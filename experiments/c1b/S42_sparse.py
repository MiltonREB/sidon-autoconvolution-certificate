def change(H,D,d,k):
    n=len(H);s=n-1-k
    def h(i):return H[i] if 0<=i<n else 0
    def g(i):return D-H[i] if 0<=i<n else 0
    return sum(v*(g(i+s)-h(i-s)-d.get(i+s,0)) for i,v in d.items())

def admissible(H,D,d):
    return sum(d.values())==0 and all(0<=i<len(H) and 0<=H[i]+v<=D for i,v in d.items())

def screen(H,D,d,rows,target):
    return admissible(H,D,d) and all(c+change(H,D,d,k)<=target for k,c in rows)

def controls():
    import random
    rng=random.Random(42);count=0
    for n in range(4,24):
        for _ in range(100):
            D=32;H=[rng.randrange(D+1) for i in range(n)];J=H.copy()
            for j in range(4):
                p,q=rng.sample(range(n),2);t=rng.randint(0,min(D-J[p],J[q]))
                J[p]+=t;J[q]-=t
            d={i:v-H[i] for i,v in enumerate(J) if v!=H[i]}
            assert admissible(H,D,d)
            for k in range(2*n-1):
                s=n-1-k
                def c(a):return sum(a[i]*(D-a[i+s]) for i in range(n) if 0<=i+s<n)
                assert c(J)-c(H)==change(H,D,d,k)
                count+=1
    print('PASS',count,'coordinated transfer coefficients')
if __name__=='__main__':controls()
