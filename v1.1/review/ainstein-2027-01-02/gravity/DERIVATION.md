# Gravitating GRUT fields

## Which problem is determined?

Use the Einstein-frame classical scalar sector with the algebraic torsion eliminated, as in the [previous derivation](../geometry/DERIVATION.md), signature (−,+,+,+), zero cosmological constant in this epoch and $8\pi G=1$ in reduced Planck units. Use $m_\chi^{-1}$ for time and distance, $M_P$ for the swing X, $m_\chi$ for each Higgs component and $M_P^2m_\chi^2$ for stress. Set $\epsilon=(3.3\times10^{13}/2.435\times10^{18})^2$. Keep the [rare.py](https://github.com/ryangrvr/GRUT-RAI/blob/55f2669a5a71663a0cbbd0bc415fc79254b2f477/code/rare.py) force convention including the fitted quartic and its logarithm regulator. The closed model omits fermion production, thermal masses, gauge fields, other matter and the additional contact shift tested in the separate swing packet.

$$
B_0=\sqrt{2/3},\quad C^2=1+e^2,\quad
\beta=\sinh(B_0 X+\operatorname{asinh}e),\quad y=\sqrt{1+\beta^2}/C,
$$

$$
U=3(\beta-e)^2/(4C^2),\quad D=3ke(e-\beta)/C^2,\quad
u=y F\cdot F,\quad I(u)=\int_0^u\lambda(s)s\,ds,\quad
\mathcal V=U+\epsilon[Du+I(u)]/2.
$$

Here $\lambda(s)=c_0+c_1\ell+c_2\ell^2$, $\ell=\ln(s+10^{-6})/2$. The integral matters because differentiating a running quartic times $u^2/4$ directly adds a different force. The matter Lagrangian is $-(\nabla X)^2/2-\epsilon y(\nabla F)^2/2-\mathcal V$. It fixes the stress tensor by metric variation, including energy flux and anisotropic stress. In arbitrary dimensions of field space, with component indices contracted,

$$
\Box X=\mathcal V_X+\epsilon y_X(\nabla F)^2/2,\qquad
\nabla_\mu(y\nabla^\mu F)=y(D+\lambda u)F .
$$

## Exact local response, without spherical symmetry

For $f=\sqrt y$, $h_i=fF_i$, each component satisfies $(\Box-m_{\rm eff}^2)h_i=0$ with $m_{\rm eff}^2=D+\lambda u+\Box f/f$. These are coupled equations because $u=\sum h_i^2$. Write $\mathcal R$ for the four-dimensional Ricci scalar, $\theta=\arctan\beta$. The Einstein trace is $\mathcal R=(\nabla X)^2+\epsilon y(\nabla F)^2+4\mathcal V$. Subtracting one sixth and using the X equation gives

$$
m_{\rm eff}^2-\mathcal R/6 =
(3k-1/2)e(e-\beta)/C^2+
(\nabla\theta)^2/4+\lambda u+\epsilon\,\Delta ,
$$

$$
\boxed{\displaystyle
\Delta=-\frac{ke^2}{2C^2}u
-\frac{y(\nabla F)^2+(D+\lambda u)u}{6(1+\beta^2)}
+\frac{\lambda u^2-2I(u)}{6}.}
$$

To see the cancellation, let $\alpha=f_X/f=B_0\beta/(2\sqrt{1+\beta^2})$. The coefficient of $y(\nabla F)^2$ is $\alpha^2-1/6=-1/[6(1+\beta^2)]$. The remaining mass terms use $\alpha D_X/2-D/6=-ke^2/(2C^2)$. The last numerator vanishes for constant quartic, or equals $\int_0^u\lambda'(s)s^2ds$ for the running force. The formula retains the Lorentzian gradient sign. At $k=1/6$ eliminating the first term leaves several sources. The old test-field identity is recovered by linearizing about $F=0$. [Symbolic checks](identity.py) verify both the identity and the primitive used by the code. This local relation alone cannot determine Weyl curvature, causal propagation or a horizon.

## Evolution and constraints

Use expansion $E_{ij}=\dot\gamma_{ij}/2$ in unit lapse and zero shift, opposite in sign to the usual ADM extrinsic curvature. Let $\Theta=E^i_i$, $\rho=T_{00}$, $s_i=T_{0i}$ and $S_{ij}=T_{ij}$. The full spatial equations in mixed indices are

$$
{}^{(3)}R+\Theta^2-E^i_j E^j_i=2\rho,\qquad
D_j E^j_i-D_i\Theta=s_i,
$$

$$
\dot E^i_j=-{}^{(3)}R^i_j-\Theta E^i_j+S^i_j+
\tfrac12(\rho-S^k_k)\delta^i_j .
$$

Here $D_i$ is the spatial covariant derivative. These equations show why specifying the density and momentum at one instant still leaves a stress-dependent evolution. For conventions see [Gourgoulhon, 3+1 Formalism](https://arxiv.org/abs/gr-qc/0703035).

In spherical symmetry use $ds^2=-dt^2+L^2dr^2+R^2d\Omega^2$, $A=\ln L$, $B=\ln(R/r)$, $J=\dot A$, $V=\dot B$, $\Gamma=R'/L$, $K=(1-\Gamma^2)/R^2$, $W=V^2+K$. The [Misner–Sharp energy](https://arxiv.org/abs/gr-qc/9710089) obeys $2Gm/R=R^2 W$. Let

$$
T=(\dot X^2+\epsilon y\dot F^2)/2,\quad
G_s=(X'^2+\epsilon y F'^2)/(2L^2),\quad
s=T_{0r}/L=(\dot X X'+\epsilon y\dot F F')/L .
$$

Then $\rho=T+G_s+\mathcal V$, $p_r=T+G_s-\mathcal V$, $p_t=T-G_s-\mathcal V$. The mixed Einstein equation gives $\dot\Gamma=-Rs/2$. The radial and time equations give

$$
\dot V=-\tfrac32 V^2-(K+p_r)/2,\quad
\dot J=-J^2+W-\rho/2+p_r/2-p_t,\quad
\dot K=-2VK+\Gamma s/R .
$$

For each scalar $\phi$, $\Box\phi=-\ddot\phi-(J+2V)\dot\phi+L^{-2}[\phi''+(2/r+2B'-A')\phi']$. At the origin use even parity and replace the spatial bracket by $3\phi''$. The constraints monitored during free evolution are

$$
W'=(\rho-3W)R'/R-LVs,\qquad
V'=(J-V)R'/R-Ls/2,\qquad
\Gamma^2+KR^2=1 .
$$

On the initial flat slice, set $L=1$, $R=r$, $K=0$ and choose the expanding root. Iterate $V^2=r^{-3}\int_0^r(\rho-\tilde r V s)\tilde r^2 d\tilde r$ five times from FLRW, with $V(0)^2=\rho(0)/3$. Then $J=(\rho-V^2)/(2V)$. Only the perturbation is integrated numerically. The Hamiltonian and momentum equations are both used. There are no independent gravitational-wave polarizations in this reduction. Geodesic slicing would have to be revisited at a caustic.

The two future radial null expansions are $2(RV\pm\Gamma)/R$. A future-trapped round sphere requires both negative. A large expanding cosmological sphere can have both positive. The code tracks the minimum outgoing numerator and maximum ingoing numerator across all radii and times. Positive outgoing numerator suffices to exclude a future-trapped round sphere on the sampled grid. It cannot exclude an event horizon determined by the later spacetime.

## Why the open system does not have a unique answer

If the prescribed thermal squared mass $M_T^2$ is included in the potential as $\epsilon u M_T^2/2$ and friction is $\gamma\dot F$ in the chosen local rest frame, the on-shell divergence of the resulting scalar stress is

$$
\nabla^\mu T^{\rm scal}_{\mu\nu}
=\epsilon y\gamma\,\dot F\cdot\partial_\nu F
-\epsilon u\,\partial_\nu M_T^2/2 .
$$

This assigns the thermal interaction energy to the scalars. Another split must change the recipient consistently. The lower time component has the opposite sign to an energy gain. There is spatial momentum transfer even for spatially uniform temperature. The contracted Bianchi identity requires an equal opposite divergence in the recipient. The global heating table gives neither this local tensor nor its pressure and transport law.

A direct nonuniqueness test follows from the mixed expansion equation. At the same initial recipient density $d$ and zero flux, two isotropic stress choices $p=0$ and $p=d/3$ satisfy identical initial gravitational constraints. Their instantaneous $\dot E^i_j$ differ by $-d\delta^i_j/6$ (radiation minus dust). Even an identical instantaneous transfer rate cannot resolve that freedom. This example demonstrates missing information, without selecting either as a physical top-quark model.

A closed extension needs a local distribution or fluid equation, its initial state, the friction frame, a thermal mass tied to that same state, and energy and momentum exchange with the opposite divergence. One must also specify the geometry and free tensor data in 3D. Until then a choice of thermal pressure, compensation mechanism or extra medium constitutes additional physics. The gravity calculation here uses the closed scalar sector.
