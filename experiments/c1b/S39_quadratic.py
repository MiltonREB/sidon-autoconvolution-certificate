import numpy as np
from scipy.signal import fftconvolve
from S39_fft import forward,adjoint,project,precondition

def residual(h,z,gaps,epsilon):
    # Gaps must be computed from exact integers and scaled by D*step.
    return forward(h,z)-epsilon*fftconvolve(z,z[::-1])-gaps

def gradient(h,z,gaps,epsilon,target):
    r=np.maximum(residual(h,z,gaps,epsilon)+target,0)
    return 2*adjoint(h+epsilon*z,r)

def direction(h,z,gaps,epsilon,target):
    return project(h+epsilon*z,-precondition(gradient(h,z,gaps,epsilon,target)))

def controls():
    rng=np.random.default_rng(3904)
    for n in (3,7,16,31,64):
        for _ in range(20):
            h=rng.uniform(.2,.8,n);z=rng.normal(size=n);v=rng.normal(size=n)
            eps=.001;gaps=rng.random(2*n-1);target=.1
            direct=(np.convolve(h+eps*z,(1-h-eps*z)[::-1])-np.convolve(h,(1-h)[::-1]))/eps-gaps
            assert np.allclose(residual(h,z,gaps,eps),direct,atol=1e-10)
            def loss(x):
                r=np.maximum(residual(h,x,gaps,eps)+target,0)
                return r@r
            t=1e-5
            assert np.isclose((loss(z+t*v)-loss(z-t*v))/(2*t),gradient(h,z,gaps,eps,target)@v,rtol=1e-5,atol=1e-6)
    print('PASS 100 quadratic and gradient controls')
if __name__=='__main__': controls()
