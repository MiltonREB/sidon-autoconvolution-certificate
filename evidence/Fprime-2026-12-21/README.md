Download the [complete certificate archive](C1a_recovery_Fprime_certificate.zip), extract it into a fresh directory, and follow the replay instructions below. The original publication is unchanged.

# Exact reoptimization of Gebendorfer's F (C1a)
**Milton Roberto Escobar Brunaud — 21 December 2026**  
Independent researcher, Chile. ORCID: 0009-0005-5155-5035. AI assistance: OpenAI ChatGPT (numerical search, independent verification and documentation).

## Result

For nonnegative heights a on n equal cells on [-1/4,1/4], the normalized autoconvolution quotient is q(a)=2n max(a*a)/(sum a)^2. The discrete convolution coefficients determine the maximum of the piecewise-linear continuous convolution at its knots. The certificate uses n=989586 and gives

**C1a ≤ q(F') < 1.502640214029528624.**

The new integer array is a reoptimization of Jonas J. Gebendorfer's F, not an independently invented starting witness. The exact reference J from the pinned supplement has quotient 1.50264021412907953042975946967581... . The improvement is about 9.95509e-11. This is an internal computational verification, not peer review or a claim that the external register has accepted this new value.

## Replay (Linux x86-64 little endian)

Dependencies: Python 3, GNU C++17, GNU MP development library. No NumPy, SciPy or network required for verification. Run from a fresh directory:

    python3 verify.py

The data are gzip compressed unsigned little-endian 64-bit integers, no header. All source code in src/exact.cpp and src/ntt_audit.cpp was written for this campaign. The first verifier uses a 192-bit carry-free packing and GMP; it checks the exact sum of convolution coefficients and a direct sum at the maximum. The second uses five independently computed modular DIF/DIT NTT convolutions and compares every coefficient (and zero padding) to the GMP result. Trial division confirms the moduli are prime. The product of primes exceeds the Cauchy-Schwarz coefficient bound S2, so residues uniquely determine every coefficient. The test checks the exact fraction and strict inequality against J. Files contain data/source only, not executables.

The search scripts (optional, require NumPy and SciPy) are included with logs as methodological evidence; they are not needed to reproduce the final certificate. The two phases used a 250e-12 target and a preconditioned nonlinear conjugate-gradient hinge-loss surrogate with FFT gradient/adjoint. The candidate was rounded to integer heights; all final claims depend only on those heights. The branch using inherited G offsets was not accepted. The profile-transfer experiment also produced a strict but much smaller gain; it is not the result claimed here. Search logs report floating-point diagnostics, not proof. To reproduce the change from the parent exactly, add the signed little-endian 64-bit delta to the original F. The delta is not needed for verification.

## Attribution and license

Parent data: Jonas J. Gebendorfer, *Optimal mass transfers and a quantitative refinement for the first autocorrelation constant*, 21 December 2026. Supplement at immutable commit:
https://github.com/RhudeJJJJ/optimizationproblems/tree/5d9c36da9259e71feed76cdb396074e1308b7e78/AC1-J

Source data: AC1-J/data/F.gz (SHA-256 in certificate.json). The ancestry identified by the upstream README includes Gebendorfer's Y (https://doi.org/10.5281/zenodo.25464848), Shuang Sun, G. Du, L. S. Cumes and Mats Heming Julner (Escapement). The prior repeated-profile J was independently replayed using the supplied F, DF and b data; see logs/J_replay.json and logs/ntt_audit.log. The search and integer adjustments in F' are changes made in the present work.

The derived numerical data are distributed under CC BY-NC-SA 4.0 in accordance with the upstream data notice: https://creativecommons.org/licenses/by-nc-sa/4.0/ . No upstream endorsement is implied. The earlier publication by Escobar is unchanged: https://doi.org/10.5281/zenodo.25468938 .
