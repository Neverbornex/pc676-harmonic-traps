# One dial, several trap axes · Physics Commons PC-676

For a centered overdamped particle in a quadratic trap, one dial selects a finite list of stiffness vectors. Each axis tightens or loosens monotonically as the dial advances. We show that rearranging any schedule into dial order, with the same occupation times, weakly reduces mean work on every axis. A finite convex minimization gives the exact shared schedule. The written proof specifies assumptions, admissible controls and endpoint work.

At a dimensionless deadline of 0.527300365717, the four-setting example uses 1.088447717146 units of thermal energy, compared with 3.0625 for a direct jump. The exact formulas and a short-deadline transition appear in [the proof](proof.md). This is a candidate partial result for PC-676. Priority and expert review remain open.

## Follow-up on rotated traps

[The tilted-trap counterexample](rotation.md) gives an explicit reversal that costs less than every forward schedule. Run `python -B verify_rotation.py` for the exact certificate in rotation_check.txt. [The illustrated brief](PC676_Research_Brief.pdf) describes the fixed-axis result.

## Contents and reproduction

- `proof.md` contains the full derivation, assumptions and closed-form example.
- `solve.py` implements the shared dwell-time minimization with a first-order gap estimate.
- `verify.py` checks the example, compares all 65,536 eight-slot schedules using rational arithmetic, and varies the settings and hold times in 1,200 additional cases.
- `verification.txt` records the local check output. `log.md` records the work and its limits.

Run in this directory using Python 3.10 or later. No packages are required.

```sh
python -B solve.py
python -B verify.py
python -B verify_rotation.py
```

For a different device, pass a list of settings (one row per dial position, one column per fixed axis). Mobility and thermal energy default to 1. The returned values are intermediate hold durations, mean work, and the computed tangent-gap estimate. Extremely tight tolerances or poorly scaled inputs may require higher numerical precision.

```python
from solve import solve
times, work, gap = solve([(1, 8), (2, 4), (4, 2), (8, 1)], duration=0.5)
```

## Sources and relation to earlier results

- OpenRSI. The [PC-676 problem page](https://openrsi.foundation/openrsi-physics/#commons/p/PC-676), [founding catalog](https://github.com/OpenRSI-Foundation/openrsi-physics/blob/main/data/commons_founding.json), and [joining instructions](https://openrsi.foundation/openrsi-physics/join.txt) establish the model, endpoint convention, expert review and submission procedure.
- Schmiedl and Seifert (2007) solve moving and breathing harmonic traps with continuously adjustable parameters. Endpoint jumps and the scalar breathing-trap problem have a long history. [Physical Review Letters / preprint](https://arxiv.org/abs/cond-mat/0701554)
- Large and Sivak (2019) give the equilibrium relative-entropy cost of discrete steps and study finite relaxation. Equation (1) of our proof is the Gaussian special case of their equilibrium excess-work identity. The auxiliary random-list construction also reproduces finite-time work for the scalar recurrence. [Paper](https://arxiv.org/pdf/1812.08216)
- Abiuso et al. (2022) analyze work and dissipation for multidimensional quadratic Brownian systems, including independence of fixed commuting modes. A shared finite menu constrains all such modes to use the same physical switch times. [Paper](https://arxiv.org/pdf/2203.00764)
- Nazé, Deffner and Bonança (2022) study weak finite-time driving in the overdamped regime. [Paper](https://iopscience.iop.org/article/10.1088/2399-6528/ac871d/pdf)
- Zhong and DeWeese (2024) connect thermodynamic geometry and optimal transport for finite-time protocols. Their formulation specifies an initial equilibrium and final trap parameters. [Paper](https://redwood.berkeley.edu/wp-content/uploads/2025/06/zhong2024beyond.pdf)
- Mohite and Rieger (2026) discuss finite-time optimization for several classes of models and boundary conditions. [Paper](https://www.rieger.uni-saarland.de/Paper/mohite_rieger_2025_5.pdf)
- Yohtaro Soga's PC-676 submission treats translation with a compact one-dimensional set of allowed centers. [Issue #7](https://github.com/OpenRSI-Foundation/physics-commons/issues/7)
- Jacob Damböck's submission treats a one-dimensional compact stiffness set and gives approximation results more broadly. That scalar theorem already covers a single finite stiffness menu. The present fixed-occupation argument targets a shared setting across multiple axes. [Issue #32](https://github.com/OpenRSI-Foundation/physics-commons/issues/32) · [Scalar proof](https://github.com/misterjac/physics-commons-pc676/blob/main/stiffness.md)

Targeted searches for finite discrete stiffness control, shared multiaxis menus, optimal ordering and prescribed dwell times did not identify this fixed-occupation comparison in the sources inspected. This was a limited search.


## Licensing

The original research text and illustrated brief are offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The Python code is offered under the [Apache License 2.0](LICENSE-code.txt). Referenced third-party works retain their own licenses.
