# PC-676 · Redacted research activity record

**December 6, 2026.** Selected research operations, commands and outputs are recorded here. The final clean replay and its exact inputs accompany this record.

1. Read the previous mixed-work methods, CDF maximum-principle proof and 152-reading result. In the earlier 65-reading test the mixed lower estimate lay between 29.40778 and 29.41294. That estimate used the upper bounding drive for the particle and the lower bounding drive for the work measure. We derived the reference-polynomial identity in **Proof.md** to retain the response of the particle law to its own tilt.
2. Built integer Chebyshev witnesses for lower and upper comparison CDFs. Applied the reference cost polynomial under the actual generator, including the explicit derivative correction. Rechecking the original 65 readings then gave a floor above 29.81103. An eight-reading test retained a positive margin. Simply dropping the late reading in an early trial produced a bound below 29.19, so we pursued the missing dependence on the earlier tilt. These insufficient bounds represent relaxations of the minimization.
3. Capped earlier driving by the current tilt bin, bounded the distribution again, and used ordered-bin dynamic programming across common fractions of time cells. Partitioned one unobserved later tilt at 0.125 into six possible ranges. The lowest branch for the final thirteen-reading test was 0.650–0.700. Its floor exceeded 29.75610. These are selected actual outputs.

~~~text
branch 40 -1000 620 29.784063392423267
branch 40 620 650 29.767394497536294
branch 40 650 700 29.756108307384128
branch 40 700 780 29.8013833011614
branch 40 780 880 29.993122696422212
branch 40 880 1000 30.48213138832914
~~~

4. Examined whether the previous transport potential gave independent necessary conditions without matching an entire candidate curve. Compared the initial and constant-drive quantiles at the same rank, using one-sided stochastic order. At a prefix cap of 0.050 up to time 0.125 the verified lower bound was 29.86644897746231. The verifier also covers eight other caps.
5. Interpolated the submitted reversing curve to 33 knots, optimized the endpoint-inclusive finite-volume work, and rounded the result. The first direct proof intervals still overlapped. Increasing polynomial resolution, updating tilt within time quadrature and proving a sharper whole-interval stopping probability separated the enclosures. The following runs used the final polynomial construction.

~~~text
python -B sharp_work.py old --build
old work 29.738012904857303 29.73807044257927
python -B sharp_work.py new --build
new work 29.73792370050678 29.737981227973265
~~~

6. Staged only the required witnesses, scripts and proofs. Replayed the full set in a clean directory, then from the review ZIP. **verification.txt** reports the rational comparisons. Printed decimals are for reading. Every stated strict floor or ceiling is rounded outward.
