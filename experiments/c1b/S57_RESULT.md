# S57 — Reference NTT modular replay

Run: https://github.com/MiltonREB/sidon-autoconvolution-certificate/actions/runs/51275075767

Parent: S55, N=876544, D=2^128. Transform length 2097152. All nine moduli passed all 2097152 comparisons, including zero padding: 18874368 total, zero mismatches. Wall time 7.53 s; peak RSS 110640 KiB.

The product of the distinct primes exceeds the nonnegative coefficient bound ND²/2, so equality of residues implies equality of bounded integer coefficients. This is a reference implementation, not native PRDU-NTT. It checks residues against the GMP profile rather than explicitly reconstructing CRT coefficients. Timings are not a controlled head-to-head benchmark against GMP or Decimal. No new optimization bound is claimed.
