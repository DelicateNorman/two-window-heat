# 1 \quad One high peak or two? The cost of two distant heat windows

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)

*New question and partial results for review, 26 December 2026.*

A planar heat equation with multiplicative forcing starts from one. Two Gaussian averages at time one must each reach $e^H$. A single early burst can feed both through diffusion. If the windows are far enough apart, two separate bursts can cost less. We ask for the transition at **constant order**, after the terms of orders $H$ and $\log H$ have been matched.

This is a deterministic variational problem motivated by the tree theory of Le Doussal [1]. No identification of that theory with a stochastic large-deviation principle is assumed or proved.

## Main results for review

In the normalization of §2 let $A_1(H)$ be the cost for one window, and $A_2(H,a)$ that for the two centers $\pm 2a e_1$. We obtain
$$
 \begin{aligned}
 A_1(H)&=H+O(1),\\
 A_2(H,a)&=\min\{2H,\ H+a^2+\beta\log H\}
           +O(\log\log H),\qquad H/2\le a^2\le 2H .
 \end{aligned}
$$
The coefficient $\beta$ is a trapped two-dimensional variational energy plus $1/2$, with $0.85355<\beta<0.87784$. For **fixed** centers the joint cost is only $H+O_a(1)$. Thus spatial separation must be compared with the growing height. These are simultaneous exceedances of two averages, not two prescribed point heights or a constraint of low height between them.

## Proposed crossover

For $a^2=H-\beta\log H+\lambda$ with $\lambda$ fixed, is there a real constant $\Lambda$, independent of $\lambda$, such that
$$
 A_2(H,a)-2A_1(H)\ \longrightarrow\ \min(0,\lambda+\Lambda)
$$
for every $\lambda$? The estimates here leave an unbounded error at that precision.

As a separate consequence of a path comparison, §§18–19 give a matching lower bound for the negative-tail conjecture [1, (2.104)] for compactly supported final weights, including the constant $4\pi/3$ in the unnormalized cost. This is not part of the question.

\newpage

# 2 \quad Precise experiment and conventions

Write $x=(x_1,x_2)\in\mathbb R^2$, $e_1=(1,0)$, and $k_t(x)=(2\pi t)^{-1}\exp(-|x|^2/(2t))$. For a bounded measurable real control $r$ square integrable over $[0,1]\times\mathbb R^2$, use the mild solution of
$$
 u_t=\tfrac12\Delta u+ru,\qquad u(0,x)=1 .
$$
Let
$$
 Z_y(r)=\int k_1(x-y)u(1,x)\,dx,\quad
 c=\inf_{0\ne f\in H^1(\mathbb R^2)}
 \frac{\|f\|_2^2\|\nabla f\|_2^2}{\|f\|_4^4},\quad
 A(r)=\frac{1}{2c}\int_0^1\!\!\int r^2.
$$
Define
$$
 A_1(H)=\inf_{Z_0\ge e^H} A(r),\qquad
 A_2(H,a)=\inf_{Z_{2a e_1},Z_{-2a e_1}\ge e^H} A(r),\qquad a\ge0.
$$
The bound on the control is not uniform in $H$ or over competitors. The infima do not require minimizers. We take $H$ positive and large. In either problem one can replace $r$ by its positive part by comparison. For one window, threshold and equality cost agree by continuous scaling of a bounded nonnegative control. Taking the maximum of two translated nonnegative controls gives the exact comparison
$$
 A_1(H)\le A_2(H,a)\le 2A_1(H).
$$

Use the constants
$$
 E=\inf_{\|g\|_2=1}
 \left\{\frac12\int|\nabla g|^2+\frac18\int |x|^2g^2
 -\frac c4\int g^4\right\},\qquad \beta=\frac12+E ,
$$
with real $H^1$ functions of finite second moment. All unmarked spatial integrals use Lebesgue measure on the plane. All logarithms are natural.

The proof uses $C$ for finite constants that may change from line to line. Constants in the stated joint estimate are independent of the control, $H$ and $a$ in the given range. We do not use $C$ for the proposed shift $\Lambda$.

\newpage

# 3 \quad Two sharp energy comparisons

The sharp planar Gagliardo–Nirenberg inequality [2,3] is
$\|f\|_4^4\le c^{-1}\|f\|_2^2\|\nabla f\|_2^2$. In [3, (1.5)–(1.6)] the positive radial ground state $Q$ solves $-\Delta Q+Q=Q^3$, with $\|Q\|_2^2=2c$. The change to $R(x)=Q(\sqrt2 x)$ gives
$$
 -\tfrac12\Delta R+R=R^3,\qquad
 \|R\|_2^2=c,\qquad \|\nabla R\|_2^2=\|R\|_4^4=2c .
$$
The last two identities follow by testing the equation against $R$ and by stationarity under spatial dilation. In particular $c$ is the mass $c_{\rm gd}$ in [1]. Put $f_0=R/\sqrt c$.

For any spatial potential $V\in L^2$, define
$$
 b_V=\frac{\|V\|_2^2}{2c},\qquad
 B_V(f)=\tfrac12\|\nabla f\|_2^2+b_V\|f\|_2^2-\int V f^2 .
$$
Then $B_V(f)\ge0$ by Cauchy–Schwarz and the sharp inequality. More precisely
$$
 B_V(f)\ge\tfrac12(\|\nabla f\|_2-\sqrt{2b_V}\|f\|_2)^2.
 \tag{3.1}
$$
The second comparison, for $s>0$ and any center $y$, is
$$
 \int V f^2-\tfrac12\int|\nabla f|^2
 -\int\frac{|x-y|^2}{8s^2} f^2
 \le (2b_V-E/s)\|f\|_2^2.
 \tag{3.2}
$$
Normalize the function to mass one, complete the square against the doubled cost $2b_V$, and rescale space by $\sqrt s$. The optimal potential at a fixed normalized profile is $(c/2)f^2$.

There is a positive radial minimizer $g$ for $E$: twice its functional is [3, (1.1)] with trapping potential $|x|^2/4$ and coupling $c<2c$, so Theorem 1 applies, with symmetric decreasing rearrangement for radiality. Both $g$ and $f_0$ are smooth, bounded and decay at least exponentially (elliptic regularity and comparison in their equations). In particular their squared densities have finite entropy and second moments.

\newpage

# 4 \quad Bounds on the new coefficient

For a normalized $g$ put $K=\int|\nabla g|^2$ and $M=\int|x|^2g^2$. Then $KM\ge1$ by integrating $\mathrm{div}(x)g^2$ by parts and using Cauchy–Schwarz. The sharp inequality gives
$$
 E\ge\inf(K/4+M/8)\ge 1/(2\sqrt2).
$$
A normalized Gaussian of density $e^{-|x|^2}/\pi$ gives $c\le2\pi$. For a lower bound we use Beckner's sharp Hausdorff–Young inequality [4]. In the unitary two-dimensional Fourier convention,
$$
 \|f\|_4\le (2\pi)^{-1/2}\frac{(4/3)^{3/4}}{4^{1/4}}\|\widehat f\|_{4/3}.
$$
Hölder gives $\|\widehat f\|_{4/3}^4\le(\ell\|f\|_2^2+\|\nabla f\|_2^2)^2\pi/\ell$ since $\int(\ell+|k|^2)^{-2}dk=\pi/\ell$. Optimize at $\ell=\|\nabla f\|_2^2/\|f\|_2^2$ to obtain $c\ge27\pi/16$.

## Gaussian times a polynomial

Set $P(x)=1+0.03(1-2x+x^2/2)$, $n=\int_0^\infty P^2e^{-x}dx$, and use
$g(y)=P(|y|^2)e^{-|y|^2/2}/\sqrt{\pi n}$. Direct radial integration yields
$$
 K=M=\frac{10045}{10009},\qquad
 Q_4=\pi\int g^4=\frac{3302534891}{6411525184}.
$$
In detail $K=4\int_0^\infty x(P'-P/2)^2e^{-x}dx/n$, $M=\int_0^\infty xP^2e^{-x}dx/n$ and $Q_4=\int_0^\infty P^4e^{-2x}dx/n^2$. Optimizing over dilations now gives
$$
 0.85355<\beta\le\frac12+\frac12\sqrt{M(K-27Q_4/32)}<0.87784.
$$
These rational comparisons are checked in **trial.py**. Numerical integration of the radial function and its derivative in **quadrature.py** is a separate check. No decimal value of the Townes mass is needed.

\newpage

# 5 \quad A moving density gives a lower bound on growth

Write $h=\log u$. Consider a probability density transported by dilation and translation:
$$
 m(t,x)=\sigma(t)^{-2} f^2((x-y(t))/\sigma(t)),\qquad
 v(t,x)=y'(t)+(\sigma'/\sigma)(x-y).
$$
Here $f=f_0$ or $g$, and the parameters are piecewise smooth with $\sigma>0$. Put $J(t)=\int m h$, $M_f=\int |x|^2 f^2$ and $K_f=\int |\nabla f|^2$. Since $m_t+\mathrm{div}(mv)=0$,
$$
 \begin{aligned}
 J'&=\int mr+\tfrac12\int m|\nabla h|^2
 +\int m(v-\tfrac12\nabla\log m)\cdot\nabla h\\
 &\ge\int mr-\tfrac12|y'|^2-\tfrac12 M_f(\sigma')^2
 -\frac{K_f}{2\sigma^2}-\frac{\sigma'}{\sigma}.
 \end{aligned}
 \tag{5.1}
$$
Complete the square, use radial centering, and note $\int v\cdot\nabla m=-2\sigma'/\sigma$. The sign of the last term matters. For a positive final weight $F$, Jensen gives
$$
 \log\int Fu\ \ge\ J+\int m\log F-\int m\log m.
 \tag{5.2}
$$
These formulas can be applied on each time piece of the constructed controls below. At fixed parameters those controls are bounded with bounded spatial derivatives, $u\ge1$, and spatial cutoff errors vanish by the decay of the profiles. No bound uniform in the shrinking scale is assumed in deriving the identities.

## An adjustable burst on a time interval of length $s$

For $0\le t\le s$ take $y=0$, $f=f_0$, $\sigma=\sqrt s(\delta+|t/s-1/2|)$ and $r=c m$, with $0<\delta\le1$. Then
$$
 A_{\rm burst}=\int_0^s\sigma^{-2}dt
 =2\left(\delta^{-1}-(\delta+1/2)^{-1}\right).
$$
This realizes any sufficiently large cost. The potential term in (5.1) is $2/\sigma^2$, the kinetic term $1/\sigma^2$, the integrated log-scale derivative is zero and $\int(\sigma')^2=1$. Thus $J(s)\ge A_{\rm burst}-M_{f_0}/2$. The endpoint density has second moment $O(s)$ and entropy $\int m\log m=-\log s+O(1)$ uniformly in $\delta$.

\newpage

# 6 \quad Single and joint upper estimates

With $s=1$ and any fixed finite set of Gaussian centers, §5 gives simultaneous log amplitudes at least $A_{\rm burst}-O(1)$, with a constant depending on the centers. This proves $A_1\le H+O(1)$ and the analogous fixed-center upper bound. Translation and pointwise maximum give $A_2\le2H+O(1)$ for arbitrary separations.

For $H/2\le a^2\le 2H$, take $s=1/H$ and use the burst on $[0,s]$. Leave $[s,2s]$ free. On $[2s,1]$ use
$$
 m_\pm(t,x)=t^{-1}g^2((x\mp at e_1)/\sqrt t),\qquad
 r=\tfrac c2(m_++m_-).
$$
If $Q_g=\int g^4$ the cost on this last interval is
$$
 A_{\rm sep}=\frac{c Q_g}{4}\log(1/(2s))+O(1).
 \tag{6.1}
$$
Indeed $\int m_+m_-\le Ct^{-1}e^{-\epsilon a\sqrt t}$ by exponential decay, so its time integral is uniformly bounded since $a\sqrt s\ge1/\sqrt2$.

## Transfer across the free interval

For either sign, Jensen with the final burst density $m(s,\cdot)$ gives
$$
 \log u(2s,x)\ge J(s)+\int m(s,y)\log k_s(x-y)\,dy
                      -\int m(s,y)\log m(s,y)\,dy .
$$
The $-\log s$ from the kernel cancels the entropy term. Under $m_\pm(2s,\cdot)$, the second moment of $x$ is $O(s+a^2s^2)=O(s)$, so the integrated right side is at least $A_{\rm burst}-O(1)$.

Now apply (5.1) with $\sigma=\sqrt t$, center $\pm at e_1$. Write $L=\log(1/(2s))$. Relative to $A_{\rm burst}$, this adds at least
$$
 -a^2(1-2s)/2+
 (cQ_g/2-M_g/8-K_g/2-1/2)L-O(1).
$$
The other branch's contribution to $\int mr$ is nonnegative. In (5.2) the Gaussian window at $\pm2ae_1$ costs an additional $a^2/2+O(1)$ and the final entropy is bounded.

\newpage

# 7 \quad What the two outgoing branches save

Using (6.1), both final log amplitudes are at least
$$
 A_{\rm burst}+A_{\rm sep}-a^2
 -\left(\tfrac12+\tfrac12K_g+\tfrac18 M_g-\tfrac c4 Q_g\right)
 \log H-O(1).
$$
The coefficient is precisely $\beta$. Choose the adjustable first cost so the total is $H+a^2+\beta\log H+C$ with sufficiently large fixed $C$. This is possible for large $H$, since the second cost is only logarithmic and independent of the chosen first cost. Together with the separate construction,
$$
 A_2(H,a)\le\min(2H,H+a^2+\beta\log H)+O(1).
$$
The use of a doubled cost in (3.2) is dual to the coefficient $c/2$ in each outgoing potential. Leaving the branches completely unforced would miss a logarithmic gain.

## Lower-bound strategy

The lower bound must apply to general controls, not just concentrated profiles. We will use the following steps.

1. A vertical line splits the entire squared-control cost in half. Growth on one side alone costs at most half the budget in log amplitude. The rest of the signal must pass through a narrow strip next to the line.
2. An exponential tilt puts the cost of propagation to a remote window into a scalar factor. This forces the median line near the origin and makes late passage negligible.
3. A second cost median, transverse to the first, restricts the useful initial volume. Localizing the forward heat flow yields a factor $H^{-1/2}$ up to logarithms.
4. In the backward evolution a moving Gaussian weight and (3.2) yield a factor $H^{-E}$ up to logarithms. The two backward estimates can each spend twice the cost of their own side after a common early cutoff.
5. A relative gradient inequality avoids losing a power of $H$ when joining the two evolutions at the intervening strip. Multiplying the bounds for opposite windows removes the displacement of the median line.

All estimates below are for bounded nonnegative $r$. We explicitly track which constants may be polynomial in $H$ and where only powers of $\log H$ are permitted.

\newpage

# 8 \quad Weighted energy toolkit

Extend $r$ by zero to $T=3/2$. At time $T$ use $k_{1/2}(x-y)$ instead of $k_1(x-y)$ at time one. This is exactly the same observable by Gaussian convolution. Put $A_V(s,t)=\int_s^t b_{V(\tau)}d\tau$ and abbreviate $A=A_r(0,T)$. Use $U_V(t,s)$ for the heat propagator from $s$ to $t$.

If a real spatial weight $\psi$ is Lipschitz with constant $K$, and $f$ is a forward solution with potential $V$, set
$$
 F(t)= e^{\psi-A_V(s,t)-K^2(t-s)/2} f(t).
$$
Integration by parts gives
$$
 \tfrac12\frac d{dt}\|F\|_2^2
 =-B_{V(t)}(F)-\tfrac12\int(K^2-|\nabla\psi|^2)F^2.
 \tag{8.1}
$$
For backward solutions the same statement holds in reverse time, normalizing by the remaining budget. Consequently, with $M=\|e^\psi f(s)\|_2$ and interval $I=[s,t_1]$,
$$
 \sup_I\|F\|_2\le M,\quad
 \int_I B_{V(t)}(F)\,dt\le M^2/2,\quad
 \int_I\|\nabla F\|_2^2\,dt\le C(1+A_V(I)) M^2.
$$
The last follows by (3.1). Also $\|F\|_{L^4(I\times\mathbb R^2)}\le C(1+A_V(I))^{1/4}M$ by the sharp interpolation inequality. A constant drift adds at most its speed times the corresponding directional Lipschitz constant to the normalization rate; a transverse weight incurs no such addition.

For flat data take $\psi=-|x-y|$. Pairing at time one with the Gaussian times $e^{-\psi}$ yields $Z_y\le C e^A$ independently of $y$. This proves the single-window lower bound. The same bound applies to any smaller control and data between zero and one.

These energy arguments extend to Lipschitz weights and bounded measurable potentials by smooth approximation and spatial cutoff. More explicitly, in conjugated variables the weak energy identity tests the equation with the weighted solution itself; the cross terms combine into $|\nabla\psi|^2$. One can start with data truncated to balls and pass to the limit in the weighted norm by contraction on differences. Linear exponential weights are allowed by Gaussian propagation at each fixed bounded potential. The constants above use only the budget, not the potential supremum.

\newpage

# 9 \quad A strip identity

It suffices to consider admissible $r$ with
$$
 A\le 2H-C_0,\qquad A\le H+a^2+\beta\log H,
$$
where $C_0$ is a large fixed constant. Otherwise the desired lower estimate holds already. Choose $b$ such that each open half-plane bounded by $x_1=b$ costs $A/2$. Such a median exists by absolute continuity and need not be unique.

For a sign $\sigma\in\{+1,-1\}$ put
$$
 r_\sigma=r\,{\bf1}_{\{\sigma(x_1-b)>0\}},\quad
 A_\sigma(s,t)=A_{r_\sigma}(s,t),\qquad
 \chi=\chi_0(a\sigma(x_1-b)),
$$
where $0\le\chi_0\le1$ is smooth, zero on $(-\infty,0]$ and one on $[1,\infty)$. The derivative strip $J$ is $0<\sigma(x_1-b)<1/a$. Let $w$ solve the backward equation with potential $r_\sigma$ and terminal value $k_{1/2}(x-2\sigma a e_1)$. For $Z_\sigma=Z_{2\sigma a e_1}$,
$$
 \begin{aligned}
 Z_\sigma={}&\int\chi w(0)+\int(1-\chi)u(T)w(T)\\
 &+\tfrac12\int_0^T\int \partial_1\chi\,
       \left(u\partial_1 w-w\partial_1 u\right).
 \end{aligned}
 \tag{9.1}
$$
Differentiate $\int\chi uw$; the potential terms cancel because $r=r_\sigma$ on the support of $\chi$ up to a null set. All integrations may first be done on bounded sets with cutoffs, then passed to the limit by the Gaussian decay of the backward flow. Section 8 controls the first term by $C e^{A/2}$.

## The terminal error

For $\sigma b\le0$ the second term is $o(e^H)$, uniformly. Indeed apply §8 with $\psi=-|x_1-b|-|x_2|$ to $u$ and use Cauchy–Schwarz. On the indicated side the complementary weighted terminal Gaussian has norm at most $C\exp[-(2a-\sigma b-1/a)^2]$, by integration in the outward distance from the strip. Here $2a$ grows and the linear weight is absorbed by the slope of the Gaussian exponent. Since $4a^2\ge2H$, the assertion follows. It remains true for both signs if $|ab|=O(\log H)$.

\newpage

# 10 \quad Tilt and first localization in time

Introduce the tilted backward field
$$
 v(t,x)=e^{a^2(1+t/2)-\sigma a x_1}w(t,x).
$$
Direct differentiation gives
$$
 -v_t=\tfrac12\Delta v+\sigma a\partial_1 v+r_\sigma v,\qquad
 v(T,x)=k_{1/2}(x-\sigma a T e_1).
$$
The terminal identity is why the observation variance matters. For
$\xi=|x_1-b|+|x_2|$ use the normalized fields
$$
 U=e^{-\xi-A_r(0,t)-t}u,\qquad
 V=e^{|x_2|-A_\sigma(t,T)-(T-t)/2}v .
$$
Their spatial $L^2$ norms are bounded uniformly, and their spacetime gradient norms are $O(\sqrt{1+H})$ by §8. We used only the transverse weight on $v$.

On $J$ the product of the undone weights in (9.1) is bounded by
$$
 C\exp\left(A-a^2+\sigma ab-a^2t/2\right),
$$
since $A_r(0,t)+A_\sigma(t,T)\le A$. Differentiation in $x_1$ costs at most $C(1+a)$ in addition to derivatives of the normalized fields. Cauchy–Schwarz in space and time shows that the absolute contribution of the strip on $t\ge s$ is at most
$$
 C(1+H)^2\exp\left(A-a^2+\sigma ab-a^2s/2\right).
 \tag{10.1}
$$
The same bound holds with the derivative term integrated by parts once more in $x_1$ as in §11.

## Pin down the median

Take $\sigma b=-|b|$. At $s=0$, admissibility and §9 force the strip contribution to be at least $e^H/2$ for sufficiently large $C_0,H$. Thus
$$
 |ab|\le A-H-a^2+O(\log H).
 \tag{10.2}
$$
By the second budget restriction in §9, $|ab|=O(\log H)$. Set $l=\log H$ and $s_0=l^2/H$. For both signs (10.1) on $t\ge s_0$ is now $o(e^H)$. Thus only early passages matter, throughout the stated range.

\newpage

# 11 \quad Removing distant transverse contributions

For the chosen sign, let $d=d_\sigma$ be a horizontal median of the **opposite vertical half's** cost $A_{-\sigma}(0,T)$, so each part of that half costs $A/4$. This choice can depend on which window is being estimated. Let $D=l^2/\sqrt H$ and $I=[0,s_0]$. Keep the part $u_0$ propagated from initial data ${\bf1}_{|x_2-d|\le2D}$ and restrict its contribution to $|x_2-d|\le D$. We show that this is sufficient in the strip term of (9.1), with error $o(e^H)$.

On any transverse subset one may first integrate by parts in $x_1$, replacing the spatial integral with its factor $1/2$ by
$$
 \int u\left((\partial_1\chi)\partial_1 w+
                  \tfrac12(\partial_1^2\chi)w\right).
 \tag{11.1}
$$
This avoids derivatives of discarded forward fields. The estimates below use $\xi$ from §10; the constants in them do not depend on $b,d$.

## Separated initial data

For $t\in I$ the $L^2$ norm on $|x_2-d|\le D$ of $e^{-\xi}(u-u_0)$ is bounded by
$$
 C \exp(A_r(0,t)-c_1 l^2)
 \tag{11.2}
$$
for a numerical $c_1>0$. Split the omitted initial data into the two outer half-planes. For each initial half-plane $F$ put $\theta=D/(2s_0)$ and use §8 with
$$
 \psi=-\xi+\theta\min(D,\mathrm{dist}(x,F)).
$$
Its initial norm is bounded; on the observation strip the extra weight is $\theta D$. Since $K\le\sqrt2+\theta$ the net factor is at most $\exp[-\theta D+(\sqrt2+\theta)^2s_0/2]\le C e^{-c_1 l^2}$, proving (11.2).


## Why split the opposite half?

For $x_2>d+D$ write $r^Y=r\,{\bf1}_{x_2>d}$, and $u^Y$ for its solution from one. At every strip time $t$,
$$
 A_{r^Y}(0,t)+A_\sigma(t,T)\le3A/4.
$$
Indeed this sum never uses the lower part of the opposite vertical half. This is stronger than using a median for the total transverse budget. Section 8 bounds $\|e^{-\xi}u^Y(t)\|_2\le C e^{A_{r^Y}(0,t)}$. The remaining difference is estimated on the next page. For $x_2<d-D$ interchange upper and lower.

\newpage

# 12 \quad A weighted transfer estimate

Let $F$ be the lower closed half-plane $x_2\le d$ and use $\psi$ from §11. In Duhamel's identity
$$
 u(t)-u^Y(t)=\int_0^t U_r(t,s)(r-r^Y)(s)u^Y(s)\,ds ,
$$
the source is supported in $F$, where $\psi=-\xi$. We claim, for $t\le s_0$,
$$
 \|\mathbf1_{x_2>d+D}e^{-\xi}(u-u^Y)(t)\|_2
 \le C(1+H)^2 e^{A_r(0,t)-c_1 l^2}.
 \tag{12.1}
$$
To verify this, pair $e^\psi(u-u^Y)(t)$ against an arbitrary unit $L^2$ function $f$ of compact support. The backward factor is $q(s)=U_r(t,s)^*(e^\psi f)$. Apply the estimates of §8 to
$$
 e^{-\psi-A_r(s,t)-K^2(t-s)/2}q(s),\qquad
 e^{-\xi-A_{r^Y}(0,s)-s}u^Y(s)
$$
with $K=\sqrt2+\theta$. Each spacetime $L^4$ norm is at most $C(1+H)^{1/4}$. The spatial weights cancel on $F$, and $A_{r^Y}(0,s)+A_r(s,t)\le A_r(0,t)$. The remaining potential has $L^2$ norm $O(\sqrt H)$. Hölder with exponents $4,4,2$, then undoing the extra weight on $x_2>d+D$, proves (12.1) by the same exponential gain as in (11.2).

## Error accounting

Insert (11.2), (12.1) and the $u^Y$ estimate in (11.1). The normalized backward gradient costs at most a polynomial in $H$ by §10. The sum of discarded early terms is bounded by
$$
 C(1+H)^C e^{-a^2+\sigma ab}
       \left(e^{A-c_1 l^2}+e^{3A/4}\right)=o(e^H).
$$
Use (10.2), the second budget restriction, and $A\ge H-O(1)$ from §8. Thus in (9.1) the early strip term built from $u_0$ on $|x_2-d|\le D$ must have magnitude at least $e^H/3$ for each sign. We now return to its **antisymmetric** derivative form. The restriction in $x_2$ introduced no boundary derivative in $x_1$.

\newpage

# 13 \quad The backward Gaussian weight

For $0\le t\le T$ use the tilt $v$ of §10 and set
$$
 y(t)=(\sigma at,d),\qquad h=t+D^2,\qquad
 z(t,x)=e^{-|x-y(t)|^2/(4h)}v(t,x).
$$
In moving coordinates $\xi=x-y(t)$ the drift disappears. The weighted equation in those coordinates is
$$
 -z_t=\tfrac12\Delta z+
 \frac{\xi\cdot\nabla z+z}{2h}
 +\left(r_\sigma-\frac{|\xi|^2}{8h^2}\right)z ,
$$
with coefficients read in moving coordinates. The middle term is skew in the real $L^2$ pairing in two dimensions. Using (3.2) between $s_0$ and $T$ gives
$$
 \|z(s_0)\|_2
 \le C \exp(2A_\sigma(s_0,T))
       \left(\frac{s_0+D^2}{T+D^2}\right)^E .
 \tag{13.1}
$$
Indeed $\|z(T)\|_2\le\|v(T)\|_2$ uniformly even if $d$ is large. On the early interval use (3.1) instead and drop the negative quadratic term.

## Normalize the short interval

For a sufficiently large constant $C$ let
$$
 N_2=C\exp(2A_\sigma(s_0,T))(s_0+D^2)^E,\qquad
 G(t)= z(t)e^{-A_\sigma(t,s_0)}/N_2 .
$$
Here and below the fields in products are in the original coordinates. We have $\sup_I\|G\|_2\le1$ and $\int_I B_{r_\sigma}(G)\le1$ by the early backward energy estimate.

For the forward field put $k=a/2$ and
$$
 N_1=(4D/k)^{1/2},\qquad
 F(t)= u_0(t)\exp(-k|x_1-b|-A_r(0,t)-k^2t/2)/N_1 .
$$
The initial norm is one; §8 gives $\sup_I\|F\|_2\le1$ and $\int_I B_r(F)\le1$. Note the sizes
$$
 N_1\le C H^{-1/2} l,\qquad
 N_2\le C e^{2A_\sigma(s_0,T)} H^{-E}l^{4E}.
$$
These two factors account for the coefficient $\beta$.

\newpage

# 14 \quad Do not estimate the gradients separately

For two real fields $F,G$ in $H^1$, put $R=(F^2+G^2)^{1/2}$. For a common potential $V$,
$$
 \int|F\nabla G-G\nabla F|
 \le\|R\|_2\sqrt{2\big(B_V(F)+B_V(G)\big)}.
 \tag{14.1}
$$
Indeed
$$
 |\nabla F|^2+|\nabla G|^2-|\nabla R|^2
 = \frac{|F\nabla G-G\nabla F|^2}{R^2}
$$
with the quotient zero on the common zero set. In $B_V(F)+B_V(G)-B_V(R)$ all terms without gradients cancel; drop $B_V(R)\ge0$ and apply Cauchy–Schwarz.

At time $t$ write $b_-(t)=b_{r_{-\sigma}(t)}$ (the minus subscript here means the opposite half). Since the potentials are nonnegative and the two halves disjoint,
$$
 B_r(G)=B_{r_\sigma}(G)+b_-(t)\|G\|_2^2-\int r_{-\sigma}G^2
 \le B_{r_\sigma}(G)+b_-(t).
$$
Set $P(t)=\exp[-A_{-\sigma}(t,s_0)]$. Then $0<P\le1$ and $\int_I P^2 b_-\le1/2$ by differentiating $P^2$. We obtain
$$
 \int_I P(t)^2
 \left(\int|F\nabla G-G\nabla F|\right)^2 dt\le C.
 \tag{14.2}
$$
The factor $P$ is supplied by the exact budgets on the early interval:
$$
 A_r(0,t)+A_\sigma(t,s_0)=A_r(0,s_0)-A_{-\sigma}(t,s_0).
$$

This controls a relative derivative without paying for the full individual kinetic energies, which can be of order $H$. If either field is multiplied by a scalar spatial weight, the additional terms in the relative derivative use only first derivatives of the log weights and $|FG|$; on the strip these terms are controlled on the next page.

\newpage

# 15 \quad Combining the two windows

On the early strip $t\in I$, $x\in J$, $|x_2-d|\le D$, we have $|x-y(t)|\le CD$. Indeed $|b|=O(l/a)$, $|x_1-b|\le1/a$ and $at\le as_0=O(D)$. Hence undoing the Gaussian in §13 costs at most a constant, and its log gradient is $O(1/D)=O(a)$. The other log gradients from the tilt and the forward weight are also $O(a)$.

Undo the factors in §13 in the antisymmetric strip integral. Since $|\partial_1\chi|\le Ca$, its absolute value is at most
$$
 C N_1N_2 e^{A_r(0,s_0)-a^2+\sigma ab}
 \int_I a e^{-(a^2-k^2)t/2} P(t)
 \left(\int |F\nabla G-G\nabla F| + Ca\int |FG|\right)dt.
$$
The spatial integrals inside this bound may be over the whole plane. The time integral is bounded uniformly: use (14.2) and Cauchy–Schwarz for its first term, and $\int |FG|\le1$ for the second, recalling $k=a/2$. Both $\int_0^\infty a^2 e^{-(a^2-k^2)t}dt$ and the version with half the exponent are constants.

Comparison with the necessary $e^H/3$ from §12 and taking logs give
$$
 H\le A_r(0,s_0)+2A_\sigma(s_0,T)-a^2+\sigma ab
 -\beta\log H+O(\log\log H).
$$
Take the average of the two signs. The shift cancels; the two tails add to the entire late budget. Thus
$$
 A\ge H+a^2+\beta\log H-O(\log\log H)
$$
under the two restrictions of §9. If either fails, $A$ already bounds the claimed minimum from below up to $O(1)$. This proves the joint estimate on page one.

## What can still be lost

The factors $l$ and $l^{4E}$ in §13 have not been optimized. Removing these losses alone would give constant-order control, not convergence of the difference or a proof that the two constructions exhaust the limiting mechanisms.

\newpage

# 16 \quad Reading the crossover

Consider $a^2=H-b_1\log H$ with fixed real $b_1$. The proved formula implies
$$
 \frac{A_2(H,a)-2A_1(H)}{\log H}\longrightarrow
 \min(0,\beta-b_1).
$$
At $b_1=\beta$ add a constant $\lambda$ to $a^2$ as on page one. For bounded $\lambda$ the present bounds imply only
$$
 -C\log\log H\le A_2(H,a)-2A_1(H)\le0.
$$
The two constructions also give an upper bound of $\lambda+O(1)$ there. In particular the question is about a finite, possibly nondifferentiable limiting profile. There is no claim that the kink in the coarser limit must persist at this finer scale.

![Two spatial scales and the resolved logarithmic transition.](windows.png){width=98%}

The left panel indicates the centers and scales used in the joint trial. The two outgoing centers stop at $\pm a$ before the final Gaussian averaging at $\pm2a$; forcing them all the way to the observation centers would pay too much kinetic energy. The shaded widths illustrate scales, not sharp support boundaries. The right panel shows the logarithmic limit and the rigorous range for $\beta$, not a fit to numerical PDE data.

## Equivalent ways to disprove the proposed profile

A proof of divergence or nonconvergence at one fixed $\lambda$ would suffice. If limits exist, one can instead prove that they are incompatible with $\min(0,\lambda+\Lambda)$ for a common constant $\Lambda$. Bounds at fixed separation, or trials alone beating one particular burst shape, do not decide the question.

\newpage

# 17 \quad What is meant by a control

The main statement uses bounded $L^2$ controls without any common bound. The estimates are uniform in that class. Here are the details relating it to a larger natural domain.

For nonnegative $r\in L^2$ define the integrated observable by increasing bounded truncations $r_n=\min(r,n)$. By the weighted single-observation estimate it is finite for Gaussian weights. Equivalently start Brownian motion at the observing point and integrate the potential in reversed time. Monotone convergence gives the same functional:
$$
 \int f(x)\,\mathbb E_x\exp\left(\int_0^1 r(1-s,B_s)\,ds\right) dx .
$$
For a signed control in an upper-tail inequality, replacing it by its positive part can only increase the observable and decrease cost. When two limiting observables meet the thresholds, for any $\epsilon>0$ the truncated ones simultaneously exceed $e^{H-\epsilon}$ for sufficiently large $n$. The lower-bound proof therefore also applies at the critical scaling with this convention, by taking the initial admissibility requirement as $e^{H-1}$ and enlarging $C_0$; no change to the ratio of $a^2$ to $H$ is then needed. The separate upper constructions already use bounded controls.

For the lower tail on the following pages one can similarly take the negative part with its minus sign to reduce the observable. The bound we derive is directly on the Brownian expectation for arbitrary square-integrable killing. An equality constraint for a bounded trial follows from scaling the killing continuously from zero when the target is below the free value. None of these arguments needs a classical solution for an arbitrary sign-indefinite critical $L^2$ coefficient.

## Relation to the original questions

For the fixed Gaussian test, the burst and weighted estimates improve the $O(\log H)$ remainder in [1, (2.86)] to $O(1)$ in the deterministic problem. They do not establish the stronger convergence with $O(1/H)$ error in [1, (2.89)]. The observation in [1, §4, p. 35] about well-separated tests motivates specifying separation quantitatively. Here we take exceedances and do not impose separate prescribed terminal point values or rule out a common peak. The costs do not add at leading order for two distinct centers kept fixed, no matter how far apart they are kept.

\newpage

# 18 \quad A separate negative-tail comparison

Set $T=1$, take flat initial data and a fixed nonnegative integrable compactly supported weight $f$ of nonzero integral. For this section measure action by $S=\frac12\int r^2$ **without** dividing by $c$. As $L\to\infty$ the least action to make the observed average at most $e^{-L}$ satisfies
$$
 S_{\min}(L)\sim\frac{4\pi}{3}\frac{L^3}{(\log L)^2}.
 \tag{18.1}
$$
This is the deterministic lower-tail quantity in [1, (2.103)–(2.104)]. We give both directions. A fixed other time follows by parabolic scaling in two dimensions ($x=\sqrt T\,y$, $r'=T r$ with rescaled arguments, and final weight $T f(\sqrt T\,y)$). The squared-control integral is unchanged.

Put $V(s,x)=(-r(1-s,x))_+$. It suffices for the lower bound to use the killing $V$. Choose a bounded probability density $m_0$ with $f\ge c_0m_0$ for some $c_0>0$, for example the normalized indicator of a positive-measure level set above a positive threshold. Let $X$ have density $m_0$, $B$ be standard Brownian motion starting at zero and $Y$ independently have density
$$
 P(y)=\frac2\pi(1-|y|^2)_+,\qquad
 M=\mathbb E |Y|^2=\tfrac13,\qquad J=\int P^2=4/(3\pi).
$$
Take all three independent. For $K>1$, put $h(s)=\sqrt{Ks}-1$ when $s\ge1/K$, zero earlier. Compare ordinary paths to $X+B_s+h(s)Y$, whose one-time density is denoted by $m_s$.

Conditionally on $X,Y$, the shift has relative entropy $|Y|^2\int |h'|^2/2$ by the Brownian translation formula. Jensen's inequality after this change of measure, then averaging in $X,Y$, gives
$$
 \log Z_f\ge \log c_0-\int V m-\frac{M K}{8}\log K .
$$
Here $Z_f$ denotes the original weighted observable. The bound follows first for bounded killing and passes to general $L^2$ killing by truncation and the density estimate below. The shift vanishes at zero; starting with $\sqrt{Ks}$ without a cutoff would have infinite energy.

\newpage

# 19 \quad Matching the constant

For $s\le4/K$, convolution gives $\|m_s\|_2\le\|m_0\|_2$. Later, $\|m_s\|_2^2\le J/h(s)^2$. Substituting $v=Ks$ and using $(\sqrt v-1)^{-2}=v^{-1}+O(v^{-3/2})$ at infinity gives
$$
 \int_0^1\|m_s\|_2^2 ds\le \frac{J\log K+O(1)}{K}.
$$
For $Z_f\le e^{-L}$, Cauchy–Schwarz in §18 and $K=8L/\log L$ imply
$$
 S\ge \frac{K(L+\log c_0-MK\log K/8)^2}{2(J\log K+O(1))}
 \sim\frac{4\pi}{3}\frac{L^3}{(\log L)^2}
$$
in the sense that the displayed lower expression has that asymptotic. Its unsquared numerator is positive for large $L$.

## An independent upper construction

Enclose the support of $f$ in the disk of radius $R_0>0$ about zero. Use
$$
 R(s)^2=R_0^2+K s(1-s/2),\quad G=K^2/8+KR_0^2/4,\quad
 V(s,x)=\frac{G}{R(s)^2}\left(1-\frac{|x|^2}{R(s)^2}\right)_+ .
$$
Then $R''=-2G/R^3$, $R'(1)=0$ and $I=\int_0^1 R^{-2}ds=(\log K+O(1))/K$. For the last formula compare to $(R_0^2+Ks)^{-1}$; the integrated difference is $O(1/K)$. With $p=R'/R$ define
$$
 F(s,x)=\exp\left[-\int_s^1(G/R^2-p)\,dt+p(s)|x|^2/2\right].
$$
Since $p'+p^2=-2G/R^4$, $(\partial_s+\Delta/2-V)F\le0$ with terminal value one. Itô's formula and nonnegativity (localize then use Fatou) give the killed expectation at $x$ at most $F(0,x)$. On the disk its log is at most $-GI+\log(R(1)/R_0)+K/4$. Thus $K=8(1+\epsilon)L/\log L$ works for every fixed $\epsilon>0$ and all sufficiently large $L$. Direct integration gives $S=\pi G^2 I/6$. Sending $\epsilon$ to zero proves (18.1); scaling down also proves the equality-constraint upper bound.

\newpage

# 20 \quad The negative tail changes for a Gaussian window

The expectation near the end of [1, p. 34] concerning Gaussian tails requires a separate check. Still in the deterministic problem with flat initial data, replace the compact weight by $k_\delta$, $\delta>0$ fixed. Write
$$
 g_\delta=(1+\delta)/8,\qquad
 J_\delta=\int_0^1\frac{ds}{\delta/2+s-s^2/2}
 =\frac{2}{\sqrt{1+\delta}}\operatorname{artanh}\frac1{\sqrt{1+\delta}} .
$$
We find, in **unnormalized** action,
$$
 S_{\min}(L)=\frac{\pi}{6g_\delta J_\delta^2}
        (L+\log L)^3+O_\delta(L^2).
 \tag{20.1}
$$
In particular at $\delta=1$ the cubic coefficient is $1.348057928\ldots$. There is no $(\log L)^{-2}$ denominator. This concerns the tree functional only, not a large-deviation statement for the stochastic model in [1].

## Same supersolution, different scaling

Use §19 with $R_0^2=K\delta/2$. Then $G=g_\delta K^2$, $I=J_\delta/K$, $p(0)=1/\delta$ and $R(1)/R_0$ is constant in $K$. Write $D=GI=g_\delta J_\delta K$. The killed expectation at each starting point is bounded both by one and by
$$
 F(0,x)=C_\delta\exp(-D+|x|^2/(2\delta)).
$$
Under $k_\delta$, the variable $|x|^2/(2\delta)$ is exponential with mean one. Integrating the smaller bound gives at most $C'_\delta(1+D)e^{-D}$ for large $D$. Thus $D=L+\log L+C''_\delta$ suffices. The cost $\pi G^2 I/6=\pi D^3/(6g_\delta J_\delta^2)$ gives the upper side.

## Lower side

Start instead with $R_0Y$ and follow $R(s)Y+B_s$, with $P,M,J$ of §18. The initial relative entropy against $k_\delta$ is $MR_0^2/(2\delta)-\log K+O_\delta(1)$. Translation adds $M\int(R')^2/2$. Since $\int(R')^2=2D-R_0^2/\delta$, total entropy is $MD-\log K+O_\delta(1)$. The squared spacetime density norm is at most $JI$ by convolution. The last step is given on the next page.

\newpage

# 21 \quad Checks, distinctions and sources

Choosing $D=L+\log L$ in the lower comparison gives
$$
 S\ge\frac{(L-MD+\log K+O_\delta(1))^2}{2JI}
 =\frac{\pi}{6g_\delta J_\delta^2}(L+\log L)^3+O_\delta(L^2).
$$
Indeed $\log K=\log L+O_\delta(1)$, $M=1/3$, $J=4/(3\pi)$ and $I=g_\delta J_\delta^2/D$. This proves (20.1). In the entropy calculation $Y$ is determined by the initial point, so the conditional translation cost is legitimate. The initial entropy is finite even though the density vanishes at the boundary of a disk. We never differentiate its square root. A fixed Gaussian window puts weight on starting points out to radius of order $\sqrt L$ at the exponential scale in question. Replacing it by a fixed compact truncation before taking the tail changes the problem.

## Reproduction

**trial.py** verifies a rational polynomial trial for the coefficient in the positive-tail crossover. **quadrature.py** integrates the radial function directly. **identities.py** checks the tilt, Gaussian conjugation, relative derivative identity and collapse scale. **tail.py** compares the two negative-tail formulas independently. These calculations test normalizations; no finite simulation is used as evidence of the proposed limiting profile.

## References

1. P. Le Doussal, [Weak noise large deviations of the 2d stochastic heat equation](https://arxiv.org/abs/2612.36338v1), preprint, particularly (2.37), (2.86), (2.89), (2.103)–(2.104), pp. 34–35 and Appendix A. The new question fixes a moving pair of Gaussian windows, their joint exceedance and the constant-order scale.
2. M. I. Weinstein, [Nonlinear Schrödinger equations and sharp interpolation estimates](https://doi.org/10.1007/BF01208265).
3. Y. Guo and R. Seiringer, [On the mass concentration for Bose–Einstein condensates with attractive interactions](https://arxiv.org/abs/1301.5682v2), (1.1), (1.5)–(1.6), Theorem 1.
4. W. Beckner, [Inequalities in Fourier analysis](https://doi.org/10.2307/1970980).
5. Y. Lin and L.-C. Tsai, [Spacetime limit shapes of the KPZ equation in the upper tails](https://arxiv.org/abs/2304.14380), a different multipoint setting in one spatial dimension.
6. I. V. Kolokolov and S. E. Korshunov, [Universal and non-universal tails of distribution functions in the directed polymer and Kardar–Parisi–Zhang problems](https://arxiv.org/abs/0805.0402).

Xinglang Zhang and Zhiqing Cui, equal contributions including supervision and computing resources. Prepared with OpenAI Codex (gpt-6.3-astra xhigh).
