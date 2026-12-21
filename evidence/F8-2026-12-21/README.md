[Previous certificate](../F7-2026-12-21/)

## Restore the original archive

Download all 4 numbered parts, SHA256SUMS and certificate.json into one folder or use a fresh clone. Run these commands from this folder on Linux.

```bash
cat C1a_F8_certificate.zip.part[0-9][0-9] > C1a_F8_certificate.zip
sha256sum -c SHA256SUMS
unzip C1a_F8_certificate.zip -d replay
python3 replay/verify.py
```

# C1a, F8 | 21 December 2026

Milton Roberto Escobar Brunaud, Chile. AI assistance by OpenAI ChatGPT in search, arithmetic checks and documentation.

The supplied nonnegative integer heights give C1a ≤ q < 1.502640212694557420. On n equal cells of width 1/(2n) in [-1/4,1/4], the integral is S/(2n). The convolution is linear between consecutive grid knots, where its values are the discrete convolution divided by 2n, including the two outer zeros. Thus q = 2n M/S². The JSON file gives the fraction, the first maximizing zero-based index and the upward decimal rounding.

## Verify offline
Run `python3 verify.py` after extraction on little-endian Linux x86-64 with g++, GMP development headers and Python 3. The verifier checks the packed GMP square, direct peak sum, total and five modular convolutions including padding. Every coefficient is at most S2 by Cauchy-Schwarz, below the prime product. The data file is headerless gzip-compressed unsigned little-endian 64-bit heights. It also reconstructs F7 from RX and recomputes the earlier fraction via GMP. Internal verification only. External review is pending.

## Search
The exact winner was S (pre-split candidate FX). The starting vector RX is the 989586-cell vector before F7 subdivision. Search uses an approximate FFT and a screen of 575453 rows. The logs report changes relative to RX in units of 1e-12. Penalties switch from quadratic to fourth power for the excess above a moving threshold. Neither the FFT nor the screen is used to certify the bound.

* J starts by extrapolating the change from F6 (PX) to F7 (RX). The initial trial has one negative height. The direction is scaled back to feasibility before further refinement and checked again after refinement.
* K starts from RX. It multiplies the weight for each screened row by 1 + 1.5/(1+g), where g is the deficit from the maximum in units of 1e-12. An attempted refinement with the original weights stopped at the first step and retained K. The trajectories have different budgets and cannot isolate a causal effect of weighting.
* mix uses a one-dimensional approximate search between J and K. The mixture selected K and the P pass retained it. F uses a higher limit on the line-search step parameter with a target of 84, starting at K. The suffix X denotes a separate line search from RX through the best initial candidate or F. All scores in the table are recomputed after rounding to nonnegative integers. The last step S uses symmetric rounded offsets to double the cell count.

The columns of logs/counts.log are candidate, cell count, multiplicity of the maximum and counts within strict normalized gaps of 1e-12 and 1e-6 respectively.

| Candidate | Objective (approximate) |
|---|---:|
| parent | 1.5026402127778992251827 |
| J | 1.5026402127398494246734 |
| K | 1.5026402127135190874747 |
| mix | 1.5026402127135190874747 |
| P | 1.5026402127135190874747 |
| KX | 1.5026402127120407171125 |
| F | 1.5026402126946044246738 |
| FX | 1.5026402126945964463132 |
| S | 1.5026402126945574190421 |

To explore again, run bash run.sh inside search/ with NumPy, GNU OpenMP, gzip and FFTW3 threads in addition to the verification requirements. Floating-point search can vary across runs. Verification uses the fixed witness and does not depend on reproducing the optimization.

## Attribution
Derived from F7 via F6, F5 and F4, descended from [F3](https://github.com/MiltonREB/sidon-autoconvolution-certificate/tree/374b7f2194dffed750fb455531fae9bd4dbb7479/evidence/F3-2026-12-21) via F2.600 and Fprime, based on [Jonas J. Gebendorfer's F](https://github.com/RhudeJJJJ/optimizationproblems/tree/5d9c36da9259e71feed76cdb396074e1308b7e78/AC1-J). Earlier sources include Shuang Sun, G. Du, L. S. Cumes and Mats Heming Julner with Escapement. Derived numerical data retain [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). No endorsement implied.
