"""Active-gradient selection for C1b. Candidate generation only."""
import numpy as np

def select(h, active, count, seed=37):
    n=len(h)
    D=1<<128
    f=np.array([v/D for v in h])
    ids=np.arange(n)
    score=np.zeros(n)
    mean=np.zeros(n)
    for k in active:
        s=n-1-k
        j=ids+s
        l=ids-s
        grad=np.where((j>=0)&(j<n),1-f[np.clip(j,0,n-1)],0)-np.where((l>=0)&(l<n),f[np.clip(l,0,n-1)],0)
        score+=grad*grad
        mean+=grad
    score=np.maximum(0,score/len(active)-(mean/len(active))**2)
    mean/=len(active)
    donors=np.flatnonzero(f>0)
    receivers=np.flatnonzero(f<1)
    q=count//4
    chosen=set(donors[np.argsort(mean[donors])[-q:]].tolist())
    chosen.update(receivers[np.argsort(mean[receivers])[:q]].tolist())
    for i in np.argsort(score)[::-1]:
        if len(chosen)>=3*count//4: break
        chosen.add(int(i))
    rng=np.random.default_rng(seed)
    remaining=np.array(sorted(set(range(n))-chosen))
    chosen.update(rng.choice(remaining,count-len(chosen),replace=False).tolist())
    return np.array(sorted(chosen),dtype=np.int64)
