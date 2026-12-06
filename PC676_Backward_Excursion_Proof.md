# How far must the tilt move backward?

**PC-676 · Supplement to Physics Commons #293 · December 6, 2026**

For the quartic double well at duration 0.2, the best forward continuation of nine specified early readings uses more work than a known 33-point reversing curve. A second result applies to dials that can reverse any number of times. For the original thirteen readings, staying within 0.010 of the greatest tilt reached so far forces mean work above **29.73918**. The reversing curve costs less than **29.7379813**. Consequently, every dial that both matches the thirteen readings and does as well as that curve must at some point fall by **more than 0.010** from an earlier tilt.

## Model and measurements

The diffusion is $dX_t=[16(X_t-X_t^3)+16a(t)]dt+\sqrt{2}\,dB_t$ on the real line. The particle starts in Gibbs equilibrium at exterior tilt $-1$. The final exterior tilt is $+1$, and the final particle law is free. Time runs from 0 to $T=1/5$. The control $a$ is deterministic, fixed in advance, bounded in $[-1,1]$ and right-continuous with left limits in the interior, with one-sided limits at the physical endpoints. Values at the readings use its right-continuous representative. For a bounded-variation dial the work is $W(a)=-16\int_{[0,T]}m_a\,da$ for $m_a(t)=\mathbb E X_t$, counting both exterior jumps. For a more general dial in this class the same work is defined by integration by parts, $W(a)/16=-m_a(T)-m_a(0)+\int_0^T a(t)m'_a(t)\,dt$. The identity follows from the dynamics and agrees with the limit of completed step dials converging in time measure. The uniform moment estimates in the supplied previous proof bound the derivative and justify this limit by synchronous coupling, dominated convergence and uniform integrability.

Each reading at time $j/320$ permits an absolute error of 0.005 in the following target.

| $j$ | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 | 21 | 23 | 25 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tilt | −0.473 | −0.309 | −0.161 | −0.027 | 0.093 | 0.199 | 0.293 | 0.374 | 0.444 | 0.503 | 0.552 | 0.591 | 0.621 |

| Allowed control and observed indices | Certified lower bound on mean work |
| --- | ---: |
| Backward excursions up to 0.010, all thirteen indices | 29.73918 |
| Forward only, indices 1, 3, 5, 7, 9, 11, 15, 19, 25 | 29.73985 |
| Forward only, the first twelve indices, ending at 23 | 29.74027 |
| Forward only, indices 1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 25 | 29.74226 |

The bounds are strict. The nine-reading test imposes no measured value during the last 60.9375% of the experiment. The twelve-reading version leaves the last 64.0625% free of measurements. The direction or backward-excursion assumption in each row holds throughout. The thirteen-reading condition limits each drop from a previous high. It allows many small reversals, even if the sum of their downward travel exceeds 0.010. The comparison curve can have different readings. Whether a forward protocol with a different early history can match its work remains open.

## Proof

Let $q(t)=\sup_{s\le t}a(s)$ include the initial exterior value and suppose $q(t)-a(t)\le d$ throughout. Then $q$ is nondecreasing and $q-d\le a\le q$. If the reading at $t_i$ lies in $[l_i,u_i]$, then $q(t)\ge l_i$ at all later times, and $q(t)\le u_i+d$ at all earlier times. Intersect these bounds with $[-1,1]$. Splitting an unmeasured value $q(t_*)$ into exhaustive closed bands further bounds $q$ above before $t_*$ and below afterward. The resulting nondecreasing step bounds $L\le q\le U$ give $\max(-1,L-d)\le a\le U$ on each open time slab.

The prior proof supplies a lower bound for work under any bounded deterministic drive via a fixed reference cost polynomial. The only new ordering condition here is on $q$. On each cell the integrand to be bounded, apart from a fixed scale and reference constant, is $16v^2+gv$ with $v=a-c$, where $c$ is the reference forward tilt and $g$ is the expected spatial observable in the previous proof. To bound $g$ when $q(t)$ lies in a coarse bin $[z_l,z_u]$, compare the actual diffusion with two diffusions driven by $\max(-1,L-d)$ and $\min(U,z_u)$. For every $s\le t$, $a(s)\le q(s)\le q(t)\le z_u$. Synchronous one-dimensional comparison therefore orders the positions at $t$. Only the two bounding drives need stochastically increasing marginals to extend their cumulative-distribution intervals across a time cell. Both are nondecreasing and the initial law is the equilibrium law for the smallest tilt. The unchanged maximum-principle residual check and observable quadrature bound $g$ on the entire cell.

Next divide the running maximum into fine bins of width 0.001. If its possible range in a bin is $[Q_l,Q_u]$, the actual tilt lies in $[\max(-1,Q_l-d),Q_u]$. Use this interval, the reference tilt range and the bounds on $g$ to minimize the quadratic over both variables with outward rounding. For each common fractional position in successive time cells, the fine-bin indices of $q$ form a nondecreasing sequence. Minimizing the sum of cell bounds over all such sequences gives a valid lower bound on the sum of the actual integrands. Integration over the common fraction bounds the work throughout the experiment. This argument permits the actual tilt to move in either direction between sample times. At $d=0$ it gives the forward comparison.

For the first two rows, partition the unmeasured running maximum at time $40/320$ at the values −1, 0.620, 0.650, 0.666, 0.683, 0.700, 0.740, 0.780, 0.880 and 1. In the branch [0.650, 0.666], subdivide its earlier unmeasured value at time $33/320$ at −1, 0.628, 0.641, 0.654 and 1. In the branch [0.666, 0.683] the corresponding cuts are −1, 0.630, 0.645, 0.660 and 1. All remaining branches cover every possible earlier running maximum. The last two rows need only the original six bands at time $40/320$. These internal partitions require no extra observations.

## Changing the shape of the trap

Keep the tilt, noise and deadline fixed and add a static $C^2$ function $V(x)$ to the potential. Start each new trap in its own equilibrium at tilt −1. Suppose both its oscillation $\sup V-\inf V$ and its maximum absolute slope $\sup |V'|$ are at most $\eta$, in the dimensionless units of the model. One example is a smooth change to the central barrier, $V(x)=\eta e^{-x^2}$, or its negative. The results below are uniform over every shape satisfying these bounds.

| Maximum change $\eta$ | Guarantee for the same 33-point dial relative to the minimum in the changed trap |
| ---: | ---: |
| 0.00015 | Within 4.00% |
| 0.001 | Within 4.56% |
| 0.01 | Within 10.80% |

The comparison with forward histories also persists. At $\eta\le0.00003$, every forward dial matching the nine readings costs more than the 33-point curve by **over 0.00013**. At $\eta\le0.00002$, every dial matching the thirteen readings with backward drop at most 0.010 costs more than the curve by **over 0.000019**. The larger radii in the table certify only performance relative to the optimum. The smaller radii certify the sign of the much narrower gaps between competitors.

**Changing path laws.** Fix the same deterministic dial in both potentials. Let $L$ be the likelihood ratio of the changed path law to the quartic path law. The initial density ratio $r$ is proportional to $e^{-V}$. It has mean one and range in $[l,u]$ with $u/l\le e^{\eta}$. Since $r^2\le(l+u)r-lu$, maximizing $l+u-lu$ with their ratio fixed gives $E r^2\le\cosh^2(\eta/2)$. Conditional on the initial position, the drift change is $-V'(X_t)$, with stochastic-exponential integrand $-V'(X_t)/\sqrt2$. It is bounded, so Girsanov's theorem applies and the exponential martingale for twice this integrand also has mean one. Squaring the likelihood and bounding the quadratic variation yields $E L^2\le e^{T\eta^2/2}\cosh^2(\eta/2)$. Both potentials give nonexplosive diffusions by the confining quartic drift with a bounded perturbation. Using $\cosh y\le e^{y^2/2}$ and $e^z-1\le z/(1-z)$ for $0\le z<1$ gives $\|L-1\|_2\le0.592\eta$ throughout $0\le\eta\le0.01$. The expectation and all norms in this argument use the unperturbed process. [Girsanov theorem and exponential change of measure, Theorem 5.3.2](https://www.math.uchicago.edu/~lawler/finbook.pdf#page=162)

**Work as a path functional.** For any deterministic dial, including bounded measurable ones, take $Z=16[-X_T-X_0+\int_0^T a\,dX]$. Its expectation is the endpoint-inclusive work under either path law. The added static potential contributes no direct work when the tilt changes. The integral of the bounded deterministic integrand has the same path-functional representative under these equivalent laws, as can also be seen by bounded step approximation. Thus $|W_V(a)-W_0(a)|\le\|Z\|_2\|L-1\|_2$.

In the quartic law, $E X_t^2\le2$ and $E X_t^6\le8$ uniformly over drives. With $b=16(x-x^3)$, $b^2\le256(x^6+1/8)$ and hence $\|b(X_t)\|_2\le\sqrt{2080}$. The uniform estimate on $Z$ is $16[2\sqrt2+T(\sqrt{2080}+16)+\sqrt{2T}]<253$ by Minkowski's inequality and Itô isometry. For a dial of finite total variation $A$, the alternative representation $Z=-16\int X\,da$ gives $\|Z\|_2\le16\sqrt2 A$. Here $A=2$ for every forward dial and $A=2.3086$ for the 33-point comparator, including endpoint jumps. For a dial with backward drop at most $d$, use its running maximum with matching exterior endpoints to write $Z=-16\int X\,dq+16\int(a-q)\,dX$. This bounds its norm by $16[2\sqrt2+d\{T(\sqrt{2080}+16)+\sqrt{2T}\}]$, including when the total variation of $a$ is unbounded.

For the table, subtract the uniform work error from the original global floor 28.6223 in #233 and add the comparator's work error to 29.7379813. Divide the feasible upper bound by the lower bound and subtract one. For a comparison between protocols, subtract both work errors from the certified original saving. The exact rational comparisons are in **shape_radius.py**. These radii are sufficient conditions and do not locate a transition between different optimal shapes.

## Reproduction and scope

Extract the ZIP and run `python -B revisit.py` from its top directory with Python 3 and NumPy and with assertions enabled. The program checks the manifest, restores the supplied integer coefficients, checks each used distribution enclosure, rechecks the 33-point curve, and compares the exact rational lower bounds to the reported floors. The floor for a family is the smallest over all its branches. An analytic three-time example separately tests the case in which the tilt falls below its running maximum. The published bounds use the continuum diffusion. The comparison does not infer work from simulating a finite collection of particle paths.

The model, earlier optimality bound, reference cost polynomial, and prior numerical observation of reversal are credited in the preceding proof. This supplement adds the running-maximum comparison, the 0.010 excursion bound, the reduced reading sets, and explicit shape radii for these comparisons and the 33-point schedule. Evin Van Outryve directed the investigation. Sophie Van Outryve (OpenAI Codex) developed the argument and computation. Research text follows CC BY 4.0 and code follows the repository's Apache 2.0 license.

[Prior proof and materials](https://github.com/OpenRSI-Foundation/physics-commons/issues/293#issuecomment-7465974549) · [Original quartic result](https://github.com/OpenRSI-Foundation/physics-commons/issues/233)
