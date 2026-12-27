# R4 · An exact upper bound for the Sidon autoconvolution constant

Milton Roberto Escobar Brunaud · [ORCID](https://orcid.org/0009-0005-5155-5035) · 27 December 2026

[Revised paper](publication/C1a_R4_full_audit.pdf) · [Revised LaTeX source](publication/C1a_R4_full_audit_arXiv.zip) · [Original paper](C1a_R4.pdf) · [Campaign data](history.csv) · [Internal replay](replay.txt) · [Attribution](ATTRIBUTION.md)

| Stage | Strict upper bound |
|---|---:|
| F′ | 1.502640214029528624 |
| F9 | 1.502640212599018130 |
| F10 | 1.502640212434909331 |
| F20 | 1.502640183311171909 |
| **R4** | **1.502640182968880901** |

The initial F′ witness refines Jonas J. Gebendorfer's F. J is a separate comparator. Across 24 milestones the decrease in normalized peak is about 3.10606 × 10⁻⁸. The margin Q(J) − Q(X) grows from 9.95509 × 10⁻¹¹ to 3.11602 × 10⁻⁸, a factor of 313.01 (2.50 decimal orders of magnitude). This measures the gain relative to J alone. The optimum remains unknown.

## Verify the entire F to R4 series

The [full audit](audit/README.md) extends this archive to all 25 witnesses. Run `python3 -u audit/replay.py` from this directory for the complete test. The original two-endpoint archive remains unchanged. [See the 25 results](audit/expected.txt). [CI replay including controls](https://github.com/MiltonREB/sidon-autoconvolution-certificate/actions/runs/52111883023) passed. The separate full-audit ZIP for Zenodo includes the same data and verification code; the manuscript and source in publication/ are the updated edition.

## Reproduce the two endpoints

Download the branch using **Code → Download ZIP** and extract it. In this directory, inspect [assemble.py](assemble.py) and the verification code before running them. The four numbered [parts](parts/) reconstruct the original 23,322,194-byte evidence archive. The script checks every part and the complete archive and never overwrites a different file. Use a clean directory on little-endian Linux x86-64 with Python 3.9+, unzip, GNU g++ with C++17, and GMP development headers.

```sh
python3 assemble.py
sha256sum -c SHA256_PUBLIC.txt
unzip C1a_R4_evidence.zip -d replay
cd replay
sha256sum -c SHA256SUMS
python3 verify.py
```

Expected R4 sum S = 35653593020477316510120. The first maximum M = 241278194523568299372081390244508309586 occurs at index 1444589 (zero-based). The rational value 2NM/S² is strictly below the displayed decimal. A packed GMP square and five modular NTT checks agree for both endpoints. Intermediate milestones are checked from archived numerical summaries. Independent replay is pending.

## Tools and rights

Page 4 documents earlier PRDU-MD experiments, B.7 DIF/DIT tests and a separate PRDU-NTT-FX-R exploration. The R4 search used custom C++ and Python with FFTW, OpenMP and SciPy. The public certificate can be verified without the private search engines.

The paper and explanatory text are CC BY 4.0. Derived data, history and numerical reports retain CC BY-NC-SA 4.0. Original verification and assembly code is MIT-licensed. See [MIT license](LICENSE-MIT.txt), [earlier credits](PRIOR_CREDITS.md) and [upstream notice](SUN_NOTICE.md). Third-party rights remain in force. OpenAI ChatGPT and Codex assisted with search, code, computation, verification and drafting.

The [v2 deposit](https://doi.org/10.5281/zenodo.25530891) covers the earlier work. The R4 deposit has reserved DOI [10.5281/zenodo.25689599](https://doi.org/10.5281/zenodo.25689599) and is still a draft. Until publication, cite this repository at the exact commit used.
