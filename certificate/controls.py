from verify_decimal import square,parse
import random,hashlib
rng=random.Random(91203)
for n in [2,3,7,32,67,128]:
 for a in [[0]*(n-1)+[1],[1]+[0]*(n-1),[rng.randrange(10**35) for i in range(n)]]:
  c=[sum(a[j]*a[i-j] for j in range(max(0,i-n+1),min(n,i+1))) for i in range(2*n-1)]
  if list(square(a))!=c:raise ValueError('direct mismatch')
raw=bytes(32);digest=hashlib.sha256(raw).hexdigest()
for b in [raw[:-1],raw+b'0',b'1'+raw[1:]]:
 try:parse(b,2,digest)
 except ValueError:continue
 raise ValueError('mutation')
for v in [[0,0],[-1,2],[10**40]]:
 try:list(square(v))
 except ValueError:continue
 raise ValueError('bad input')
print('PASS decimal: 18 direct comparisons and 6 rejected inputs')
