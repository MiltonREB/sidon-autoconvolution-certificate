import json,hashlib,sys
from pathlib import Path
from fractions import Fraction
r=json.loads(Path('decimal.json').read_text())
f=json.loads(Path('flex.json').read_text())
def check(ok):
 if not ok:raise ValueError('certificate mismatch')
check(hashlib.sha256(Path('flex.u128le').read_bytes()).hexdigest()==f['sha256'])
for a,b in [('peak','M'),('n','N'),('index','k'),('sum_heights','S'),('ratio','exact'),('multiplicity','count'),('ceiling18','ceil18'),('sha256_coefficients_u320le','convolution_sha256')]:check(r[a]==f[b])
p=Path('product.bin')
check(p.stat().st_size==40*(2*f['N']-1))
h=hashlib.sha256();total=0;peak=-1;cnt=0
with p.open('rb') as file:
 for i in range(2*f['N']-1):
  x=file.read(40);h.update(x);v=int.from_bytes(x,'little')
  check(v<=f['S2']);total+=v
  if v>peak:peak=v;k=i;cnt=1
  elif v==peak:cnt+=1
check((peak,k,cnt,total)==(f['M'],f['k'],1,f['S']**2))
check(h.hexdigest()==f['convolution_sha256'])
b=Path('flex.u128le').read_bytes()
check(sum(int.from_bytes(b[i:i+16],'little')**2 for i in range(0,len(b),16))==f['S2'])
primes=[2305842979148922881,2305842798760296449,2305842644141473793,2305842343493763073,2305842163105136641]
import math
check(f['S2']<math.prod(primes)<2**320)
sun=Fraction(2538990768824124071766318127819740555420537324528095032704243302280295031991435264,1689686319473703938748634094540104469461568547599087829559686642877234443417536929)
q=Fraction(f['exact'])
check(q<sun)
print('PASS all paths',h.hexdigest(),'Sun gap',float(sun-q))
