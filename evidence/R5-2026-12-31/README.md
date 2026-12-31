# R5 — exact Sidon autoconvolution certificate and Lean 4 formalization

**Milton Roberto Escobar Brunaud** (independent researcher, Chile), 31 December 2026. [ORCID 0009-0005-5155-5035](https://orcid.org/0009-0005-5155-5035).

**Strict upper bound: C1a < 1.502640166673497724.** This is a witness bound, not a claim of optimality.

- [Zenodo preprint and complete frozen publication archive](https://doi.org/10.5281/zenodo.25844817)
- R4 antecedent: [10.5281/zenodo.25689599](https://doi.org/10.5281/zenodo.25689599).
- ZIP: `R5_FINAL_20261231.zip` (34,851,169 bytes; 126 files).
- ZIP SHA-256: `f4b988e54e0bd506367fa8e15ec1bc3c73b23843f4351102dcff90c59aeba3e4`.
- Raw unsigned 64-bit little-endian height array SHA-256: `9a9b0488ce487a66ad0677b38280b1a4235eff4e7d6ddfd4fc3b1a96b38dc7c3`.

## Exact witness values

| Quantity | Value |
|---|---:|
| Number of equal cells N | 3958344 |
| Mass S | 35653593020477315608744 |
| Sum of squares | 1780578265397108099317103347164288678588 |
| Maximum M | 241278191907026631563813423506615301146 |
| Unique peak (zero-based) | 3692637 |
| Linear coefficients | 7916687 |
| Transform length | 8388608 |
| Modular positions (five primes, including padding) | 41943040 |

The exact quotient 2NM/S² is
`59691380204126714055676967628554352349966389 / 39724334227182148541022877778878457977789298`.
The strict decimal bound follows by integer cross-multiplication.

## Reproduction

Download the frozen archive from the DOI, verify the SHA-256 above, extract it, and check `SHA256SUMS_RELEASE` from the extracted root. On little-endian x86-64 Linux, use Python 3, g++ C++17, GMP development headers, Lean/elan and the pinned Mathlib configuration.

1. In `witness/`: `python3 verify.py` (assertions enabled). Exact GMP packed square and five modular NTT checks.
2. In `formal/`: install/select the pinned toolchain, run `lake exe cache get`, then `python3 audit_release.py`. This rebuilds and audits 548 discrete and 7 analytic declarations.
3. From the extracted root: `bash runtime/run_native.sh`. The native Lean program scans all coefficients using the archived witness. See `REPRODUCTION_ADDENDUM.md` for the portability fix and reproduction evidence.

Lean 4.38.0-rc2, commit `f0762daa887268d43a6198ba4c4eed7f8e3ad59b`; Mathlib `8a6aa27d13628b69413247dd3bd62da3d08a8963`.

## Scope and attribution

The project-internal replay in Colab on 31 December 2026 passed with zero discrepancies. The 555 audited declarations use only the standard axioms propext, Classical.choice and Quot.sound. The certificate is hybrid: the external witness computation and the native executable are not a kernel-only proof of the concrete continuous inequality. The paper explains the integral-to-triangular-interpolation identity; the full integration bridge and C++ implementation refinement remain outside the formal proof. No external independent replay, peer review or registry acceptance is claimed.

R5 refines R4, descending from Jonas J. Gebendorfer's F via F′ and F20. Preserve the original notices and credits in the archive (including earlier work by G. Du, L. S. Cumes, Mats Heming Julner, and Shuang Sun). The article is CC BY 4.0, the derived witness CC BY-NC-SA 4.0, and original numerical verification code MIT; consult the archive for individual source notices. No private optimization engine is included.

OpenAI ChatGPT and Codex assisted with search, implementation, verification, and drafting under the author's direction. Independent replication and discrepancies are welcome.
