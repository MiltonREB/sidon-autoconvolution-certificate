"""Offline certificate for K03-P. CPython 3.11+ with the C decimal module."""
import hashlib, json, sys, time
from decimal import Decimal, localcontext, Inexact, Rounded
from fractions import Fraction
from pathlib import Path
from _decimal import __libmpdec_version__

N=1979172
DIGEST='97a78255254baa5a5e20de57f4c330f2c3f839d5d7f86839e2da4539e07616df'
K=699319
M=2565710073498795700213723879928933231742666198065421592211188913234852083208
S=82211588464492421494748879038499789564136
LIMIT=1502640306396720011
def check(ok,reason):
    if not ok: raise ValueError(reason)
def parse(raw,n,digest):
    check(len(raw)==16*n,'length')
    check(hashlib.sha256(raw).hexdigest()==digest,'SHA-256')
    return [int.from_bytes(raw[i:i+16],'little') for i in range(0,len(raw),16)]
def square(a):
    n=len(a)
    check(n and min(a)>=0 and max(a)>0,'heights')
    B=sum(v*v for v in a)
    w=80
    check(B<10**w,'packing bound')
    digits=(2*n-1)*w
    with localcontext() as ctx:
        ctx.prec=2*n*w
        ctx.Emax=ctx.prec+1
        ctx.Emin=-ctx.Emax
        ctx.traps[Inexact]=ctx.traps[Rounded]=True
        x=Decimal(''.join(str(v).zfill(w) for v in reversed(a)))
        y=x*x
        check(y.is_finite() and y.adjusted()<digits,'product length')
        packed=format(y,'f').zfill(digits)
        check(len(packed)==digits and packed.isdigit(),'product encoding')
    for end in range(digits,0,-w):
        v=int(packed[end-w:end])
        check(v<=B,'coefficient outside bound')
        yield v
def verify(path):
    a=parse(path.read_bytes(),N,DIGEST)
    check(sum(a)==S,'sum')
    peak=-1;total=0;count=0;h=hashlib.sha256()
    for k,v in enumerate(square(a)):
        total+=v
        h.update(v.to_bytes(40,'little'))
        if v>peak:peak=v;idx=k;count=1
        elif v==peak:count+=1
    check(k+1==2*N-1 and total==S*S,'sum of coefficients')
    check((peak,idx,count)==(M,K,1),'maximum')
    check(sum(a[i]*a[K-i] for i in range(K+1))==M,'direct peak')
    num=2*N*M;den=S*S
    check((LIMIT-1)*den<num*10**18<LIMIT*den,'strict decimal enclosure')
    print(json.dumps(dict(n=N,coefficients=k+1,peak=peak,index=idx,multiplicity=count,
      sum_heights=S,ratio=str(Fraction(num,den)),ceiling18=LIMIT,
      positive_slack=LIMIT*den-num*10**18,sha256_coefficients_u320le=h.hexdigest()),indent=2))
if __name__=='__main__':
    verify(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('flex.u128le'))
