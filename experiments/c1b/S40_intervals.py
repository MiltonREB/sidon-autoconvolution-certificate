from S40_transfer import coefficients,bounds

def feasible(a,b,c,lo,hi):
    # Solve b*x*x+a*x+c <= 0 over integer interval.
    if lo>hi:return []
    def f(x):return b*x*x+a*x+c
    cuts=[lo,hi+1]
    if b:
        t=(-a)//(2*b)
        cuts.extend(x for x in (t,t+1,t+2) if lo<x<=hi)
    cuts=sorted(set(cuts));out=[]
    for l,r in zip(cuts,cuts[1:]):
        r-=1
        if f(l)<=0 and f(r)<=0:out.append((l,r))
        elif f(l)>0 and f(r)>0:continue
        else:
            x,y=l,r
            left=f(l)<=0
            while x<y:
                m=(x+y)//2
                if (f(m)<=0)==left:x=m+1
                else:y=m
            out.append((l,x-1) if left else (x,r))
    return out

def intervals(H,D,p,q,rows,target):
    lo,hi=bounds(H,D,p,q)
    result=[(lo,hi)]
    for k,c in rows:
        a,b=coefficients(H,D,p,q,k)
        result=[v for l,r in result for v in feasible(a,b,c-target,l,r)]
        if not result:break
    return result

def controls():
    import random
    rng=random.Random(401)
    for _ in range(20000):
        a,b,c=[rng.randint(-100,100) for _ in range(3)]
        lo=rng.randint(-100,0);hi=rng.randint(0,100)
        got={x for l,r in feasible(a,b,c,lo,hi) for x in range(l,r+1)}
        assert got=={x for x in range(lo,hi+1) if b*x*x+a*x+c<=0}
    print('PASS 20000 exact interval controls')
if __name__=='__main__':controls()
