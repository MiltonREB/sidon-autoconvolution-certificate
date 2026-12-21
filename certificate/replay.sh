set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
python3 controls.py
python3 -I verify_decimal.py > fresh.json
cmp decimal.json fresh.json
g++ -std=c++17 -O3 ntt.cpp -o ntt
g++ -std=c++17 -O3 packed.cpp -lgmpxx -lgmp -o packed
python3 tests.py
./packed 1979172 5 flex.u128le product.bin
./ntt 1979172 5 flex.u128le product.bin
python3 compare.py
