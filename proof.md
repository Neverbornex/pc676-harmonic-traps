# Minimum-work switching with one dial shared by several trap axes

**Physics Commons PC-676 · Candidate partial result · 2 December 2026**

## The model and the claim

Let $\theta=k_BT_{\rm bath}>0$ and let $\mu>0$ be the scalar mobility. A deterministic, open-loop dial selects one of $m+1$ quadratic potentials, in any temporal order,

$$U_i(x)=\tfrac12\sum_{a=1}^d k_{ai}x_a^2,\qquad i=0,\dots,m.$$

All stiffnesses are positive. The axes and trap center are fixed. For each axis $a$, its stiffness is monotone in the *same dial ordering*, with either direction allowed and ties permitted. Begin in equilibrium at setting 0. At the deadline $\tau$ prescribe setting $m$, with free relaxation thereafter. Jumps at the start, in the interior and at the end count as work. Only the endpoint *settings* are prescribed. The variances at the deadline are free.

**Ordering theorem.** Among protocols spending given total times at each setting, running all the settings in dial order minimizes the mean work of each axis simultaneously. Therefore there is a globally optimal schedule for **any** deadline that makes a single ordered pass. Some settings may receive zero time. Optimizing the common dwell times is a convex problem. If at least one axis changes strictly at every step, the intermediate dwell vector is unique when there is at least one intermediate setting. A two-setting menu has the direct-jump work at its optimum. With a one-setting menu the work is zero.

The admissible schedules include deterministic protocols with arbitrarily many finite switches and their limits in the work convention below. The result allows modes with distinct relaxation rates and a mixture of compression and expansion. The one-dimensional result in Physics Commons issue #32 already treats arbitrary compact scalar stiffness sets. The additional assertion here is the comparison at *each fixed occupation vector* and its consequence for a shared, finite, multiaxis menu.

## 1. Express work as an average over finite ordered lists

For one axis, suppress $a$. Its second moment $v=\mathbb E[X^2]$ obeys $\dot v=2\mu(\theta-kv)$, with $v(0)=\theta/k_0$. This follows by applying Itô's formula to $dX=-\mu kX\,dt+\sqrt{2\mu\theta}\,dB$. At a jump from stiffness $b$ to $c$, mean work is $(c-b)v/2$. During a hold at stiffness $b$ for time $h$,

$$v_{\rm after} = \frac{\theta}{b}+
      \left(v_{\rm before}-\frac{\theta}{b}\right)e^{-2\mu b h}.$$

Use the following auxiliary random calculation. Let a variable $V$ start at $\theta/k_0$. At each hold independently replace it by $\theta/b$ with probability $1-e^{-2\mu b h}$, otherwise retain it. Induction in the displayed recurrence gives $\mathbb E[V]=v$ at every jump. The jump work is linear in $v$, so expected work is obtained exactly by substituting $V$ and averaging. The auxiliary resets represent a scalar recurrence. No physical reset is performed.

For one realization, let $b_0=k_0,b_1,\ldots,b_\ell,b_{\ell+1}=k_m$ list the initial stiffness, the stiffnesses at all successful resets in chronological order, and the final stiffness. Between resets $V$ stays constant, so its work over successive dial changes telescopes. The total is $\frac{\theta}{2}\sum_{r=0}^{\ell}(b_{r+1}/b_r-1)$. Subtracting the fixed equilibrium free-energy difference $\frac{\theta}{2}\log(k_m/k_0)$ turns this into a sum of edge costs

$$D(b,c)=\frac{\theta}{2}\big[c/b-1-\log(c/b)\big]\ \ge 0. \tag{1}$$

Thus the physical mean excess work is the expectation of this path sum. The endpoint free-energy difference can have either sign.

## 2. Sort the successful resets

For $b,c,d$ in monotone order, direct subtraction gives

$$D(b,d)-D(b,c)-D(c,d)=\frac{\theta}{2}(c/b-1)(d/c-1)\ \ge 0. \tag{2}$$

Fix the set of dial settings sampled in a realization, and include both endpoints. Sort the distinct labels into their dial order. For any path through these labels, each forward edge costs at least the sum of the adjacent forward edges it spans, by repeated use of (2). Each backward edge costs at least zero by (1). Each gap between consecutive sorted labels must be crossed forward at least once because the path begins at the first label and ends at the last. The sorted path therefore has the least cost. Repeated stiffnesses and adjacent duplicate labels give zero-cost edges. The proof works in the same dial order when stiffness decreases.

At dial setting $i$, the probability of at least one successful reset across **all** its holds is $1-\exp(-2\mu k_i t_i)$, where $t_i$ is their total duration. These indicators are independent across labels, because they use disjoint sets of independent trials. A single hold of length $t_i$ in the sorted schedule therefore has exactly the same distribution of sampled label sets. Taking expectations proves the one-axis inequality at fixed occupations. It applies separately to every axis, with its own rates and distribution of sampled labels. All axes use the very same reordered physical schedule. Summation proves the theorem.

For completeness, measurable finite-menu controls can use the natural extension of inclusive work by integration by parts,
$$W_a=\tfrac12[k_{am}v_a(\tau)-k_{a0}v_a(0)-\int_0^\tau k_a(t)\dot v_a(t)\,dt].$$
This agrees with jump work for finite-switch protocols. Approximate each label's measurable time set in measure by finite unions of intervals, resolving overlaps in a fixed order. The stiffness functions converge in $L^1$ and the occupation times converge. The bounded positive menu bounds the variances by the extreme equilibrium values. The integral variance equation and Grönwall's inequality then give uniform convergence of variances and $L^1$ convergence of their derivatives. Those derivatives are uniformly bounded, so the displayed work converges too. The sorted schedules converge by continuity in dwell times. In particular, arbitrarily rapid switching gives the same lower bound.

## 3. The finite convex minimization

Write $\Delta_{ai}=k_{a,i+1}-k_{ai}$ and $r_{ai}=2\mu k_{ai}$. Let $t_i\ge0$ be the common hold time at interior level $i$. At equilibrium the contributions to an ordered staircase sum to

$$W_{\rm base}=\frac{\theta}{2}\sum_a\sum_{i=0}^{m-1}\frac{\Delta_{ai}}{k_{ai}}.$$

After holding at level $i$, the variance deviation from $\theta/k_{ai}$ equals the previous deviation plus the change in equilibrium variance, multiplied by $\exp(-r_{ai}t_i)$. Induction and multiplication by the work factor $\Delta_{ai}/2$ at the next jump give

$$W(t)=W_{\rm base}+\frac{\theta}{2}\sum_a\sum_{1\le j\le i\le m-1}
\Delta_{ai}\left(\frac1{k_{a,j-1}}-\frac1{k_{aj}}\right)
\exp\!\left[-\sum_{h=j}^i r_{ah}t_h\right]. \tag{3}$$

All coefficients are nonnegative for either direction of monotonicity. Each term is convex and nonincreasing in its dwell variables. Time at either endpoint of the ordered schedule has no effect on work. Putting all available time among interior settings is always optimal when at least one such setting exists. Minimize (3) on the closed simplex $\sum_{i=1}^{m-1}t_i=\tau$. A minimizer exists by continuity and compactness. If one axis is strictly monotone, each singleton term $i=j$ has a positive coefficient. Their Hessians already sum to a positive-definite diagonal matrix, proving strict convexity of (3). The uniqueness assertion concerns the dwell vector on this simplex.

The minimizer is characterized by equal partial derivatives on positive holds, with greater or equal derivatives on unused settings. For any feasible $t$, its first-order optimality gap is at most $\nabla W(t)\cdot t-\tau\min_i\partial_i W(t)$, by the supporting-hyperplane inequality. The reference solver uses this certificate in floating-point arithmetic. It is a numerical diagnostic. The analytic example below gives an exact optimum directly.

## 4. A four-setting trap that changes shape

The four allowed $(k_x,k_y)$ pairs are $(1,8),(2,4),(4,2),(8,1)$ in dimensionless units with $\theta=\mu=1$. Every setting has the same equilibrium free energy because the determinant is 8. The two intermediate hold times are $u$ and $v$ with $u+v=\tau$. Equation (3) gives

$$\begin{aligned}
W={}&\tfrac34+\tfrac12 e^{-4u}+\tfrac12 e^{-8v}+e^{-4u-8v}\\
 &+\tfrac18 e^{-8u}+\tfrac18 e^{-4v}+\tfrac1{16}e^{-8u-4v}.
\end{aligned}$$

A single jump costs $49/16$. For $q=(\sqrt{14}-2)/5$, choose $\tau=-\log(q)/2$. At $u=v=\tau/2$, the derivative along $v=\tau-u$ is $-3q/2+3q^2+15q^3/4=0$ because $5q^2+4q-2=0$. Strict convexity makes this the unique optimal allocation.

$$W_{\min}=\tfrac34+\tfrac58(q+q^2)+\tfrac{17}{16}q^3
=1.088447717146\ldots$$

Here $\tau=0.527300365717\ldots$ and each intermediate hold lasts $0.263650182858\ldots$. Relative to the direct jump this saves $64.45885005\ldots\%$ in mean work. For other deadlines, minimize the displayed one-variable function. At $u=0$, the derivative is $-3+8e^{-8\tau}+\frac14e^{-4\tau}$. At $u=\tau$, it is $\frac92+2e^{-4\tau}-\frac54 e^{-8\tau}>0$. Thus for $0<\tau\le-\frac14\log[(\sqrt{1537}-1)/64]=0.128981844215\ldots$, spend the whole duration at $(4,2)$. Above that threshold both intermediate settings receive positive time.

The axes genuinely compete for time in this example. At the equal-hold optimum the derivative of the horizontal contribution along the simplex is $-2q+4q^2+4q^3$ and the vertical contribution is its negative. Neither is zero. The optimum balances their opposing marginal work changes.

## Scope and verification

This is a special case of PC-676. It covers a finite ordered menu of fixed-axis quadratic traps, one common dial, deterministic control, constant mobility and initial thermal equilibrium. Rotating axes, nonmonotone mode stiffnesses and arbitrary anharmonic potentials remain outside the argument. Whether this specific theorem has an earlier equivalent in the literature requires independent review. See README.md for sources and verification.txt for results. The local calculations are independent implementations of the worked example and objective, and have no official checker status.

