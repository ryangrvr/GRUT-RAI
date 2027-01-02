# Existing swing calculation and checks

## The two-way force

Use the [branch scalar grid](https://github.com/ryangrvr/GRUT-RAI/blob/55f2669a5a71663a0cbbd0bc415fc79254b2f477/code/shake_grid.c) and [book equations 3–4](https://github.com/ryangrvr/GRUT-RAI/blob/55f2669a5a71663a0cbbd0bc415fc79254b2f477/book/GRUT_V1.md) as the starting point. Time is in inverse swing masses. Let x be the canonical swing in reduced Planck units measured from its minimum, X its homogeneous branch history, z = x − X, F the four real Higgs components in swing-mass units, and ε = (3.3 × 10¹³ / 2.435 × 10¹⁸)². With B = √(2/3), C = √(1+e²) and e = 90, define

$$
\beta=\sinh(Bx+\mathrm{asinh}\,e),\quad y=\sqrt{1+\beta^2}/C,\quad r=y|F|^2=h^2,
\quad U=A(\beta-e)^2,\quad A=\frac{3}{4 C^2},\quad D=\frac{3ke}{C^2}(e-\beta).
$$

The prescribed heat mass squared is W. Put M = D + W + λ(r) r. Use the running quartic in the **force**, as in the branch. A primitive with the same force has ∂V/∂r = M/2. Writing the derivative of a naive λ(r)r²/4 instead would introduce an extra term. Under the test convention the fitted quartic is the relaxed one, so the fixed-swing coefficient receives [the static correction](../medium/README.md) δ = 3 k² e² ε / C² once. The unshifted control omits it. This is classical matching at the assumed scale, without a loop-level matching calculation.

With an overdot denoting time, a subscript x an ordinary derivative and H the background expansion rate, the conservative parts of the equations are

$$
\partial_t(a^3 y\dot F)=a\nabla\!\cdot(y\nabla F)-a^3yMF,
$$

$$
\ddot z+3H\dot z-\Delta z/a^2+U_x(X+z)-U_x(X)
=\frac{\epsilon}{2}\left[
y_x(|\dot F|^2-|\nabla F|^2/a^2)-D_x r-y_x|F|^2 M\right].
$$

Subtracting the homogeneous equation avoids seeding z with the residual error of two background solvers. The external loss factor multiplies the Higgs momentum during the kick, with force weight (1+loss)/2 and pair threshold from the reference table. W enters the potential as a prescribed coefficient multiplying r. The heat and damping are not a closed energy sector.

The [kernel](swing.c) uses a periodic fourth-order spatial stencil. For each one-sided link displacement of one or two cells use weights 4/3 and −1/12, endpoint-average y and a squared difference divided by twice the spacing squared. Varying this discrete energy gives the flux and a reciprocal source with one quarter of the two-sided weighted sum of squared differences. All fields are in double precision. The kick updates momenta, then a half swing drift, a Higgs kinetic drift and another half swing drift advance the fields. The middle drift also updates the swing momentum because 1/y depends on the swing. The first kick is a half step. The small difference formulas use fifth and sixth order expansions in Bz for sinh and cosh with a stop at |z| ≥ 0.001. The benchmark maxima are below 10⁻⁶. The local control removes only the swing Laplacian. The omit_kinetic control removes the two derivative sources on the right while retaining normalization in the potential. These controls break parts of the physical coupling intentionally.

[Energy test](energy.py) · [Values](energy.csv). On a static lossless box at the minimum, use constant quartic, ε = 10⁻⁵ to resolve exchange and a final half kick. Independently sum the discrete energy. Relative total error falls from 2.503 × 10⁻⁵ to 3.912 × 10⁻⁷ in three step halvings. The largest reverse-integration discrepancy is below 5 × 10⁻¹⁵. This checks implementation in a conservative limit.

## A cancellation that fixes the sign of the kinetic source

Take no expansion, damping, thermal term or quartic, at the swing minimum. Use a standing wave F₁ = cos(x₁/2) cos(t/2) with all other components zero at leading order. Write α = Be/C. At the minimum y = 1, y_x = α, D_x = −3kα and U_xx = 1. The spatial means of F₁² and its time-minus-space derivative square are (1+cos t)/4 and −cos(t)/8 respectively. Thus at first order

$$
\langle\ddot z+z\rangle=\epsilon\frac{\alpha}{8}
\left[3k+(3k-\tfrac12)\cos t\right].
$$

From zero data, the constant part gives a factor 1−cos t and the resonant part gives t sin(t)/2. The resonant coefficient changes sign at k = 1/6. This is the same zero as in the book’s leading decay formula. A nonresonant response remains. [Standing-wave test](standing.py) at t = 8.5π gives the following [results](standing.csv) for the coefficient after removing the constant-source solution.

| k | Expected | 12³ | 24³ | 32³ |
|---|---:|---:|---:|---:|
| 0 | −0.5 | −0.499794 | −0.499987 | −0.499995 |
| 1/6 | 0 | 0.000606 | 0.000038 | 0.000011 |
| 1.13 | 2.89 | 2.892917 | 2.890186 | 2.890051 |

This example is a calibration of the response and the relative sign. It does not assert exact cancellation in a time-dependent background.

## Finite-time amplification

For the linear operator let m² = U_xx(X) and write the forcing as εJ. Let R² be the spatial mean of ż² + z² + |∇z|²/a². After integration by parts, R times its derivative has contributions −3H〈ż²〉, −H〈|∇z|²〉/a², (1−m²)〈zż〉 and ε〈Jż〉. The largest eigenvalue of the two-variable quadratic part gives

$$
\dot R\le \gamma R+\epsilon\|J\|_{\rm rms},\quad
\gamma=\frac{\sqrt{9H^2+(1-m^2)^2}-3H}{2}.
$$

From zero data, the gain for ε times a maximum RMS forcing is G(T) = p(T)∫₀ᵀ dt/p(t) where p(t) = exp(∫₀ᵗ γ ds). [Quadrature](gain.py) gives 43.409 at t = 25. The last two columns in [bounds.csv](bounds.csv) only concern the direct path J = −D_x r/2 followed by ΔD ≈ D_x z. Its coefficient estimate ε max|D_x|² G/2 is 4.47 × 10⁻⁸ at t = 25. This excludes the kinetic source and is an RMS estimate. The pointwise test below includes that source.

## A local estimate allowing coherent focusing

On the discrete lattice write p for the canonical momentum of z and Wⱼ for the Fourier stiffness including the kick interval. It uses U_xx(X) and the nonnegative symbol of the spatial operator. Define d as the time step divided by the midpoint scale factor cubed. Apart from roundoff a step can be written

$$
p_* = p-W_j z + I_j,\qquad
z_{\rm next}=z+d p_*+d K_j/2,\qquad p_{\rm next}=p_*+K_j .
$$

I contains the direct D derivative, y derivative in the potential, gradient source and nonlinear remainder from subtracting U_xx(X)z. K is the velocity source during the middle drift. [Instrumentation](instrument.py) records each of these five impulses' maximum absolute value over the whole box at every step. It does not change the equations.

Start at the target time with weights (u,v) = (1,0) for displacement and momentum. Going backward, I has transfer v+du and K has transfer v+du/2. Replace v by v+du, then u by u−Wⱼv. For a single mode, summing the absolute transfer times a³ times the kick interval gives the maximum displacement from a unit bounded acceleration. For a point in real space, inverse-transform each transfer before taking the sum of absolute values. Multiply by the relevant spatial peak of the impulse and sum over all steps and terms. This is the convolution triangle inequality. All points can contribute at once, including the uniform mode. [Implementation](focus_bound.py) uses a type-I cosine transform for even symbols and checks the normalization against a full complex inverse FFT.

Only the sampled first-hit endpoints are targeted. For the resulting displacement limit Z, use the maximum of |D_x| over X(T) ± Z times Z to estimate the direct mass change. These are floating-point estimates with a conditional algebraic bound, without interval rounding. The terms use the observed source envelopes. Changing the dynamics could change those envelopes. A direct-mass limit does not bound every kinetic effect or the sensitivity of a near-critical trajectory.
