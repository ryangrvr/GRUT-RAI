# Initial data, the time shift and an independent check

## Background and preparation

Use [the book's inflation and modes appendix](https://github.com/ryangrvr/GRUT-RAI/blob/55f2669a5a71663a0cbbd0bc415fc79254b2f477/book/GRUT_V1.md), the potential and initial state of [shake.py](https://github.com/ryangrvr/GRUT-RAI/blob/55f2669a5a71663a0cbbd0bc415fc79254b2f477/code/shake.py), and the scalar kernel in [the prior packet](https://github.com/ryangrvr/GRUT-RAI/tree/5dd4448536f25acc02bc35dee4bdb3f375f2e403/v1.1/review/ainstein-2027-01-02/swing). Time is in inverse swing masses. The reduced Planck mass sets the unit of the canonical swing X. Set a = 1 at the end of inflation. The initial roll starts at X = −4.2 with zero velocity. Integrate forward to ε_H = 1. Write v = dX/dt and u = v/H, with ε_H = u²/2. The potential is

$$
U(X)=\frac{3}{4(1+e^2)}
\left[\sinh\left(\sqrt{2/3}X+\operatorname{asinh} e\right)-e\right]^2,\quad e=90 .
$$

In [spectrum.py](spectrum.py) the flat-slice fluctuation Q follows the single-field reduction of [Eqs. 24–26](https://arxiv.org/pdf/astro-ph/0106022#page=13) with the full mass term. In reduced Planck units,

$$
\ddot Q+3H\dot Q+\left[\frac{K^2}{a^2}+U_{XX}
-\frac1{a^3}\frac{d}{dt}\left(\frac{a^3v^2}{H}\right)\right] Q=0.
$$

The last derivative is (3+ε_H)v² + 2v(dv/dt)/H. At the early start set Q = 1/(a√(2K)) and Qdot = (−H−iK/a)Q. These are finite-time positive-frequency data for aQ. The overall conversion to Planck units is applied once at sampling. For modes that have not exited by the end, there is no exit time on the inflationary history. For the common primary handoff use five e-folds before the end and compare six. The smallest starting K/(aH) is 65.1. The independent curvature calculation below uses the book's five e-folds before **each exit** where one exists.

At the end, rotate the common complex phase so Q is real and positive. Let q = |Q|, p = Qdot in that phase. For each representative of a ±K pair, take G₁,G₂ independent complex draws whose real and imaginary parts each have unit variance. The Fourier-series coefficients of the classical field and velocity are

$$
(z_K,\dot z_K)=\frac{m_\chi/M}{\sqrt{2 L^3}}
\left(qG_1,\ \Re(p)G_1+\Im(p)G_2\right)
$$

with conjugate coefficients at −K. This reproduces the symmetrized field, velocity and cross covariance. The factor mχ/M is 3.3 × 10¹³ / (2.435 × 10¹⁸). At a = 1 the momentum used in the solver equals the velocity. The default handoff uses Qdot. A separate control subtracts the lapse contribution v²Q/(2H). Use NumPy default_rng with the integer sequence [20270102,L,seed]. The Higgs draws are unchanged. Exclude the zero mode. Use 514 signed vectors for 0 < K ≤ 2 on side 16. On side 32 add only the six lowest signed modes to the tiled Higgs state. This isolates newly admitted wavelengths.

The [mode table](spectrum.csv) has maximum deviation of the normalized Wronskian from one below 2 × 10⁻⁹. Summing variances on side 16 gives an RMS of 3.648944 × 10⁻⁶. On side 32 the single long shell gives 1.884952 × 10⁻⁶. Starting one e-fold earlier gives 3.648955 × 10⁻⁶ and 1.884693 × 10⁻⁶. These are theoretical RMS amplitudes for the specified cutoffs, not fitted values.

## Removing the common time shift

[clocks.py](clocks.py) independently evolves the comoving curvature R with Q = u R. At the same starting time for the doubled-box mode, the two solvers agree in complex Q and Qdot after phase alignment to relative error below 5 × 10⁻¹⁰. The evolution can be written

$$
\frac{d}{dt}\left(a^3 u^2\dot{\mathcal R}\right)
=-K^2 a u^2\mathcal R .
$$

For the field at equal density, use the linear constraints and time slicing reviewed by [Malik and Wands, sections 6–9](https://arxiv.org/pdf/0809.4944). In spatially flat gauge the lapse perturbation is A = vQ/(2H). The proper velocity perturbation is Qdot − vA. Thus

$$
\delta\rho=v(\dot Q-v A)+U_X Q,\quad
\dot\rho=-3Hv^2,\quad
Q_\rho=Q-v\frac{\delta\rho}{\dot\rho}.
$$

Substituting Q = u R, the background equation and dH/dt = −v²/2 cancels the common shift exactly at linear order,

$$
Q_\rho=\frac{u}{3H}\dot{\mathcal R},\qquad
\delta v_\rho=\dot Q-v A-\dot v\,\frac{\delta\rho}{\dot\rho}.
$$

The proper velocity on this slice obeys v δvρ + U_X Qρ = 0. The [density control](density.py) uses the same Gaussian coordinates with those two projected complex amplitudes. It changes only the swing data supplied to a scalar solver with prescribed expansion. This is a diagnostic, not a fully gauge-invariant evolution of a coupled system.

## Why the leading term is quadratic

For the growing adiabatic solution in the long-wave limit, R approaches a constant and the decaying homogeneous velocity is negligible at the endpoint. Integrating the curvature equation gives the leading equal-density fraction at the end, with a_end = 1,

$$
\left|\frac{Q_\rho}{Q}\right|\sim
C\left(\frac{K}{H_{\rm end}}\right)^2,\qquad
C=\frac{H_{\rm end}}{3u_{\rm end}^2}\int^{t_{\rm end}} a(t)u(t)^2\,dt .
$$

This assumes a sufficiently long prior attractor era for the wavelengths considered. The numerical integral starts at the pinned beginning of the roll. [coefficient.py](coefficient.py) uses only the background. Four Simpson resolutions give C = 0.08939534 to eight decimal places. The independently evolved modes span K/H_end from 0.81252 down to 1/1024. The latter gives 0.08939562 after dividing the fraction by (K/H_end)². [precision.py](precision.py) uses a consistent endpoint to avoid subtracting almost equal field shifts with slightly different background solvers. At the smallest wave number the direct fraction is 8.52543 × 10⁻⁸ and the subtraction in [clocks.csv](clocks.csv) gives 8.52646 × 10⁻⁸. The figure uses the latter table. This is an application of single-field adiabatic evolution, not a unique prediction of GRUT.

## Phase alignment and outcome rule

[aligned.py](aligned.py) uses the fourth-order lattice dispersion and the exact linearized kick and drift times of the swing kernel. At the origin a linear combination of the whitened initial cosine coordinates determines z at target time T. Sine components vanish at that site in a homogeneous background. If the row is b(T), the two extremizers on a sphere of radius ν are ±ν b/|b| by Cauchy–Schwarz. Choose ν = 19.27 to stress the response at the same numerical signal level as the Higgs preparation. This is a selected displacement, without a probability interpretation. At 16.75 the linear maximum is 1.134 × 10⁻⁵. At the original first hits of seeds 1 and 7 it is 8.238 × 10⁻⁶ and 7.561 × 10⁻⁶. The nonlinear, two-way calculation lands within 1% of each target. This optimization concerns one site at one specified time, not the best possible Higgs history.

[evolve.py](evolve.py) keeps reciprocal feedback on, matches the static quartic once as in the preceding packet and uses the original core radius 3. The first column named first is the first core hit of 20. A return requires reaching 20 and subsequently staying below 10 in the core from t = 60 through 80 without hitting the global stop of 100. The sample diagnostics use the first global hit or the end when absent. A missing time is −1. A coarse difference would need to persist at both smaller step and higher spatial resolution before counting as a rescue. The calculations do not justify a cosmological extrapolation.
