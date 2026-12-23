from S40_intervals import intervals
from S40_transfer import bounds

def optimize_pair(H,D,p,q,rows,M):
    # Exact minimax over the supplied rows only.
    best=intervals(H,D,p,q,rows,M-1)
    if not best:return None
    low,high=0,M-1
    while low<high:
        mid=(low+high)//2
        v=intervals(H,D,p,q,rows,mid)
        if v:high=mid;best=v
        else:low=mid+1
    best=intervals(H,D,p,q,rows,low)
    return low,best

def controls():
    import random
    rng=random.Random(403)
    for _ in range(1000):
        n=rng.randint(2,12);D=16
        H=[rng.randrange(D+1) for i in range(n)]
        p,q=rng.sample(range(n),2)
        def profile(a):
            return [sum(a[i]*(D-a[i+s]) for i in range(n) if 0<=i+s<n) for s in range(n-1,-n,-1)]
        C=profile(H);M=max(C)
        lo,hi=bounds(H,D,p,q)
        vals=[]
        for d in range(lo,hi+1):
            a=H.copy();a[p]+=d;a[q]-=d
            vals.append((max(profile(a)),d))
        optimum=min(v for v,d in vals)
        got=optimize_pair(H,D,p,q,list(enumerate(C)),M)
        if optimum==M:assert got is None
        else:
            assert got[0]==optimum
            assert {d for l,r in got[1] for d in range(l,r+1)}=={d for v,d in vals if v==optimum}
    print('PASS 1000 exact minimax controls')
if __name__=='__main__':controls()
