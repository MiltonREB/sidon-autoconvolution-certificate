def coefficients(H,D,p,q,k):
    n=len(H)
    s=n-1-k
    def h(i): return H[i] if 0<=i<n else 0
    def g(i): return D-H[i] if 0<=i<n else 0
    A=g(p+s)-g(q+s)-h(p-s)+h(q-s)
    B=-2 if s==0 else int(s==p-q)+int(s==q-p)
    return A,B

def bounds(H,D,p,q):
    return max(-H[p],H[q]-D),min(D-H[p],H[q])

def screen(H,D,p,q,delta,rows,target):
    lo,hi=bounds(H,D,p,q)
    if not lo<=delta<=hi:return False
    for k,c in rows:
        a,b=coefficients(H,D,p,q,k)
        if c+a*delta+b*delta*delta>target:return False
    return True

def controls():
    import random
    rng=random.Random(40)
    count=0
    for n in range(2,13):
        for _ in range(100):
            D=16;H=[rng.randrange(D+1) for _ in range(n)]
            p,q=rng.sample(range(n),2)
            lo,hi=bounds(H,D,p,q);delta=rng.randint(lo,hi)
            J=H.copy();J[p]+=delta;J[q]-=delta
            def c(a,k):
                s=n-1-k
                return sum(a[i]*(D-a[i+s]) for i in range(n) if 0<=i+s<n)
            for k in range(2*n-1):
                a,b=coefficients(H,D,p,q,k)
                assert c(J,k)==c(H,k)+a*delta+b*delta*delta
                count+=1
    print('PASS',count,'exact transfer coefficients')
if __name__=='__main__':controls()
