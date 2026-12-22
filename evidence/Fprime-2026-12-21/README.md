# Fprime verification-only certificate

## Download the certificate

Download [C1a_recovery_Fprime_certificate.zip](C1a_recovery_Fprime_certificate.zip) into this directory.

Check the archive and certificate metadata with `sha256sum -c SHA256SUMS`. Then extract the archive into a fresh directory and run `python3 verify.py`.


This is a verifier-only release for the fixed witness. It retains the witness, exact GMP verifier, independent five-prime NTT audit, exact certificate metadata, checksums, attribution, and license notices. Search and optimization programs, search logs, and intermediate candidate data are excluded.
## Certified quantities

| Quantity | Value |
| --- | --- |
| Number of heights (n) | 989586 |
| Sum (S) | 8913398255119329128020 |
| Sum of squares (S2) | 444941040660155039692874627357543132384 |
| Maximum convolution coefficient (M) | 60319549877740303756563974147794312334 |
| First peak index (zero-based) | 1977770 |
| Exact quotient q | 14922845521328379058310779230254795591338431/9931083556795537638492814831374251693640050 |
| Strict upper bound (18 decimals) | 1.502640214029528624 |
| Witness SHA-256 | `7663c3ea4a4ce5a974197852ee437f17390e12965e361f0cc0d3350a1cb4a983` |

## Reproduce the verification

Extract this archive into a fresh directory and run `python3 verify.py` on little-endian Linux x86-64 with Python 3, GNU C++, and GMP development headers. Do not run Python with `-O`; the verifier uses assertions. It checks every packaged SHA-256 entry, the fixed witness hash, exact sums, the GMP integer convolution and peak, the rational quotient, and five modular NTT comparisons including padding.

AI assistance: OpenAI ChatGPT. External scientific review remains pending.

## Attribution and license

Parent data: Jonas J. Gebendorfer, *Optimal mass transfers and a quantitative refinement for the first autocorrelation constant*, 21 December 2026. Supplement at immutable commit:
https://github.com/RhudeJJJJ/optimizationproblems/tree/5d9c36da9259e71feed76cdb396074e1308b7e78/AC1-J

Source data: AC1-J/data/F.gz (SHA-256 in certificate.json). The ancestry identified by the upstream README includes Gebendorfer's Y (https://doi.org/10.5281/zenodo.25464848), Shuang Sun, G. Du, L. S. Cumes and Mats Heming Julner (Escapement). The prior repeated-profile J was independently replayed using the supplied F, DF and b data; see logs/J_replay.json and logs/ntt_audit.log. The search and integer adjustments in F' are changes made in the present work.

The derived numerical data are distributed under CC BY-NC-SA 4.0 in accordance with the upstream data notice: https://creativecommons.org/licenses/by-nc-sa/4.0/ . No upstream endorsement is implied. The earlier publication by Escobar is unchanged: https://doi.org/10.5281/zenodo.25468938 .
