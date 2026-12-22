# F6 verification-only certificate

## Download the certificate

Download all 4 numbered parts and reassemble the archive in this directory:

```sh
cat C1a_F6_certificate.zip.part[0-9][0-9] > C1a_F6_certificate.zip
```

Check the archive and certificate metadata with `sha256sum -c SHA256SUMS`. Then extract the archive into a fresh directory and run `python3 verify.py`.


This is a verifier-only release for the fixed witness. It retains the witness, exact GMP verifier, independent five-prime NTT audit, exact certificate metadata, checksums, attribution, and license notices. Search and optimization programs, search logs, and intermediate candidate data are excluded.
## Certified quantities

| Quantity | Value |
| --- | --- |
| Number of heights (n) | 1979172 |
| Sum (S) | 17826796510238658255548 |
| Sum of squares (S2) | 889882084433799232579241397843477303928 |
| Maximum convolution coefficient (M) | 120639099660946749156310845012531727676 |
| First peak index (zero-based) | 734507 |
| Exact quotient q | 29845691019269412427649255968142805565995534/19862167113591075275889281677368825904548769 |
| Strict upper bound (18 decimals) | 1.502640212852046552 |
| Witness SHA-256 | `5908e4355ff8923bc07950c4aecc76a5ef6a63ea944ffa0b11c0516980b615bd` |

## Reproduce the verification

Extract this archive into a fresh directory and run `python3 verify.py` on little-endian Linux x86-64 with Python 3, GNU C++, and GMP development headers. Do not run Python with `-O`; the verifier uses assertions. It checks every packaged SHA-256 entry, the fixed witness hash, exact sums, the GMP integer convolution and peak, the rational quotient, and five modular NTT comparisons including padding.

AI assistance: OpenAI ChatGPT. External scientific review remains pending.

## Attribution
Derived from the F5 search, using F4 heights and the F5 C checkpoint, descended from [F3](https://github.com/MiltonREB/sidon-autoconvolution-certificate/tree/374b7f2194dffed750fb455531fae9bd4dbb7479/evidence/F3-2026-12-21) via F2.600 and Fprime, based on [Jonas J. Gebendorfer's F](https://github.com/RhudeJJJJ/optimizationproblems/tree/5d9c36da9259e71feed76cdb396074e1308b7e78/AC1-J). Earlier sources include Shuang Sun, G. Du, L. S. Cumes and Mats Heming Julner with Escapement. Derived numerical data retain [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). No endorsement implied.
