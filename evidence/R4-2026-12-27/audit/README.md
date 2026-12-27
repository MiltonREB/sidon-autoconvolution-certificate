# Full numerical replay from F to R4

This supplement extends the [two-endpoint archive](../README.md) to all 25 numerical witnesses in the selected line. It leaves the archived files unchanged. The original F belongs to Jonas J. Gebendorfer. The 24 subsequent witnesses comprise F′, F2.600, F3 through F20 and R1 through R4. The F32 experiments belong to a separate series. J is a fixed comparator whose arithmetic is checked from its published quotient, outside these 25 replays.

## Reproduce

Download the complete repository branch. Use Linux x86-64, Python 3.9 or newer, GNU g++ with C++17, GMP development files, and about 2 GiB of free working disk. From this directory inspect the source and run

    sha256sum -c SHA256SUMS
    python3 -u replay.py
    (cd .. && sha256sum -c SHA256_PUBLIC.txt)

No search program, network access or Python package installation is needed. [Expected output](expected.txt) lists stage, cell count, strict decimal bound, first maximizing index starting at zero, residue comparisons including padding and status. The script checks the historical CSV against the endpoint archive and the new [exact ledger](stages.json). The evidence status column of the original CSV records the scope of the earlier archive.

## What each run proves

For every array the program checks byte length, SHA-256, nonnegative integer encoding, sum S, sum of squares, full maximum M and first maximizing index. GMP squares a packed integer in 192-bit slots. Cauchy–Schwarz bounds each coefficient by the sum of squares. The program checks that the coefficients fit 128 bits, that they sum to S squared and that direct summation reproduces the peak. Five modular transforms separately check every coefficient including zero padding. The code checks the primality and length requirements and that the product exceeds the coefficient bound.

The run checks all 24 strict decreases by comparing exact fractions 2NM/S² and verifies outward rounding at 18 decimal places. It covers 100,937,747 linear convolution coefficients and 534,773,760 modular positions including padding. This is a numerical certificate of each witness. It establishes neither global optimality nor the historical execution of a particular search algorithm. Independent replication remains welcome.

## Provenance and encoding

[Source F.gz](https://github.com/RhudeJJJJ/optimizationproblems/blob/5d9c36da9259e71feed76cdb396074e1308b7e78/AC1-J/data/F.gz) has compressed SHA-256 bf38d641e159b2edc32d5ea62860e080d0a34046565105911d888655bb562c70. Its decompressed SHA-256 is cff44efbaae42fa963028ec891a91a1d5f53501d93458f44d35eef591da0b9cf. The F to F′ difference matches the original signed adjustment file. To check F separately, download that pinned gzip and compare the output of gzip -dc F.gz | sha256sum with the latter digest.

Each height vector is a sequence of little-endian unsigned 64-bit integers. F′ and R4 come directly from the two-endpoint archive. The block named Fprime reconstructs F by subtraction. For each stage from F2.600 through R3, repeat every previous height once or twice to match the grid and add the signed difference. Differences are signed 64-bit little-endian words grouped by byte position, zlib-compressed and split into numbered pieces. This encoding is solely for storage. The 25 restored arrays were compared byte for byte with the source witnesses. The exact raw hashes for F′ through R4 must also match the original archive.

See [credits](../ATTRIBUTION.md), [earlier notices](../PRIOR_CREDITS.md) and [upstream notice](../SUN_NOTICE.md). Numerical data and derived reports retain CC BY-NC-SA 4.0. Original verifier and workflow code use the [MIT license](../LICENSE-MIT.txt). AI assistance included code, checks and documentation.

## Corruption tests

After the full run, execute python3 controls.py in this directory. The test copies data into temporary storage and checks that the verifier rejects a changed bound at F17, a changed maximizing index at F′ and a flipped bit in a height of F.
