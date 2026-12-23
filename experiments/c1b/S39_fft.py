import numpy as np
from scipy.signal import fftconvolve

def forward(h,d):
    return fftconvolve(d,(1-h)[::-1])-fftconvolve(h,d[::-1])

def adjoint(h,w):
    return fftconvolve(w,1-h,mode='valid')-fftconvolve(w,h[::-1],mode='valid')[::-1]

def project(h,z):
    # Project onto zero-sum tangent cone with boundary signs.
    lo,hi=float(z.min()),float(z.max())
    def at(t):
        a=z-t
        return np.where(h==0,np.maximum(a,0),np.where(h==1,np.minimum(a,0),a))
    for _ in range(64):
        mid=(lo+hi)/2
        if at(mid).sum()>0: lo=mid
        else: hi=mid
    return at((lo+hi)/2)

def precondition(z):
    out=1e-5*z.copy()
    for s,w in zip((1,5,23,101,457,1559,4096),(.6,.1,.025,.005,.001,.00025,.0001)):
        if s>=len(z): continue
        v=w*(z[:-s]-z[s:])
        out[:-s]+=v
        out[s:]-=v
    return out

def controls():
    rng=np.random.default_rng(39)
    for n in (2,3,7,16,31,64,127,256):
        for _ in range(20):
            h=rng.random(n);d=rng.normal(size=n);w=rng.normal(size=2*n-1)
            f=forward(h,d)
            direct=np.convolve(d,(1-h)[::-1])-np.convolve(h,d[::-1])
            assert np.allclose(f,direct,atol=1e-10)
            assert np.allclose(f@w,d@adjoint(h,w),atol=1e-9)
            h[0]=0;h[-1]=1
            p=project(h,d)
            assert abs(p.sum())<1e-10 and p[0]>=0 and p[-1]<=0
    print('PASS 160 operator/adjoint/projection controls')

if __name__=='__main__': controls()
