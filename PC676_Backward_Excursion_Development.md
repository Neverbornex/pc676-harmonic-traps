# Development and verification record

**PC-676 · December 6, 2026**

1. Started with the published 13-reading certificate and its exact 33-point comparator. Omitted the reading at index 23 and replayed all six branches of the unobserved later tilt. The preliminary floor was 29.75203. Omission of indices 21 and 23 also succeeded. Dropping the final reading instead extended the time without observations to the final 64.0625% of the experiment.
2. Tried seven readings at indices 1, 5, 9, 13, 17, 21 and 25. The initial method gave a bound below 29.70 in a central branch. This did not decide whether seven readings suffice. For the nine indices reported here, a single coarse checkpoint also gave a lower bound below the comparator. Subdividing its central bands and adding a second, unmeasured checkpoint produced positive margins in every branch.
3. To allow actual reversals, replaced the ordered tilt in the dynamic program with the running maximum. The calculation now bounds the actual tilt separately inside each running-maximum bin. With all thirteen readings and a permitted drop of 0.010, the original central band [0.650, 0.700] gave a floor of 29.72421. Subdividing and bounding the earlier running maximum at 33/320 raised the full-family floor to 29.73918. No observed tilt at either internal checkpoint enters the theorem.
4. Replayed the four families with the same running-maximum checker, setting the allowed drop to zero for forward-only dials. The checked margins over the comparator exceeded 0.00120875, 0.00187627, 0.00229470 and 0.00428808 for the thirteen-, nine-, twelve- and eleven-reading results, respectively. These comparisons concern different admissible families.
5. Derived the path-law perturbation estimate for a changed equilibrium and a changed drift. Bounded the work observable separately for arbitrary dials, finite-variation dials and bounded backward excursions. The exact arithmetic in **shape_radius.py** checks the shape radii and the relative-work guarantees.
6. Collected 288 CDF witnesses. Identical time-slab polynomials are shared losslessly, leaving 8,291 distinct integer arrays. **unpack_rows.py** restores each selected input. The published replay checks all called diffusion residuals, work enclosures and branch minima using these coefficients. **verification.txt** records its output. **SHA256SUMS.txt** binds all its material inputs.

The preceding certificate, definitions and credit are available in the [earlier supplement](https://github.com/OpenRSI-Foundation/physics-commons/issues/293#issuecomment-7465974549).

## Selected redacted commands and outputs

The following excerpts are from the recorded development runs. Paths are relative to the experiment. The optional search scripts proposed branches. The reviewed archive replays those selected in the theorem.

```text
python -B omit_trial.py 1,5,9,13,17,21,25 --bands=2,1,0
[1, 5, 9, 13, 17, 21, 25] 650 700 29.692448767565363
[1, 5, 9, 13, 17, 21, 25] 620 650 29.7089327002989
[1, 5, 9, 13, 17, 21, 25] -1000 620 29.744052680872553

python -B backtrack.py 1,3,5,7,9,11,13,15,17,19,21,23,25 10 --bands=2,1,0
drop 10 band 650 700 work 29.724211254261608
drop 10 band 620 650 work 29.73950588657724
drop 10 band -1000 620 work 29.759406762860888

python -B probe_split.py 10 650 666 33 -1000,628,641,654,1000
10 (650, 666) (33, -1000, 628) 29.755125334404582
10 (650, 666) (33, 628, 641) 29.746516468666666
10 (650, 666) (33, 641, 654) 29.7399937386738
10 (650, 666) (33, 654, 1000) 29.739189987920398

python -B pack_draws.py
packed 288 CDF witnesses via 8291 distinct slab polynomials 12668253 bytes
```

## Complete reviewer replay

The public replay command is `python -B revisit.py`. The expected output follows.


~~~text
PASS analytic three-time backward-step comparison.
33-point work 29.73792370050678 29.737981227973265
bounded backward motion [(40, -1000, 620)] work bound 29.75940676
bounded backward motion [(40, 620, 650)] work bound 29.73950588
bounded backward motion [(40, 650, 666), (33, -1000, 628)] work bound 29.75512533
bounded backward motion [(40, 650, 666), (33, 628, 641)] work bound 29.74651646
bounded backward motion [(40, 650, 666), (33, 641, 654)] work bound 29.73999373
bounded backward motion [(40, 650, 666), (33, 654, 1000)] work bound 29.73918998
bounded backward motion [(40, 666, 683), (33, -1000, 630)] work bound 29.7612692
bounded backward motion [(40, 666, 683), (33, 630, 645)] work bound 29.75174958
bounded backward motion [(40, 666, 683), (33, 645, 660)] work bound 29.7449095
bounded backward motion [(40, 666, 683), (33, 660, 1000)] work bound 29.73950465
bounded backward motion [(40, 683, 700)] work bound 29.73989514
bounded backward motion [(40, 700, 740)] work bound 29.74206841
bounded backward motion [(40, 740, 780)] work bound 29.79229724
bounded backward motion [(40, 780, 880)] work bound 29.87096033
bounded backward motion [(40, 880, 1000)] work bound 30.29367679
PASS bounded backward motion floor 29.739189987920398 saving 0.0012087599471330278
nine forward readings [(40, -1000, 620)] work bound 29.77311761
nine forward readings [(40, 620, 650)] work bound 29.7398575
nine forward readings [(40, 650, 666), (33, -1000, 628)] work bound 29.75843265
nine forward readings [(40, 650, 666), (33, 628, 641)] work bound 29.74917256
nine forward readings [(40, 650, 666), (33, 641, 654)] work bound 29.74176175
nine forward readings [(40, 650, 666), (33, 654, 1000)] work bound 29.74119029
nine forward readings [(40, 666, 683), (33, -1000, 630)] work bound 29.76612513
nine forward readings [(40, 666, 683), (33, 630, 645)] work bound 29.75583955
nine forward readings [(40, 666, 683), (33, 645, 660)] work bound 29.74801961
nine forward readings [(40, 666, 683), (33, 660, 1000)] work bound 29.74210734
nine forward readings [(40, 683, 700)] work bound 29.74109133
nine forward readings [(40, 700, 740)] work bound 29.74392721
nine forward readings [(40, 740, 780)] work bound 29.79809484
nine forward readings [(40, 780, 880)] work bound 29.88335977
nine forward readings [(40, 880, 1000)] work bound 30.32091243
PASS nine forward readings floor 29.739857500337237 saving 0.0018762723639726274
twelve earlier readings [(40, -1000, 620)] work bound 29.76870253
twelve earlier readings [(40, 620, 650)] work bound 29.75689888
twelve earlier readings [(40, 650, 700)] work bound 29.74027593
twelve earlier readings [(40, 700, 780)] work bound 29.75061969
twelve earlier readings [(40, 780, 880)] work bound 29.87895718
twelve earlier readings [(40, 880, 1000)] work bound 30.26734622
PASS twelve earlier readings floor 29.74027593686449 saving 0.0022947088912248247
eleven forward readings [(40, -1000, 620)] work bound 29.78129245
eleven forward readings [(40, 620, 650)] work bound 29.75632253
eleven forward readings [(40, 650, 700)] work bound 29.74226931
eleven forward readings [(40, 700, 780)] work bound 29.77250616
eleven forward readings [(40, 780, 880)] work bound 29.93641513
eleven forward readings [(40, 880, 1000)] work bound 30.39730026
PASS eleven forward readings floor 29.742269312881106 saving 0.004288084907841646
shape radius .00015 global relative gap below 4 percent
shape radius .001 global relative gap below 4.56 percent
shape radius .01 global relative gap below 10.80 percent
shape nine forward radius .00003 saving above .00013
shape thirteen bounded drop radius .00002 saving above .000019
~~~
