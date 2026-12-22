# F4 verification-only certificate

## Download the certificate

Download [C1a_F4_certificate.zip](C1a_F4_certificate.zip) into this directory.

Check the archive and certificate metadata with `sha256sum -c SHA256SUMS`. Then extract the archive into a fresh directory and run `python3 verify.py`.


This is a verifier-only release for the fixed witness. It retains the witness, exact GMP verifier, independent five-prime NTT audit, exact certificate metadata, checksums, attribution, and license notices. Search and optimization programs, search logs, and intermediate candidate data are excluded.
## Certified quantities

| Quantity | Value |
| --- | --- |
| Number of heights (n) | 989586 |
| Sum (S) | 8913398255119329128431 |
| Sum of squares (S2) | 444941041131910247666616202124766911925 |
| Maximum convolution coefficient (M) | 60319549833467916951705363591125256293 |
| First peak index (zero-based) | 935844 |
| Exact quotient q | 119382764083004364129140607869374555747929396/79448668454364301115269332016702102092521761 |
| Strict upper bound (18 decimals) | 1.502640212926644585 |
| Witness SHA-256 | `8423efb7be363765e257391f9817b2750f808d0fd7c346283db3c0cfae66a9b0` |

## Reproduce the verification

Extract this archive into a fresh directory and run `python3 verify.py` on little-endian Linux x86-64 with Python 3, GNU C++, and GMP development headers. Do not run Python with `-O`; the verifier uses assertions. It checks every packaged SHA-256 entry, the fixed witness hash, exact sums, the GMP integer convolution and peak, the rational quotient, and five modular NTT comparisons including padding.

AI assistance: OpenAI ChatGPT. External scientific review remains pending.

## Attribution
Reoptimized heights from [F3](https://github.com/MiltonREB/sidon-autoconvolution-certificate/tree/374b7f2194dffed750fb455531fae9bd4dbb7479/evidence/F3-2026-12-21) via F2.600 and Fprime, based on [Jonas J. Gebendorfer's F](https://github.com/RhudeJJJJ/optimizationproblems/tree/5d9c36da9259e71feed76cdb396074e1308b7e78/AC1-J). Earlier sources include Shuang Sun, G. Du, L. S. Cumes and Mats Heming Julner with Escapement. Derived numerical data retain [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). No endorsement implied.
