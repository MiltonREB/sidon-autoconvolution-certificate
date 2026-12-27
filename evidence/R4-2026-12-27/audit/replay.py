"""Run from a fresh checkout. Python 3.9+, little-endian Linux with g++ and GMP."""
import sys, json, hashlib, struct, subprocess, math, tempfile
from pathlib import Path
from fractions import Fraction as Q
base=Path(__file__).resolve().parent
if not __debug__ or sys.byteorder!='little':
    raise SystemExit('Assertions and little-endian host required')
P=[2130706433,2113929217,2088763393,1811939329,2013265921]
assert len(set(P))==5 and all(all(p%i for i in range(2,math.isqrt(p)+1)) for p in P)
rows=json.loads((base/'stages.json').read_text())
assert list(rows)==['F','Fprime','F2.600']+['F'+str(i) for i in range(3,21)]+['R'+str(i) for i in range(1,5)]
def replay(folder):
    prev=None
    comparisons=0
    with tempfile.TemporaryDirectory() as tmp:
        t=Path(tmp)
        for name,libs in [('exact',['-lgmpxx','-lgmp']),('ntt_audit',[])]:
            subprocess.run(['g++','-std=c++17','-O3',str(base/(name+'.cpp')),*libs,'-o',str(t/name)],check=True)
        for tag,r in rows.items():
            n=r['n']
            path=folder/tag
            b=path.read_bytes()
            assert len(b)==8*n and hashlib.sha256(b).hexdigest()==r['witness_sha256'],tag
            v=memoryview(b).cast('Q')
            s=sum(v)
            s2=sum(x*x for x in v)
            L=1<<(2*n-2).bit_length()
            assert s==int(r['S'])>0 and s2==int(r['S2'])<math.prod(P)<2**192
            assert all((p-1)%L==0 for p in P)
            M,k=int(r['M']),r['peak']
            assert 0<=k<2*n-1 and sum(v[i]*v[k-i] for i in range(max(0,k-n+1),min(k+1,n)))==M
            a,q=subprocess.check_output([t/'exact',path,t/'coeff'],text=True).splitlines()
            assert list(map(int,a.split()[1:10:2]))==[n,s,s2,M,k],tag
            x=Q(2*n*M,s*s)
            assert x==Q(q)==Q(r['Q']) and Q(r['upper_18'])-Q(1,10**18)<x<Q(r['upper_18'])
            assert prev is None or prev>x
            prev=x
            out=subprocess.check_output([t/'ntt_audit',path,t/'coeff'],text=True)
            assert [line.split()[:3] for line in out.splitlines()]==[[str(p),'PASS',str(L)] for p in P]
            comparisons+=5*L
            print(tag,n,r['upper_18'],k,5*L,'PASS',flush=True)
    print('PASS',len(rows),'witnesses,',len(rows)-1,'strict improvements,',comparisons,'modular positions including padding')

def restore(folder,kit):
    """Decode numerical differences only. A hash pins each recovered array."""
    import array, gzip, zlib, zipfile
    archive=kit/'C1a_R4_evidence.zip'
    assert hashlib.sha256(archive.read_bytes()).hexdigest()=='c3b5edd470ef114d4e1812fdc9db5abd59a377fff82ccc37f656b0768a0cf6a7'
    with zipfile.ZipFile(archive) as z:
        ledger=json.loads(z.read('history.json'))
        del ledger['J']
        assert ledger=={tag:r for tag,r in rows.items() if tag!='F'}
        fp=gzip.decompress(z.read('data/Fprime.gz'))
        last=gzip.decompress(z.read('data/R4.gz'))
    def delta(tag):
        size=8*rows[tag]['n']
        files=sorted((base/'blocks').glob(tag+'.z.??'))
        packed=b''.join(p.read_bytes() for p in files)
        planes=zlib.decompress(packed)
        assert len(planes)==size
        raw=bytearray(size)
        for i in range(8):
            raw[i::8]=planes[i*(size//8):(i+1)*(size//8)]
        return memoryview(raw).cast('q')
    def save(tag,b):
        assert len(b)==rows[tag]['n']*8 and hashlib.sha256(b).hexdigest()==rows[tag]['witness_sha256'],tag
        (folder/tag).write_bytes(b)
    save('Fprime',fp)
    save('R4',last)
    a=memoryview(fp).cast('Q')
    save('F',array.array('Q',(x-y for x,y in zip(a,delta('Fprime')))).tobytes())
    for tag in list(rows)[2:-1]:
        d=delta(tag)
        factor=len(d)//len(a)
        assert factor in (1,2) and factor*len(a)==len(d)
        a=array.array('Q',(a[i//factor]+h for i,h in enumerate(d)))
        save(tag,a.tobytes())

def check_tables(kit):
    import csv
    with (kit/'history.csv').open(newline='') as f:
        table=list(csv.DictReader(f))
    assert [r['stage'] for r in table]==['J']+list(rows)[1:]
    j=Q(table[0]['exact_quotient'])
    margin=j-Q(rows['Fprime']['Q'])
    assert margin>0
    for entry in table[1:]:
        r=rows[entry['stage']]
        assert int(entry['N'])==r['n'] and entry['strict_upper_18']==r['upper_18']
        assert entry['exact_quotient']==r['Q']
        diff=j-Q(r['Q'])
        assert diff==Q(entry['margin_vs_J_exact'])
        assert abs(Q(entry['factor_vs_Fprime_margin'])-diff/margin)<=Q(1,2*10**9)
    assert Q('313.00768')<diff/margin<Q('313.00769')

if __name__=='__main__':
    kit=base.parent
    check_tables(kit)
    subprocess.run([sys.executable,str(kit/'assemble.py')],check=True)
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp)
        restore(folder,kit)
        replay(folder)
