# Free starting and plateau tilts in the quartic double well

**PC-676 · Supplement to issue #295 · December 6, 2026**

In the quartic double well with duration $T=1/5$, a fixed 33-knot reversing schedule costs less than **29.7379813**. We prove a strict work floor of **29.79076** for a family of forward schedules in which the starting tilt and plateau tilt are both completely free. A second calculation covers a continuous family of faster and slower initial rises, including other schedules in a neighborhood of every rise. Two forward candidates found by a search outside the preceding certificate are covered.

## The two comparisons

Use the dynamics $dX=[16(X-X^3)+16a]dt+\sqrt2\,dB$, the Gibbs initial distribution at tilt $-1$, and exterior final tilt $+1$. The final distribution is free. Every schedule is chosen in advance and takes values in $[-1,1]$. For a bounded-variation dial the mean work is $W=-16\int_{[0,T]}E_aX_t\,da$, including the jumps at both physical endpoints. For a bounded measurable dial use $W/16=-m(T)-m(0)+\int_0^T a\,m' dt$ with $m(t)=E_aX_t$. The previous bounded-control moment and coupling argument identifies this with the work limit of completed finite schedules converging in time measure.

**Free endpoint tilts.** Let $f$ be linear between the knots $t=j/80$ for $j=0,\ldots,16$. Its first six values in thousandths are $0,278,506,687,825,923$, followed by eleven copies of $1000$. Choose *any* $-1\le l\le h\le1$ and set $a(t)=l+(h-l)f(t)$. This includes a constant dial, any size of initial or terminal jump, and any permitted height of the plateau beginning at $0.075$. For this entire two-parameter family,
$$
29.79076 \;<\; \min_{l\le h} W(a) \;<\; 29.82806 .
$$
The lower bound gives a saving greater than **0.05278** for the known reversal. The upper bound comes from the feasible choice $l=-0.55,\ h=0.62$. The continuity estimate below also gives $W>29.739$ for **any** bounded deterministic drive whose root-mean-square (RMS) distance from *any* member of this family is at most $0.00012$. That drive may reverse at any time.

**Changing the early rise.** Take the earlier reference $c$ with first six knots $(-554,-227,40,252,415,530)/1000$ and eleven copies of $0.620$. Let $b$ have first six knots $(70,95,95,80,55,25)/1000$ and eleven zeros. All times and interpolations are as above. The controls $c+\lambda b$ are admissible and nondecreasing precisely for $-223/35\le\lambda\le18/5$. For **every** such $\lambda$, every bounded drive within RMS distance **0.0173** of $c+\lambda b$ costs more than the reversal if it is nondecreasing from time $0.075$ onward. Its earlier motion is arbitrary. The most delayed admissible center is more than 0.276 RMS units from $c$, while the most advanced is more than 0.156 away. The previous single-reference result ended at radius 0.05368. Distance throughout means $\|a-u\|_{\rm RMS}=(T^{-1}\int_0^T(a-u)^2\,dt)^{1/2}$.

## Work certificates at the interpolation nodes

For $(l,h)$ in the full square $[-1,1]^2$, allow a decreasing ramp when $l>h$ for the interpolation only. The real drift remains bounded in tilt everywhere on this square. Put $Y_f=\int X_t\,df(t)$. The path observable for the work is
$$
Z_{lh}=-16[(1+l)X_0+(h-l)Y_f+(1-h)X_T].
$$
The formula accounts for the jump from $-1$ to $l$, the ramp, and the jump from $h$ to $+1$. The known uniform second moment $E X_t^2\le2$ follows also from the differential barrier $dE X^2/dt\le32(E X^2-(E X^2)^2+\sqrt{E X^2})+2$ and initial equilibrium. Thus $\|Z_{lh}\|_2\le96\sqrt2$ on the square and each of its two pathwise parameter derivatives has norm at most $32\sqrt2$.

The exact certificate at each pair of parameters uses a rational Chebyshev polynomial for the position CDF on each of 64 time intervals and $x\in[-3,3]$. Its residual in $F_t=F_{xx}-16(x-x^3+a)F_x$, including the exact affine slope of the drive on each slab, is bounded by the sum of the absolute residual coefficients. The maximum principle adds the Gibbs initial error, interface jumps, spatial boundary allowance and integrated residual as in the preceding proof. At any time the clipped mean is $3-\int_{-3}^3F(t,x)dx$. The clipping error is at most $2\cdot10^{-26}$ from the uniform second moment and previous whole-line exit estimate $10^{-52}$. The mean error from a uniform CDF error $\delta$ is at most $6\delta$. On linear ramp segments one needs the time average of the mean. Integrate the polynomials exactly using the spatial integral $6/(1-j^2)$ and normalized time average $1/(1-i^2)$ for even modes, zero for odd modes. Multiply each error by the absolute size of the corresponding tilt change. An independent polynomial test checks the generalized residual against the previous operator. The 231 interpolation nodes and the two additional direct checks are encoded losslessly in the reviewer archive.

For any forward drive which stays at or below zero up to the terminal jump, the mean at every time is bounded above by the terminal mean $m_z(T)$ under constant zero interior tilt. This follows by synchronous comparison and stochastic increase of the zero-drive law starting at the equilibrium of the smaller tilt. To see the latter, first compare the starting law with its evolution under zero and then apply the order-preserving zero-drive semigroup. The positive Stieltjes measure $da$ has mass two, giving $W\ge-32m_z(T)=2W(0)+32m(0)>29.94$. This covers all $h\le0$ in the two-parameter family.

## Why the finite interpolation bounds the full continuum

Vary one tilt parameter by $s$ at a time, with change of drive $s\,d(t)$, where $d=1-f$ for the initial tilt and $d=f$ for the plateau. Set $Q=128\int_0^T d^2 dt$. Under the original law the path likelihood is $L_s=\exp(sG-s^2Q/2)$ with $G$ a centered Gaussian of variance $Q$. Since $E L_s L_t=\exp(Qst)$, taking derivatives at zero gives $\|L_0^{(n)}\|_2=\sqrt{n!Q^n}$. Gaussian exponential moments justify these derivatives in $L^2$. The path observable is affine in the changed parameter. Differentiating its expected work and using Cauchy–Schwarz gives, everywhere on the square,
$$
|\partial^n W|\le96\sqrt2\sqrt{n!Q^n}+32n\sqrt2\sqrt{(n-1)!Q^{n-1}} .
$$
This uses a real change of drift and the same initial law. The identity is also the Gaussian Hermite generating-function identity. [Cameron–Martin theorem](https://www.dpmms.cam.ac.uk/~jpm205/teaching/lent2016/lecture_notes.pdf#page=27) · [Hermite generating functions](https://dlmf.nist.gov/18.12)

Use 11 rational nodes across $-1\le l\le1$ and seven nodes in each of three equal subintervals of $0\le h\le1$. The exact rational node lists are given in **surface_points.py**. For $n$ nodes the one-variable interpolation error is bounded by $\sup|W^{(n)}|$ times the maximum absolute nodal product divided by $n!$. The verifier bounds this product in Bernstein form, including the endpoints. For the tensor product, first bound the error in $h$, then apply the $h$ interpolation operator to the error in $l$. Its norm is at most the maximum sum of absolute Lagrange basis values, also bounded in Bernstein form. The respective one-variable errors are less than 0.004975 and 0.002722, and the $h$ operator norm is less than 2.199. The exact combined allowance is less than **0.010959**.

Convert the interval-valued nodal work data to Bernstein coefficient intervals on 24 subdivisions in $l$ and 12 per $h$ strip. Each basis change uses rational arithmetic and rounds outward. The interpolated polynomial takes values between its smallest and largest coefficients on each box. Keep every box intersecting $l\le h$. The smallest polynomial lower bound is **29.801721**. After the interpolation allowance the continuous lower bound exceeds **29.7907626**.

To allow perturbations of any admissible family member $a_0$, compare to a general deterministic $a$ at RMS distance $r$. Integration by parts under the actual law bounds the contribution of the change in the path observable by $16T(\sqrt{2080}+16)r$ in expectation, since $|m'_a|\le\sqrt{2080}+16$ by the earlier sixth-moment bound. For the fixed $Z_{a_0}$, the likelihood estimate and forward variation two give the additional bound $32\sqrt2\sqrt{\exp(128Tr^2)-1}$. These formulas hold by step approximation for bounded measurable $a$. Their sum, evaluated at $r=0.00012$ and subtracted from the full-family floor, gives the claimed wider class.

## How the early-rise neighborhoods fit together

For each center in the table, the program rechecks its own adjoint work polynomial, CDF residual and mean and variance enclosures. The plateau likelihood argument is in the included **PC676_Energy_Proof.md**. Concretely, with $v=a-c_\lambda$, $E_t=\int_0^t v^2$, the prior work inequality is
$$
 W(a)\ge L_\lambda+16\int_0^T(16v^2+vG_a)\,dt.
$$
For the reference observable, the mean response to the drive change is bounded by its reference standard deviation times $\sqrt{e^{128E_t}-1}$. The signed multiplier on the plateau has nonpositive primitive and zero integral, so its pairing with a late nondecreasing drive is nonnegative. The code computes the error integrals for this center and minimizes the resulting energy inequality over $0\le E_T\le T r^2$. In particular each radius in the table certifies work strictly above 29.7379813.

| Center $\lambda$ | −6 | −4 | −3 | −2 | −1 | 0 | 1 | 2 | 3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Certified RMS radius used | .087 | .063 | .052 | .042 | .036 | .053 | .038 | .044 | .055 |

The squared RMS norm of $b$ is exactly $601/320000$. Two centers separated by $\Delta\lambda$ are therefore $|\Delta\lambda|\sqrt{601/320000}$ apart. Subtract 0.0173 from each certified radius. The remaining intervals on the parameter line overlap consecutively and cover both extreme admissible values. The triangle inequality now covers every schedule within 0.0173 of any center on the line. Checking the coordinate inequalities on the knots gives the stated admissible parameter interval.

## Reproduction and scope

A 12-start search constrained to stay outside the old radius found two distinct rounded schedules, one rising earlier, the other later. Their RMS distances from the old reference are respectively 0.0539920 and 0.0540031. Direct backward-equation work certificates give **29.85443 to 29.85449** for the earlier rise and **29.84925 to 29.84932** for the later rise. Each costs more than the reversal by over **0.11127**. These are certified intervals for two explicit schedules. The search did not establish the lowest cost outside the old radius.

Extract the exact review ZIP and run **python -B shape_review.py** with Python 3 and NumPy, with assertions enabled. The program checks the manifest, decodes every coefficient array, checks all 233 CDFs and reconstructs the continuous bound. It also checks the work of the reversing comparator, the local certificates along the early-rise family, and exact RMS distances for the two forward schedules from the outside search. The fitted polynomials serve as witnesses. Their residuals, endpoint errors and all final inequalities are checked against the continuum diffusion.

The proof allows every starting and plateau tilt for the specified normalized rise. Freely changing all intermediate times and tilts is a larger optimization problem. Neither this minimum nor the universal forward minimum identifies the exact unrestricted optimum. Zhong and DeWeese previously found nonmonotonicity numerically in the biased double well. The earlier work established the 33-knot comparator, the universal work floor, and the original neighborhood theorem. Evin Van Outryve directed the investigation. Sophie Van Outryve (OpenAI Codex) developed the argument and computation. Text follows CC BY 4.0 and code follows Apache 2.0.

[Earlier neighborhood and 33-knot comparator](https://github.com/OpenRSI-Foundation/physics-commons/issues/295#issuecomment-7466789408) · [Original quartic proof](https://github.com/OpenRSI-Foundation/physics-commons/issues/233) · [Zhong and DeWeese](https://arxiv.org/abs/2205.08662)

