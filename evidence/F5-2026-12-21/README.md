[Previous certificate](../F4-2026-12-21/)

## Restore the original archive

Download all 3 numbered parts, SHA256SUMS and certificate.json into one folder or use a fresh clone. Run these commands from this folder on Linux.

```bash
cat C1a_F5_certificate.zip.part[0-9][0-9] > C1a_F5_certificate.zip
sha256sum -c SHA256SUMS
unzip C1a_F5_certificate.zip -d replay
python3 replay/verify.py
```

# C1a, F5 | 21 December 2026

Milton Roberto Escobar Brunaud, Chile. AI assistance by OpenAI ChatGPT in search, arithmetic checks and documentation.

The supplied nonnegative integer heights give C1a ≤ q < 1.502640212903724585. On n equal cells of width 1/(2n) in [-1/4,1/4], the integral is S/(2n). The convolution is linear between consecutive grid knots, where its values are the discrete convolution divided by 2n, including the two outer zeros. Thus q = 2n M/S². The JSON file gives the fraction, the first maximizing zero-based index and the upward decimal rounding.

## Verify offline
Run `python3 verify.py` after extraction on little-endian Linux x86-64 with g++, GMP development headers and Python 3. The verifier checks the packed GMP square, direct peak sum, total and five modular convolutions including padding. Every coefficient is at most S2 by Cauchy-Schwarz, below the prime product. The data file is headerless gzip-compressed unsigned little-endian 64-bit heights. Internal verification only. External review is pending.

## Search
The selected run was S from checkpoint C. The files A.txt and B.txt contain exact unsplit results. split0.log covers a direct split of the parent. The split.py script uses the supplied integer heights and their convolution. The search uses squared and fourth-power penalties for excess over a target, with extra weight for rows above 1900000. It linearizes at the parent and periodically reevaluates the quadratic term. Only exact verification of rounded heights determines the result. Logs show residual maxima in units of 1e-12 relative to F4 over screened rows. Numerical search can vary with thread scheduling. For optional discovery, decompress the included witness_F4.u64le.gz as parent.bin in search/, compile ../src/exact.cpp as exact with -lgmpxx -lgmp, run ./exact parent.bin parent.conv and bash run.sh with NumPy and FFTW3 threads installed. Then run python3 score.py C followed by python3 split.py C. The split doubles the cell count and uses symmetric rounded offsets chosen by balancing the largest individual and adjacent peaks. This heuristic is checked by complete integer convolution.

## Attribution
Reoptimized heights from F4 (SHA-256 in certificate.json), derived from [F3](https://github.com/MiltonREB/sidon-autoconvolution-certificate/tree/374b7f2194dffed750fb455531fae9bd4dbb7479/evidence/F3-2026-12-21) via F2.600 and Fprime, based on [Jonas J. Gebendorfer's F](https://github.com/RhudeJJJJ/optimizationproblems/tree/5d9c36da9259e71feed76cdb396074e1308b7e78/AC1-J). Earlier sources include Shuang Sun, G. Du, L. S. Cumes and Mats Heming Julner with Escapement. Derived numerical data retain [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). No endorsement implied.
