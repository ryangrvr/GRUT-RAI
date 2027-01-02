# What the calculations settle

**Working conclusion · 1 January 2027.** Version 1 has a reproducible numerical core. Its cleanest forecast to test is the ripple strength at a specified tilt. A proof now sharpens the twelve-generator claim, and a cancellation reduces the scope of a proposed explanation for the excess of matter. Neither result selects a new law of nature.

## 1. What was checked

The release manifest verified 175 entries. Two complete runs of the release checker each accepted 34 required links, preserved the open failure with the large-$e$ tilt and rejected 784 altered values plus 10 reviewer examples. The checker sampled 197 out of 2,116 counted numbers. The reported finite-grid ratios 0.948 and 0.973 both miss the 2% requirement. Only the extrapolation to 0.998 passes. The calculation of the sky likelihood from raw data and the full high-resolution lattice campaign were outside this check.

A second distinction concerns A2. The book uses a universal no-zero-divisor rule in the first three doublings and a restriction on allowed changes at the fourth. The working draft makes that reading explicit. If A2 was intended to apply to every element of the entire fourth algebra, the displayed zero-divisor example contradicts it. The draft does not propose a new multiplication law.

## 2. Twelve generators, conditionally

The proof in V.3.3 counts orbit dimensions. It requires the fifteen-generator action on the specified sixteen-dimensional complex representation. A vector with any color component has an orbit of dimension at least five under color alone. If both colorless doublets are occupied and no color is present, the orbit has dimension six. A single colorless doublet has orbit dimension three. This exhausts nonzero vectors. Hence the maximum stabilizer has dimension twelve and is attained precisely in the last case. The ray maximum is thirteen.

The exact rank examples in stabilizer.log distinguish both cases, including a colorless vector with components on both sides, where only nine generators survive. The proof supplies a consequence of A6. It leaves the choice of A6 itself open. It also does not select the number of families.

## 3. A restriction on the two-doublet matter proposal

The possible extension in names_one.py gives every channel the same underlying antisymmetric family matrix. The matrices here omit the common norm. Write $Q$ for the quark enhancement squared, $t=4(1+Q)$ and $b=2(Q-1)$. In the order used by the release,

$$
T_u=2I+\sqrt 3\,\sigma_y+\sigma_z,\quad
T_d=2I-\sqrt 3\,\sigma_y+\sigma_z,\quad
T_\nu=4I-T_u,\quad T_\ell=4I-T_d.
$$

Thus $T=Q(T_u+T_d)+T_\nu+T_\ell=tI+b\sigma_z$. Put $B=x\sigma_x+y\sigma_y+z\sigma_z$ for the unit traceless direction of the mass-squared matrix. In the ordered mass basis $B'=\operatorname{diag}(-1,1)$. Expanding the trace in that basis proves the first equality below, and multiplying Pauli matrices proves the second.

$$
\operatorname{Im}[(T_\nu')_{12}T'_{21}]
=\operatorname{tr}(B[T,T_\nu])/(4i)=\sqrt3\, b x.
$$

All four channel matrices become real symmetric under the same diagonal rephasing. A real linear combination of them and their symmetrized products does too. Orthogonal diagonalization of such a mass operator leaves the channel matrices real, so the displayed source vanishes. This remains true if real coefficients run with energy. It covers neither arbitrary additional flavor structures nor all possible loop contributions. The formula is for nondegenerate masses and the specified decay source. Exact degeneracy requires a different treatment.

**How large could the coefficient be if a new mixing were allowed?** The two opposite numerators meet opposite mass denominators in the near-degenerate expression. For equal production and equal leading mass factors the average normalized coefficient, up to an overall sign convention, is

$$
C=\frac{\sqrt3\, bxt}{t^2-b^2z^2},\qquad
|C|\le\frac{\sqrt3\,|b|}{t}.
$$

Indeed $|x|\le\sqrt{1-z^2}\le1-z^2/2$ and $b^2/t^2\le1/4$. At $Q=1.26^2$ the bound is 0.196660. The two orientations $x=\pm1$ saturate the bound with opposite signs. The other two coordinate axes give zero. The old favorable mixture already maximizes this particular coefficient. Searching for another orientation cannot improve the bound within this approximation.

The exact expressions were checked by direct diagonalization for 4,096 axes and three weights per axis. The largest absolute discrepancy was $1.25\times10^{-14}$ after rounding up. During implementation an initial sign error in the mean branching formula failed the numerical test. The corrected result used in matter.py is $[2t+bz(\sqrt3 y+z)]/(t^2-b^2z^2)$.

### Size and time scales

The archived electron–muon estimate uses $M=10^{12}$ GeV, $m_\chi=3.3\times10^{13}$ GeV, $k=1.3$, $T=4\times10^{10}$ GeV, $Y_{\nu_R}=2.45\times10^{-10}$ and no cancellation in the loop bound. It gives a coupling of $3.6965\times10^{-5}$. Substitution in the same yield estimate gives a maximum fractional squared-mass separation of about $6.45\times10^{-6}$, a mass separation of about $3.22\times10^{-6}$. This is the origin of the rounded “one in 200,000” statement about squared masses. It is a requirement under the benchmark, with no mechanism to select that separation.

For an additional diagnostic, retain the same masses and set both new curvature couplings to zero. Use the two-body phase space from different_matter.py, the quark enhancement in the total width, and a visible entropy denominator. At the favorable orientation the branching fraction into the neutrino channel is $p=2/t=0.19323$. Half the energy in that channel goes into right-handed neutrinos on average. Immediate decay gives $N_{\mathrm{eff}}=3.11493$ compared with the V1 leading value 3.10581. The parents have $\gamma=16.5$ and $\Gamma/(\gamma H)=0.0172$ at the nominal production time. Immediate decay is a poor time approximation.

To isolate the effect of delay, start at $a=1$ with an instantaneous injection of freely propagating parents. Use $f$ for their initial energy share, $\gamma_0$ for their initial Lorentz factor, $u=\sqrt{1+(a^2-1)/\gamma_0^2}$, survival $S=\exp(-\tau)$ and radiation deposit $A$ in units of the initial parent energy with radiation redshift removed. Then

$$
\frac{d\tau}{d\ln a}=\frac{\Gamma}{H\gamma},\quad
\gamma=\frac{\gamma_0 u}{a},\quad
\frac{dA}{d\ln a}=uS\frac{d\tau}{d\ln a},\quad
H=\frac{H_i}{a^2}\sqrt{1-f+f(A+Su)}.
$$

At $\tau=40$ the calculation gives $A=1.04981$ and $N_{\mathrm{eff}}=3.11536$. The small shift from prompt decay here is understandable because much of the energy still redshifts like radiation. Gauge scattering of the heavy doublets, production over time, washout, finite-temperature masses, quantum coherence and flavor transport are omitted. Neither number can be used as a revised cosmological forecast. For background see [Dick et al.](https://arxiv.org/abs/hep-ph/9907562), [Heeck, Heisig and Thapa](https://doi.org/10.1103/PhysRevD.108.035014) and the general [geometric treatment of CP in two-doublet models](https://arxiv.org/abs/0707.3344). The GRUT coefficients and restrictions above were calculated here.

## 4. A curve and a chosen interval

The release mode run reproduced its archived text exactly. Its five frozen comparisons at $k=1.3$ differ by at most about 0.00005 in $r$, at the displayed precision. The new solver integrates the two complex modes together and uses the analytic logarithmic derivative of $z$. The scalar amplitude fixes the energy scale. Both calculations use the V1 potential and thermal assumptions. They share physical assumptions even though they use different code.

The release uses visible radiation density in the last expansion term of the pivot matching. If the total density there includes the decoupled wave, $\rho_{\mathrm{rh}}=\rho_{\mathrm{vis}}/f_{\mathrm{vis}}$, the explicit shift at fixed background is $-\ln(f_{\mathrm{vis}})/3$. The entropy term continues to use visible temperature. The comparison below includes iteration of the pivot.

| Case at $e=73$, $k=1.3$ | $N_*$ | $n_s$ | $r$ |
|---|---:|---:|---:|
| Visible density, modes started five e-folds before crossing | 52.186989 | 0.97617098 | 0.00558891 |
| Total density, same start | 52.194053 | 0.97617777 | 0.00558800 |
| Total density, six e-folds before crossing | 52.194061 | 0.97617753 | 0.00558801 |

Numerical digits are supplied to compare runs. They do not represent physical precision. The $e=73$ point was already in the V1 check folder. What is added here is a second integration, the expansion sensitivity check and targeted survival tests. For the transverse Hartree approximation the two resolutions use $(n_k,\Delta t)=(160,0.01),(320,0.005)$ and the release running-coupling reference mass. The scalar lattice uses $64^3$, $L=20$, seeds 1 and 2, and $m_\chi=3.74\times10^{13}$ GeV. At $k=1.3$ the field survived both time windows. At $k=1.8$ and the central top mass both Hartree runs failed at 24 and the lattice runs at 19.81 and 20.34. Finite runs do not prove survival until thermalization.

The expanded grid uses total density, 16 values of $e$ and five Higgs couplings. PCHIP interpolation was confined to the sampled tilt range. The three unavailable entries at 0.963 stay blank. The largest of the 22 available differences was $6.125\times10^{-5}$ rounded up, against $3\times10^{-4}$ allowed. The tables are modes.csv and forecast_check.csv in the audit directory. This is a numerical consistency check, with no new measurements and no claim of a global bound. The full V1 forecast still stands or fails as published. A physical selection of its upper tilt edge remains open.

## 5. The next decision

Before another yield scan, calculate the heavy-sector mass corrections permitted by a specified extension including the already measured flavor matrices. Retain independent phases and counterterms explicitly. Check whether complex conjugation combined with a field redefinition still makes the relevant matrices simultaneously real. A new term whose sign is free would leave the sign of the surplus unexplained. A nonzero invariant of fixed sign would justify a transport calculation that predicts both the surviving asymmetry and the radiation count. A zero result closes only the tested mechanism.
