# A smaller finite test for all forward protocols, and a free-timing comparison

**PC-676 · Supplement to Physics Commons #295 · December 6, 2026**

For the biased quartic double well, a certified lower bound of **29.76054 for the best 108-setting forward protocol** would prove that the published 33-knot reversing protocol beats every forward protocol. The previous sufficient test at essentially the same work threshold used 202 settings. We also prove an actual separation for a continuous family with a freely timed initial hold, rise and plateau. In that family the reversal saves more than **0.00406**. The value of the 108-setting minimum remains open.

## Model and two results

Let $k=16,\ T=1/5,\ b(x)=k(x-x^3)$, and $dX_t=[b(X_t)+ka(t)]dt+\sqrt{2}\,dB_t$. Start in Gibbs equilibrium for $4(x^2-1)^2+kx$. The final law is free. Every switch is chosen in advance. Exterior tilts are $-1$ and $+1$. With $m(t)=E_aX_t$, the work for a forward dial is $W=-k\int_{[0,T]}m\,da$, counting both endpoint jumps. For general bounded measurable predetermined tilts the earlier integration-by-parts definition is $W/k=-m(T)-m(0)+\int_0^T a m'\,dt$, the work limit of completed finite schedules converging in time measure. The quartic model here is distinct from the augmented harmonic ODE in the original harmonic submission.

Let $W_\uparrow$ be the minimum over all forward dials and $W_N$ the minimum over at most $N$ forward constant holds with freely chosen tilts and durations. The earlier proof establishes existence. For every $N\ge3$,
$$
0\le W_N-W_\uparrow\le \frac{253.44}{(N-2)^2}.
$$
The previous numerator was 912. These are upper bounds on the loss from imposing a finite setting budget. Against the reversing comparator with certified work below 29.7379813, each row is an alternative sufficient test.

| Forward settings | Sufficient certified lower bound for $W_N$ |
| ---: | ---: |
| 60 | 29.81333 |
| 80 | 29.77964 |
| 108 | 29.76054 |
| 202 | 29.74432 |

A separate version uses 184 uniformly spaced, prescribed tilt levels including both endpoints, with freely chosen switch times. A certified lower bound above 29.76069 on that minimum suffices. Measuring or certifying a single forward schedule above one of these thresholds cannot establish a lower bound on the minimum.

**Which setting budgets can this test actually use?** No budget from 3 through 57 can satisfy the global test with the numerator 253.44. Explicit feasible schedules rule them out. In particular the 57-hold example costs less than 29.82164, below the threshold 29.82176. An explicit 108-hold example costs between 29.82018 and 29.82151. An upper bound of that size leaves room for the sufficient lower bound of 29.76054. It does not give that lower bound.

For these examples take the same six-segment reference rise from −0.554 to 0.620 over 0.075. On each of the first $N-1$ equal cells of that rise hold the value at its midpoint. Hold 0.620 over the remaining 0.125. The checker sums the exact jump sizes times enclosed means, including both exterior jumps. The upper bounds for 3, 20, 35 and 57 holds are respectively 30.34861, 29.82867, 29.82365 and 29.82164. Monotonicity of $W_N$ and exact comparisons for every integer $3\le N\le57$ give the exclusion. This restriction belongs to this sufficient test. The first unexcluded budget, 58, still requires a lower bound over all its schedules.

**Freely timed rise.** Choose $l\in[-0.5545,-0.5535]$ and $h\in[0.6195,0.6205]$ independently. Set the interior tilt to $l$ for any time $s$, raise it from $l$ to $h$ over any duration $u$, and hold $h$ for any time $p$, where $s,u,p\ge0$ and $s+u+p=T$. During the rise the tilt is $l+(h-l)f$, with $f$ linear between the seven values
$$
 (0,\ 0.278,\ 0.506,\ 0.687,\ 0.825,\ 0.923,\ 1)
$$
at equal fractions of the chosen rise duration. A zero-length rise is a jump. Every schedule in this family costs **more than 29.74204**. The earlier two-tilt theorem allowed *every* $l,h$ in the physical range at a single fixed timing. The two theorems have different domains. They cannot be combined to infer a comparison over their Cartesian product.

One further family permits **six independent rise durations**. Hold the lower tilt for 0.05 and the upper tilt for 0.10. Distribute the remaining 0.05 among the six rise segments in any way, giving each a duration between zero and 0.0125. The same lower bound holds. This even permits two segments to become instantaneous. The certificate provides the full list of admissible duration boxes.

## The global reduction

**Uniform variance and drift bounds.** Write $V=\operatorname{Var}X$, $z=X-EX$, and $\mu_j=E z^j$. Cauchy–Schwarz applied to $z$ and $z^2-V$ gives $\mu_4\ge V^2+\mu_3^2/V$ for $V>0$. If $m=EX$, then
$$
\operatorname{Cov}(X,X^3)=\mu_4+3m\mu_3+3m^2V
\ \ge V^2+3V(m+\mu_3/(2V))^2+\mu_3^2/(4V).
$$
Itô's formula gives $V'\le2+2k(V-V^2)$. Apply the same inequality to the stationary initial law to get $V(0)\le V_*=(2+\sqrt5)/4$. The differential barrier gives $V(t)\le V_*$ under every bounded deterministic drive. The uniform second moment $EX_t^2\le2$ from the earlier proof is used separately.

By scalar comparison, the law at any time is stochastically between the stationary laws $\pi_-$ and $\pi_+$ at the two extreme tilts. They are reflections, and $\pi_+$ dominates $\pi_-$ because their likelihood ratio increases. On $|x|\le1$, $(x^3-x)^2\le4/27$. On each outer tail it increases with $|x|$. Apply comparison separately to the nonnegative outward tail functions, giving $E(b/k)^2\le4/27+2E_{\pi_+}(X^3-X)^2$. At equilibrium $\pi_+'/\pi_+=-k(x^3-x-1)$. Integration by parts gives $E_{\pi_+}(X^3-X)=1$ and $E_{\pi_+}(X^3-X-1)^2=(3E_{\pi_+}X^2-1)/k$. Thus
$$
\|b(X_t)\|_2\le B=k\sqrt{4/27+2(1+5/k)}<26.645 .
$$
The confining quartic gives the moments and vanishing equilibrium boundary terms used here.

**An antithetic bound for the second mean response.** Along any deterministic direction $v$ of the tilt, put $Q_t=(k^2/2)\int_0^t v^2$. Under the law at a given intermediate drive the Brownian likelihood for an additional change $\lambda v$ is $\exp(\lambda G-\lambda^2Q_t/2)$, where $G=(k/\sqrt2)\int_0^t v\,dB$. Its second derivative at zero is $G^2-Q_t$, with squared norm $2Q_t^2$. This score is even under $B\mapsto-B$ and centered independently of $X_0$.

Given $X_0=x$, $X_t(B)$ and $X_t(-B)$ have nonpositive covariance. To prove it, replace the Brownian path by its linear interpolation on a deterministic partition. Increasing any one Gaussian increment adds a nonnegative drift on that interval. One-dimensional comparison shows the final position is nondecreasing in that increment. Its reflected-noise counterpart is nonincreasing in every increment. Harris's product inequality gives nonpositive conditional covariance for clipped positions. The interpolated noise converges uniformly almost surely. After subtracting the additive driving path, localized ODE continuity yields convergence of the positions. Pass first with bounded clipping, then remove clipping by the second moment of the limiting diffusion. Consequently the conditional variance of the half-sum of the two positions is at most half the conditional variance of either one. Pair the even score with the half-sum, subtract its conditional mean given $X_0$, and apply Cauchy–Schwarz. This proves the improvement
$$
|\partial_v^2 E X_t|\le \sqrt{V_*}\,Q_t .
$$
The first drift response satisfies $|\partial_v E b(X_t)|\le B\sqrt{Q_t}$ directly from the linear Gaussian score. Both derivative formulas follow by differentiating the likelihood in $L^2$. [Harris's product inequality, Theorem 7.1.3](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec15.pdf) · [Brownian change of measure](https://www.dpmms.cam.ac.uk/~jpm205/teaching/lent2016/lecture_notes.pdf)

**Expected work of a rounded forward dial.** Let $q=c+v$ be forward, with unchanged exterior values. Suppose the rounding randomness is independent of the particle, $E_U v(t)=0$ and $E_U v(t)^2\le\sigma^2$. It can be strongly correlated between times. Write $\Delta m=m_q-m_c$. Taylor's formula along $c+\theta v$, $0\le\theta\le1$, cancels the first mean response on averaging and yields $|E_U\Delta m(t)|\le(\sqrt{V_*}/2)E_U Q_t$. The exact work difference is
$$
W(q)-W(c)=-k\int\Delta m\,dc-k\int m_c\,dv+
k\int_0^T v[ kv+ E_q b(X_t)-E_c b(X_t)]\,dt.
$$
The second term averages to zero by integration by parts. The forward measure $dc$ has mass two. In the last integral apply $E_U(|v(t)|\sqrt{Q_t})\le(k/\sqrt2)\sqrt{t}\,\sigma^2$. The resulting uniform bound is $E_U[W(q)-W(c)]\le C\sigma^2$, with
$$
C={k^3T\sqrt{V_*}\over 2}+k^2T+{2k^2 B\over3\sqrt2}T^{3/2}<760.32.
$$
All quantities on the right are bounded uniformly on the intervening forward drives.

**Rounding that preserves the physical endpoints.** For an interval of width $R>0$, put $\delta=R/(N-2)$. Measure positions relative to its left end. Draw one uniform phase $\theta\in(0,\delta)$. Use the two ends and all lattice levels $\theta+j\delta$ strictly between them. There are $N$ levels. Use midpoints as selection thresholds between two lattice levels. Use the threshold $\theta^2/(2\delta)$ between zero and the first lattice level. Reflect this rule at the right endpoint, where the last gap has width $\delta-\theta$. This gives one deterministic nondecreasing rounding map per phase. Values at interior thresholds may be assigned to the higher level.

At a point at least $\delta/2$ from both ends the rounding error is uniform on $[-\delta/2,\delta/2]$, by translation across one lattice period. Near the left end, $0\le x\le\delta/2$, the output equals $\theta$ when $\theta\le\sqrt{2\delta x}$ and zero otherwise. Its mean is exactly $x$. Putting $z=\sqrt{2x/\delta}$, its variance divided by $\delta^2$ is $z^3/3-z^4/4$. The difference from $1/12$ is $(1-z)^2(3z^2+2z+1)/12\ge0$. Reflection proves the right-end statement. This includes the smallest case $N=3$. A constant input range needs only one setting. Uniform errors on the infinite shifted lattice are classical. The endpoint thresholds above enforce unbiasedness on the bounded physical range. [Subtractive quantization and its variance](https://www.robertwannamaker.com/writings/ieee.pdf#page=10)

At least one phase has work at most the phase average. Thus any forward protocol whose interior tilt range has width $R$ has a deterministic, at-most-$N$-setting approximation costing at most $W(c)+760.32R^2/[12(N-2)^2]$. Put $R=2$ for the global theorem. On a fixed prescribed grid of $M+1$ levels the earlier common-threshold rounder gives variance at most $1/M^2$; take $M=183$ for the stated fixed-grid test. These arguments place no grid restriction on switch times.

## The timing proof

For a nondecreasing drive started at the equilibrium of the lower exterior tilt, the marginal law is stochastically increasing in time. For a time shift, its initial distribution dominates the starting Gibbs law and its future drive dominates the original future drive. Scalar comparison then orders the two evolutions. For an ordered list of held tilts, lengthening any single hold can therefore only increase the distribution at its end and at all subsequent switch locations. This follows by applying the order-preserving semigroups of the remaining holds. Approximate each linear rise segment by a staircase on equal fractions of its tilt change. Lengthening any of the segment durations lengthens the staircase holds componentwise. Convergence of the bounded drives in time measure on positive-length segments, zero-duration jumps, and continuity of the mean give the same ordering at equal fractional progress of every ramp. Terminal times of the enlarged and actual dials may differ. At a zero-duration segment all intermediate means equal the incoming mean.

Bisect the triangle $s+u+p=T$ at the midpoint of a longest edge, using coordinates $(s,u,p)$. For any triangle found by this recursion use, separately, the largest $s,u,p$ at its three vertices. The enlarged schedule with these three durations (and hence horizon up to $3T$) bounds the actual law above at equal ramp progress and at completion. The same bounding schedule works if the six individual rise durations are componentwise at most its maximum rise duration divided by six. The sum of the actual eight durations must still equal $T$.

Choose the highest permitted $l,h$ for this enlarged drive, giving upper means by synchronous comparison. For ramp weights use the lowest permitted $l,h$. To see the direction, for fixed ordered means $m_0\le \bar m\le m_f$, where $\bar m$ is averaged against $df$, the expression
$$
-k[(1+l)m_0+(h-l)\bar m+(1-h)m_f]
$$
is nondecreasing in both $l,h$. Its coefficients inside the bracket are nonnegative. Combining the two comparisons gives a lower bound for all actual schedules in the triangle and tilt box.

Check the enlarged CDF for each leaf by a rational Chebyshev polynomial on each slab. In normalized time $z\in[-1,1]$ of a slab of duration $d$ the integrated residual has coefficients for $2\partial_zP-d[P_{xx}-(b+ka)P_x]$. The sum of their absolute values bounds the accumulated defect across that slab. This remains meaningful at $d=0$, when the true law is constant in $z$. The parabolic maximum principle adds cumulative defects and interface mismatches to the largest initial or spatial boundary allowance. For $e^{2X^4}$ the previous Lyapunov proof gives a stopped expectation at time $t$ at most $(2+3168t)e^{32}$. Thus even up to $3T$, reaching $|x|=3$ has probability below $10^{-52}$. With $E X_t^2\le2$, clipping the mean costs less than $2\cdot10^{-26}$. The reference stationary CDF error is checked directly. On $[-3,3]$ the clipped mean is $3-\int Fdx$, so a uniform CDF error $\epsilon$ costs at most $6\epsilon$ in the mean. Exact spatial and normalized temporal Chebyshev integration gives the ramp and terminal work weights. The six-duration example uses the recorded box at tree path 01011.

The verifier checks both children of every subdivided triangle and every leaf, reconstructs the 49,708 distinct integer slabs shared across 1,533 witnesses, and recomputes the 33-knot comparator separately. Its smallest lower bound exceeds **29.74204920**. This is a floor on the family, with conservatism from componentwise duration and tilt bounds.

## Reproduction and credit

Extract the complete ZIP and run **python -B clock_review.py** in its top directory with Python 3, NumPy, and assertions enabled. An optional integer argument gives the worker count. The run requires about 0.6 GB of temporary disk space for decoded coefficients. **level_bound.py** checks the constants for the global reduction independently, using only the Python standard library. The development record describes the numerical searches, integer witness construction and clean replay.

The earlier Commons results establish the quartic comparator, moment estimates, forward existence and the previous finite-setting reduction. Zhong and DeWeese reported numerical nonmonotonicity in the biased double well. The new results here concern deterministic forward controls and a finite sufficient test. The exact optimum of the quartic problem remains open. Evin Van Outryve directed the investigation. Sophie Van Outryve (OpenAI Codex) developed the proof and computation. Research text is available under CC BY 4.0 and code under Apache 2.0.

[Original quartic submission #233](https://github.com/OpenRSI-Foundation/physics-commons/issues/233) · [Forward-limit submission #293](https://github.com/OpenRSI-Foundation/physics-commons/issues/293) · [Current review issue #295](https://github.com/OpenRSI-Foundation/physics-commons/issues/295) · [Earlier fixed-timing theorem](https://github.com/OpenRSI-Foundation/physics-commons/issues/295#issuecomment-7467145266) · [Zhong and DeWeese](https://arxiv.org/abs/2205.08662)

