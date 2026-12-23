# S42 coordinated sparse transfers

- Parent: S40, run 51239455000.
- Seed lineage: J. P. Samar, MIT-licensed D=2^128 witness, upstream jsamar/erdos36-1b-ub-d128 commit bf3880b9678ba321c233e02f11077ca80e9a3d1f.
- N=438272; D=2^128.
- Exact peak M=9663892601499329294359613281327929390000160406765628408895283418828466217247143832.
- Q=2M/(N D^2).
- Decimal upper bound (ceiling at 36 places): 0.380854836288324858636013126933110973.
- Eight accepted cycles, each strictly improving the full GMP integer convolution peak.
- Improvement versus S40 approximately 4.881020386633871e-20.
- Candidate generation: SciPy HiGHS linear programming, 2048 selected variables, 450 active rows, exact sparse quadratic screening, full GMP acceptance.
- Run: https://github.com/MiltonREB/sidon-autoconvolution-certificate/actions/runs/51240585822
- Artifact: https://github.com/MiltonREB/sidon-autoconvolution-certificate/actions/runs/51240585822/artifacts/17623918901
- Artifact SHA256: e2f54cb6209636f62ef953703960a6c6f61c3e3585067ee373ee292f8ad7fa47
- Artifact expiration: 2027-03-23. Permanent binary preservation remains necessary.
- M reconstructed from the verified S40 peak and eight logged integer gains. Independent replay of the final S42 artifact is pending S43.
- No external independent review or native PRDU engine integration claimed.
