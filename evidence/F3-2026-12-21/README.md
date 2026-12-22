# F3 verification-only certificate

## Download the certificate

Download [C1a_F3_certificate.zip](C1a_F3_certificate.zip) into this directory.

Check the archive and certificate metadata with `sha256sum -c SHA256SUMS`. Then extract the archive into a fresh directory and run `python3 verify.py`.


This is a verifier-only release for the fixed witness. It retains the witness, exact GMP verifier, independent five-prime NTT audit, exact certificate metadata, checksums, attribution, and license notices. Search and optimization programs, search logs, and intermediate candidate data are excluded.
## Certified quantities

| Quantity | Value |
| --- | --- |
| Number of heights (n) | 989586 |
| Sum (S) | 8913398255119329128420 |
| Sum of squares (S2) | 444941041132108326840058306594474002934 |
| Maximum convolution coefficient (M) | 60319549835185599956661251663893143796 |
| First peak index (zero-based) | 922963 |
| Exact quotient q | 7461422755400247139839072673633170074563557/4965541778397768819692077328443092303231025 |
| Strict upper bound (18 decimals) | 1.502640212969434353 |
| Witness SHA-256 | `3ac8a5957839a1c891295596fd0a7b27e8323cf61b78868235f2c41d2a3b4a50` |

## Reproduce the verification

Extract this archive into a fresh directory and run `python3 verify.py` on little-endian Linux x86-64 with Python 3, GNU C++, and GMP development headers. Do not run Python with `-O`; the verifier uses assertions. It checks every packaged SHA-256 entry, the fixed witness hash, exact sums, the GMP integer convolution and peak, the rational quotient, and five modular NTT comparisons including padding.

AI assistance: OpenAI ChatGPT. External scientific review remains pending.

## Attribution
Reoptimized heights from [F2.600](https://github.com/MiltonREB/sidon-autoconvolution-certificate/tree/d26a9f69d8c898b981395a1f9338c42756291462/evidence/F2-P600-2026-12-21) via Fprime, based on [Jonas J. Gebendorfer's F](https://github.com/RhudeJJJJ/optimizationproblems/tree/5d9c36da9259e71feed76cdb396074e1308b7e78/AC1-J). Earlier sources include Shuang Sun, G. Du, L. S. Cumes and Mats Heming Julner with Escapement. Derived numerical data retain [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). No endorsement implied.
