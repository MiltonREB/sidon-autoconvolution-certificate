# F2-P600 verification-only certificate

Author: Milton Roberto Escobar Brunaud ? ORCID: 0009-0005-5155-5035

This verifier-only release certifies the fixed F2-P600 witness. It contains the witness, GMP exact-convolution verifier, five-prime NTT audit, exact certificate metadata, checksums, attribution, and license notices. Search/optimization programs, search logs, and the delta/intermediate candidate data are excluded.

## Certified quantities

| Quantity | Value |
| --- | --- |
| Number of heights (n) | 989586 |
| Sum (S) | 8913398255119329128133 |
| Sum of squares (S2) | 444941040722318579237836307528038356353 |
| Maximum convolution coefficient (M) | 60319549866626642168474109635962153376 |
| First peak index (zero-based) | 922963 |
| Exact quotient q | 13264751572070131625984804501825165224609408/8827629828262700123328549628516775770229521 |
| Strict upper bound (18 decimals) | 1.502640213752672532 |
| Witness SHA-256 | `08dbccdf0476701266918e9b053ca54a204bb205f2ae4deace4f42f9ea71eada` |
| Previous Fprime upper bound | 1.502640214029528624 |

## Reproduce the verification

Download [C1a_F2_P600_certificate.zip](C1a_F2_P600_certificate.zip), verify it with `sha256sum -c SHA256SUMS`, extract into a fresh directory, and run `python3 verify.py` on little-endian Linux x86-64 with Python 3, GNU C++17, and GMP development headers. Do not run Python with `-O`; the verifier uses assertions. It checks every packaged SHA-256 entry, the fixed witness hash, exact sums, GMP integer convolution and peak, the rational quotient, and five modular NTT comparisons. No search rerun is needed.

AI assistance: OpenAI ChatGPT. External scientific review remains pending.

## Provenance, license and status

Parent Fprime: https://github.com/MiltonREB/sidon-autoconvolution-certificate/tree/cfacda9eea7d8c38caf6a8ccba6c6003a1bd47f9/evidence/Fprime-2026-12-21 . Fprime reoptimized Gebendorfer F at commit 5d9c36da9259e71feed76cdb396074e1308b7e78 in https://github.com/RhudeJJJJ/optimizationproblems/tree/5d9c36da9259e71feed76cdb396074e1308b7e78/AC1-J . Upstream authors include Jonas J. Gebendorfer, Shuang Sun, G. Du, L. S. Cumes and Mats Heming Julner (Escapement). Derived numerical data retain CC BY-NC-SA 4.0. The previous GitHub and Zenodo deposits are unchanged. Internal computational certificate only; external acceptance has not been established.
