# Sidon autoconvolution constant — exact computational certificate

## R4 · Research update · 27 December 2026

**$C_{1a} < 1.502640182968880901$** from 3,958,344 nonnegative integer heights. Internal checks passed for all 25 witnesses from Gebendorfer’s F to R4, including F′. [Full public CI replay](https://github.com/MiltonREB/sidon-autoconvolution-certificate/actions/runs/52111883023) passed with all three corruption controls. External replication is welcome. The earlier published records are listed below.

[Full F → R4 verification](evidence/R4-2026-12-27/audit/README.md) · [Results](evidence/R4-2026-12-27/audit/expected.txt) · [Read the revised paper](evidence/R4-2026-12-27/publication/C1a_R4_full_audit.pdf) · [Reproduce R4](evidence/R4-2026-12-27/README.md) · [24 milestones](evidence/R4-2026-12-27/history.csv) · [Revised TeX source](evidence/R4-2026-12-27/publication/C1a_R4_full_audit_arXiv.zip)

Compared with F′, the normalized peak fell by about $3.10606 \times 10^{-8}$. The margin over Jonas J. Gebendorfer's fixed witness J grew **313.01-fold**.

**Zenodo R4 (reserved DOI, unpublished draft):** [10.5281/zenodo.25689599](https://doi.org/10.5281/zenodo.25689599). The DOI is expected to resolve after the deposit is published.

## Previous preprint

**Preprint:** *Independent Exact Verification and Improved Upper Bounds for the Sidon Autoconvolution Constant*  
**Author:** Milton Roberto Escobar Brunaud (independent researcher, Chile)  
**ORCID:** [0009-0005-5155-5035](https://orcid.org/0009-0005-5155-5035)  
**Zenodo DOI (v2.0):** [10.5281/zenodo.25530891](https://doi.org/10.5281/zenodo.25530891)  
**Concept DOI:** [10.5281/zenodo.25468935](https://doi.org/10.5281/zenodo.25468935)  
**Version:** 2.0 (2026-12-22)

[![Exact certificate](https://github.com/MiltonREB/sidon-autoconvolution-certificate/actions/workflows/verify.yml/badge.svg)](https://github.com/MiltonREB/sidon-autoconvolution-certificate/actions/workflows/verify.yml)

[![Zenodo v2 exact verification](https://github.com/MiltonREB/sidon-autoconvolution-certificate/actions/workflows/zenodo-v2-verification.yml/badge.svg)](https://github.com/MiltonREB/sidon-autoconvolution-certificate/actions/workflows/zenodo-v2-verification.yml)

## Published version 2.0

**Best certified upper bound in version 2.0: C1a < 1.502640212434909331 (F10).**

| Construction | Strict upper bound |
|---|---:|
| J (Jonas J. Gebendorfer; reproduced baseline) | 1.502640214129079531 |
| F9 | 1.502640212599018130 |
| F10 | 1.502640212434909331 |

[Published preprint and certificates](https://doi.org/10.5281/zenodo.25530891) · [Repository evidence](evidence/J-F9-F10-2026-12-22/) · [Successful public replay](https://github.com/MiltonREB/sidon-autoconvolution-certificate/actions/runs/51159962561).

The 22 December 2026 replay downloaded all five published files, checked byte identity and SHA-256, and reproduced J, F9 and F10 using exact GMP arithmetic and five modular NTT checks per construction (62,914,560 residue positions including padding). F9 and F10 descend from Gebendorfer's F via Fprime and intermediate constructions, not directly from J. Credit for J remains with Gebendorfer. The original verification code is MIT; derived numerical data retain CC BY-NC-SA 4.0; the manuscript is CC BY 4.0. Third-party licenses remain applicable. External scientific review and full code provenance review remain pending. No claim of current world record or optimality is made.

## Historical follow-up certificates

The following historical certificates precede F9 and F10. Each folder contains the certificate, attribution and verification instructions. F5–F8 use numbered parts of the original ZIP files.

| Certificate | Cells | Strict upper bound |
|---|---:|---:|
| [F3](evidence/F3-2026-12-21/) | 989,586 | 1.502640212969434353 |
| [F4](evidence/F4-2026-12-21/) | 989,586 | 1.502640212926644585 |
| [F5](evidence/F5-2026-12-21/) | 1,979,172 | 1.502640212903724585 |
| [F6](evidence/F6-2026-12-21/) | 1,979,172 | 1.502640212852046552 |
| [F7](evidence/F7-2026-12-21/) | 1,979,172 | 1.502640212777824944 |
| [F8](evidence/F8-2026-12-21/) | 1,979,172 | 1.502640212694557420 |

[Check the F4–F8 verification jobs](https://github.com/MiltonREB/sidon-autoconvolution-certificate/actions/workflows/refinements.yml). Automated verification checks arithmetic and file integrity. Independent review remains pending.

## Original Zenodo result

$$C_{1a} < 1.502640306396720011.$$

The preprint supplies a nonnegative step function on 1,979,172 equal cells of the interval of length 1/2. It refines the specified construction by Shuang Sun. The exact ratio of the witness is approximately 1.5026403063967200104712274489. The reduction relative to the cited Sun witness is about 9.35763 × 10⁻¹².

For the integer heights `a`, let `S = sum(a)`, `c = a*a` be the ordinary linear convolution, and `M = max(c)`. The maximum of the normalized continuous step-function autoconvolution equals `2*N*M/S^2`.

The local replay compares all 3,958,343 convolution coefficients using a packed GMP square, modular NTT checks over five distinct primes with product exceeding the coefficient bound, and decimal packing with a common coefficient-stream digest. Independent external reproduction and peer review remain pending. The claim is a strict upper bound for the constant and improvement over the cited witness. No claim of global optimality or current world record is made.

## Files

- [Preprint and frozen witness archive (Zenodo)](https://doi.org/10.5281/zenodo.25468938) — authoritative version 1.0 with PDF and ZIP.
- [paper](paper/) — local LaTeX source used to generate the preprint.
- [certificate](certificate/) — original verifier sources, expected exact results, attribution, licenses and manifest from the frozen ZIP. The 31,666,752-byte witness is supplied by the archive.
- [Verification guide](VERIFICATION.md) — commands, format and checks.
- [Citation metadata](CITATION.cff).

## Reproduce

On little-endian 64-bit Linux with Python 3.12 (C decimal module), g++ (C++17), GMP development headers and sha256sum:

```bash
python3 prepare_witness.py
(cd certificate && sh replay.sh)
```

Alternatively, download the ZIP from the DOI and run `python3 prepare_witness.py /path/to/Sidon_C1a_certificate_v1.zip`. The installer validates the fixed archive SHA-256, compares the repository files byte for byte against the archive, and installs only the witness. Several GB of RAM and writable disk space are needed.

The [local replay log](evidence/local-replay-2026-12-21.txt) records a successful full replay with exit code 0. [GitHub Actions reproduced version 1.0](https://github.com/MiltonREB/sidon-autoconvolution-certificate/actions/runs/50832345764) on 21 December 2026.

The verifier certifies the final witness. It does not rerun the full optimization search. Review the scripts and use an isolated writable directory. GitHub Actions provides a small-case test job and a full replay job. The full job must obtain the archive and finish all checks to pass.

## Provenance and licensing

- [Problem 1a](https://github.com/teorth/optimizationproblems/blob/main/constants/1a.md) in the optimization problems repository.
- [Shuang Sun's construction](https://github.com/DeepLSUN/optimization-certificates/tree/0c6a2ea7660f6ee9ac14b7d307ee82e5d9c22db1/bound-1a) is the starting witness.
- [Attribution and changes](certificate/ATTRIBUTION.md) and [original notices](certificate/SUN_SOURCES.md) credit earlier constructions and the subdivision idea.
- [License scopes](certificate/LICENSES.md): article and original explanatory material CC BY 4.0, adapted numerical witness and reports CC BY-NC-SA 4.0, original verifier code MIT. New wrapper and workflow code are MIT under the same notice. Third-party notices retain their terms.

OpenAI ChatGPT and Codex assisted with search design, code, computation, verification and drafting.

## Citation

Escobar Brunaud, M. R. (2026). *Independent Exact Verification and Improved Upper Bounds for the Sidon Autoconvolution Constant* (Version 2.0) [Preprint]. Zenodo. https://doi.org/10.5281/zenodo.25530891

Historical version 1.0:


Escobar Brunaud, M. R. (2026). *An exact step-function bound for the Sidon autoconvolution constant* (Version 1.0) [Preprint]. Zenodo. https://doi.org/10.5281/zenodo.25468938

Reports of external replication and discrepancies are welcome in the repository's Issues.
