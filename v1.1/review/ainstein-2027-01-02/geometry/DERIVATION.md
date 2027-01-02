# Geometric Higgs response of the GRUT swing

## Scope and conventions

Start from [the book, Eqs. 3–4 and the kinetic term in the appendix](https://github.com/ryangrvr/GRUT-RAI/blob/55f2669a5a71663a0cbbd0bc415fc79254b2f477/book/GRUT_V1.md) and the specific normalization in [rare.py](https://github.com/ryangrvr/GRUT-RAI/blob/55f2669a5a71663a0cbbd0bc415fc79254b2f477/code/rare.py). The identity concerns a classical linear Higgs component on a spacetime whose only appreciable source is the canonical swing. Neglect the cosmological constant, intrinsic electroweak mass, vector, other matter, thermal corrections, damping and Higgs stress in this derivation. The separate nonlinear grid control restores several of these terms.

Use signature (−,+,+,+), the Levi-Civita scalar R after eliminating the algebraic torsion, and the convention R = 6(dH/dt + 2H² + κ/a²) for spatial curvature κ. Times and lengths are in inverse swing masses. Divide curvature and squared masses by the swing mass squared. X is the dimensionless canonical swing measured in reduced Planck units from its minimum. The letter e denotes the GRUT parameter. Set

$$
B=\sqrt{2/3},\quad C=\sqrt{1+e^2},\quad
\beta=\sinh(BX+\operatorname{asinh}e),\quad
y=\sqrt{1+\beta^2}/C,\quad f=\sqrt y .
$$

The potential and the Higgs mass coefficient are

$$
U=\frac{3(\beta-e)^2}{4C^2},\qquad D=\frac{3ke(e-\beta)}{C^2}.
$$

The code uses the branch convention s = ke/(2c) for the coupling in the book. The book's inflationary mass-ratio definition of k is approximate in this convention. A more general s changes the coefficient of the term proportional to e−β.

## An identity on the swing solution

The Higgs component F obeys

$$
\nabla_\mu(f^2\nabla^\mu F)-f^2 D F=0 .
$$

Put h = fF. By the product rule the equation becomes

$$
(\Box-m_{\rm eff}^2)h=0,\qquad m_{\rm eff}^2=D+\Box f/f .
$$

The swing equation and the Einstein trace give

$$
\Box X=U_X,\qquad R=(\nabla X)^2+4U .
$$

The required derivatives are

$$
\frac{f_X}{f}=\frac{B\beta}{2\sqrt{1+\beta^2}},\quad
\frac{f_{XX}}{f}=\frac16\left(1+\frac1{1+\beta^2}\right),\quad
\frac{f_X}{f}U_X=\frac{\beta(\beta-e)}{2C^2}.
$$

Subtract R/6. Combining the two potential terms with D gives the displacement term below. For the gradient term use θ = arctan β and θ_X = B/√(1+β²). This yields

$$
\boxed{m_{\rm eff}^2-\frac R6=
\left(3k-\frac12\right)\frac{e(e-\beta)}{1+e^2}
+\frac14 g^{\mu\nu}\partial_\mu\theta\,\partial_\nu\theta .}
$$

This derivation does not require spatial homogeneity. The last term is negative for a timelike gradient and positive for a spacelike one. The angle θ just reparametrizes the existing swing. No extra degree of freedom has been introduced. If instead the scalar equation contains a source S = □X − U_X and the trace contains T = R − (∇X)² − 4U, the right side acquires (f_X/f)S − T/6, in addition to any direct changes to the test-field equation. The identity by itself is not an enclosure of all gravitational feedback.

## What cancels at k = 1/6

For a homogeneous swing the last term is −θdot²/4 = −Xdot²/[6(1+β²)]. At a nontrivial turning point this term vanishes and the displacement term requires k = 1/6 for e ≠ 0. At a minimum crossing with nonzero speed the displacement term is zero whatever k is. The other term is then −Xdot²/[6(1+e²)] < 0. Consequently **no constant k makes the field exactly conformally coupled during a complete nontrivial oscillation** in this model. A static swing at its minimum is a degenerate case.

Near the minimum, X and Xdot count as first order in the oscillation amplitude. The displacement gives the linear term proportional to 1−6k. The velocity correction starts at second order. The leading single-swing decay zero in the book therefore survives. In the approximation X = A cos t with slowly varying A, the correction at k = 1/6 starts as −A²(1−cos 2t)/[12(1+e²)]. This is a constant offset and a second harmonic at this order. It is not a new decay width.

## Wave equation and amplitude bound

Take an eigenfunction of the spatial operator −Δ with eigenvalue λ. Write q² = λ+κ, u = ah, and dη = dt/a. The [conformal FLRW rescaling](https://arxiv.org/pdf/1505.00998#page=4) uses a²R/6 = a″/a + κ. The canonical mode equation is

$$
u''+\left[q^2+a^2\left(3k-\frac12\right)\frac{e(e-\beta)}{1+e^2}
-a^2 W\right]u=0,\qquad W=\frac{\dot X^2}{6(1+\beta^2)} .
$$

Here primes are conformal-time derivatives. Keeping q fixed for comparisons is a local spectral test. It does not impose a global topology or the quantized spectrum of a closed universe. The curvature contribution has been combined with the eigenvalue. Curvature can still change a and X.

At k = 1/6 start with the conformal positive-frequency data (u,u′) = (1,−iq)/√(2q). For q > 0, resolve the later pair in the same free basis with amplitudes A₊ and A₋. The negative-frequency magnitude is |√(q/2)u − iu′/√(2q)|. Variation of constants gives a pure phase term proportional to A₋ and an off-diagonal coupling of magnitude a²W/(2q) to A₊. Since |A₊|²−|A₋|² = 1, the derivative of asinh |A₋| is bounded above by a²W/(2q). Thus

$$
|A_-(T)|\le \sinh\left[\frac1{2q}\int_0^T a W\,dt\right].
$$

This is a finite-time transfer diagnostic. The selected initial data need not be the state inherited from inflation. A nonzero mixing coefficient in this basis is not a measurement or an invariant particle density. The bound need not be small for arbitrarily small q.

## Large-e prediction without fitting a coefficient

For positive e, β/e = cosh(BX) + √(1+e⁻²) sinh(BX). At fixed X it tends to exp(BX). The limiting roll has U∞ = 3[exp(BX)−1]²/4. The branch starts at X = −4.2 and zero speed before inflation, then sets a = 1 when the acceleration ends. On a fixed finite interval, smooth dependence on e⁻² and a transverse end event give

$$
e^2 W \longrightarrow \dot X_\infty^2\exp(-2BX_\infty)/6 .
$$

To first order in the pump, the negative-frequency amplitude is given by the Fourier component at 2q. Higher transfers start at order e⁻⁴. Hence at fixed q > 0 and fixed endpoint T,

$$
|A_-(T)|=\frac{L(q,T)}{e^2}+O(e^{-4}),\qquad
L(q,T)=\frac1{2q}\left|\int_0^T
\frac{a_\infty\dot X_\infty^2}{6}\exp(-2BX_\infty)
\exp(-2iq\eta_\infty)\,dt\right| .
$$

The [limiting integration](limit.py) uses no finite-e mixing data. At T = 80 and q = 2π/16 it gives L = 0.08343227603. Thus the squared amplitude scales as e⁻⁴ when L is nonzero. Both L and the numerical size depend on the preparation, mode and endpoint. Two additional q values were tested directly against the original F equation in [holdout.py](holdout.py).
