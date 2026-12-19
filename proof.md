# When a rare fast population raises the relative entropy

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal problem proposers. Results for review, 19 December 2026 UTC.

## 1. Three statements with different quantifiers

Megías and Santos [1, §§3.2–3.3] ask about monotone decay of the Kullback–Leibler divergence to the homogeneous cooling state of a freely cooling granular gas. We study **three-dimensional inelastic hard spheres**, with speeds divided by the actual time-dependent thermal speed. Here is a proposed obstruction to the unrestricted inequality and a new question about a neighborhood in which the sign could hold.

Let $0<\alpha<1$ be the normal restitution coefficient. Let $F$ be a smooth positive radial stationary profile of mass one and energy $\int |v|^2 F=3/2$, with two-sided exponential bounds as in §2. Define
$$
 \lambda=\liminf_{r\to\infty} \frac{-\log F(r)}r\in(0,\infty),\qquad
 d_s(f)=D(f\Vert F)+\int_{\mathbb R^3} e^{s\lambda |v|}|f-F|\,dv.
$$
Here $D(f\Vert F)=\int f\log(f/F)$. Admissible $f$ are positive with the same mass and energy, with $f-F$ smooth, radial and compactly supported. There is **no common support radius**. Use the production $P(f)$ of §2 with positive sign meaning increase.

1. **Increasing examples.** For each $0\le s<\theta(\alpha)$ of §3 there are admissible $f_n$ with $d_s(f_n)\to0$, $P(f_n)>0$ and even $P(f_n)/D(f_n\Vert F)\to+\infty$. The divergence along the actual normalized flow increases above its initial value for all sufficiently small positive times for each such datum. In particular small KL and simultaneous convergence in all polynomially weighted $L^1$ spaces do not guarantee the sign.
2. **Fixed speeds.** For each fixed ball, near enough to elasticity there is negative production for all nonzero admissible perturbations supported there with sufficiently small relative amplitude. The estimates are uniform over shapes on that ball, not over radii.
3. **Open.** For $\alpha$ close to one the normalized profile is unique. Let $s_{\rm loc}(\alpha)$ be the infimum of $s\ge0$ for which $P(f)\le0$ throughout some $d_s(f)<\varepsilon$, or $+\infty$ if none. Is
$$
 \lim_{\alpha\uparrow1}s_{\rm loc}(\alpha)=(\sqrt3-1)/2\ ?
$$
We prove only the corresponding lower limit inequality. The radius $\varepsilon$ may depend on both $\alpha$ and $s$. No assertion is made at a critical weight.

\newpage

# 2. Collision and entropy conventions

Let $u=v-w$, $c=(1+\alpha)/2$. Use the collision of two equal masses
$$
 v'=v-c(u\cdot n)n,\qquad w'=w+c(u\cdot n)n.
$$
Conditional on a collision, $n$ on the unit sphere has density $(\widehat u\cdot n)_+/\pi$ relative to area, where $\widehat u=u/|u|$; at $u=0$ the choice is irrelevant. For a test $\psi$ put
$$
 \langle Q_f,\psi\rangle=
 \frac12\iint f(v)f(w)|u|\,
 \mathbb E_n[\psi(v')+\psi(w')-\psi(v)-\psi(w)]\,dv\,dw .
$$
In particular the loss part is $f\nu_f$, $\nu_f(v)=\int |v-w| f(w)\,dw$. The scalar $x=\widehat u\cdot n$ has density $2x$ on $[0,1]$. Equivalently $u'=v'-w'=(1-c)u+c|u|\omega$ with uniform $\omega$ on the sphere, since the cosine $1-2x^2$ is uniform and azimuth is uniform.

The change of the sum of squared speeds is $-2c(1-c)(u\cdot n)^2$. Thus in collision units the normalized equation, at $\int|v|^2 f=3/2$, is
$$
 \partial_t f=Q_f-\zeta_f\operatorname{div}(vf),\qquad
 \zeta_f=-\tfrac13\langle Q_f,|v|^2\rangle
   =\frac{1-\alpha^2}{24}\iint f(v)f(w)|v-w|^3\,dv\,dw . \tag{1}
$$
This is [1, (6)–(10)] up to a positive time factor. It preserves the chosen energy. Write $Q_F=\zeta_F\operatorname{div}(vF)$. For $\ell=\log(f/F)$, a smooth compactly supported test, define
$$
 P(f)=\langle Q_f,\ell\rangle+\zeta_f\int f\,v\cdot\nabla\ell . \tag{2}
$$

**Profile input.** Mischler and Mouhot [3, Theorem 1.1] give a smooth radial profile with $a_1e^{-a_2r}\le F(r)\le A_1e^{-A_2 r}$ for some positive constants, after a constant velocity rescaling to our second moment. Their angular factor in the uniform scattering representation is constant for hard spheres in dimension three. A scalar change of collision rate multiplies both terms in (1). The relation between fixed dilation and energy follows by testing the stationary equation on $|v|^2$. Near elasticity use [4, Theorem 1.1(i)–(ii)]; §8 spells out what convergence is used.

\newpage

# 3. The speed split

If a fast particle of speed $R$ hits one at rest, the outgoing speeds divided by $R$ are
$$
 A(x)=\sqrt{1-c(2-c)x^2},\qquad B(x)=cx .
$$
For $0\le t\le1$ put
$$
 \Phi_\alpha(t)=\int_0^1 2x\left[(A(x)-t)_++(B(x)-t)_+\right]dx-(1-t). \tag{3}
$$
This tests a linear penalty above a speed threshold. It is not an assumed high-energy form of the entire distribution. The logarithmic likelihood in §5 will realize a one-sided version of this penalty.

**Interior root.** The two outgoing vectors sum to the incident velocity and are noncollinear for $0<x<1$, so $A+B>1$ there. Thus $\Phi_\alpha(0)>0$. The function is convex, $\Phi_\alpha(1)=0$ and its left derivative at one is $1$ (neither speed has an atom there). It follows that it has exactly one zero $\theta(\alpha)$ in $(0,1)$: it is negative just left of one, and after a return to zero from negative values convexity forces strictly positive slope. It is positive below the interior root and negative between the two roots.

For an explicit evaluation set $d=c(2-c)$ and $z=\min\{1,(1-t^2)/d\}$. The contributions to the integral in (3) are
$$
 \frac{2[1-(1-dz)^{3/2}]}{3d}-tz,\qquad
 \begin{cases}
  2c/3-t+t^3/(3c^2),&t<c,\\
  0,&t\ge c .
 \end{cases}
$$
Integrate in $x^2$ for the first and from $t/c$ to one for the second. At $c=1$ they both equal $2/3-t+t^3/3$. Consequently
$$
 \Phi_1(t)=\tfrac13(1-t)(1-2t-2t^2),\qquad
 \theta(\alpha)\longrightarrow(\sqrt3-1)/2.
$$
The convergence follows by continuity and the strict signs on either side. Only the split calculation is continued to $\alpha=1$; the Maxwellian at elasticity does **not** have finite $\lambda$.

Fix $s<\theta(\alpha)$ with $s\ge0$ and choose $s<t<\theta(\alpha)$. The strictly positive margin $\Phi_\alpha(t)$ will absorb all errors below. The weight exponent in $d_s$ is $s\lambda$, whereas the small mass introduced next is $\exp(-t\lambda R)$.

\newpage

# 4. Construct positive initial data

Put $V(r)=-\log F(r)$. The two exponential bounds give $|V(r)|\le C(1+r)$. In addition, positivity of the gain term in the stationary equation gives
$$
 \zeta_F(3F+rF')\ge -\nu_F F,\qquad
 V'(r)\le \frac{3+\nu_F(r)/\zeta_F}{r}\le C_F\quad(r\ge1)
$$
since $\nu_F(r)\le r+\int |w|F(w)\,dw$. The inequality holds distributionally and hence for the smooth radial representative. Choose $R\to\infty$ along a sequence with $V(R)/R\to\lambda$. Then
$$
 \sup_{1\le y\le1+\varepsilon} V(Ry)/R\le\lambda+C_F\varepsilon+o(1),
 \qquad V(Ry)/R\ge(\lambda-o(1))y\quad(t\le y\le2). \tag{4}
$$
Only this one-sided control is used; no exact tail equivalent is needed.

Take small $\varepsilon>0$ with $t+4\varepsilon<1$ and $s(1+\varepsilon)<t$. Use nonnegative smooth radial probability densities $a,b$ on $\mathbb R^3$ supported respectively in the open shells
$$
 1<|v|<1+\varepsilon,\qquad t+\varepsilon<|v|<1+\varepsilon ,
$$
with $b$ strictly positive on $t+2\varepsilon\le|v|\le1+\varepsilon/2$. Smooth cutoffs and normalization suffice. Set
$$
 m=e^{-t\lambda R},\qquad
 h=m R^{-3}\left[a(v/R)+R^{-1}b(v/R)\right].
$$
The small second component supplies a floor at the outgoing speeds. It is negligible in mass but not in the logarithm.

Choose a core correction $k$ supported in a fixed ball to give $h+k$ zero mass and second moment. Explicitly use a linear combination of two fixed smooth radial probability densities with distinct second moments and solve the two linear equations. Its coefficients are $O(mR^2)$ since the energy of $h$ is $O(mR^2)$. Hence $f=F+k+h$ is admissible for large $R$ by positivity on the fixed core. The two supports are disjoint.

In $d_s$, the weighted perturbation is $O(mR^2+m e^{s\lambda(1+\varepsilon)R})=o(1)$. On the core $\ell=\log(1+k/F)=O(mR^2)$ in $C^1$, and on the high shell $0\le\ell=\log(1+h/F)\le C R$ by (4) and the exponential lower bound on $F$. Using $(F+y)\log(1+y/F)-y\le y\log(1+y/F)$ for $y>-F$ and zero total perturbation mass gives $0<D(f\Vert F)\le C(m^2 R^4+mR)$.

\newpage

# 5. What a collision reads

Write $\ell=\ell_0+\ell_H$ for the core and high-shell parts, extended by zero. On the support of the main component $a(v/R)$,
$$
 R^{-1}\ell_H(v)\le\lambda(1-t)+C_F\varepsilon+o(1).
$$
Indeed use $\log(1+z)\le\log 2+(\log z)_+$ for $z>0$, the upper bound on the density of $h$ and (4). For $0\le y\le1+\varepsilon/2$,
$$
 R^{-1}\ell_H(Ry)\ \ge\ \lambda(y-t)_+-2\lambda\varepsilon-o(1). \tag{5}
$$
For $y\ge t+2\varepsilon$ use the strictly positive minimum of $b$ there and $\ell_H\ge\log(h/F)$; the power $R^{-4}$ costs only $4\log R/R$. Below that interval nonnegativity suffices. Here and below the little-oh terms may depend on the fixed cutoffs; coefficients of the displayed $\varepsilon$ errors do not.

Take $v$ in the main component and $|w|\le\sqrt R$. With the collision axis along $v-w$, write $v'=w+u-c(u\cdot n)n$ and $w'=w+c(u\cdot n)n$. Their speed ratios to $R$ differ from $A(x),B(x)$ by at most $\varepsilon+2/\sqrt R$ uniformly in impact angle. If either ratio exceeds $1+\varepsilon/2$, (5) is not available there. But for fixed $\varepsilon$, once $R$ is large this event requires
$$
 A(x)>1-2\varepsilon\quad\text{or}\quad B(x)>1-2\varepsilon .
$$
Its probability is $o_{\varepsilon\downarrow0}(1)$ since neither split speed has an atom at one. Use nonnegativity on this event; the target positive parts in (3) are bounded by one. Else use (5) and the Lipschitz property of the positive part. Since $\ell_H(w)=0$, we get
$$
 \frac{\mathbb E_n[\ell_H(v')+\ell_H(w')-\ell_H(v)-\ell_H(w)]}{R}
 \ge \lambda\Phi_\alpha(t)-e(\varepsilon)-o_R(1),
$$
where $e(\varepsilon)\to0$. First fix the shell width so the right side eventually exceeds $\lambda\Phi_\alpha(t)/2$. Only then send $R$ to infinity on the chosen sequence.

In this comparison, replacing the thin pedestal by exactly zero would generally invalidate (5). Also, an estimate comparing only total squared speeds would have the wrong observable: the logarithmic penalty depends on speed above a cutoff.

\newpage

# 6. Balance for the entire gas

Keep $\varepsilon$ fixed as in §5. Let $g=F+k$ be the positive background, $h_a$ the main component of $h$ and $h_b$ its pedestal, so $f=g+h_a+h_b$. Neither component separately needs to have the prescribed second moment.

**High-shell collision term.** Pair $h_a$ with $g$ at $|w|\le\sqrt R$. The latter has mass $1-o(1)$ there, the former mass $m$, and the relative speed is at least $R-\sqrt R$. The two orderings cancel the factor $1/2$ in §2. The bound in §5 gives at least $c_0 mR^2$ for some $c_0>0$.

For every other pair use nonnegativity of $\ell_H$ for the gain. The remaining losses are $o(mR^2)$:

* In $g$ the test is supported only at speeds at least $(t+\varepsilon)R$, where $g=F$. All such losses against the full gas are bounded by
$$
 C R \int_{|v|\ge(t+\varepsilon)R}(1+|v|)F(v)\,dv=o(m R^2)
$$
by $V(r)\ge(\lambda-o(1))r$ there.
* Losses for $h_b$ are $O((m/R)R^2)$. For $h_a$ against either high component they are $O(m^2 R^2)$. For $h_a$ against $g$ above $\sqrt R$, the mass and first moment of this part of $g$ tend to zero, giving $o(m R^2)$.

**High-shell drift.** On its support $f=F+h$. Use the exact cancellation
$$
 \int f\,v\cdot\nabla\ell_H
 =\int v\cdot\nabla h+\int h\,v\cdot\nabla V
 =-3\int h-\int V\operatorname{div}(v h)=O(mR).
$$
Indeed the last divergence has $L^1$ norm $O(m)$ by dilation of the fixed smooth cutoffs. No bound on the negative part of $V'$ is required. Also $\zeta_f$ stays bounded by uniform third moments.

**Core.** The test $\ell_0$ gives zero in (2) when the operator and drift are evaluated at $F$, by stationarity. Subtract this zero. Since $\|f-F\|_{L^1_j}=O(mR^2+mR^j)$ for $j=0,1,3$ (weight $1+|v|^j$), $|\zeta_f-\zeta_F|=O(mR^3)$. The collision difference costs $O(mR^2)\|\ell_0\|_\infty$ using $|v-w|\le|v|+|w|$. The drift difference costs $O(mR^3)\|\ell_0\|_{C^1}$ on the fixed support. Together they are $O(m^2R^5)=o(mR^2)$.

Hence $P(f)\ge c_0 mR^2/2$ eventually, while $D(f\Vert F)=O(mR)$ by §4. This proves the stated sign, ratio and lower bound on $s_{\rm loc}$.

\newpage

# 7. Actual short-time increase

A formal differentiation of entropy is unnecessary. Start at one fixed datum $f$ constructed above. Let $p(\tau)$ solve the homogeneous physical equation $\partial_\tau p=Q_p$ with that datum, in the rate convention of §2. Write $E(\tau)=\int|v|^2p(\tau,v)\,dv$,
$$
 r(\tau)=\sqrt{E(\tau)/E(0)},\qquad
 t=\int_0^\tau r(\sigma)\,d\sigma,\qquad
 f_t(v)=r(\tau)^3 p(\tau,r(\tau)v).
$$
The Cauchy result [5, Theorem 1.2], or [3, §§1.1 and 1.5], gives continuity in $L^1_2$ and positivity of the energy. Fourth moments stay bounded on compact time intervals by [3, Proposition 3.1(i)], using the smooth finite-time change from their fixed-dilation variables. Our initial data have all polynomial moments. Interpolation gives $L^1_3$ continuity. Thus the energy identity makes $r$ differentiable, with $r'(0)=-\zeta_f$. These inputs are for each fixed datum, with no need for time-uniform estimates along the sequence.

For smooth compactly supported $\psi$, differentiate $\int p(\tau,v)\psi(v/r(\tau))\,dv$. Collision rates scale by $r$ and $-r'/r^2=\zeta_{f_t}$. This yields (1) weakly, in particular
$$
 \lim_{t\downarrow0}\frac{\int(f_t-f)\ell}{t}
 =\langle Q_f,\ell\rangle+\zeta_f\int f v\cdot\nabla\ell=P(f).
$$
Here $\ell$ is held fixed at its initial value. The collision pairing is continuous by the weighted continuity above; the compact tests after scaling and their time derivatives vary continuously for small times.

The entropies are finite locally: [3, Theorem 1.3(i)] propagates an $L^p$ bound for $p>1$ in the fixed rescaling; the exponential lower bound on $F$ controls the reference term. The negative part of ordinary entropy is controlled by the second moment, for example by splitting at density $e^{-1-|v|^2}$. Now
$$
 D(f_t\Vert F)-D(f\Vert F)=D(f_t\Vert f)+\int(f_t-f)\ell \ \ge\ \int(f_t-f)\ell .
$$
Consequently the lower right difference quotient is at least $P(f)>0$. This is an increase above the initial value for all sufficiently small positive times. It does not claim a common time interval, a late-time sign, or a positive derivative throughout a fixed interval. It concerns the continuum single-particle equation, not finite-particle entropy.

\newpage

# 8. Compatibility with relaxation

For $\alpha$ sufficiently close to one, [4, Theorem 1.1] gives uniqueness after fixing the dilation coefficient and the mass and momentum. A velocity scaling fixes the energy instead. In detail, if $G$ has coefficient $\tau$ and $G_b(v)=b^3 G(bv)$, its coefficient is $\tau/b$ and its second moment is that of $G$ divided by $b^2$. This follows directly from the degree-one collision rate. At fixed mass, profiles with the same energy would be mapped to the unique fixed-dilation profile and must coincide.

For the near-elastic family in [4, Theorem 1.1(ii)] the fixed-dilation profiles converge to a nondegenerate Maxwellian in $W^{k,1}$ for arbitrarily large fixed $k$ and in $L^1$ with a fixed exponential weight. After normalizing the energy to $3/2$, the factors converge to a positive constant. Thus the $F=F_\alpha$ used here converge to $F_1=\pi^{-3/2}e^{-|v|^2}$ locally in $C^1$ and in every polynomially weighted $L^1$, with a uniform $L^\infty$ bound. This follows from Sobolev embedding, the second moment convergence and strong continuity of the dilation on the limiting Gaussian. There is no need for uniformity of the exponential *lower* tail constant.

Our increasing examples can also be chosen in the attraction regime of [4, Theorem 1.1(iv)]. Fix mass, zero momentum and energy as above; take an $L^1_3$ budget strictly larger than the uniform bound for these near-elastic profiles. Choose $\alpha<1$ sufficiently close to one for that budget, then let $R$ grow in §4. The perturbations have $L^1_3$ norm tending to zero. Consequently the fixed-dilation trajectory converges to the stationary profile in $L^1_2$. Its instantaneous temperature tends to the stationary one; normalizing each distribution to the same energy preserves convergence in $L^1_2$ by continuity of dilation. The two clocks both run to infinity: the physical thermal speed is then asymptotic to a positive constant divided by $1+\tau t_{\rm phys}$ in the fixed-dilation representation.

Thus even if one asks that the reference be the actual limiting velocity law, a small initial rise in KL is consistent with attraction. The Lyapunov functional constructed under additional conditions in [4, Theorem 1.1(v)] is not the bare divergence in (2). Our result uses neither a uniform perturbation theorem for arbitrary high-speed tails nor a finite-particle approximation. In [2, (11)–(14), (30)] the effective thermal scale gives a constant dilation coefficient. We focus on the instantaneous convention of [1].

\newpage

# 9. Fixed-speed perturbations

Fix $B>0$ and suppose $h=f-F$ is supported in the ball of radius $B$. We show there are $\alpha_B<1$ and $\eta_B,\kappa_B>0$ such that
$$
 \alpha_B<\alpha<1,\quad \|h/F\|_\infty\le\eta_B
 \quad\Longrightarrow\quad P(F+h)\le-\kappa_B\|h\|_2^2. \tag{6}
$$
As before $h$ is radial and satisfies the moment constraints. No uniform derivative bound on $h$ is imposed.

Write $g=h/F$, $J_F=\operatorname{div}(vF)$, $L_\alpha h$ for the derivative of $Q$ at $F$, and $z_\alpha(h)$ for the derivative of $\zeta$. Since $f\nabla\ell=F\nabla g$, the exact formula is
$$
 P(F+h)=\langle Q_{F+h}-Q_F,\ell\rangle+
 \zeta_F\langle J_F,\ell-g\rangle
 -(\zeta_{F+h}-\zeta_F)\langle J_F,g\rangle . \tag{7}
$$
Use $\ell=\log(1+g)$ and assume $\|g\|_\infty\le1/2$. Uniformly near elasticity this gives
$$
\begin{aligned}
 P(F+h)&=\mathscr B_\alpha(h)+O_B(\|g\|_\infty\|h\|_2^2),\\
 \mathscr B_\alpha(h)&=\langle L_\alpha h,g\rangle
 -\tfrac12\zeta_F\langle J_F,g^2\rangle
 -z_\alpha(h)\langle J_F,g\rangle .
\end{aligned}
$$
Indeed $F$ has a uniform positive lower bound on the ball and $J_F$ is uniformly bounded there by §8. The quadratic collision on $h,h$ against $\ell$ costs at most $C_B\|h\|_1^2\|g\|_\infty$ by the weak formula. For the linear collision use the uniform $L^2$ bound on the ball proved next and $\|\ell-g\|_2\le C\|g\|_\infty\|g\|_2$. The scalar Taylor remainder after $-g^2/2$ is at most $C\|g\|_\infty |g|^2$. Finally $|z_\alpha(h)|\le C_B(1-\alpha^2)\|h\|_2$, and the quadratic remainder in $\zeta$ costs $C_B(1-\alpha^2)\|h\|_2^2$ before pairing. Both terms involving $J_F$ in the quadratic form vanish uniformly on the unit sphere of this $L^2$ space as $\alpha\uparrow1$.

It remains to show convergence of the first quadratic term **uniformly** over the ball-supported radial inputs and strict coercivity of its elastic limit.

\newpage

## Operator convergence on the ball

In the linear collision pairing against a radial test supported in the same ball, use $h(v)F(w)$ in place of $f(v)f(w)/2$ in §2, by symmetry. The loss on $v$ is multiplication by $-\nu_F$ and converges uniformly on the ball. The loss on $w$ is an integral operator with kernel $-|v-w|F(w)$ in the pairing, converging in squared integral on the product of balls.

For either gain, at fixed $v,w$ the corresponding outgoing velocity is uniform on a sphere of radius $d=c|u|/2$ centered at
$$
 a_\pm=(v+w\pm(1-c)(v-w))/2 .
$$
Thus the radial test at speed $y$ is integrated against
$$
 \frac{y}{2|a_\pm|d}\,
 \mathbf1_{\left||a_\pm|-d\right|<y<|a_\pm|+d}\,dy .
$$
Exceptional centers or zero radii are null sets. After multiplication by $|u|$ and integration in $F(w)\,dw$, this gives a kernel against $y^2dy$ bounded by $C/y$ uniformly, since $\int F(w)/|a_\pm|\,dw$ is bounded by the uniform density bound and mass. The coefficient of $w$ in $a_\pm$ stays bounded away from zero. For a.e. $(v,y)$ the kernels converge: first cut off large $|w|$ by integrability (the reciprocal is uniformly bounded there), then small $|a_\pm|$ at cost $O(\epsilon^2)/y$ for cutoff $\epsilon$, and use dominated convergence on the rest. Moving interval endpoints are harmless by Fubini in $y$. The majorant $C/y$ is square integrable against $dv\,y^2dy$ on the bounded domain. This proves operator norm convergence in radial $L^2$, with the constant angular normalization understood. Also $1/F$ converges uniformly on the ball.

**Elastic limit.** Write $g_1=h/F_1$. By elastic pre/post symmetry,
$$
 \mathscr B_1(h)=-\tfrac14\iint F_1(v)F_1(w)|u|\,
 \mathbb E_n[(g_1(v')+g_1(w')-g_1(v)-g_1(w))^2]\,dv\,dw .
$$
Indeed exchange the two incoming labels, then incoming and outgoing directions using the uniform-sphere representation and Maxwellian energy invariance. For $|v|\le B$, take $10(B+1)<|w|<11(B+1)$ and $1/2<x<3/4$. Both outgoing speeds exceed $B$: add the bounded $v$ to a split of $w-v$, whose two fractions are at least $1/2$. Thus the square is $g_1(v)^2$ there, giving a strictly negative bound by $-c_B\|h\|_2^2$ with $c_B>0$. Uniform convergence followed by small $\eta_B$ gives (6). This argument cannot pass to balls of unbounded radius with fixed constants.

\newpage

# 10. Where the bound lies

![](split.png)

On the left, the marked roots are the **interior** ones. On the right, each point strictly below the solid curve, with $0<\alpha<1$, admits the increasing examples of §§4–7 for the indicated weight. At the endpoints only the speed-split calculation is plotted. The curve is a lower bound, not a measured or proved phase boundary.

**Monotonicity check on (3).** The interior root increases with $c$. To see this on $0\le t\le3/8$, the contribution of $A$ has derivative in $c$ at least that of the uncut mean of $A$, since $A$ decreases with $c$ and the positive-part cutoff can only remove negative contributions. Differentiate away from the null threshold sets, using $|\partial_c A|=(1-c)x^2/A\le1$ a.e. Its uncut mean is $2(1-c+1/(2-c))/3$. The contribution of $B$ has derivative $2(1-(t/c)^3)/3$. Thus
$$
 \partial_c\Phi_\alpha(t)\ge
 \tfrac23\left((2-c)^{-2}-(t/c)^3\right)
 \ge\tfrac23\left(\tfrac49-\tfrac{27}{64}\right)=\tfrac{13}{864}.
$$
Since the elastic root is less than $3/8$, the signs of §3 prove the claim.

The example checker uses (3) and its closed form with rational inputs: $(1-dz)^{3/2}=\max(1-c,t)^3$. It rejects a bracket around the boundary zero instead of the interior zero. A separate enclosure works in the outgoing relative direction, whose cosine is uniform. With $y=x^2$ uniform, each of $\sqrt{1-dy}$ and $c\sqrt y$ is monotone, so left and right rectangles with integer square-root rounding give certified opposite signs at test points. No sampled value of the cooling profile is used.

**What remains.** Proving the proposed limit requires an upper bound uniform over the allowed data for each fixed $\alpha$ sufficiently near one and each weight strictly above the limiting number (the required proximity to one may depend on the weight). Multiple speed ranges and large likelihood ratios are allowed. Conversely, a larger lower limit along a subsequence of restitution coefficients would disprove the proposed limit. Neither a fixed-velocity argument nor an estimate for evolution within a finite moment closure suffices.

\newpage

# 11. Scope and sources

**The proposed negative result is restricted to the stated dynamics.** It concerns the candidate $D(\text{actual}\Vert\text{stationary})$ for a homogeneous, isotropic single-particle law in three velocity dimensions. It does not contest the simulation observations in [1] for their selected initial conditions. The high-speed population in the proof can have exponentially small mass. The collision contribution that detects it is itself exponentially small in absolute value. The divergence ratio grows because the initial KL is even smaller. This is not a claim of a macroscopic transient of uniform size.

The proof does not take a limit of particle-number entropy production, assume the existence of a pointwise limit of $V(r)/r$, or use a perturbation expansion in $1-\alpha$ in the increasing examples. In particular [2] compares several evolutions and notes the limitations of a heuristic minimization argument. We do not draw conclusions here for stochastic heating, general velocity-dependent restitution, or the direction $D(F\Vert f)$.

## References and exact inputs

[1] A. Megías and A. Santos, [Kullback–Leibler Divergence of a Freely Cooling Granular Gas](https://doi.org/10.3390/e22111308), Entropy 22 (2020), 1308. See [thermal scaling, p. 3](https://arxiv.org/pdf/2010.03357v2#page=3), [conjectured sign, p. 11](https://arxiv.org/pdf/2010.03357v2#page=11), §3.3.2 and the toy model. Our local exponential-weight question is separate from their sign conjecture.

[2] M. I. García de Soria, P. Maynar, S. Mischler, C. Mouhot, T. Rey and E. Trizac, [Towards an H-theorem for granular gases](https://doi.org/10.1088/1742-5468/2015/11/P11009), J. Stat. Mech. (2015), P11009. [Preprint](https://arxiv.org/abs/1508.06838v1), §§II–IV.

[3] S. Mischler and C. Mouhot, [Cooling Process for Inelastic Boltzmann Equations for Hard Spheres, Part II: Self-Similar Solutions and Tail Behavior](https://doi.org/10.1007/s10955-006-9097-8), J. Stat. Phys. 124 (2006), 703–746. [Preprint](https://arxiv.org/abs/math/0607536), Theorems 1.1 and 1.3, Proposition 3.1, (1.25)–(1.26).

[4] S. Mischler and C. Mouhot, [Stability, Convergence to Self-Similarity and Elastic Limit for the Boltzmann Equation for Inelastic Hard Spheres](https://doi.org/10.1007/s00220-009-0773-9), Commun. Math. Phys. 288 (2009), 431–502. [Preprint](https://arxiv.org/abs/math/0701449), Theorems 1.1 and 1.3. We only use the near-elastic uniqueness, convergence of profiles and the attraction statement with bounded third moment.

[5] S. Mischler, C. Mouhot and M. Rodriguez Ricard, [Cooling Process for Inelastic Boltzmann Equations for Hard Spheres, Part I: The Cauchy Problem](https://doi.org/10.1007/s10955-006-9096-9), J. Stat. Phys. 124 (2006), 655–702. [Preprint](https://arxiv.org/abs/math/0607535), Theorem 1.2.
