# C1a — F2 further exact reoptimization (2026-12-21)
Milton Roberto Escobar Brunaud, ORCID 0009-0005-5155-5035. AI assistance: OpenAI ChatGPT (numerical search, implementation, verification, and documentation).

For a nonnegative piecewise-constant density on n equal cells in [-1/4,1/4], q(a)=2n max(a*a)/(sum a)^2. The exact rational quotient of this witness is below **1.502640213752672532**. Therefore C1a <= q(F2) < 1.502640213752672532.

* n = 989586
* Previous Fprime certificate: 1.502640214029528624
* Approximate gain vs Fprime: 2.7685609165727522658136069423665422566988588515355240721127995795205222399543065E-10
* Approximate gain vs archived Gebendorfer J: 3.7640699862074451059075878653295336643396162153702350299334713348433670106019800E-10
* Exact rational: 13264751572070131625984804501825165224609408/8827629828262700123328549628516775770229521

[Download F2.600](C1a_F2_P600_certificate.zip) · [Previous F′ certificate](../Fprime-2026-12-21/) · [Earlier Zenodo deposit](https://doi.org/10.5281/zenodo.25468938)

## Replay

Extract into a new directory (Linux little-endian x86-64, Python 3, GNU C++17, GMP development headers). Run `python3 verify.py`. This checks SHA-256, integer sums, GMP exact convolution, and every coefficient against five modular DIF/DIT NTTs. The product of the primes exceeds the Cauchy-Schwarz coefficient bound; the residue comparisons establish unique identification. No network access or NumPy/SciPy is required for replay.

Data: 64-bit unsigned little-endian nonnegative integer heights compressed with gzip; the signed 64-bit delta reconstructs this witness from Fprime. The numerical discovery used FFT surrogates with quadratic and fourth-power hinge losses and masked local or spectral preconditioners. A two-height correction was also tested. Logs distinguish the search residuals (not proofs) from the full exact verification. The selected candidate is P600.bin. Search scripts document the experiment and require the parent F input and corresponding exact convolution plus the preceding checkpoints if rerunning discovery; these are not required to check the standalone integer witness.

## Provenance, license and status

Parent Fprime: https://github.com/MiltonREB/sidon-autoconvolution-certificate/tree/cfacda9eea7d8c38caf6a8ccba6c6003a1bd47f9/evidence/Fprime-2026-12-21 . Fprime reoptimized Gebendorfer F at commit 5d9c36da9259e71feed76cdb396074e1308b7e78 in https://github.com/RhudeJJJJ/optimizationproblems/tree/5d9c36da9259e71feed76cdb396074e1308b7e78/AC1-J . Upstream authors include Jonas J. Gebendorfer, Shuang Sun, G. Du, L. S. Cumes and Mats Heming Julner (Escapement). Derived numerical data retain CC BY-NC-SA 4.0. The previous GitHub and Zenodo deposits are unchanged. Internal computational certificate only; external acceptance has not been established.
