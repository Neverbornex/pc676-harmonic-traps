# A four-setting rotated trap where reversing the middle settings saves work

## What changes

The original example has four settings with principal stiffness pairs $(1,8)$, $(2,4)$, $(4,2)$ and $(8,1)$. Call the middle settings $A$ and $B$. Keep the endpoints fixed in the laboratory frame. Rotate each middle setting's entire potential by $60^\circ$ relative to its original orientation. The two middle settings still share a basis with each other. They do not share that basis with the endpoints. Take thermal energy and mobility equal to one and begin in equilibrium. This is an idealized calculation for predetermined controls with instantaneous switches and final relaxation allowed.

**Claim.** With deadline $\tau=2\log 2$, the schedule start, $B$, $A$, finish, with a hold of $\log 2$ at each middle setting, costs $9833/8192$. Every schedule in increasing dial order, including schedules that skip settings or wait at the endpoints, costs at least $699/512$. Thus this particular reversal beats the best possible forward schedule by at least $1351/8192$ units of thermal energy. The bound applies to all nonnegative forward hold times. We make no claim that the exhibited reversal is globally optimal among unrestricted schedules.

## Covariance calculation

Write $U(x)=x^\mathsf{T}Kx/2$. In the common principal-axis basis of the middle settings, $K_A=\operatorname{diag}(2,4)$ and $K_B=\operatorname{diag}(4,2)$. Write a symmetric matrix as $(M_{11},M_{12}/\sqrt 3,M_{22})$. Then the starting and final stiffnesses are $(25/4,7/4,11/4)$ and $(11/4,-7/4,25/4)$. The initial covariance is $K_0^{-1}=(11/32,-7/32,25/32)$ in the same notation.

A change $K\to L$ costs $\operatorname{tr}[(L-K)C]/2$ at covariance $C$. A hold of duration $t$ at $K$ maps $C$ to $K^{-1}+e^{-Kt}(C-K^{-1})e^{-Kt}$. This follows from the linear overdamped covariance equation $\dot C=2I-KC-CK$. At a diagonal setting the two diagonal deviations therefore decay by $e^{-2k_x t}$ and $e^{-2k_y t}$, and the off-diagonal covariance by $e^{-(k_x+k_y)t}$. The basis representation makes every jump cost rational whenever $e^{-t}$ is rational. With $e^{-t}=1/2$ for each hold this gives $66107/32768$ in forward order and $9833/8192$ in reverse.

## A lower bound over every forward timing

Allow $u,v\ge0$ at $A,B$ respectively. Waiting at the initial equilibrium before the first change or at the terminal setting after the last change adds zero work. Put $x=e^{-2u}$ and $y=e^{-2v}$. The covariance recurrence gives the forward work polynomial

$$256 W_F(x,y)=528-40x^2-136x^4-40y^4-136y^2
   +25x^2y^4+289x^4y^2+294x^3y^3.$$

One way to verify the coefficients is to propagate the initial covariance through $A$. Its new entries are $(1/2-5x^2/32,-7x^3/32,1/4+17x^4/32)$. Through $B$, multiply deviations from $(1/4,0,1/2)$ by $y^4,y^3,y^2$, respectively. Sum the three trace jump costs.

For $x,y\in[0,1]$, the 25 products of degree-four Bernstein basis functions are nonnegative and sum to one. Consequently the value of $W_F$ is at least its least coefficient in that basis. If $c_{ab}$ is the coefficient of $x^a y^b$ in $W_F$ as displayed above (including the factor $1/256$), the coefficient at $(i,j)$ is

$$b_{ij}=\sum_{a\le i,\;b\le j} c_{ab}
      \frac{\binom ia\binom jb}{\binom4a\binom4b}.$$

This identity follows from expanding $x^a=\sum_{i=a}^4{\binom ia}/{\binom4a}\,\binom4i x^i(1-x)^{4-i}$ and doing the same in $y$. The smallest of the 25 rational numbers is $b_{2,4}=699/512$, as tabulated in rotation_check.txt. The comparison uses a square containing every possible forward schedule at the common deadline, so the lower bound includes arbitrary endpoint waits.

## Reproduction and attribution

Run `python -B verify_rotation.py` with Python 3.10 or later. The script separately computes trace work, checks the polynomial at an identifying five-by-five grid, enumerates its Bernstein coefficients in rational arithmetic, and checks the strict inequality.

Abiuso et al. derive the multivariate quadratic Brownian framework and study rotating traps. Our comparison concerns two explicit orders on one discrete menu and certifies the inequality against all forward timings. Related work on rotation already exists. Priority of the precise ordering theorem and counterexample remains subject to review. [Abiuso et al., 2022](https://arxiv.org/pdf/2203.00764) · [Physics Commons PC-676](https://openrsi.foundation/openrsi-physics/#commons/p/PC-676)

