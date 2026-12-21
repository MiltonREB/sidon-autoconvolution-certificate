# Verification guide — version 1.0

## Frozen input and exact results

The version DOI is [10.5281/zenodo.25468938](https://doi.org/10.5281/zenodo.25468938).

| Item | Expected value |
|---|---|
| Archive | Sidon_C1a_certificate_v1.zip |
| Archive size | 22,785,650 bytes |
| Archive SHA-256 | `fd1e38107baefcc7ab73da5926b5a23ba660a3a39b3709e6c1598c9d4cd98664` |
| Witness | flex.u128le |
| Witness size | 31,666,752 bytes |
| Witness format | 1,979,172 unsigned 128-bit integers, little-endian, no header |
| Witness SHA-256 | `97a78255254baa5a5e20de57f4c330f2c3f839d5d7f86839e2da4539e07616df` |
| Linear convolution size | 3,958,343 |
| Unique maximum index (zero-based) | 699319 |
| Strict upper bound | 1.502640306396720011 |
| SHA-256 of coefficient stream (40 bytes per coefficient, little-endian, ascending index) | `48ca8d3daecf9a98b9af5e341d913b6c39253b2557dec7aad90c768be98ef6c8` |

The exact mass, peak, sum of squared heights and ratio are in [flex.json](certificate/flex.json). Attribution and data licensing are in the same directory.

## Environment

64-bit little-endian Linux, Python 3.12 with the C decimal implementation, C++17 compiler, GMP development headers, sha256sum. On Ubuntu install the compiler and GMP headers with `sudo apt-get install g++ libgmp-dev`. Allow several GB of RAM and writable space (the packed convolution file alone is about 151 MiB). Source-only controls run without the witness.

## Get the exact witness

From the repository root:

```bash
python3 prepare_witness.py
```

For a locally downloaded Zenodo ZIP:

```bash
python3 prepare_witness.py /path/to/Sidon_C1a_certificate_v1.zip
```

The installer checks the exact ZIP SHA-256 and size, CRC and 14 manifest entries, including the witness. It compares all archived text files with the Git checkout and installs only the witness. No network download is needed if using the local ZIP.

## Compute

```bash
cd certificate
sha256sum -c SHA256SUMS
python3 -I verify_decimal.py > fresh.json
cmp decimal.json fresh.json
```

The decimal-only route uses integer-valued decimal operations with sufficient precision and traps rounding and inexact arithmetic. Full replay:

```bash
sh replay.sh
```

This also performs small exact comparisons and intentional corruption tests, computes the packed GMP square, checks all coefficients and the zero padding with five NTT moduli, checks bounds and computes the coefficient-stream digest. A successful full run ends in `PASS all paths`. Read the scripts before execution.

For source-only controls with no witness:

```bash
python3 controls.py
g++ -std=c++17 -O3 ntt.cpp -o ntt
g++ -std=c++17 -O3 packed.cpp -lgmpxx -lgmp -o packed
python3 tests.py
```

## Third-party reproduction

Use the definition in the paper and recompute the sum of heights, ordinary convolution, maximum, exact ratio and strict decimal inequality by integer cross multiplication. Report the input and coefficient SHA-256, maximum location, multiplicity, environment, method, resource usage and discrepancies. If using the supplied implementation, record that fact. An independently implemented checker is particularly valuable.

The numerical conclusion is a bound for this witness. An automated run is computational replication, not peer review or a proof of global optimality.
