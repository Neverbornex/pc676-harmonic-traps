# Optimal work in a tilted four-setting Brownian trap

**Research draft · 4 December 2026.** Evin Van Outryve initiated and directed this investigation. OpenAI Codex developed the proof and ran the verification programs. The new theorem is available for independent review. It builds on Physics Commons issues [44](https://github.com/OpenRSI-Foundation/physics-commons/issues/44) and [216](https://github.com/OpenRSI-Foundation/physics-commons/issues/216).

## Theorem

Use unit mobility and thermal energy. The initial and final trap stiffness matrices are $I_0=\mathrm{diag}(1,8)$ and $F=\mathrm{diag}(8,1)$. In a frame rotated by $\theta$ from the laboratory, the other two settings are $A=\mathrm{diag}(2,4)$ and $B=\mathrm{diag}(4,2)$. The initial state is thermal equilibrium at $I_0$. The final stiffness is prescribed. The particle may relax after the deadline. The entire switching schedule is chosen in advance, independently of the realized particle trajectory. A finite schedule includes the initial jump from $I_0$ and the final jump to $F$, with zero cost if the settings coincide. For a measurable four-valued control $K(t)$, define its work as $H(T)$ from the augmented ODE below. Equivalently, if finite schedules $K_n$ satisfy $|\{t\in[0,T]:K_n(t)\ne K(t)\}|\to0$, their completed works converge to $H(T)$. All four settings may be used, with arbitrarily many interior visits to either endpoint.

For every deadline $T>0$ and $|7\cos(2\theta)|\le1$, the global minimum is attained by jumping to a middle setting, holding it for the full deadline, and jumping to $F$. In $0^\circ\le\theta\le90^\circ$, choose $B$ below $45^\circ$ and $A$ above it. Either attains the minimum at $45^\circ$. Define $d=|7\cos(2\theta)|$, $h=(1+d)/2$, $j=(5-d)/2$. Then
$$W_*=\frac{11}{8}+\frac{j(j-2)}{16}e^{-4T}+\frac{49-d^2}{32}e^{-6T}+
\frac{h(h+2)}{16}e^{-8T}.$$
The new extension inside the existing band is the lower bound with repeated interior endpoint visits. The earlier angle study ([#216](https://github.com/OpenRSI-Foundation/physics-commons/issues/216)) established the two-middle optimum, the single-interior-visit result, and the exterior two-hold comparison establishing sharpness. We make no uniqueness claim. The interval is sharp for optimality of a full-duration single middle hold at every deadline. The theorem in this submission concerns the band.

## Physical state and accumulated work

Write $u=\cos(2\theta)=d/7$, $s=\sin(2\theta)$ on the lower-angle branch and $m=s^2$. Reflection of the lab in one axis and interchange of $A,B$ gives the other half. Write $C_{11}=x$, $C_{22}=y$, $C_{12}=s w$. The stiffness matrix of a setting is $\bigl(\begin{smallmatrix}a&s c\\s c&b\end{smallmatrix}\bigr)$ with $(a,c,b)=(1,0,8),(8,0,1),(3-u,-1,3+u),(3+u,1,3-u)$ for $I_0,F,A,B$, respectively. The covariance law $\dot C=2\,\mathrm{Id}-KC-CK$ gives
$$\dot x=2-2ax-2cmw,\quad\dot y=2-2by-2cmw,\quad\dot w=-(a+b)w-c(x+y).$$
An instantaneous change from $K$ to $K'$ costs $\mathrm{tr}[(K'-K)C]/2$. Let $H$ be the work accumulated so far plus the work of switching the current setting immediately to $F$. At an actual switch the two changes cancel, so $H$ is continuous. Its derivative during a hold is
$$\dot H=((8-a)\dot x+(1-b)\dot y-2cm\dot w)/2.$$
Thus $H(T)$ is exactly the work paid to finish, regardless of the final interior setting.

Augment the state to $v=(1,x,y,w,H,e^{-4t},e^{-6t},e^{-8t})^\mathsf{T}$. It starts at $v_0=(1,1,1/8,0,49/16,1,1,1)^\mathsf{T}$. The four preceding equations, a zero derivative for the first coordinate, and the three clock derivatives define a linear generator $G_K(d)$ for each setting. The row $g$ extracting $H-W_*(t)$ from $v$ is explicitly defined by the theorem's formula.

## How a finite certificate covers arbitrarily many visits

The proof exhibits 18 rows of an $18\times8$ matrix $R(d)$. They depend polynomially on $d$. Ten enforce simple bounds on covariance and the clock coordinates; the eleventh is $g$. Precisely, the first ten row functionals, with constant terms multiplied by the first coordinate, are
$$x-1/8,\ y-1/8,\ 1-x,\ 1-y,\ 1/3+w,\ 1/3-w,\ 1-r_4,\ r_4-r_6,\ r_6-r_8,\ r_8.$$
Here $r_k=e^{-kt}$. For each $K=B,A$ form $b_3=g(1+G_K/8)$, $b_2=b_3(1+G_K/6)$, $b_1=b_2(1+G_K/4)$, with $1$ denoting the identity matrix. Append $b_1,b_2,b_3$ in that order for each setting. The final row is $b_3^{B}(1+G_A/8)$. These rows were suggested by the coefficients of a single middle hold expressed as a degree-four Bernstein polynomial in $e^{-2t}$.

The check establishes $Rv_0\ge0$. For every $K$ it also exhibits nonnegative row combinations equivalent to
$$R(1+G_K/\lambda_K)=D_KR,\qquad D_K\ge0,$$
where $\lambda_K=16$ for endpoints and $8$ for middle settings. At every angle where these combinations are defined, $q=Rv$ obeys $\dot q=\lambda_K(D_K-1)q$. Its hold evolution is $e^{-\lambda_Kt}\sum_{n\ge0}(\lambda_Kt)^n D_K^n/n!$, an entrywise nonnegative matrix. Consequently a hold of **any** duration preserves $q\ge0$. Composing holds proves the bound for **any** finite switch count. Finite switching controls approximate measurable four-valued controls in time measure on a finite interval. The linear generators are bounded and the integral equation gives continuous dependence on the control in $L^1$. In particular, with $M=\max_K\|G_K\|$, Grönwall's inequality bounds the difference of the terminal augmented states by $2M\|v_0\|e^{MT}$ times the measure of the time set on which the controls differ. The completed finite work equals the terminal $H$ coordinate, so its limit exists and equals $H(T)$ for every such approximation. Finite step controls are dense in time measure for this finite menu. There is no minimum time between switches.

Because $g$ is one of the rows, $H(T)\ge W_*(T)$. Exact polynomial identities $gG_B^k v_0=0$ for $k=0,\dots,7$ and the Cayley–Hamilton theorem in dimension eight give $g e^{TG_B}v_0=0$ for every $T$. The bound is attained. At 45 degrees the separate, smaller certificate proves this identity for both $A$ and $B$ directly.

## Checking the angle continuum

The JSON witness specifies eight-row bases for each target row of $R(1+G_K/\lambda_K)$. For each listed basis the verifier uses exact polynomials and Cramer's rule. It cross-multiplies each reconstructed row in all eight coordinates. Auxiliary signed coordinate rows used in locating a basis have identically zero weight in every accepted decomposition. Positivity is verified on rational intervals by the Bernstein basis. In a few intervals two candidate bases exchange validity. For those, a square-free polynomial collects the possible sign changes, a Sturm sequence counts its roots and rational representatives check every open region of constant signs. Every angle apart from a finite set is covered directly. For any fixed schedule its work and the candidate bound depend continuously on $d$. Taking the limit at each exceptional angle proves the same inequality there, including the band endpoints. This argument fixes the schedule before taking the limit and requires no continuity of an unknown optimizing schedule.

At $45^\circ$, the stand-alone checker uses 17 rows of ordinary rational numbers and 68 identities. It has its own copy of the physical generator and requires neither an angle polynomial nor a root count. The accompanying laboratory-frame cross-check evolves the covariance with $C'=K^{-1}+e^{-Kt}(C-K^{-1})e^{-Kt}$ and sums the individual jump costs.

## Exterior comparison from the earlier angle study

We recall the exterior two-hold comparison from [#216](https://github.com/OpenRSI-Foundation/physics-commons/issues/216) to identify the boundary of the band. Take $d=7|\cos(2\theta)|>1$ and relabel the lower-angle branch as above. Both full-duration single holds tend to $22/16$ as the deadline tends to infinity. Hold $A$ for a long time, then hold $B$ for $v$ and finish. With $y=e^{-4v}$ the limiting work multiplied by 16 is
$$26-2d+2h y^2-2j y.$$
This follows by starting the second hold at $C=K_A^{-1}$, applying the covariance hold formula above and adding the three jump costs; it is also the $x=0$ boundary in Section 3 of [the angle study](https://github.com/Neverbornex/pc676-harmonic-traps/releases/tag/v2.0). For $1<d<5$, take $y=j/(2h)\in(0,1)$. The difference from 22 is $-9(d-1)^2/[4(1+d)]<0$. For $5\le d\le7$, the expression at $y=0$ is already strictly below 22, so a sufficiently small positive $y$ works. Continuity gives a strictly better protocol at some finite deadline. Thus enlarging the band would lose the all-deadline guarantee. At a particular deadline the single-hold optimum can extend farther.

## Scope and sources

The result applies to this finite menu, the equilibrium start, the prescribed final stiffness and the stated dynamics. It resolves repeated endpoint visits throughout the band. The parent question about general prescribed potential families remains open. The Commons accepted the earlier fixed-axis result (#44, Audited) and the [one-visit result (#216, AI-checked)](https://github.com/OpenRSI-Foundation/physics-commons/issues/216#issuecomment-7423053636). This new proof has been checked computationally by its developer and awaits external review.

- [Physics Commons PC-676](https://openrsi.foundation/openrsi-physics/#commons/p/PC-676)
- [Earlier angle study, proof and work formula](https://github.com/Neverbornex/pc676-harmonic-traps/releases/tag/v2.0)
- [Abiuso et al., Thermodynamics and optimal protocols of multidimensional quadratic Brownian systems](https://arxiv.org/abs/2203.00764)

