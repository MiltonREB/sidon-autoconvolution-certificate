#include <gmpxx.h>
#include <cstdint>
#include <vector>
#include <fstream>
#include <iostream>
#include <algorithm>
#include <cassert>
#include <chrono>
using U=unsigned __int128;
using namespace std;
string dec(U x){if(!x)return "0";string s;while(x){s+=char('0'+x%10);x/=10;}reverse(s.begin(),s.end());return s;}
int main(int argc,char**argv){
 if(argc!=3)return 1;
 ifstream in(argv[1],ios::binary|ios::ate);assert(in); size_t n=in.tellg()/8;in.seekg(0);
 vector<uint64_t>a(n);in.read((char*)a.data(),n*8);assert(in);
 U s=0; mpz_class M2=0; for(auto x:a){s+=x; mpz_class t(x);M2+=t*t;} assert(mpz_sizeinbase(M2.get_mpz_t(),2)<=192);
 vector<uint64_t> words(3*n);for(size_t i=0;i<n;i++)words[3*i]=a[i];
 mpz_class A,C;mpz_import(A.get_mpz_t(),words.size(),-1,8,0,0,words.data());words.clear();words.shrink_to_fit();
 C=A*A;A=0;
 size_t count=0; vector<uint64_t> packed(3*(2*n-1));mpz_export(packed.data(),&count,-1,8,0,0,C.get_mpz_t());assert(count<=packed.size());vector<uint64_t> out(2*(2*n-1));for(size_t i=0;i<2*n-1;i++){assert(packed[3*i+2]==0);out[2*i]=packed[3*i];out[2*i+1]=packed[3*i+1];}
 U M=0;size_t k=0;mpz_class total=0;for(size_t i=0;i<2*n-1;i++){U c=U(out[2*i])+(U(out[2*i+1])<<64);if(c>M){M=c;k=i;}}
 for(size_t i=0;i<2*n-1;i++){mpz_class t;mpz_import(t.get_mpz_t(),2,-1,8,0,0,&out[2*i]);total+=t;}
 mpz_class S(dec(s));assert(total==S*S);
 U direct=0;for(size_t i=(k>=n?k-n+1:0);i<n&&i<=k;i++)direct+=U(a[i])*a[k-i];assert(direct==M);
 ofstream f(argv[2],ios::binary);f.write((char*)out.data(),out.size()*8);assert(f);
 cout<<"N "<<n<<" S "<<dec(s)<<" S2 "<<M2<<" M "<<dec(M)<<" peak "<<k<<" PASS total direct_peak\n";
 mpq_class q(mpz_class(2*n)*mpz_class(dec(M)),S*S);q.canonicalize();cout<<q<<"\n";
}
