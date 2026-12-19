# A stress budget for a trapped dust shell to escape before a bounce

The proposed scenario in [A. del Rio's contribution, Fig. 27 and the associated discussion](https://arxiv.org/html/2410.14414v1) involves a compact trapped region with two timelike boundaries. Here are necessary tests for the renormalized stress tensor in four dimensions. One applies along any trapped geodesic dust shell. Another distinguishes a smooth merger of timelike horizons from a meeting at a sharp stellar surface. Neither assumes homogeneity, stationarity or a two-dimensional quantum field.

## A proper-time sum rule

Use signature $-+++$ and $c=1$. Take spherical symmetry with areal radius $R>0$ and write
$$
G_{\mu\nu}=8\pi G(\rho U_\mu U_\nu+Q_{\mu\nu}).
$$
Here $U$ is the radial unit geodesic velocity of separately conserved dust, $n$ its outward radial unit normal, and $Q$ includes all other sources, for instance the renormalized stress of the massless conformally coupled scalar ($\xi=1/6$) in the in-vacuum. If geometric counterterms are moved onto the right they must be included in $Q$. No bound on that particular state is presumed. Define
$$
P=Q(n,n),\quad j=Q(U,n),\quad F=(\nabla R)^2,\quad
\chi=(U+n)R,\quad \beta=-8\pi G R^2(P+j).
$$
With this sign convention an outward radial beam has $j<0$. The two future expansions in this normalization are $2(U\pm n)R/R$. A future-trapped sphere has $\chi<0$ and $F<0$.

Suppose a dust shell is trapped from proper time $\tau_a$ to $\tau_b$ and exits through $\chi_b=0$, with the other expansion still negative. Allow $\chi_a=0$ for entry or $\chi_a<0$ for a start inside. Then
$$
\boxed{\int_a^b\beta\,\frac{d\tau}{R}
=\int_a^b (1-F)\,\frac{d\tau}{R}-2\chi_a .}
$$
Consequently, writing $L=\int_a^b d\tau/R$ and using brackets for the normalized $d\tau/R$ average,
$$
\sup\beta\ \ge\ \langle\beta\rangle
=1+\langle -F\rangle+2|\chi_a|/L>1 .
$$
The deeper the trapping and the more negative the starting outgoing expansion, the greater the required stress. At a differentiable exit $\beta_b\ge1$, strictly so at a transverse exit. A pressureless classical source makes no direct contribution to $\beta$.

For example, **if** $|P+j|\le C\hbar/R^4$ throughout the interval in this freely falling frame, the minimum radius there satisfies
$$
R_{\min}^2\le
\frac{8\pi C\,\ell_P^2}{1+\langle-F\rangle+2|\chi_a|/L},
\qquad \ell_P^2=G\hbar .
$$
A macroscopic exit therefore requires violation of such a bound with order-one $C$ somewhere on the trapped segment. This scaling assumption does not follow from the Hadamard property. Large state-dependent stresses, an additional short length scale or large local curvature could invalidate it.

**Derivation.** For the warped metric $h_{ab}dx^a dx^b+R^2d\Omega^2$ the orbit-space Ricci tensor is $\mathrm{Ric}(h)_{ab}-2H_{ab}/R$, where $H=\nabla^2 R$ is the Hessian. The angular Ricci tensor is $(1-F-R\,\mathrm{tr}_h H)$ times the unit sphere metric. Taking the trace and using the two-dimensional Ricci identity gives
$$
G_{ab}=-\frac{2}{R}H_{ab}
+h_{ab}\left(\frac{2}{R}\mathrm{tr}_h H-\frac{1-F}{R^2}\right).
$$
This is also consistent with the spherical mass balance in [S. A. Hayward, Eq. (2.7)](https://arxiv.org/pdf/gr-qc/9710089). The $nn$ and $Un$ components give
$$
H_{UU}=-\frac{1-F}{2R}-4\pi G R P,\qquad
H_{Un}=-4\pi G R j.
$$
The radial orthonormal frame is parallel along the geodesic, so $2R\dot\chi=\beta-(1-F)$. Integration proves the claim. It works on a one-sided dust limit at a shell-free matching surface if the indicated derivatives have regular traces. A strict accelerating minimum of the radius later requires $P<-(1-F)/(8\pi G R^2)$ there, from $\ddot R=H_{UU}$. The two tests probe different combinations of stress.

## Endpoint tests

Assume the future-trapped region locally ends at an ordinary marginal sphere with $w=nR=-UR>0$. On the marginal sphere,
$$
\frac{UF}{8\pi G Rw}=-B-P-j,\qquad
\frac{nF}{8\pi G Rw}=B-\rho-Q(U,U)-j,\qquad
B=\frac{1}{8\pi G R^2}.
$$
Indeed $dF=2H(\nabla R,\cdot)$, $\nabla R=w(U+n)$, and $H_{nn}=(1-F)/(2R)-4\pi G R(\rho+Q(U,U))$.

**Smooth meeting.** Use local inertial coordinates $(t,x)$ at the meeting, with $t=0$ there. Suppose $F$ is $C^2$, nonnegative nearby for $t\ge0$, and a timelike branch of zeros reaches the point from $t<0$. Then $F_x=0$ by the spatial minimum, and $F_t=0$ because the branch has $x=O(|t|)$ by causality. In particular
$$
P+j=-B,\qquad Q(U+n,U+n)=-\rho.
$$
The Hessian of $F$ is positive semidefinite since the quadratic form is nonnegative along every future half-plane direction and is even. It has a causal kernel direction by taking a convergent subsequence of $x(t)/t$ along the branch. Thus its determinant vanishes. If the two branches have distinct limiting slopes, the entire Hessian vanishes. A regular fold with $F_t\ne0$ is excluded. Degenerate contacts remain possible, as the local sign diagram $F=(x-vt)^2+t^3$, $|v|<1$, illustrates.

**Meeting across a density jump.** Suppose instead that the timelike stellar surface passes through the endpoint, with one timelike marginal branch on each side. Take $t$ as proper time at the surface and $x$ as signed outward normal distance. Assume $F$ is continuous and one-sided $C^1$, the dust density tends to $\rho_s$ inside and vanishes outside, and the radial quantum stress components have common traces in the surface frame. There is no surface layer. Put
$$
A=B-Q(U,U)-j,\qquad D=-B-P-j.
$$
Then
$$
\boxed{0\le D\le\min(A,\rho_s-A)\le\rho_s/2 .}
$$
In fact $F$ has a spatial minimum at zero and is nonnegative just to the future. Its normalized derivatives are $A$ outside, $A-\rho_s$ inside, and $D$ tangentially. The two zeros satisfy $x/t\in[-1-o(1),0]$ outside and $x/t\in[0,1+o(1)]$ inside. The respective first-order expansions along them give $D\le A$ and $D\le\rho_s-A$. This explains why imposing full smoothness across a sharp dust edge can produce an excessively restrictive test. For discontinuous quantum energy density one must use the two separate one-sided normal derivatives instead.

These conditions concern the disappearance of future trapping through an outgoing marginal sphere. They do not cover simultaneous vanishing of both expansions. The shell sum rule requires an actual trapped dust history. If trapping occurs entirely outside the star, that argument does not apply to the surface.

## A solvable check

In a spatially flat homogeneous test interior take $8\pi G/3=1$, $a=(1+9\tau^2/4)^{1/3}$ and $R=r_0a$ on $\tau<0$. Put $x=-3\tau/2$. The effective pressure is $P=-a^{-6}$ and $j=0$. Directly,
$$
1-F=\frac{r_0^2x^2}{(1+x^2)^{4/3}},\qquad
\beta=\frac{3r_0^2}{(1+x^2)^{4/3}} .
$$
The first expression peaks at $x=\sqrt3$, so trapping requires $r_0>4^{2/3}/\sqrt3$. At a crossing $\beta=3/x^2$, below one on entry and above one on exit. For $r_0=2$ the two times are approximately $-5.15962$ and $-0.41447$, with $\langle\beta\rangle=1.50116$ and exit $\beta=7.76148$. The accompanying Python check integrates the budget independently for five radii. This prescribed bounce checks the identities only. It supplies neither the matched quantum state nor the self-consistent collapse solution.

## Relation to earlier work

The broader kinematic obstruction from [null defocusing in transition geometries](https://arxiv.org/abs/2606.22404) concerns a null projection. Here the geodesic shell estimate integrates a radial pressure plus mixed component over proper time, with a trapping-depth term. The endpoint tests additionally use one-sided regularity and causal approach. No energy inequality for a specified quantum state is inferred from kinematics.
