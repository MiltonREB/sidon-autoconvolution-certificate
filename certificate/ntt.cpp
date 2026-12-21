#include <vector>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <cstdint>
using namespace std;
using W=uint64_t;
using D=__uint128_t;
void check(bool b){if(!b)throw runtime_error("invalid data or arithmetic mismatch");}
W mul(W a,W b,W p){return D(a)*b%p;}
W power(W a,W n,W p){
 W z=1;
 while(n){if(n&1)z=mul(z,a,p); a=mul(a,a,p);n>>=1;}
 return z;
}
W add(W a,W b,W p){return a+b>=p?a+b-p:a+b;}
W sub(W a,W b,W p){return a>=b?a-b:a+p-b;}
void square(vector<W>& v,W p,W a){
 size_t n=v.size();
 check((p-1)%(1ULL<<32)==0 && power(a,(p-1)/2,p)==p-1);
 check((p-1)%n==0);
 W root=power(a,(p-1)/n,p);
 check(power(root,n/2,p)==p-1);
 vector<W> table(n/2,1);
 for(size_t i=1;i<table.size();i++)table[i]=mul(table[i-1],root,p);
 for(size_t h=n/2;h;h/=2){
  size_t stride=n/(2*h);
  for(size_t b=0;b<n;b+=2*h)for(size_t i=0;i<h;i++){
   W x=v[b+i],y=v[b+h+i];
   v[b+i]=add(x,y,p);
   v[b+h+i]=mul(sub(x,y,p),table[i*stride],p);
  }
 }
 for(W& x:v)x=mul(x,x,p);
 for(size_t h=1;h<n;h*=2){
  size_t stride=n/(2*h);
  for(size_t b=0;b<n;b+=2*h)for(size_t i=0;i<h;i++){
   W x=v[b+i],y=mul(v[b+h+i],i?p-table[n/2-i*stride]:1,p);
   v[b+i]=add(x,y,p);v[b+h+i]=sub(x,y,p);
  }
 }
 W inv=power(n,p-2,p);
 for(W& x:v)x=mul(x,inv,p);
}
int main(int argc,char**argv){
 check(argc==5);
 size_t n=stoull(argv[1]),w=stoull(argv[2]),N=1;
 check(n>1&&n<=(1<<21)&&(w==2||w==5));
 while(N<2*n)N*=2;
 vector<W>a(n*2),result(w*(2*n-1));
 auto read=[](const char*name,vector<W>&v){
  ifstream f(name,ios::binary);check(bool(f.read((char*)v.data(),v.size()*8)));check(f.peek()==EOF);
 };
 read(argv[3],a);read(argv[4],result);
 W P[]={2305842979148922881ULL,2305842798760296449ULL,2305842644141473793ULL,2305842343493763073ULL,2305842163105136641ULL};
 W G[]={3,3,3,5,7};
 for(size_t j=0;j<w;j++){
  W p=P[j];vector<W>v(N);
  for(size_t i=0;i<n;i++)v[i]=((D(a[2*i+1])<<64)+a[2*i])%p;
  square(v,p,G[j]);
  for(size_t i=0;i<2*n-1;i++){
   W z=0;
   for(size_t t=w;t>0;t--)z=((D(z)<<64)+result[i*w+t-1])%p;
   check(z==v[i]);
  }
  for(size_t i=2*n-1;i<N;i++)check(!v[i]);
  cout<<p<<" "<<2*n-1<<" OK"<<endl;
 }
}
