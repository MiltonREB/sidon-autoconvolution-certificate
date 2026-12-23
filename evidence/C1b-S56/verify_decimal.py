import decimal as d, lzma, hashlib, json, time
from pathlib import Path
root=Path(__file__).resolve().parent
raw=lzma.decompress((root/'witness.xz').read_bytes())
meta=json.loads((root/'certificate.json').read_text())
assert hashlib.sha256(raw).hexdigest()==meta['raw_sha256']
H=[int.from_bytes(raw[i:i+17],'little') for i in range(0,len(raw),17)]
N=len(H);D=1<<128;w=85
assert N==876544 and 2*sum(H)==N*D and min(H)>=0 and max(H)<=D
assert 10**w>N*D*D//2
d.getcontext().prec=2*N*w+10
d.getcontext().Emax=2*N*w+10
d.getcontext().Emin=-(2*N*w+10)
d.getcontext().traps[d.Inexact]=True
d.getcontext().traps[d.Rounded]=True
t=time.monotonic()
x=d.Decimal(''.join(str(v).zfill(w) for v in reversed(H)))
y=d.Decimal(''.join(str(D-v).zfill(w) for v in H))
z=format(x*y,'f').zfill((2*N-1)*w)
M=0;peak=0
for k in range(2*N-1):
    end=len(z)-k*w
    c=int(z[end-w:end])
    if c>M:M=c;peak=k
assert M==int(meta['M'])==19327785202998657539679463644811177133919176431757805101011328626741273818175473579
s=(2*M*10**36+N*D*D-1)//(N*D*D)
print('PASS',2*N-1,'exact coefficients', 'M',M,'peak',peak,'upper36',s,'seconds',time.monotonic()-t)
print('raw_sha256',hashlib.sha256(raw).hexdigest())
