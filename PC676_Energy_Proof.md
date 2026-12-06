# A local separation between reversing and late-forward protocols

**PC-676, quartic double well, December 6, 2026. Supplement to issue #295.**

At duration $T=1/5$, the known 33-knot reversing schedule beats every schedule in an explicit neighborhood that moves only forward from time $3/40$ onward. The comparison allows any earlier motion and requires no dial readings. The same calculations give a lower bound on how far a competitive schedule must turn back. A separate comparison resolves the seven-reading test left open in the preceding supplement.

## Model and statements

The tilt $a\in[-1,1]$ is deterministic and chosen in advance. The potential is $4(x^2-1)^2-16a x$, and $dX=[16(X-X^3)+16a]dt+\sqrt2\,dB$. Start in Gibbs equilibrium at tilt $-1$, finish at exterior tilt $+1$, and leave the final distribution free. With $m=E_aX$, work includes both endpoint jumps. For a bounded measurable control define $W(a)/16=-m(T)-m(0)+\int_0^T a(t)m'(t)\,dt$. For bounded variation this equals $-\int_{[0,T]}m\,da$ in units of $W/16$. For bounded measurable controls this is the work limit of completed finite step schedules whose controls converge in time measure, by the bounded-control moment and coupling estimates in the prior proof. The plateau result is unchanged by modification on a time-null set. For point readings and excursions take the right-continuous interior representative of a dial with one-sided limits. The excursion also has an essential-supremum formulation for measurable controls.

The forward reference $c$ is linearly interpolated at $t=j/80$, $j=0,\ldots,16$. Its first six values in thousandths are $-554,-227,40,252,415,530$. All eleven remaining values are $620$. Put $u=3/40=0.075$,
$$
r(a)^2=T^{-1}\int_0^T(a-c)^2\,dt,\qquad
d(a)=\sup_{u\le s\le t<T}\{a(s)-a(t)\}.
$$
Use one-sided interior limits at the endpoints. For measurable controls use the essential supremum over ordered time pairs. The physical jumps are included in work. The final jump to $+1$ cannot increase the backward excursion.

**Theorem 1.** Each row gives a strict work lower bound for every drive satisfying the indicated radius and nondecreasing on $[u,T)$. The final column applies to every drive in the same radius whose work is at most that of the given 33-knot reversing dial. No tilt values are prescribed.

| Maximum RMS distance $r$ | Late-forward work exceeds | Required late backward excursion exceeds |
| ---: | ---: | ---: |
| 0.040000 | 29.77203 | 0.02654 |
| 0.046373 | 29.75749 | 0.01521 |
| 0.050000 | 29.74821 | 0.00798 |
| 0.052000 | 29.74278 | 0.00374 |
| 0.053500 | 29.73854 | 0.00044 |
| 0.053680 | 29.73803 | 0.000038 |

The reversing dial is linear between the values in **reverse33.json**, divided by 10000 at $t=j/160$. Its work is between **29.7379237 and 29.7379813**. Exact linear-segment integration gives $r^2=860147/400000000$, or $0.04637205<r<0.04637206$. It therefore belongs to the balls in rows two through six. In the second row the unrestricted infimum is lower than the late-forward infimum by **more than 0.01950**. Both classes have the same radius. The first row gives a necessary condition for matching the comparator and does not assert that it can be attained there.

**Theorem 2.** Every globally nondecreasing tilt that meets the following seven readings to within $0.005$ has work greater than **29.74541**. Its disadvantage relative to the 33-knot curve is greater than **0.00743**. No individual readings are imposed after $25/320$. This theorem has no RMS restriction.

| Index $j$ in $t=j/320$ | 1 | 5 | 9 | 13 | 17 | 21 | 25 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tilt | -0.473 | -0.161 | 0.093 | 0.293 | 0.444 | 0.552 | 0.621 |

## A work estimate from one reference law

The prior proof, included as **Prior_Early_Reading_Proof.md**, proves the following inequality for the saved reference polynomial, with $v=a-c$ and a certified $L_c>29.81817$:
$$
 W(a)\ge L_c+16\int_0^T(16v^2+vG_a)\,dt .
$$
It also supplies a fixed bounded observable $h(t,x)$ and a certified slab error $\epsilon$ such that $|G_a-E_ah(t,X_t)|\le\epsilon$ for every drive. The observable is the bilinear interpolation of the stored grid, held constant in space outside $[-2,2]$. The slab error includes polynomial sampling, interpolation, tails, and the stopping correction. It is incurred once for the actual drive.

Write $E_t=\int_0^t v^2\,ds$. Under the reference law the likelihood ratio for the change of drift is the Brownian exponential with deterministic integrand $16v/\sqrt2$. It has mean one and second moment $\exp(128E_t)$. Both diffusions share their initial law. By centering $h$ and applying Cauchy–Schwarz,
$$
  |E_a h-E_c h|\le\sigma_c(t)\sqrt{\exp(128E_t)-1},
  \qquad \sigma_c(t)^2=\mathrm{Var}_c(h(t,X_t)).
$$
Bounded tilt on a finite horizon ensures the change of measure is valid. See [J. Miller, Stochastic Calculus, Cameron–Martin theorem](https://www.dpmms.cam.ac.uk/~jpm205/teaching/lent2016/lecture_notes.pdf).

On any prefix ending at $p$, choose a deterministic piecewise constant $\eta$. Enclose $A\ge\int_0^p(|E_ch-\eta|+\epsilon)^2\,dt$ and $S\ge\int_0^p\sigma_c^2\,dt$. For $E=E_p\le R$, use an upper bound $\rho(R)^2\ge(\exp(128R)-1)/R$, interpreted continuously at zero. The same bound holds at all smaller energies. Because $\int_0^p v^2 E_t\,dt=E^2/2$, two Cauchy–Schwarz bounds give
$$
 \int_0^p(16v^2+vG_a-v\eta)\,dt
 \ge [16-\rho(R)\sqrt{S/2}]E-\sqrt{AE}.
$$
The verifier partitions possible $E$ at increments of $10^{-5}$. On an interval with upper endpoint $R$, put $x=128R$ and choose $\rho(R)^2=128[1+x/(2(1-x/3))]$. This follows by a geometric majorant for the exponential series when $0\le x<3$. It rounds square roots upward and minimizes the resulting quadratic in $\sqrt E$ over the interval, checking its vertex when applicable.

## Checking the reference distribution and moments

The reference CDF solves $F_t=F_{xx}-[16(x-x^3)+16c(t)]F_x$. **linear_cdf.py** checks the saved rational Chebyshev polynomial on each of 64 time slabs in $[-3,3]$. It differentiates the polynomial, multiplies by the exact affine-in-time tilt, and bounds the residual by the sum of absolute coefficients. The parabolic maximum principle bounds the CDF error by the initial or boundary error plus cumulative interface and integrated residual errors, as in the earlier proof. An independent two-variable polynomial test checks this operator at nine rational points, including nonzero mixed time-space terms.

**paired_stats.py** encloses the CDF across each cell by the bilinear interpolant of its rounded nodal samples plus a uniform error. To the nodal and PDE error it adds $(M_{xx}\Delta x^2+M_{tt}\Delta t^2)/8$ in normalized coordinates, with derivative bounds from the sums of absolute coefficients of the differentiated polynomial. Successive one-dimensional interpolation and contractivity of linear interpolation give this remainder. For clipped piecewise linear $h$, summation by parts gives its expectation as the right endpoint value minus the sum of its spatial increments times the average CDF on each cell. A bilinear CDF has spatial average equal to its two endpoint values averaged. The resulting pairing with $h$ is quadratic in fractional time within each cell. Its three Bernstein coefficients enclose the whole range. The CDF error is multiplied by the maximum spatial total variation of the two neighboring observable rows. For the variance subtract a constant per slab, square and round upward at nodes, then interpolate. Jensen's inequality bounds the squared centered observable by that interpolant. Its expected value bounds the variance. Reference expectations and all error bounds refer to the continuum diffusion.

## Late monotonicity and a quantitative backward excursion

Set $\eta=0$ up to $u$. On the plateau take the midpoints $g_i$ of the enclosed mean-gradient intervals and fit the sequence $-g_i/32$ by least squares to a nondecreasing sequence $z_i$ on equal time cells. Put $\eta_i=32(z_i+g_i/32)$. The verifier checks that all prefix sums of $\eta_i$ are nonpositive and the total is zero. Across a partial cell its primitive is linear and stays nonpositive. Integration by parts against a nondecreasing drive therefore gives $\int_u^T(a-c)\eta\,dt\ge0$, since $c$ is constant there. For an arbitrary drive use its running maximum $q$ over the plateau and $0\le q-a\le d$. The resulting bound is $\int v\eta\,dt\ge-d\int\eta_+\,dt$. For measurable drives use an essential running maximum, with the same inequalities almost everywhere.

The verified whole-horizon enclosures are $A<0.0012911$, $S<8.09965$, and $0<16\int\eta_+\,dt<1.28266$. **local_replay.py** uses the underlying exact rational values and $R=T r^2$. Subtracting the comparator's certified upper work and dividing by the drawdown coefficient proves the last column.

## Seven readings

For a globally forward drive the measured ranges bound all intermediate tilts from above and below. Apply the energy estimate on $[0,13/320]$ with $\eta=0$, using the simpler CDF bounds in **energy_bound.py**. On each subcell the maximum squared distance from $c(t)$ to the two allowed tilt endpoints is a convex function of the affine reference. Its endpoint trapezoid therefore bounds the integral from above. For the remainder of the run apply the previous ordered CDF and fine-bin minimization to the suffix, retaining all the earlier history in its distribution bounds. Minimize the two integrals separately and add $L_c$ just once.

The exhaustive branch partition is identical to the nine-reading proof in **Prior_Drawdown_Proof.md**: nine tilt ranges at unmeasured time $40/320$, with two of them further divided into four ranges at $33/320$. The replay checks all 15 leaves and takes the smallest floor. The limiting branch has tilt between 0.683 and 0.700 at $40/320$. The partition imposes no extra observations.

## Reproduction and scope

Extract **PC676_Energy_Review.zip** and run `python -B energy_review.py` from its top directory with Python 3 and NumPy, assertions enabled. The program checks the SHA-256 manifest, the reference and comparator work certificates, the moment enclosures, and all fifteen seven-reading branches. Decimal values in the theorems are rounded conservatively and asserted using rational comparisons.

The results apply to the specified quartic at $T=1/5$. A forward schedule that lies outside the radius can still compete if it misses at least one of the seven bands. The unrestricted globally optimal schedule remains unknown. Earlier work established the comparator and global lower bound, and identified reversal numerically. This supplement proves the neighborhood and seven-reading comparisons. Evin Van Outryve directed the investigation. Sophie Van Outryve (OpenAI Codex) developed the argument and computation. Research text follows CC BY 4.0 and code follows Apache 2.0.

[Current issue #295](https://github.com/OpenRSI-Foundation/physics-commons/issues/295) · [Earlier comparator and work identity](https://github.com/OpenRSI-Foundation/physics-commons/issues/293#issuecomment-7465974549) · [Original quartic result #233](https://github.com/OpenRSI-Foundation/physics-commons/issues/233)

