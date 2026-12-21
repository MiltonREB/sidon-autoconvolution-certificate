# K03-Q · External replay kit for the frozen K03-P witness

Version 1.0. Companion to Sidon_C1a_v1.pdf. The bound is C1a < 1.502640306396720011. This package certifies a finite witness. It does not rerun the numerical search. No third-party replay is claimed.

## Minimal route

Use an extracted copy and a 64-bit build of CPython with the standard C decimal module. Tested with CPython 3.12.16 and libmpdec 4.0.0. Allow several GB of memory. Run

    python3 -I verify_decimal.py

The only input required by this script is flex.u128le. It reads no other certificate or search files. Compare stdout with decimal.json. The last line of numerical interest is the SHA-256 of the full coefficient stream, in ascending index order, each integer occupying 40 bytes little endian. The decimal method is adapted conceptually from Sun's packing approach.

## Full local replay

On little-endian 64-bit Linux with Python 3.12, g++ with C++17, GMP development headers and sha256sum, run the following in a writable, clean copy.

    sh replay.sh

This also compares a GMP square with NTT residues over five distinct moduli and checks the coefficient-stream digest against the decimal path. It runs 18 small direct decimal comparisons, 6 decimal negative controls, 12 direct native tests and 36 single-bit mutations. Errors must terminate the run. The C++ executables expect data conforming to the supplied format. The scripts create intermediate files in the extracted directory.

## Invitation to an independent reviewer

For a separate implementation, use only flex.u128le and the mathematical definition in the note. Record the file digest, coefficient count, mass, maximum, multiplicity, zero-based maximizing index, exact ratio and strict inequality. Report the environment, software versions, method, any code shared with this package, timing and discrepancies. Keep failed checks. The expected values are in flex.json. Only compare after computing your results.

## Provenance

Frozen input archive PRDU_MD_K03P.zip SHA-256 025f7f35b09c9a09be095c6cc52cfd5ee9dccdcb88b814b253a867b3e0aa100a. K03-Q uses the same witness. The K03-P archive contains additional optimization code and search comparisons.

See ATTRIBUTION.md and SUN_SOURCES.md for the numerical data. SUN_SOURCES.md is a verbatim upstream notice describing the parent data. See LICENSES.md for scope.
