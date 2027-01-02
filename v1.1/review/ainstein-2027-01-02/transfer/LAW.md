# Local transfer from GRUT fields to particles

This candidate covers the early scalar and top sector, prior to a model of decays and redistribution. Start from the [closed Einstein and scalar equations](../gravity/DERIVATION.md) with signature (−,+,+,+). Keep their zero-temperature running force and primitive. Set $u=y(X)F_aF_a$, $b=y_t^2/2=0.105$, $m_t^2(x)=b u(x)$. This local effective mass differs from the laboratory top-mass input to the running quartic. The potential coefficient $D(X)=3ke(e-\beta)/(1+e^2)$ is in swing-mass units. Energy densities below are in $m_\chi^4$ unless explicitly multiplied by the gravity conversion factor $\epsilon=(m_\chi/M_P)^2$.

## What the old loss term requires

If scalar damping is $\gamma\partial_t F_a$ on the left of the positive-time wave equation, the source for a recipient, omitting the external thermal term, is

$$
J_{\rm old}^{\nu}=-y\gamma\sum_a\partial_t F_a\,\partial^\nu F_a.
$$

An orthonormal observer in that frame measures $J^0=y\gamma|\dot F|^2$ and $\mathbf J=-y\gamma\sum_a\dot F_a\,\boldsymbol\nabla F_a$. A positive sum of future particle momenta has $J^0\geq|\mathbf J|$. For one field with nonzero damping and velocity the test becomes $|\dot F|\geq|\boldsymbol\nabla F|$. Multiply the old friction coefficient by any positive constant and the problem remains. A populated bath can exchange spacelike momentum, as can spatial stresses. The obstruction concerns local creation from an initially empty, positive-energy particle population without any other compensating term. Splitting the external thermal potential differently also changes the transfer being tested.

## One admissible new assumption about production

In the real scalar truncation define the symmetric matrix

$$
C_{ab}=-\partial_\mu F_a\,\partial^\mu F_b.
$$

It is a rank-one positive term minus a positive semidefinite spatial Gram matrix, so at most one eigenvalue is positive. If none is positive, set the direct creation rate to zero. Otherwise take its positive eigenvalue $\sigma$ and unit eigenvector n with the sign fixed by future orientation of

$$
U^\mu=-n_a\partial^\mu F_a/\sqrt{\sigma}.
$$

Then $U_\mu U^\mu=-1$ and $U^\mu\partial_\mu F_a=\sqrt{\sigma}n_a$. In this frame the selected derivative has no spatial component. This uses the existing fields to define the local production frame, with no universal preferred frame. A single-component field gives $\sigma=\dot F^2-|\boldsymbol\nabla F|^2$. The choice to produce only through the timelike direction is a model postulate. It can omit nonlocal and nonadiabatic production. Continuity at an exactly null derivative is understood by setting the direct source to zero there. Regularity of the full initial-value problem across that switch remains to be checked.

Use the benchmark vacuum-like rate

$$
\Gamma_0=\frac{3y_t^2}{16\pi}\sqrt D\,(1-4m_t^2/D)^{3/2}
\quad (D>4m_t^2),
$$

zero otherwise. This adapts a [tree-level scalar decay rate](https://arxiv.org/abs/hep-ph/9406430) with an assumed local parent energy $\sqrt D$. Only the large positive D, small daughter-mass limit matches the coefficient 0.0125 in [lump.c](https://github.com/ryangrvr/GRUT-RAI/blob/55f2669a5a71663a0cbbd0bc415fc79254b2f477/code/lump.c) to rounding. The old rate uses $|D|$ and a step gate. A negative D gives no real stationary parent at zero wave number in this ansatz. Tachyonic field growth remains in the field equations.

## State, transport and blocking

Start $f_t=f_{\bar t}=0$ per spin and color. The six states of each species give total degeneracy 12. Between injections move on the future shell $p^2=-m_t^2$ with $dx^\mu/d\lambda=p^\mu$ and

$$
\frac{D p^\mu}{d\lambda}=-\frac12\partial^\mu m_t^2 .
$$

This preserves the mass shell. In the local frame of U draw opposite spatial momenta $\mathbf p,-\mathbf p$. The exact dilute two-body limit has $p_*=\sqrt{D/4-m_t^2}$ and individual energy $\sqrt D/2$. For a finite spectral width use $W(p)=\max(0,1-|p/p_*-1|/\delta)$ with default $\delta=1/4$. Broadening treats the field as a source with an energy spread. Only the zero-width limit is monoenergetic. Define

$$
B(\mathbf p)=[1-f_t(\mathbf p)][1-f_{\bar t}(-\mathbf p)],\qquad
Z=12\int\frac{d^3p}{(2\pi)^3} E W,\quad E=\sqrt{p^2+m_t^2}.
$$

When the channel is open the injection along characteristics per unit production-frame time for either member of a pair is

$$
\dot f_t(\mathbf p)|_{\rm inj}=\dot f_{\bar t}(-\mathbf p)|_{\rm inj}
=\frac{y\Gamma_0\sigma}{Z}W(p)B(\mathbf p).
$$

Multiply this rate by $-U\cdot p$ for the affine-parameter collision term. Each pair has zero total three-momentum in this frame even for direction-dependent blocking. Let $\Gamma=\Gamma_0\int E W B\,d^3p/\int E W\,d^3p$. The first moment of production is exactly $J^\nu=y\Gamma\sigma U^\nu$. Blocking must change the field friction by the same factor. This is a gain-only, early-time approximation. Inverse reactions, top decay and momentum redistribution are omitted. Tracking daughters later requires transferring their parent four-momentum to the daughter distributions with a collision term whose summed first moment vanishes.

## Return force and Einstein source

In any local orthonormal frame define $dP=d^3p/[(2\pi)^3 E]$, summing species and internal states as indicated,

$$
T_{\rm part}^{\mu\nu}=\sum_s g_s\int dP\,p^\mu p^\nu f_s,\qquad
M_{\rm kin}^2=b\sum_s g_s\int dP\, f_s .
$$

Use the scalar stress of the previous closed calculation with its original potential. Do not add the table or a separate thermal potential. The particle energies already carry the field-dependent mass. The equations become

$$
\nabla_\mu(y\nabla^\mu F_a)=y(D+\lambda u+M_{\rm kin}^2)F_a+
y\Gamma\sqrt{\sigma}\,n_a ,
$$

$$
\Box X=\mathcal V_X+\frac{\epsilon}{2}y_X(\nabla F)^2+
\frac{\epsilon}{2} M_{\rm kin}^2 y_X F_aF_a.
$$

Set the term containing n to zero when production is off. The particle force is the usual [varying-mass kinetic force](https://arxiv.org/abs/1809.04907). Taking its first moment gives

$$
\nabla_\mu T_{\rm part}^{\mu\nu}
=J^\nu-\tfrac12 M_{\rm kin}^2\partial^\nu u .
$$

Contracting the added scalar forces with their gradients gives the opposite result, including the X derivative of y. Thus in gravity units

$$
\boxed{\quad G^{\mu\nu}=T_{\rm scal}^{\mu\nu}+\epsilon T_{\rm part}^{\mu\nu},\qquad
\nabla_\mu(T_{\rm scal}^{\mu\nu}+\epsilon T_{\rm part}^{\mu\nu})=0 .\quad}
$$

Energy released as the effective particle mass falls can flow back to the fields. A field gradient accelerates the particles and supplies equal opposite recoil to the fields. Particle energy density, flux and anisotropic stress are all available without assuming perfect radiation.

## Thermal limit and bookkeeping check

In a relativistic equilibrium top population at zero chemical potential,

$$
M_{\rm kin}^2=\frac{12b}{2\pi^2}\int_0^\infty\frac{p\,dp}{e^{p/T}+1}
=\frac{y_t^2}{4}T^2=0.0525\,T^2 .
$$

This agrees with the top part of the [high-temperature Higgs self-energy](https://arxiv.org/abs/hep-ph/9303251). The energy-density coefficient is $10.5\pi^2/30$. The old estimate uses the top energy degrees of freedom together with a 0.12 thermal coefficient that also budgets other interactions. The top-only limit cannot justify that full coefficient on its own. The actual calculation never assigns a temperature to a nonthermal distribution.

For a homogeneous expanding solution use $q=a p$ and $H=\dot a/a$. In the following equations $r_F=y\dot F^2/2+[Du+I(u)]/2$, $Q=y\Gamma\dot F^2$, and $R_X=[D_Xu+(D+\lambda u+M_{\rm kin}^2)y_X F^2-y_X\dot F^2]/2$. The two checks integrated independently of the endpoint energies are

$$
\dot\rho_{\rm part}+3H(\rho_{\rm part}+p_{\rm part})=Q+M_{\rm kin}^2\dot u/2,
$$

$$
\dot r_F+\dot\rho_{\rm part}+3H(y\dot F^2+\rho_{\rm part}+p_{\rm part})=\dot X R_X.
$$

The swing equation supplies exactly the negative of the right side of the second equation after unit conversion. The tests measure balances at the scale of the smaller sectors, so the much larger homogeneous swing energy cannot hide an error.

## Direct connection to the gravity calculation

The trace of the new stress is $T^\mu_{{\rm part}\,\mu}=-uM_{\rm kin}^2$ by the mass shell. Hence $\mathcal R$ acquires $+\epsilon uM_{\rm kin}^2$ relative to its expression at the same field state. With $f=\sqrt y$, $\alpha=f_X/f$, the X force adds $\epsilon\alpha^2uM_{\rm kin}^2$ to $\Box f/f$. The change on the right of the [nonlinear local curvature identity](../gravity/DERIVATION.md) is therefore

$$
\delta(m_{\rm eff}^2-\mathcal R/6)=M_{\rm kin}^2
\left[1-\frac{\epsilon u}{6(1+\beta^2)}\right].
$$

This is a comparison of local expressions at identical scalar data. The separate source in $(\Box-m_{\rm eff}^2)(fF_a)=f\Gamma\sqrt{\sigma}\,n_a$ is dissipative. A time history also changes the scalar data and spacetime. The trace formula cannot substitute for evolving the full stress.
