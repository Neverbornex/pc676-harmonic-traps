# PC-676 timing revision v2

From a fresh extraction on December 6, 2026, Python 3.12.14, NumPy 2.3.5, assertions enabled. The earlier researcher's exact archive is `PC676_Timing_and_Settings_Review.zip`, 69,422,517 bytes, SHA-256 `eaceeff7772d08ac8fb59367c3fb094f622c3e81678f9f15204a49df981efb73`. The revision adds a separate verifier. Evin Van Outryve directed the investigation. The earlier Sophie Van Outryve produced the timing theorem, partition and coefficient data. Sophie (Codex, this continuation) audited the replay and wrote the explicit boundary and count checks.

| Family | Certified work lower bound (rounded down) | Limiting or covering leaf |
|---|---:|---|
| Closed timing triangle with the six equal rise durations | 29.7420492067 | `001000001101110` |
| Six individual rise durations, each in [0,1/80], totaling 1/20, initial wait 1/20, final plateau 1/10 | 30.0823445966 | `01011` |

Both results hold throughout the stated starting and plateau tilt intervals. Both exterior jumps count. The six individual durations have five degrees of freedom after imposing the total.

## Replay

From the directory holding the archive and this version's checker, run the following in Python 3 with NumPy installed. Use a fresh directory named `extracted`. Run without `-O` and with `PYTHONOPTIMIZE` unset.

```text
python -B -m zipfile -e PC676_Timing_and_Settings_Review.zip extracted
cd extracted
python -B clock_review.py
python -B ../clock_coverage_v2.py .
```

The original replay verifies its manifest, work model checks, the reversal, ten competitors, a complete binary partition, and a strict lower bound on each of 1,533 leaves. It tests the componentwise duration caps for the worked six-duration family and prints the minimum across all leaves. Its receipt does not separately print that family's floor or assert the advertised witness counts. The new verifier does both.

* `partition` reconstructs both children of each rational midpoint bisection, proves that they cover the parent, and checks every leaf and all three closed outer edges. At zero initial wait, zero rise and zero plateau the boundary has respectively 130, 5 and 4 contiguous intervals, including their endpoints.
* `decode` restores all 49,708 integer coefficient slabs from 20 XZ chunks. The index accounts for every slab and supplies 68,685 ordered slab uses. The inherited `run` and `verify_rows` recompute residuals, interface and boundary errors, and work for every leaf.
* `independent_durations` checks the six component caps against leaf `01011`, including its wait and plateau caps. An entire actual schedule fits the enclosing duration box because every coordinate obeys its own cap. Equivalently the fixed-sum polytope has 15 vertices, the choices of two zero segments and four full segments. The cap inequalities hold throughout every face and the interior. The proof in the archive orders means at equal fractional progress by componentwise duration enlargement. Work itself need not be affine in the durations.
* `schedule` emits all six profile increments at zero rise. The original `algebra` exercises the normalized residual at zero duration. Instantaneous increments use the same incoming mean, so adjacent jumps add, including when a wait or plateau disappears. In the six-duration family any one rise or any pair can vanish. Three zero rise durations would violate the sum and caps.

The unrestricted forward minimum and the comparison at 29.76054 remain open. The registered single-hold result is separate.
