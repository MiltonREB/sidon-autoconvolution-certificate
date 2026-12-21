# Independent verification guide

This repository documents the archived numerical certificate deposited at [Zenodo DOI 10.5281/zenodo.25468938](https://doi.org/10.5281/zenodo.25468938).

## Exact input

Download the file `Sidon_C1a_certificate_v1.zip` **directly from the Zenodo DOI**. Extract into a new directory. The archive contains `flex.u128le`, `SHA256SUMS`, `verify_decimal.py`, and other verification materials.

Inspect third-party notices (`ATTRIBUTION.md`, `SUN_SOURCES.md`, `LICENSES.md`) before redistributing the data.

The input `flex.u128le` is a little-endian sequence of nonnegative 128-bit integers, with **1,979,172** entries.

Its SHA-256, from the frozen archive, is:

```text
97a78255254baa5a5e20de57f4c330f2c3f839d5d7f86839e2da4539e07616df
```

## Check the archive

On Linux with `sha256sum` installed:

```bash
unzip Sidon_C1a_certificate_v1.zip -d sidon-certificate
cd sidon-certificate
sha256sum -c SHA256SUMS
```

All 14 listed files should report OK.

## Verify using Python

The deposited README describes this command for 64-bit CPython with the standard C `decimal` implementation:

```bash
python3 -I verify_decimal.py
```

Compare the exact output with `decimal.json`. Allow **several GB of RAM**; this is not a lightweight job. The archived package was originally tested with CPython 3.12.16 and libmpdec 4.0.0.

## Full cross-check

On 64-bit little-endian Linux with Python 3.12, a C++17 compiler, GMP developer headers, and `sha256sum`:

```bash
sh replay.sh
```

This command checks hashes, exact coefficient data and full GMP-versus-NTT agreement, and runs local controls. Use an isolated writable directory. Read scripts before execution.

## Mathematical comparison

For a nonnegative integer vector (a) of length (N), define `S = sum(a)`, `C = a*a` (ordinary, not circular, convolution) and `M = max(C)`. The test certificate reports:

```text
2*N*M / S^2 < 1.502640306396720011
```

A third-party reproduction should recompute the **integer numerator and denominator** and compare by exact cross multiplication, not only floating point. Record input SHA-256, software versions, resource usage, maximum location and multiplicity, coefficient-stream digest, and any discrepancies.

The test count **2N-1 = 3,958,343** is the number of convolution coefficients for this input. The deposited preprint reports agreement of three local methods; **independent verification by an external reviewer remains pending**.

## Limits and attribution

The witness is adapted from Shuang Sun's numerical data under CC BY-NC-SA 4.0. Code and manuscript carry separate notices in the Zenodo archive. This repository does not relicense the original source material.

Please open a GitHub issue if you reproduce the bound or detect a mismatch.
