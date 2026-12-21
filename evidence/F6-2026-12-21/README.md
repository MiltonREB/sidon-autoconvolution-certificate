[Previous certificate](../F5-2026-12-21/)

## Restore the original archive

Download all 4 numbered parts, SHA256SUMS and certificate.json into one folder or use a fresh clone. Run these commands from this folder on Linux.

```bash
cat C1a_F6_certificate.zip.part[0-9][0-9] > C1a_F6_certificate.zip
sha256sum -c SHA256SUMS
unzip C1a_F6_certificate.zip -d replay
python3 replay/verify.py
```

# C1a, F6 | 21 December 2026

Milton Roberto Escobar Brunaud, Chile. AI assistance by OpenAI ChatGPT in search, arithmetic checks and documentation.

The supplied nonnegative integer heights give C1a ≤ q < 1.502640212852046552. On n equal cells of width 1/(2n) in [-1/4,1/4], the integral is S/(2n). The convolution is linear between consecutive grid knots, where its values are the discrete convolution divided by 2n, including the two outer zeros. Thus q = 2n M/S². The JSON file gives the fraction, the first maximizing zero-based index and the upward decimal rounding.

## Verify offline
Run `python3 verify.py` after extraction on little-endian Linux x86-64 with g++, GMP development headers and Python 3. The verifier checks the packed GMP square, direct peak sum, total and five modular convolutions including padding. Every coefficient is at most S2 by Cauchy-Schwarz, below the prime product. The data file is headerless gzip-compressed unsigned little-endian 64-bit heights. Internal verification only. External review is pending.

## Search
The exact winner was S (pre-split candidate PX). Search resumes from the floating-point C checkpoint of F5 on the 989586-cell F4 grid. F5 itself is the split version of C. Unlike the search residuals (relative to F4 in units of 1e-12, screened rows only), the certified gain is relative to F5 and uses all coefficients. The code adjusts heights with conjugate directions and quadratic or quartic excess penalties. S denotes a split of PX into pairs with opposite rounded offsets. X denotes optional extrapolation along a direction from F4. All final comparisons use integer convolution and rational arithmetic.

The raw D iterate had one negative height and was discarded. The reported D uses a feasible interpolation from C (fraction 0.9709558656302003). The continuations E and P freeze cells whose normalized starting height is at most 0.00004. Every scored integer vector passed a nonnegativity check before evaluation.

| Candidate | Objective (approximate) |
|---|---:|
| C | 1.5026402129039488551974 |
| D | 1.5026402129009079440011 |
| DX | 1.5026402129008429249059 |
| E | 1.5026402128660592942836 |
| EX | 1.5026402128660477460967 |
| P | 1.5026402128521783596043 |
| PX | 1.5026402128521777272704 |
| S | 1.5026402128520465514661 |

To explore again, run bash run.sh inside search/ with NumPy, GNU OpenMP, gzip and FFTW3 threads in addition to the verification requirements. Floating-point search can vary across runs. Verification uses the fixed witness and does not depend on reproducing the optimization.

## Attribution
Derived from the F5 search, using F4 heights and the F5 C checkpoint, descended from [F3](https://github.com/MiltonREB/sidon-autoconvolution-certificate/tree/374b7f2194dffed750fb455531fae9bd4dbb7479/evidence/F3-2026-12-21) via F2.600 and Fprime, based on [Jonas J. Gebendorfer's F](https://github.com/RhudeJJJJ/optimizationproblems/tree/5d9c36da9259e71feed76cdb396074e1308b7e78/AC1-J). Earlier sources include Shuang Sun, G. Du, L. S. Cumes and Mats Heming Julner with Escapement. Derived numerical data retain [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). No endorsement implied.
