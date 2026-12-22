# F8 verification-only certificate

## Download the certificate

Download all 4 numbered parts and reassemble the archive in this directory:

```sh
cat C1a_F8_certificate.zip.part[0-9][0-9] > C1a_F8_certificate.zip
```

Check the archive and certificate metadata with `sha256sum -c SHA256SUMS`. Then extract the archive into a fresh directory and run `python3 verify.py`.


This is a verifier-only release for the fixed witness. It retains the witness, exact GMP verifier, independent five-prime NTT audit, exact certificate metadata, checksums, attribution, and license notices. Search and optimization programs, search logs, and intermediate candidate data are excluded.
The fixed parent vector is included solely to check the exact reconstruction of the preceding certified witness; it is not a search program.

## Certified quantities

| Quantity | Value |
| --- | --- |
| Number of heights (n) | 1979172 |
| Sum (S) | 17826796510238658255318 |
| Sum of squares (S2) | 889882096061952408944220286253424126860 |
| Maximum convolution coefficient (M) | 120639099648302772917559458678083007628 |
| First peak index (zero-based) | 1846381 |
| Exact quotient q | 4421583854243161031125777573163313006909704/2942543276087566707463223892992513256252603 |
| Strict upper bound (18 decimals) | 1.502640212694557420 |
| Witness SHA-256 | `808c92362475366a969677ebdcbf0b6b4ab661b5dd13f35b7fba6388802d6299` |

## Reproduce the verification

Extract this archive into a fresh directory and run `python3 verify.py` on little-endian Linux x86-64 with Python 3, GNU C++, and GMP development headers. Do not run Python with `-O`; the verifier uses assertions. It checks every packaged SHA-256 entry, the fixed witness hash, exact sums, the GMP integer convolution and peak, the rational quotient, and five modular NTT comparisons including padding.

AI assistance: OpenAI ChatGPT. External scientific review remains pending.

## Attribution
Derived from F7 via F6, F5 and F4, descended from [F3](https://github.com/MiltonREB/sidon-autoconvolution-certificate/tree/374b7f2194dffed750fb455531fae9bd4dbb7479/evidence/F3-2026-12-21) via F2.600 and Fprime, based on [Jonas J. Gebendorfer's F](https://github.com/RhudeJJJJ/optimizationproblems/tree/5d9c36da9259e71feed76cdb396074e1308b7e78/AC1-J). Earlier sources include Shuang Sun, G. Du, L. S. Cumes and Mats Heming Julner with Escapement. Derived numerical data retain [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). No endorsement implied.
