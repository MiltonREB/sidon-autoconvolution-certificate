# S39: multiscale search for C1b
Source inspiration: Jonas J. Gebendorfer, An improved upper bound for the first autocorrelation constant (2026-12-20), sections 8–9; Optimal mass transfers and a quantitative refinement (2026-12-21), sections 2–5. These concern C1a, not C1b.

For H in [0,D]^n with sum H=nD/2, let G=D-H on the grid and zero outside. C=H*reverse(G). For balanced perturbation d:
C(H+d)=C+d*reverse(G)-H*reverse(d)-d*reverse(d).
Define Ld=d*reverse(G)-H*reverse(d). For residual weights w, the adjoint at i is sum_k w[k]*(G[i+n-1-k]-H[i-n+1+k]), with zero extension.
Use FFT for L and its adjoint, not for decisive acceptance. Form residuals from exact integer gaps before conversion to floating point, avoiding cancellation of nearly equal normalized peaks.
Optimize squared positive excess over a trial target. Apply a graph Laplacian preconditioner at spacings 1,5,23,101,457,1559,4096, then project to the box and zero-sum tangent cone. Refresh the exact quadratic residual periodically. Round to integers and restore mass without violating the box. Full GMP convolution must strictly lower M before accepting.
For pair transfers d=t(e_q-e_p), every coefficient is a quadratic in t. Use exact integer interval intersection on selected active rows to reject impossible candidates; omitted rows must be checked before acceptance. Do not require the peak index to remain fixed.
For structured refinements, the C1a repeated multiplicative profile is not directly valid because the complement changes. Use bounded additive offsets and derive the complementary cross-correlation identity first.
S38 remains the running baseline. S39 is a proposed independent branch, not a completed implementation or theorem.
