# How far the 108-setting forward test is resolved

**Biased quartic double well · PC-676 · December 6, 2026**

For the best forward schedule with at most 108 freely chosen constant tilts and durations, we obtain
\[
             28.70732<W_{108}<29.82083 .
\]
The lower bound applies to every predetermined nondecreasing tilt, including continuously moving dials. The upper bound comes from one explicit schedule with 108 distinct levels and 107 internal switches. The sufficient threshold \(29.76054\) still lies inside this interval. A known reversing schedule costs less than \(29.7379813\).

There is a strict comparison for schedules whose interior tilt stays at or below **0.427**. Every such forward schedule costs more than **29.76603**, even when its final exterior jump goes directly to \(+1\). The review also gives deadlines at which competitive schedules must have passed specified tilts. Finally, an exact three-schedule test rules out global convexity of forward work in the tilt function.

## Model

Write \(T=1/5\) and \(b(x)=16(x-x^3)\). The diffusion solves \(dX_t=[b(X_t)+16a(t)]dt+\sqrt2\,dB_t\) on the real line. It starts in Gibbs equilibrium for \(4(x^2-1)^2+16x\). Its terminal law is free. The exterior tilts are \(-1,+1\). Every switch is chosen in advance. Work for bounded-variation tilts is \(W=-16\int_{[0,T]}\mathbb E X_t\,da(t)\), including both exterior jumps. For a bounded measurable predetermined tilt one can use \(W/16=-m(T)-m(0)+\int_0^Ta m'\,dt\), where \(m=\mathbb E X\). The earlier moment and coupling proof identifies this with the work limit of completed finite schedules converging in time measure. Point readings use the monotone right-continuous interior representative. An interior cap excludes the final exterior tilt from the cap.

The previous sufficient test follows from \(0\le W_{108}-W_\uparrow\le253.44/106^2\). Here \(W_\uparrow\) is the unrestricted forward minimum. The sufficient test is a statement about the minimum over schedules. There are continuously many choices of levels and durations.

## A lower bound that retains tilt order

We use the transport map and contact estimates of submission #233. Write \(Q,w,g,G\) for its initial potential, time-dependent transport velocity, terminal potential and normalized tilted terminal equilibrium. Its endpoint dual is \(D_0=\mathbb E_{\pi_-}Q-\log\mathbb E_{\pi_+}e^g>27.86795\). With current velocity \(v=b+16a-\partial_x\log p_t\), set \(r=\mathbb E[(v-w)^2]\). The exact work identity at every split is
\[
 W=D_0+B(t)+H(t),\qquad B(t)=\int_0^t r(s)ds,\qquad
 H(t)=\int_t^T r(s)ds+D_{\rm KL}(p_T\|G).
\]
The archive includes the assumptions, derivations, rational data and validators for the inherited terms.

Put \(A=b-w,\ k=\mathbb E A\). The rate equals the sum of \((k+16a)^2\) and \(\operatorname{Var}(A-\partial_x\log p_t)\). For the second term we use an inherited spline \(f\), shift \(c\) and multiplier \(\gamma\). Integration by parts and completing a square give the expectation lower test
\[
 F(k,y)=(A_R-k)(2f+\gamma)+2f'-(f-c)^2,
\]
with a subtraction of \(|\gamma|10^{-5}\) for clipping \(A_R\). For a prefix or suffix budget at most \(q\), the corresponding initial transport or terminal transport–entropy contact test bounds its expectation below by a computed support minus \(\lambda q\). Applying the same supports to the two signs of the clipped force encloses \(k\). The constants are rebuilt at both ends of each force interval. For a fixed law the true observable is affine in \(k\), so the chord between those two lower bounds is valid at every intervening value. The bounds on the physical drift and the transport velocity give \(|k|<115\). In particular the earlier moment bound gives \(\|b\|_2<26.645\) and the map verifier checks \(|w|\le16\).

Suppose the tilt stays between \(\alpha\) and \(\beta\) on a slab. On a subinterval \(l\le k\le h\), its squared-mean contribution is at least \(\max(0,l+16\alpha,-16\beta-h)^2\). We add this to the larger of zero and the chord lower bound for the variance, then minimize over the whole enclosed range of the common force. Four subdivisions per intersected force interval keep the two terms coupled. Directed integer rounding weakens each lower bound. A second implementation minimizes the underlying piecewise-quadratic function over rational breakpoints and checks the direction of rounding.

For a time slab of length \(1/2500\), let \(x\) be a lower bound for the starting budget in the sweep direction. If the ending budget reaches a trial level \(q\), it is already at least \(q\). Otherwise the conditional lower rate \(r_q\) holds throughout, giving the final lower bound \(\min(q,x+r_q/2500)\). Each numerical trial is valid independently, and their maximum remains valid. The starting and fallback budgets from #233 are recomputed.

Partition the entire tilt interval into 1,024 bins. For a forward path on a slab the starting and ending bins satisfy \(i\le j\). Every interior tilt then belongs to the interval from the lower edge of \(i\) to the upper edge of \(j\). The recursion minimizes over all compatible predecessor bins. For efficiency some adjacent predecessors are grouped. A group uses its smallest starting budget and its widest possible tilt interval. The verifier checks exhaustive coverage of the indices at every destination. In the suffix sweep the direction of the recurrence reverses. Jumps at time-grid points and tilt-bin boundaries are covered by the same monotonicity argument. Physical switch times, durations and tilt levels remain free.

At \(t=0.1328\), minimize the sum of the two disjoint budget bounds over a **common** tilt bin. This gives \(B(t)+H(t)\ge550092504/655360000\). Addition to the strict dual floor yields \(W>28.70732454833984375\) for every forward schedule.

## A cap and deadlines from the distribution of the particle

If a forward tilt has value at most \(z\) at \(s=n/320<T\), then the whole past tilt is at most \(z\). The process driven by \(z\) up to \(s\) and \(+1\) thereafter dominates the actual process in stochastic order by the scalar comparison theorem. For a cap on the full interior, use the constant \(z\) comparator. Polynomial residual bounds for the cumulative distribution functions rigorously enclose the comparator at all required grid points.

Divide the unit rank interval into 2,048 pieces. In each piece let \(x_-\) bound the initial quantile below, and \(U_s\) bound the comparator quantile above. For an upper quantile use the higher end of the rank interval and the lower certified CDF. Every actual terminal quantile \(y\) in that piece belongs to \([x_-,U_T]\), since every physical drive also stochastically dominates stationary \(\pi_-\). An unresolved tail rank is assigned zero in the contact calculation.

For the partition containing every \(s=2j/320\), the kinetic action dominates the sum of squared Wasserstein displacements divided by the intervening times. In one dimension the same uniform rank provides all those couplings. At each rank, Cauchy–Schwarz lets us group the subintervals at any chosen \(s\). Given initial and terminal quantiles \(x,y\), forcing the intermediate quantile below \(U_s\) adds at least
\[
 \frac{T}{s(T-s)}
 \left[(1-s/T)x+(s/T)y-U_s\right]_+^2
\]
to the linear-interpolation cost \((y-x)^2/T\). Because all the time points belong to the same partition, the largest such penalty can be taken separately for every rank before integration.

The endpoint contact is \(K_T(x,y)=(y-x)^2/T+g(y)-Q(x)\). On the side \(y<m(x)\) of the transport map \(m\), it increases with \(x\) and decreases with \(y\). It is nonnegative everywhere. Thus for a terminal trial cell \([y_l,y_h]\) use the one-sided endpoint contact at \((x_-,y_h)\), and compute the bridge penalties with \(x_-,y_l\). Minimize their sum over a cover of the possible terminal quantiles. Summing over rank pieces gives a lower bound on \(B(T)\). For the full cap 0.427 this exceeds \(0.80525961\).

For terminal relative entropy use \(D_{\rm KL}(p_T\|G)\ge E_{p_T}h-\log E_Ge^h\). Take a nonincreasing step function \(h\) on the spatial grid. Stochastic order bounds its expectation below by that for the comparator. The latter uses only lower CDF values times nonnegative downward step sizes. The terminal Gibbs quadrature bounds the exponential expectation above by using the largest test value in each cell and a uniform tail allowance. A pooled likelihood-ratio fit proposes test heights. The verifier rounds them, checks monotonicity and evaluates the inequality with directed rational bounds. At cap 0.427 this contributes more than \(1.09282088\). These two quantities are disjoint terms in the exact work identity at \(T\).

Each row below is an independent exclusion. If the stated tilt has not been passed by the indicated time, the floor in the last column applies to every forward continuation. Both the exterior endpoint jumps count. Times use the model horizon of 0.2.

| Time | Tilt at that time at most | Certified work exceeds |
| ---: | ---: | ---: |
| 0.13750 | 0.200 | 29.81852 |
| 0.15000 | 0.275 | 29.81754 |
| 0.16250 | 0.325 | 29.83598 |
| 0.17500 | 0.365 | 29.82070 |
| 0.18750 | 0.400 | 29.76606 |
| 0.19375 | 0.410 | 29.79344 |
| Entire interior | 0.427 | 29.76603 |

There are early exclusions in the other direction. Let \(\tau(y)\) be the first crossing of tilt \(y\), using the completed dial including the endpoint jumps. The work is \(-16\int_{-1}^1m_a(\tau(y))\,dy\). A reading \(a(s)\ge z\) gives \(\tau(y)\le s\) for \(y\le z\). In any tilt interval \((l,r]\) containing \(y\), the actual drive up to the crossing is dominated by constant \(r\). The expected position for constant \(r\) increases in time, by scalar comparison and the Markov property starting from \(\pi_-\). Thus the mean at the crossing is at most \(m_r(s)\) for these levels and \(m_r(T)\) for the others. Integrate these upper bounds over sixteen equal tilt intervals, splitting the integral at \(z\). The verifier obtains an upper mean by left-endpoint integration of the lower CDF on \([-2,2]\) and a positive tail allowance of \(10^{-8}\). Indeed the upper equilibrium density on \(2+u\) is bounded by \(e^{-4-80u}/10^6\). Its integral against \(u\) is less than that allowance.

| Time | Tilt at least | Certified work exceeds |
| ---: | ---: | ---: |
| Initial interior value | 0.675 | 29.77875 |
| 0.02500 | 0.875 | 30.17263 |
| 0.05625 | 1.000 | 30.06190 |

## An exact competitor and a convexity check

Three finite-volume searches allowed every level and every internal switching time to move. The searches projected onto the two ordered coordinate sets. A centered finite-difference check independently tested the adjoint gradient. The best candidate was refined on 256 spatial cells. Its rounded levels and switching times are explicit rational numbers in **free108_schedule.json**. The verifier checks every duration is positive, each tilt increases strictly, and the durations sum to \(1/5\). A separate continuum CDF certificate evaluates every jump including the exterior jumps. The resulting work belongs to \((29.82050898,29.82082771)\).

As a check on a possible global convexity argument, consider the three single-hold dials with interior values \(-1/2,0,+1/2\). Each runs for the full duration with the prescribed exterior tilts. Their work intervals are respectively \((38.53332,38.53485)\), \((35.95108,35.95254)\), and \((31.97429,31.97528)\). Exact interval arithmetic gives
\[
 W(0)-[W(-1/2)+W(1/2)]/2>0.69602 .
\]
Thus even this one-dimensional forward family violates convexity. This example leaves open the curvature on a small neighborhood of the best forward candidates.

The terminal jump gives a quantitative reason to keep track of the earlier drive. The explicit schedule holds 0.6205491 from time 0.07702346 to the end. The continuum CDF check puts its terminal mean between 0.07260019 and 0.07262874. Holding even 0.620 from the beginning gives terminal mean above 0.31927978. Scalar comparison gives at least that mean for a drive held at 0.6205491 throughout. Substituting that last comparator into just the actual final jump would underestimate its work by more than **1.49747**, since the multiplier is \(16(1-0.6205491)\). This calculation concerns one explicit schedule. It identifies a loss of precision from forgetting its early history.

## Reproduction and credit

Extract the reviewer ZIP and run **python -B review108.py** from its top directory with Python 3 and NumPy, with assertions enabled. The run rebuilds the earlier transport inputs, the new force supports and the exhaustive ordered-bin calculation. It checks the explicit 108-setting witness, the cap and reading exclusions, and the three separate constant drives.

Evin Van Outryve directed the investigation. Sophie Van Outryve (OpenAI Codex) developed the proofs and computations. Text is CC BY 4.0 and code is Apache 2.0. The independent numerical observation of nonmonotonicity in this model by Zhong and DeWeese is credited in the earlier submissions. The 108-setting comparison here concerns the quartic double well.

[Original transport work and model](https://github.com/OpenRSI-Foundation/physics-commons/issues/233) · [Forward regularity and finite approximations](https://github.com/OpenRSI-Foundation/physics-commons/issues/293) · [Sufficient 108-setting test](https://github.com/Neverbornex/pc676-harmonic-traps/blob/2deca1eeaded08929b5f4ba53f23574ac4affb68/PC676_Timing_and_Settings.md) · [Review issue](https://github.com/OpenRSI-Foundation/physics-commons/issues/295)

