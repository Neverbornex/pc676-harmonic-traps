# Work bounds from early tilt measurements in a quartic double well

**PC-676 · December 6, 2026 · Supplement to issues #233 and #293**

Let $k=16$, $T=1/5$, $b(x)=16(x-x^3)$ and $dX_t=(b(X_t)+ka(t))dt+\sqrt2\,dB_t$. The potential is $4(x^2-1)^2-16a x$. Start in Gibbs equilibrium at tilt $-1$, finish at tilt $+1$, and allow the terminal law to be free. Every dial is chosen in advance. The comparison class consists of nondecreasing dials in $[-1,1]$ with arbitrary interior variation and physical endpoint jumps. Write $m_a(t)=E X_t$ and $W(a)=-k\int_{[0,T]}m_a\,da$, including both endpoint jumps. Use the right-continuous interior representative when specifying a reading.

## Results

**Thirteen readings suffice through time 0.078125.** At time $j/320$, place the following bounds on tilt. Each listed target has an allowed error of **±0.005**. Every forward schedule meeting these bounds has work **greater than 29.75610**. The initial interior tilt is free and there are no readings after the thirteenth. In particular the schedule may choose any forward continuation during the last **60.9375%** of the experiment.

| $j$ | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 | 21 | 23 | 25 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Target | −0.473 | −0.309 | −0.161 | −0.027 | 0.093 | 0.199 | 0.293 | 0.374 | 0.444 | 0.503 | 0.552 | 0.591 | 0.621 |

**A strictly improved reversing protocol.** Linearly interpolate the 33 integers in **reverse33.json** divided by 10000 at $t=j/160$, $j=0,\ldots,32$. Include the initial and final jumps. Its mean work is between **29.7379237 and 29.7379813**. A new enclosure for the original 17-point reversing protocol from #233 is **29.7380129 to 29.7380705**. The exact rational bounds prove a strict saving greater than **0.00003167** over that specific curve and greater than **0.01812** over every forward dial in the thirteen-reading family. With the universal work floor of 28.6223 proved in #233 the new curve is within **3.898%** of the global infimum.

**Three other forward families.** Take the 65-point curve in the third row of **reference/forward_curves.json** as the target in thousandths at $t=j/320$. A measurement at $j=0$ or $64$ means the interior one-sided limit. The 65-reading family itself has work above **29.81103**; monotonicity makes the redundant readings across its exactly flat section dispensable. Eight measurements at indices $1,4,8,12,16,20,25,63$, each with tolerance 0.005, give work above **29.74556**. The 15 indices $0,2,\ldots,24,25,64$ with tolerance 0.010 give work above **29.75913**.

**One-time necessary conditions.** For any forward dial competitive with the 33-point protocol, the tilt must exceed each cap in the table below at the specified time. More generally, a dial that stays at or below the cap through the specified time satisfies the corresponding work floor even if it reverses later. These statements use the transport estimate in section 4.

| Time | Prefix tilt cap | Work exceeds |
| ---: | ---: | ---: |
| 0.025 | −1.000 | 29.87412 |
| 0.0375 | −0.750 | 29.76121 |
| 0.05 | −0.625 | 29.86658 |
| 0.0625 | −0.450 | 29.82566 |
| 0.075 | −0.312 | 29.82459 |
| 0.0875 | −0.187 | 29.81468 |
| 0.10 | −0.090 | 29.82614 |
| 0.1125 | −0.020 | 29.86171 |
| 0.125 | +0.050 | 29.86644 |

The sign of the comparison between the best unrestricted forward dial and the best known reversal remains open. From the free-level rounding theorem in #293, a lower bound above **29.760782** for the 202-setting forward minimum would suffice for the strict comparison with the new reversing curve. The 13-reading lower bound covers a different class.

## 1. A lower bound that keeps the response to the actual tilt

Use the 17-point **forward** reference $c$ given by CENTER in **reference/verify_monotone.py**. Define $f(t,x)$ as its fitted conditional future work in units of $W/k$; the fit approximates the expected $-\int_{(t,T]} X_r\,dc(r)$ from state $x$. Use the center polynomial in **reference/curve_witnesses.zip**, divided by its scale and the tilt denominator 1000. Its residual, interfaces, initial expectation and terminal condition give the quantity $L_c>29.81817$ returned by the original checker. The deterministic residual bound applies to the whole box under every drive; only the reference drift has been substituted into the PDE itself.

Let $v=a-c$. Integration by parts, with $v$ zero outside the experiment, gives $W(a)/k=-\int m_a\,dc+\int v(E_a b+ka)\,dt$. Apply stopped Itô integration of the same polynomial under the actual drive $a$, writing $\tau$ for the first exit from $(-3,3)$, with immediate stopping if the initial state lies outside. The change of generator adds $kv f_x$ on surviving paths. All other defects have the same uniform bound as for the reference. The mixed Stieltjes cost has the fixed reference variation $dc$, so the same missed-work and boundary allowances apply. Thus

$$
 W(a)\ge L_c+k\int_0^T\{k v(t)^2+v(t)G_a(t)\}\,dt,\qquad
 G_a=kc+E_a b(X_t)+kE_a[{\bf1}_{t<\tau}f_x(t,X_t)] .
$$

This uses the derivative of the supplied polynomial. It does not require a derivative error estimate for the unknown exact adjoint. The residual of the polynomial itself accounts for the substitution error. Deterministic tilt allows the scalar $v(t)$ to be taken outside the expectation. The two endpoint jumps cancel in the integration-by-parts step for $v$ and remain included in $L_c$ and the work being bounded.

Clip position to $[-2,2]$, and tabulate the observable $h(t,x)=kc(t)+b(x)+k f_x(t,x)$ there. Stochastic comparison with the two stationary extreme-tilt Gibbs processes bounds $\Pr(|X_t|>2)$ by $10^{-9}$. Indeed a one-sided stationary integral above 2 is at most $\exp(-4)/80$, while its normalizing integral on $[5/4,4/3]$ exceeds $\exp(17)/12$. Reflection gives the other tail. The initial law is ordered below the positive-tilt stationary law by their increasing likelihood ratio. The uniform sixth-moment bound $\mathbb E X_t^6\le8$ is derived in **reference/Finite_grid_proof.md**. Since $b^2\le256(x^6+1/8)$, the drift-clipping error is below $0.0015+96\,10^{-9}$ by Cauchy–Schwarz. The derivative-observable error is bounded by $\sup_{|x|\le3}|k f_x|[1/2250000+2\,10^{-9}]$ using the original whole-interval stopping probability. Both allowances enter every interval for $G_a$.

## 2. Bounds on the expected response

On each of 64 time slabs form step envelopes $l\le a\le u$ from the past lower readings and future upper readings. Use $-1$ or $+1$ where the relevant direction is unobserved. The one-dimensional synchronous comparison gives ordered particle positions under ordered past drives. A nondecreasing bounding drive also has stochastically increasing marginals: its law at a time shift dominates the initial law, and the shifted input dominates the original input. Running the shifted and unshifted copies with ordered initial states and common future noise proves the assertion.

Further restrict the current tilt at a time $t$ to a bin $[z_l,z_u]$. Then the entire past drive is bounded above by $\min(u,z_u)$. The lower drive $l$ and this capped upper drive produce upper and lower bounds on the actual CDF, respectively, at every feasible time in the bin. For $t$ in a time cell $[t_0,t_1]$, and $x$ in a space cell $[x_i,x_{i+1}]$, the CDF of the upper drive at $(t_1,x_i)$ is a lower bound and the CDF of the lower drive at $(t_0,x_{i+1})$ is an upper bound. This uses monotonicity of the two reference marginals. It needs no information about the actual drive after $t$ to use the capped upper reference at $t_1$.

Each proposed CDF has integer Chebyshev coefficients. Under constant tilt $z$, its equation is $F_t=F_{xx}-(b+kz)F_x$. The maximum principle on $[-3,3]$ bounds its error by the largest of the starting and boundary errors plus integrated residuals and all interface mismatches. The supplied fits run through every switch, carrying accumulated errors forward. Coefficient differentiation, the initial Gibbs normalization and boundary error are checked as in **reference/Proof.md**. Each time slab is subdivided into 16 cells for response integration. Space on $[-2,2]$ is divided into 1024 equal cells.

For the spatially piecewise-linear interpolant of $h$ with values $h_i$, its expectation on the clipped law is $h_{\rm last}-\sum_i(h_{i+1}-h_i)\bar F_i$, where $\bar F_i$ is the cell average of the true CDF. This follows by integration by parts, including possible clipped endpoint atoms. Use the appropriate CDF endpoint according to the sign of each observable increment. Compute both time-endpoint quadratures over the same admissible CDF intervals, then use their convex hull. Linear interpolation in time and space costs at most $\|h_{xx}\|\Delta x^2/8+\|h_{tt}\|\Delta t^2/8$. The checker differentiates the polynomial in its normalized coordinates and uses the corresponding normalized widths.

The polynomial sampling grids are rational. Chebyshev basis values there are obtained by exact integer recurrence and rounded to the nearest $2^{-22}$. Each contraction uses an explicit absolute dot-product bound below $2^{52}$, where binary64 represents each integer product and partial sum exactly. Errors from the rounded coefficients, basis and output of each contraction are added to the observable or CDF enclosure. The bounds on residuals and the dynamic program are independent of the floating-point procedure used to propose the witnesses.

## 3. Ordering constraints and the unobserved checkpoint

Divide the full allowed tilt range into bins of width 0.001. For each time cell $i$ and tilt bin $j$ compute a lower bound $c_{ij}$ on $kv^2+gv$ using the ranges for the actual tilt, reference tilt and $G_a$ throughout that cell. Intersect with the coarser cap bins from section 2 and take the smallest bound over nonempty intersections. For fixed $v$, the expression is affine in $g$. At either endpoint for $g$, the quadratic on the interval for $v$ is minimized by projecting $-g/(2k)$ onto that interval. The implementation uses the equivalent completed-square expression and rounds downward. The scalar dynamic program is

$$
 D_i(j)=c_{ij}+\min_{d\le j}D_{i-1}(d).
$$

The continuous-time justification matters. Fix a fraction $\theta$ of a time cell and inspect the true tilt at that same fraction in every successive cell. Its bin indices are nondecreasing. Choose consistent bin indices at boundaries. Thus the sum of the actual integrands at these sample times is at least $\min_j D_{\rm last}(j)$. Integrate this inequality over $\theta\in[0,1]$ and multiply by the cell duration. The result applies to any measurable monotone trajectory, including jumps inside every cell.

For the thirteen early readings, split the possible **unobserved** tilt at time $40/320$ into the six closed bins below. In each case its upper endpoint bounds all earlier tilts and its lower endpoint bounds all later tilts. The bins exhaust $[-1,1]$. The capped CDF calculations use auxiliary cut points $-1,.620,.655,.690,.730,.790,.860,.930,1$. The program checks each branch with all its allowed histories.

| Unobserved tilt at 0.125 | Certified branch floor, rounded down |
| --- | ---: |
| −1.000 to 0.620 | 29.78406 |
| 0.620 to 0.650 | 29.76739 |
| 0.650 to 0.700 | 29.75610 |
| 0.700 to 0.780 | 29.80138 |
| 0.780 to 0.880 | 29.99312 |
| 0.880 to 1.000 | 30.48213 |

For the three secondary reading sets, **verify.py** uses a simpler feasible lower bound. It first minimizes the quadratic over each cell independently. It may improve this by subtracting $e_i a$ from the cell integrand, where the program verifies that the partial sums of $e_i$ are nonpositive and their total is zero. Monotonicity and summation by parts give $\sum e_i a_i\ge0$ at every common sample fraction. The remaining $-e_i c(t)$ term integrates exactly using the linear reference. Isotonic least squares proposes the multipliers. Their checked sign and sum conditions suffice for validity.

## 4. One-sided prefix caps from transport

This calculation uses the **previously published** endpoint transport construction and its remaining-cost lower bound at 0.1328. Write $v_0(x)=5(m(x)-x)$ for the velocity of the certified increasing transport map in **reference/transport_map.json**, $Y_s(x)=x+s v_0(x)$, $Q'=-2v_0$ and $S(s,Y_s(x))=Q(x)-s v_0(x)^2$. The baseline proves $W=D_0+B(s)+H(s)$, with $H$ nonincreasing. The verifier recomputes $D_0>27.86795$. All the gate times obey $s\le0.1328$, so we use the prior bound $H(s)\ge286509737/655360000$. The original proof and its complete replay are in the [pinned #233 archive](https://raw.githubusercontent.com/Neverbornex/pc676-harmonic-traps/6c47b1045dedd28742dbc196b0ce5b0eebca3bea/PC676_Reviewer_Materials.zip), SHA-256 **ed4fe98422e8d8dfcf31a393650a3fe08ba69f737bbf2ecabd095ab12124624d**.

In one dimension optimal quadratic transport couples equal probability ranks. The initial part $B(s)$ bounds below the rank average of $K(x,y)=(y-x)^2/s+S(s,y)-Q(x)$ for initial and time-$s$ quantiles $(x,y)$. This follows by the quadratic transport action lower bound plus the two potential terms in the earlier decomposition. $K\ge0$, with equality at $y=Y_s(x)$. For $y<Y_s(x)$ its derivatives in $x,y$ are $2(Y_s(x)-y)/s>0$ and $2(Y_s^{-1}(y)-x)/s<0$.

If the entire past tilt is at most $z$, then each true time-$s$ quantile is bounded above by the quantile under constant tilt $z$. Split ranks into 2048 equal intervals. On each, obtain a lower bound $x_L$ on the initial position and an upper bound $y_U$ on the constant-drive position by inverting the certified CDF intervals on a rational spatial grid. Where either is unavailable use zero as the contact lower bound. Otherwise use $K(x_L,y_U)$ if $y_U<Y_s(x_L)$ and zero elsewhere. Both derivatives above justify that choice. The inverse of the piecewise-affine $Y_s$ and the potential $Q$ are evaluated with fractions. Summing the rank contributions and adding $D_0$ and the inherited $H$ bound gives the table in Results.

## 5. Comparing the two reversing schedules

The 33-point candidate came from a deterministic finite-volume work gradient initialized at the linearly interpolated 17-point curve. Each endpoint is optimized independently. The candidate is rounded to a denominator of 10000. The two true continuum work intervals use separate, freshly generated polynomials. The backward equation and defect calculation are those of the #233 proof. For a residual $R$, its expectation on surviving paths is bounded by the smaller of its whole-box norm and its norm on $|x|\le2$ plus $10^{-9}$ times its whole-box norm. An exact Chebyshev change of coordinates with outward rounding bounds the core norm.

A stronger whole-line stopping estimate resolves the small difference between the two curves. With $V=\exp(2x^4)$,
$$
 L_a V/V=24x^2+128x^4+128a x^3-64x^6 .
$$
For $|x|\ge2$ the expression is nonpositive. On $|x|\le2$, $L_a V\le3168\exp(32)$. The initial Gibbs normalizer exceeds one, and the unnormalized integrand for $E V$ on either tail is at most $\exp(-2u^4+8u^2+16u-4)$ for $u=|x|\ge2$. Its logarithm is 28 at two and decreases with slope at most −16. Consequently $EV(X_0)\le2\exp(32)$. Stopping and integrating gives an upper bound of $636\exp(32)$ at any stopped time up to $T$. Exit by then from $(-3,3)$, including starting outside, has probability at most $636\exp(-130)<10^{-52}$. The missed first absolute moment at any deterministic time on this event is at most $2\,10^{-26}$ by the uniform second moment. The exact checker includes endpoint, interface, residual, stopping and initial normalization errors. No comparison between different fitted grids is used as an error estimate.

The 3.898% statement uses the prior universal lower bound and a feasible upper bound. The unrestricted optimizer, and the strongest possible bound for a continuously adjustable forward dial, remain open. Zhong and DeWeese previously reported numerical reversal in the biased double-well family. The transport action principle used above is established in the literature. [Zhong and DeWeese](https://arxiv.org/abs/2205.08662) · [Dechant and Sakurai](https://arxiv.org/abs/1912.08405) · [Physics Commons #233](https://github.com/OpenRSI-Foundation/physics-commons/issues/233) · [Physics Commons #293](https://github.com/OpenRSI-Foundation/physics-commons/issues/293)
