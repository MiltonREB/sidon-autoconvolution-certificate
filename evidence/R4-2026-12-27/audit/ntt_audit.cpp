#include <cstdint>
#include <fstream>
#include <vector>
#include <iostream>
#include <cassert>
#include <chrono>
using namespace std; using U=unsigned __int128;
template<uint32_t P> uint32_t mul(uint32_t a,uint32_t b){return uint64_t(a)*b%P;}
template<uint32_t P> uint32_t powm(uint32_t a,uint64_t e){uint32_t r=1;for(;e;e>>=1,a=mul<P>(a,a))if(e&1)r=mul<P>(r,a);return r;}
template<uint32_t P> void test(const vector<uint64_t>&v,const vector<uint64_t>&c){
 size_t n=1;while(n<2*v.size()-1)n*=2;assert((P-1)%n==0);
 uint32_t root=0;for(uint32_t j=2;!root;j++){auto r=powm<P>(j,(P-1)/n);if(powm<P>(r,n/2)==P-1)root=r;}
 vector<uint32_t>a(n);for(size_t i=0;i<v.size();i++)a[i]=v[i]%P;
 for(size_t l=n;l>=2;l>>=1){size_t h=l/2;auto wstep=powm<P>(root,n/l);for(size_t i=0;i<n;i+=l){uint32_t w=1;for(size_t j=0;j<h;j++){auto u=a[i+j],v=a[i+j+h];uint32_t s=u+v;if(s>=P)s-=P;uint32_t d=u>=v?u-v:u+P-v;a[i+j]=s;a[i+j+h]=mul<P>(d,w);w=mul<P>(w,wstep);}}}
 for(auto &x:a)x=mul<P>(x,x);
 auto inv=powm<P>(root,P-2);for(size_t l=2;l<=n;l<<=1){size_t h=l/2;auto step=powm<P>(inv,n/l);for(size_t i=0;i<n;i+=l){uint32_t w=1;for(size_t j=0;j<h;j++){auto u=a[i+j],v=mul<P>(a[i+j+h],w);uint32_t s=u+v;if(s>=P)s-=P;a[i+j]=s;a[i+j+h]=u>=v?u-v:u+P-v;w=mul<P>(w,step);}}}
 auto invn=powm<P>(n,P-2);for(size_t i=0;i<n;i++){auto x=mul<P>(a[i],invn);auto want=i<c.size()/2?uint32_t((U(c[i*2+1])<<64|c[i*2])%P):0;assert(x==want);}
 cout<<P<<" PASS "<<n<<" root "<<root<<endl;
}
vector<uint64_t> read(const char*name){ifstream f(name,ios::binary|ios::ate);assert(f);size_t n=f.tellg()/8;f.seekg(0);vector<uint64_t>a(n);f.read((char*)a.data(),n*8);assert(f);return a;}
int main(int argc,char**argv){assert(argc==3);auto v=read(argv[1]),c=read(argv[2]);assert(c.size()==2*(2*v.size()-1));test<2130706433>(v,c);test<2113929217>(v,c);test<2088763393>(v,c);test<1811939329>(v,c);test<2013265921>(v,c);}
