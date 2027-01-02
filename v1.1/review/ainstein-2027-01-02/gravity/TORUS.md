# Initial tidal gravity in three dimensions

Use the [eight conditional preparations](../swing/README.md) at $\nu=19.27$, side 16, seeds 1 through 8. Only the older fixed-expansion sensitivity runs use the heat and friction prescriptions. The initial gravity solve uses the closed stress in [the derivation](DERIVATION.md). The spectrum and preparation conditions depend on the linear background, independent of the top-mass fit. The gravity stress uses the fit for input 172.52. The [solver](torus.py) retains the four Higgs components and uses the same Fourier coefficients on odd grids of size 33 and 49 to avoid a Nyquist derivative ambiguity.

## An obstruction before evolution

Integrate the ADM momentum constraint over a flat periodic three-torus. The integral of a divergence vanishes. For spatially homogeneous X, the mean of $s_i/\epsilon=\sum_a P_a\partial_i F_a$ must therefore vanish, where the initial canonical momentum is $P_a=y\dot F_a$. This condition is independent of the choice of expansion tensor on that slice. It applies even to an arbitrarily small nonzero source. A general curved torus, a nonperiodic local patch or an additional compensating source is a different initial-value problem.

The actual eight means have magnitudes from 0.00424 to 0.00892 in these scaled units. The original draws are legitimate for a nongravitating periodic simulation. They require further specification for gravity.

## A reproducible choice of initial state

Hold all $F_a$ fixed. Write z for the independent cosine and sine coefficients of the momenta in units of their original Gaussian standard deviations. The three mean momenta in scaled units are $Mz$. Each Fourier mode contributes $k_i(F_{\sin}P_{\cos}-F_{\cos}P_{\sin})/2$ per component. Let C contain the momentum columns of the seven linear constraints in box.py. These are four conditional field values and three derivatives of the first component of the filtered linear target. The least Euclidean change to z with $C\delta z=0$ and $M(z+\delta z)=0$ is

$$
N=M[I-C^T(CC^T)^{-1}C],\qquad
\delta z=-N^T(NN^T)^{-1}Mz .
$$

This is a conditional change of momenta at fixed fields. It does not supply a probability weight for the fields in a new ensemble. Physical RMS momentum changes by 1.92–4.17% in the sense $\|\delta P\|/\|P\|$. The largest remaining mean is below $1.4\times10^{-17}$ in scaled units. Other ways to compensate are possible.

## Solving the constraints

Choose zero free transverse-traceless initial shear. Write $E_{ij}=\Theta\delta_{ij}/3+\sigma_{ij}$ and solve

$$
\Theta=+\sqrt{3\rho+3\sigma_{ij}\sigma_{ij}/2},\qquad
\partial_j\sigma_{ij}=s_i+2\partial_i\Theta/3 .
$$

Take $\sigma_{ij}=\partial_i W_j+\partial_j W_i-2\delta_{ij}\partial_kW_k/3$. For each nonzero Fourier vector q, invert the divergence by multiplying the source by $-(I-\hat q\hat q^T/4)/q^2$. The constant part of W is zero. Four iterations alternate the trace and shear. Compute the trace perturbation by rationalizing the difference of square roots. Subtract homogeneous stress and scale the perturbations by $\epsilon$ before checking residuals. Across 16 runs, maximum absolute residuals divided by the peak source perturbations are below $5\times10^{-16}$ for the Hamiltonian and $4\times10^{-15}$ for momentum. These are residuals of the discrete spectral system. They do not bound continuum or model error.

## The instantaneous tensor and tidal response

On this flat slice the electric and magnetic Weyl tensors and the nonzero-mode transverse-traceless (TT) rate of expansion follow from Gauss–Codazzi and the spatial Einstein equations. Up to orientation of the magnetic part,

$$
\mathcal E_{ij}=[\Theta\sigma_{ij}/3-\sigma_{ik}\sigma_{kj}-S_{ij}/2]^{\rm TF},\quad
\mathcal B_{ij}=\varepsilon_{(i}{}^{kl}\partial_k\sigma_{j)l},\quad
(\dot E^i_j)^{\rm TT}=[S^i_j-\Theta\sigma^i_j]^{\rm TT}.
$$

TF removes the trace. For TT, use $P=I-\hat q\hat q^T$, project $A\mapsto PAP-P\,{\rm tr}(PA)/2$, and discard the zero mode. Only $\epsilon y\partial_iF\cdot\partial_jF$ contributes to the stress after either projection. The TT rate refers to the mixed expansion in the initial Cartesian frame.

| Initial spatial RMS Frobenius norm, in units of the swing mass squared | Minimum | Maximum |
|---|---:|---:|
| Electric Weyl | 2.577 × 10⁻¹¹ | 2.922 × 10⁻¹¹ |
| Magnetic Weyl | 1.645 × 10⁻¹¹ | 1.763 × 10⁻¹¹ |
| TT expansion rate | 1.400 × 10⁻¹¹ | 1.539 × 10⁻¹¹ |

[Initial data and results](torus.csv) agree between grids within $10^{-9}$ relatively in these three norms. The TT source is nonzero even though no free initial TT shear was supplied. These values describe the initial slice. A gravitational-wave spectrum or a late-time tidal response would require evolution.

## Sensitivity of the old prescribed-expansion benchmark

The [paired replay](sensitivity.py) uses the original swing packet's full matter setting at $48^3$, step 0.025, prescribed homogeneous expansion, contact shift, damping and heat. It tests sensitivity to the preparation choice alone. Seed 6 stays below the field cutoff in both cases through 80. The other seven cross in both, with changes of zero or one time step. See [all 16 runs](sensitivity.csv). The metric solved above is not evolved in these controls. These are conditional stress tests, with no estimate of cosmological frequency.
