# F7 verification-only certificate

## Download the certificate

Download all 3 numbered parts and reassemble the archive in this directory:

```sh
cat C1a_F7_certificate.zip.part[0-9][0-9] > C1a_F7_certificate.zip
```

Check the archive and certificate metadata with `sha256sum -c SHA256SUMS`. Then extract the archive into a fresh directory and run `python3 verify.py`.


This is a verifier-only release for the fixed witness. It retains the witness, exact GMP verifier, independent five-prime NTT audit, exact certificate metadata, checksums, attribution, and license notices. Search and optimization programs, search logs, and intermediate candidate data are excluded.
The fixed parent vector is included solely to check the exact reconstruction of the preceding certified witness; it is not a search program.

## Certified quantities

| Quantity | Value |
| --- | --- |
| Number of heights (n) | 1979172 |
| Sum (S) | 17826796510238658256118 |
| Sum of squares (S2) | 889882088528577720670270506537209198332 |
| Maximum convolution coefficient (M) | 120639099654987885624486070748727066968 |
| First peak index (zero-based) | 719319 |
| Exact quotient q | 119382764071180841783592672807949823292595248/79448668454364301108637763714893321221107481 |
| Strict upper bound (18 decimals) | 1.502640212777824944 |
| Witness SHA-256 | `7f063b989817eef17f43f5c9dda09066cb2a974769397faef5078db9527f1cd1` |

## Reproduce the verification

Extract this archive into a fresh directory and run `python3 verify.py` on little-endian Linux x86-64 with Python 3, GNU C++, and GMP development headers. Do not run Python with `-O`; the verifier uses assertions. It checks every packaged SHA-256 entry, the fixed witness hash, exact sums, the GMP integer convolution and peak, the rational quotient, and five modular NTT comparisons including padding.

AI assistance: OpenAI ChatGPT. External scientific review remains pending.

## Attribution
Derived from F6 via F5 and F4, descended from [F3](https://github.com/MiltonREB/sidon-autoconvolution-certificate/tree/374b7f2194dffed750fb455531fae9bd4dbb7479/evidence/F3-2026-12-21) via F2.600 and Fprime, based on [Jonas J. Gebendorfer's F](https://github.com/RhudeJJJJ/optimizationproblems/tree/5d9c36da9259e71feed76cdb396074e1308b7e78/AC1-J). Earlier sources include Shuang Sun, G. Du, L. S. Cumes and Mats Heming Julner with Escapement. Derived numerical data retain [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). No endorsement implied.
