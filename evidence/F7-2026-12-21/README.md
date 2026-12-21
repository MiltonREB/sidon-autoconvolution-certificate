[Previous certificate](../F6-2026-12-21/)

## Restore the original archive

Download all 3 numbered parts, SHA256SUMS and certificate.json into one folder or use a fresh clone. Run these commands from this folder on Linux.

```bash
cat C1a_F7_certificate.zip.part[0-9][0-9] > C1a_F7_certificate.zip
sha256sum -c SHA256SUMS
unzip C1a_F7_certificate.zip -d replay
python3 replay/verify.py
```

# C1a, F7 | 21 December 2026

Milton Roberto Escobar Brunaud, Chile. AI assistance by OpenAI ChatGPT in search, arithmetic checks and documentation.

The supplied nonnegative integer heights give C1a ≤ q < 1.502640212777824944. On n equal cells of width 1/(2n) in [-1/4,1/4], the integral is S/(2n). The convolution is linear between consecutive grid knots, where its values are the discrete convolution divided by 2n, including the two outer zeros. Thus q = 2n M/S². The JSON file gives the fraction, the first maximizing zero-based index and the upward decimal rounding.

## Verify offline
Run `python3 verify.py` after extraction on little-endian Linux x86-64 with g++, GMP development headers and Python 3. The verifier checks the packed GMP square, direct peak sum, total and five modular convolutions including padding. Every coefficient is at most S2 by Cauchy-Schwarz, below the prime product. The data file is headerless gzip-compressed unsigned little-endian 64-bit heights. It also reconstructs F6 from PX and recomputes the earlier fraction via GMP. Internal verification only. External review is pending.

## Search
The exact winner was S (pre-split candidate RX). The search starts with PX, the 989586 integer heights before F6 subdivision. Run A uses the previous spatial directions. B changes the stencil, threshold for freezing small heights and target schedule. At the transition from quadratic to fourth-power penalties the target is reduced using the measured RMS excess with a floor of 48 percent of the initial target (active for both runs). Both programs screen rows for speed. Logged residuals use PX as reference in units of 1e-12. Only the full GMP results are used to rank integer candidates. B retained the starting point. R refines A. T and U continue with respective targets 115 and 99. RX and UX search along the lines through PX and R or U respectively. S doubles the selected grid using opposite rounded offsets. The improvement in certificate.json compares the final rational value to the stored exact F6 value.

| Candidate | Objective (approximate) |
|---|---:|
| parent | 1.5026402128521777272704 |
| A | 1.5026402128028198054925 |
| B | 1.5026402128521777272704 |
| R | 1.5026402127779005497399 |
| RX | 1.5026402127778992251827 |
| T | 1.5026402127779005497399 |
| U | 1.5026402127779005497399 |
| UX | 1.5026402127778992251827 |
| S | 1.5026402127778249433591 |

To explore again, run bash run.sh inside search/ with NumPy, GNU OpenMP, gzip and FFTW3 threads in addition to the verification requirements. Floating-point search can vary across runs. Verification uses the fixed witness and does not depend on reproducing the optimization.

## Attribution
Derived from F6 via F5 and F4, descended from [F3](https://github.com/MiltonREB/sidon-autoconvolution-certificate/tree/374b7f2194dffed750fb455531fae9bd4dbb7479/evidence/F3-2026-12-21) via F2.600 and Fprime, based on [Jonas J. Gebendorfer's F](https://github.com/RhudeJJJJ/optimizationproblems/tree/5d9c36da9259e71feed76cdb396074e1308b7e78/AC1-J). Earlier sources include Shuang Sun, G. Du, L. S. Cumes and Mats Heming Julner with Escapement. Derived numerical data retain [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). No endorsement implied.
