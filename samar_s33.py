import lzma, numpy as np, hashlib, json
from pathlib import Path
from scipy.optimize import linprog
from decimal import Decimal,getcontext
p=Path(__file__).parent; D=1<<128
raw=lzma.decompress((p/'samar_s32.xz').read_bytes()); H=[int.from_bytes(raw[i:i+17],'little') for i in range(0,len(raw),17)]; n=len(H)
r=(p/'samar_s32_profile.u280le').read_bytes(); R=[int.from_bytes(r[i:i+35],'little') for i in range(0,len(r),35)]; M=max(R); active=sorted(range(len(R)),key=R.__getitem__,reverse=True)[:450]
rng=np.random.default_rng(145); ids=sorted(set(int(i) for i in rng.integers(0,n,12800) if 0<H[i]<D)); scale=10**23
def grad(i,s):return (D-H[i+s] if 0<=i+s<n else 0)-(H[i-s] if 0<=i-s<n else 0)
A=np.array([[grad(i,n-1-j)/D for i in ids] for j in active]); gaps=np.array([(M-R[j])/(D*scale) for j in active]); k=len(ids)
res=linprog(np.r_[np.zeros(k),-1.],A_ub=np.c_[A,np.ones(len(active))],b_ub=gaps,A_eq=[np.r_[np.ones(k),0]],b_eq=[0],bounds=[(max(-1,-H[i]/scale),min(1,(D-H[i])/scale)) for i in ids]+[(None,None)],method='highs',options={'time_limit': 2400, 'disp': True}); print('LP',res.success,res.fun,flush=True)
if not res.success:raise SystemExit()
v=[int(round(x*scale)) for x in res.x[:-1]]; v[-1]-=sum(v); assert sum(v)==0
# full independent GMP gate, using existing verifier implementation
import ctypes as c
G=c.CDLL('libgmp.so.10'); Z=c.c_long*4; a,b,z=Z(),Z(),Z(); imp=G.__gmpz_import; exp=G.__gmpz_export; imp.argtypes=[c.c_void_p,c.c_size_t,c.c_int,c.c_size_t,c.c_int,c.c_size_t,c.c_void_p];exp.argtypes=[c.c_void_p,c.POINTER(c.c_size_t),c.c_int,c.c_size_t,c.c_int,c.c_size_t,c.c_void_p];exp.restype=c.c_void_p
for x in (a,b,z):G.__gmpz_init(x)
best=M
for div in [1,2,3,4,5,7,10,20]:
 w=[x//div for x in v];w[-1]-=sum(w); T=H.copy()
 for i,x in zip(ids,w):T[i]+=x
 if min(T)<0 or max(T)>D:continue
 assert sum(T)*2==n*D
 aa=b''.join(x.to_bytes(35,'little') for x in T);bb=b''.join((D-x).to_bytes(35,'little') for x in reversed(T));imp(a,len(aa),-1,1,0,0,aa);imp(b,len(bb),-1,1,0,0,bb);G.__gmpz_mul(z,a,b);out=c.create_string_buffer((2*n-1)*35);cnt=c.c_size_t();exp(out,c.byref(cnt),-1,1,0,0,z); rr=out.raw; peak=max(int.from_bytes(rr[i:i+35],'little') for i in range(0,len(rr),35));print('div',div,'gain',M-peak,flush=True)
 if peak<best:
  best=peak; data=b''.join(x.to_bytes(17,'little') for x in T);(p/'samar_s33.xz').write_bytes(lzma.compress(data));(p/'samar_s33_profile.u280le').write_bytes(rr);getcontext().prec=85; report=dict(M=str(peak),parent_M=str(M),Q=str(Decimal(2*peak)/Decimal(n*D*D)),gain=str(Decimal(2*(M-peak))/Decimal(n*D*D)),changed=sum(x!=0 for x in w),raw_sha256=hashlib.sha256(data).hexdigest(),div=div);(p/'samar_s33.json').write_text(json.dumps(report,indent=2));print(report,flush=True)
