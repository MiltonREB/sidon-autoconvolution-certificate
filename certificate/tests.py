from pathlib import Path
import random,subprocess,resource
resource.setrlimit(resource.RLIMIT_CORE,(0,0))
rng=random.Random(20261220)
def enc(arr,size):return b''.join(v.to_bytes(size,'little') for v in arr)
for w in (2,5):
 for n in [2,3,8,17,63,96]:
  a=[rng.getrandbits(54 if w==2 else 125) for _ in range(n)]
  c=[sum(a[j]*a[k-j] for j in range(max(0,k+1-n),min(k+1,n))) for k in range(2*n-1)]
  Path('small.in').write_bytes(enc(a,16))
  args=[str(n),str(w),'small.in','small.out']
  subprocess.run(['./packed']+args,check=True)
  if Path('small.out').read_bytes()!=enc(c,w*8):raise ValueError('GMP')
  subprocess.run(['./ntt']+args,check=True,stdout=subprocess.DEVNULL)
  for i in [0,n-1,2*n-2]:
   c[i]^=1
   Path('small.out').write_bytes(enc(c,w*8))
   r=subprocess.run(['./ntt']+args,capture_output=True)
   if r.returncode==0 or b'invalid data or arithmetic mismatch' not in r.stderr:raise ValueError('mutation')
   c[i]^=1
print('12 direct convolution tests passed; 36 corruptions rejected')
