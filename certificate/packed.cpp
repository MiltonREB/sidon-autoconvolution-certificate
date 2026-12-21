#include <cstdint>
#include <gmpxx.h>
#include <vector>
#include <fstream>
#include <stdexcept>
using namespace std;
int main(int argc,char**argv){
 if(argc!=5)return 1;
 size_t n=stoull(argv[1]),w=stoull(argv[2]);
 if(n<2||n>2097152||(w!=2&&w!=5))return 1;
 ifstream f(argv[3],ios::binary);
 vector<uint64_t>v(n*w,0);
 for(size_t i=0;i<n;i++)if(!f.read((char*)&v[i*w],16))return 2;
 if(f.peek()!=EOF)return 3;
 mpz_class x,z;
 mpz_import(x.get_mpz_t(),v.size(),-1,8,-1,0,v.data());
 z=x*x;
 if(mpz_sizeinbase(z.get_mpz_t(),2)>(2*n-1)*w*64)return 4;
 vector<uint64_t>y((2*n-1)*w,0);
 size_t count;
 mpz_export(y.data(),&count,-1,8,-1,0,z.get_mpz_t());
 ofstream out(argv[4],ios::binary);
 out.write((char*)y.data(),y.size()*8);out.close();
 return !out;
}
