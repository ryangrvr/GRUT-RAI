# A local sufficient condition for growth

The goal is to decide whether any signal from outside a patch could prevent its field reaching a specified large value in the unregulated model. This is a **conditional comparison for a continuum restart** from specified data. It does not prove that the original discretized history converges to those data, that a physical bubble expands, or that the universe is lost.

## Result

At k = 1.13, top input 172.52, side 16, the original and fresh groups produced 14 first hits. I reconstructed each at its first sampled hit of 20 and repeated eight of those calculations with different discretizations. The same local comparison works for all 22 restarts, with either of two choices of momentum timing.

* At radius 0.45, all pass a common sufficient condition for reaching |h| = 100 somewhere in the cone in less than 0.44549 conformal time.
* A follow-up with finer enclosures and patch-specific data bounds works up to |h| = 1,000, the default numerical guard in the pinned rare.py. The least time margin is over 0.0099. The two radii were chosen after seeing the profiles. The higher threshold is a mathematical continuation of the assumed force.

The two early dispersing pulses and the lighter top first-hit cases examined in the [floating-point search](cone.csv) fail to satisfy the same simple sufficient test over the scanned radii. Failure is inconclusive. A negative margin or an infinite upper time is never a prediction of recovery.

## Comparison argument

Use the branch equations in three spatial dimensions. Let a be the scale factor, y the normalization in the wave equation, η conformal time, z = a√y and U = z F for the four-component field F. Then |h| = |U|/a. Let e be the fixed unit direction of F at the central maximum at restart. For Q = e·U and a prime denoting conformal time differentiation, the undamped equation is

$$
Q''-\Delta Q = [G(\eta)-\lambda(|h|)|U|^2]Q,
\qquad G=z''/z-a^2 c_m/y-w_T.
$$

Here w_T is the comoving thermal mass squared from the branch. This follows by substituting U into the equation for canonical momentum P = a³ y dF/dt. The top damping is off in the field range used below. Work up to the first guard and assume the model admits a regular solution over that interval. The comparison also applies to sufficiently regular mild solutions satisfying the wave integral identity.

On a ball of comoving radius R at restart, assume Q ≥ q and Q′ − |∇Q| ≥ p > 0. On its shrinking ball of radius R − τ, with τ elapsed conformal time, the free wave is the spherical average of

$$
Q_0(x+\tau\omega)+\tau[Q'_0(x+\tau\omega)+\omega\cdot\nabla Q_0(x+\tau\omega)].
$$

This identity follows by writing the radial equation for radius times the spherical mean, which satisfies the one-dimensional wave equation. Thus the free part is at least q + pτ. The source contribution integrates spherical means of the right-hand side with nonnegative weight τ − s on spheres of radius τ − s. All required points at time s are inside the ball of radius R − s.

If G ≥ −B, −λ ≥ l > 0 and Q ≥ q with l q² > B, the source is at least f(Q) = l Q³ − B Q, since |U| ≥ Q. This function is positive and increasing on that range. Continuity and the free bound keep Q ≥ q. Iterating the positive integral kernel starting at q + pτ bounds Q from below by the solution u of

$$
u''=l u^3-Bu,\qquad u(0)=q,\quad u'(0)=p.
$$

Start the iteration at q + pτ and add the source integral of the preceding iterate to this same free bound at each step. The iterates converge before the finite target by local Lipschitz continuity and domination by the ODE solution. If a ≤ A, reaching u = A H forces |h| ≥ H at or before that time somewhere in the cone. The ODE energy integral gives the upper time test

$$
T=\int_q^{AH}\!\frac{du}{\sqrt{p^2+(u^2-q^2)[l(u^2+q^2)/2-B]}} < R.
$$

Before this bound expires, no outside data are needed. The argument is deliberately one-sided and does not say what happens after H.

## Force and background assumptions

For H = 100 use A = 4.45, B = 4.1, l = 0.00585, q = 50, p = 27. For H = 1,000 use A = 4.5, B = 4.2, l = 0.00580, q and p from [strong.csv](strong.csv). These satisfy q ≥ 45. In the latter test 10 ≤ |h| ≤ 1,000 until the guard. In the former the lower bound is 50/4.45. In both cases |cm/y| < 0.25 keeps the pair damping inactive since h² > |cm/y|/0.42. The code uses λ = c₀ + c₁ x + c₂ x² with x = log(h² + 10⁻⁶)/2. Assume c₀ ≤ −0.00436, c₁ ≤ −0.000756, 0 ≤ c₂ ≤ 0.000056. The convex polynomial upper bound is checked at both ends of [2.4,4.61] or [2.3,6.91] as applicable.

Let Hubble rate J and scale factor a₀ at restart be bounded above by the outward rounded columns of [envelope.csv](envelope.csv) divided by 10⁵ and 10⁴ respectively. The fitted coefficients, background and maximum w_T ≤ 0.151 are obtained numerically. The rational checks **assume** those envelopes. We have not performed interval integration of the background or a physical validation of the quartic fit.

For the pinned background with potential coefficient A₀ = 3/(4·8101), b = √(2/3), scalar x and velocity v, the Friedmann equation gives dJ/dt = −v²/2. Thus |v| ≤ √6 J₀, |sinh(b(x+x₀))−90| ≤ 181 J₀ = δ and a ≤ a₀/(1−a₀ J₀ R). This bounds |cm/y| by (6·1.13·90/8101)δ/2, and |dv/dt| by 3√6 J₀² + 2 A₀ δ b (91+δ). With D = d log z/dt = J + bv tanh(b(x+x₀))/2 ≥ 0, z″/z = a²(D² + JD + dD/dt). Use dD/dt ≥ −3J₀² − b |dv/dt|/2. [constants.py](constants.py) verifies the numerical inequalities with rational arithmetic, including a radius of 0.48 for the stronger test.

## Exact checks on rounded data

[center.py](center.py) exports projected Q and two Q′ arrays, rounded to hundredths and stored as integers in [patches.jsonl](patches.jsonl). At fixed direction e, Q′ = e·P/z + (z′/z)Q. The two choices use the preceding half-step momentum and the average across the pending kick. These define two different initial data sets. No exact identification with continuum momenta is assumed.

Use tensor-product cubic Hermite interpolation with centered nodal differences. In one dimension the Bernstein controls of a cell are f₀, f₀+(f₁−f₋₁)/6, f₁−(f₂−f₀)/6, f₁. Subdivide each axis dyadically and keep every subcell touching the closed ball. The derivative in each coordinate is quadratic along that coordinate. Elevate its degree to three, giving the same nonnegative partition of unity as Q′. By convexity of the norm, a lower bound on each coefficient of Q′ minus the norm of the corresponding gradient coefficient bounds the whole polynomial combination. Both checkers round gradient magnitudes up componentwise, and verify the final lower bounds by integer squaring. The extra rescaling in strong.py handles derivative differences with a one-unit rounding allowance per difference before degree elevation.

The ODE integrand decreases, so upper left sums work. Integer square roots round each reciprocal speed upward. The strong checker uses 65,536 intervals. All positive margins are checked before conversion to decimals. Radii are 0.48 except the three N = 64 seed 7 cases at 0.44. The computation concerns those interpolated data. Error in the physical law, starting distribution or preceding numerical evolution is outside the bound.
