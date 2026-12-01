# Internal travel and algebraic causal support

## Compare two threshold times

Use a prepared, saturated, written cycle of $M\ge4$ vertices in the PR #9 Hamiltonian. The initially disconnected exterior can be in any allowed state. This applies the PR #10 triangle-free cut bound with

$$
a(M,N)=\frac{\kappa\mu\nu}{6}\sqrt{\frac{M}{N-1}},
\qquad
\delta_{\rm freeze}(t)=a(M,N)|t|^3 .
$$

The comparison freezes the *presence* of the cycle edges. Their $m,b,r$ stages can still change. Until the first opening, the only graph-changing term on this triangle-free region is weak removal of a reserved edge, and reaching its reserved stage requires two reversals. The bound is a norm comparison of the full and projected evolutions starting in the wholly written cycle. [PR #10 cut derivation](../relational_regulation_20261201/CAUSALITY.md)

For two preparations on this support with the same exterior state, the exterior receiver's trace distance is at most $2\delta_{\rm freeze}(t)$. The reference has exact separation, and the factor of two applies the comparison to both inputs. This covers a joint exterior receiver at fixed dynamics. It does not allow interventions that open the cycle before or during the test. At $\epsilon=0.10$,

$$
\tau_{\rm exterior}\ \ge\
\bigl(\epsilon/(2a(M,N))\bigr)^{1/3}.
$$

For the independent single-excitation internal preparation, let $\widehat p_{\rm in}(t)$ be the projected arrival probability in the chosen group. The full probability is at least $\widehat p_{\rm in}(t)-\delta_{\rm freeze}(t)$. Consequently a time at which this lower bound exceeds $\epsilon$ is an upper bound on $\tau_{\rm internal}$. Divide the two certified times to obtain a lower bound on $\mathcal R=\tau_{\rm exterior}/\tau_{\rm internal}$.

### Fixed-rate computations

The receiver is the group at cycle distance at least $\lceil M/4\rceil$ from the source. Both probe Hamiltonians are inherited from PR #9, with unit hopping. The presence-fixed computation keeps the stage ladders $m\leftrightarrow b\leftrightarrow r$ at $1/8$. The two probes have different arrival curves. Their first samples above 0.10 are equal on the declared grid, and the same sample is also certified for each of the two total system sizes.

| $M$ | Internal time upper bound | $\mathcal R$ lower bound, $N=4M$ | $\mathcal R$ lower bound, $N=M^7$ |
|---:|---:|---:|---:|
| 4 | 0.25 | 26.70 | 85.69 |
| 6 | 0.75 | 8.93 | 42.84 |
| 8 | 0.75 | 8.95 | 57.12 |
| 10 | 1.25 | 5.38 | 42.84 |

These certificates use measurements of the finite projected ring and inequalities for the full law. The largest exterior was not simulated. At fixed $N/M$, the exterior time guarantee stays of order one at fixed rates. These data and bounds give no growing-ratio claim at fixed density. If an internal linear-time upper bound with a uniform arrival margin extended to large $M$ in the presence-fixed model, then $N\gg M^7$ would suffice for the comparison error to vanish and for this ratio certificate to grow. The uniform internal upper bound at fixed rates remains open.

### A growing ratio under explicit parameter scaling

A separate controlled family permits a proof of growth. For its transport estimate freeze the original written records as well as edge presence. At site zero start one excitation on a cycle of length $M$, a multiple of 16. Both frozen-written probe Hamiltonians differ only by a constant, so they give the same probabilities. At $t=M/16$ with hopping strength one, measure the group at distance at least $M/16$.

On the infinite line at this time, put $x=2t=M/8$. The position distribution has characteristic function $J_0(2x\sin(\theta/2))$, obtained by Fourier evolution with dispersion $-2\cos k$. Expansion gives $\mathbb E[X^2]=x^2/2$ and $\mathbb E[X^4]=x^2/2+3x^4/8$. Applying the second-moment inequality for $X^2$ at half its mean bounds $\Pr(|X|\ge x/2)$ below by $1/(6+8/x^2)$.

Embed the cycle in an interval of the line with its closing edge across the endpoints. The two propagators from site zero agree in Taylor orders below $M/2$, since shorter words cannot reach a changed bond. Their state-vector difference is at most $2x^{M/2}/(M/2)!$. This exponentially small term also bounds the arrival contrast error. The frozen-written cycle probability in the group therefore eventually exceeds 0.16.

For the full model keep $\kappa=\mu=1/8$ and take $\nu_M=1/(4M^{3/2})$ and $N=M^5$. The first departure from the wholly written initial cycle consists of erasing one of its $M$ records, with total off-block norm $\nu_M\sqrt M$. A second Duhamel comparison bounds the interior probability error at $t=M/16$ by $1/64$. The full model still crosses 0.10 internally by that time. Meanwhile the triangle-free exterior bound gives $\tau_{\rm exterior}\ge c M^{7/6}$ at fixed threshold. This proves a ratio lower bound growing as $M^{1/6}$ in the controlled family. The code checks the frozen-written Fourier evolution and the finite certificates at $M=64,128,256,512$. This construction supplies a written cycle, an exterior whose size scales separately, and an erase coupling that depends on cycle size. Fixed local rates and spontaneous geometry require further results.

## What the interaction algebra determines

For a sender unitary $U$ and a receiver effect $B$, the difference in readout probability is

$$
\big|\operatorname{tr}\rho\,[U^\dagger B(t)U-B(t)]\big|
\ \le\ \|[B(t),U]\|.
$$

The norm is attained by some state if the maximization is unrestricted. An operational geometry must specify allowed states and operations, so its state-restricted response can be smaller. For commuting local factors at $t=0$, the first-order operator is proportional to $[[H,U],V]$ for local unitaries $U,V$ on the two factors.

For independent full finite matrix factors $i,j$, let $\mathcal E_i$ average conjugation by local unitaries on $i$. The connected part of the generator acting nontrivially on both factors is

$$
H_{ij}^{\rm conn}=(1-\mathcal E_i)(1-\mathcal E_j)H
=\int dU_i\,dV_j\, [[H,U_i],V_j]\,V_j^\dagger U_i^\dagger .
$$

Expanding the commutators gives the four terms of the two twirls. Since $\mathcal E_i H$ commutes with all $U_i$, and $\mathcal E_j H$ with all $V_j$, the double commutator depends only on $H_{ij}^{\rm conn}$. Thus

$$
\|H_{ij}^{\rm conn}\|
\le \sup_{U_i,V_j}\|[[H,U_i],V_j]\|
\le4\|H_{ij}^{\rm conn}\|.
$$

This extracts elementary joint support from the operator algebra without assigning coordinates. Pauli twirling verifies the identity exactly on four qubits. A prepared chain has connected norms 0.5 on adjacent pairs and zero elsewhere. A permutation-symmetric generator with two- and three-site terms gives 0.75 on every pair. More generally, if the site factors and $H$ are invariant up to a permutation action transitive on site pairs, the unrestricted norm is the same for all of those pairs. A nontrivial sparse direct-support structure in such a model would require restrictions of access or a different physical factorization. There is related work deriving interaction locality from Lieb–Robinson estimates with specified site algebras and a metric. [Wilming and Werner](https://doi.org/10.1103/PhysRevB.105.125101)

There is also a witness inside PR #9's constrained algebra. $Z_i=(-1)^{q_i}$ preserves the capacity sectors and is a physical phase operation on the free-charge register. Between a basis configuration with two spare endpoints and its new $ij$ reservation, the double commutator $[[H,Z_i],Z_j]$ has matrix element of magnitude $4\lambda_N$ from the weak reservation term. Both endpoint parities flip. In particular this holds for the widely separated endpoints of a prepared saturated-interior path. This is an operator-norm witness, and the optimal states for that norm can include a superposition with the reservation already present. The particular receiver contrast under a fixed initial graph remains a separate measurement.

The twirling identity assumes independent full matrix factors. A representation-based U₁C could supply effective factor algebras and restricted carriers. It would still have to derive their causal support, including a physical account of first mergers and a bound on remote influence. The PR #9 stationary shortcut and the PR #10 first-merger obstruction continue to apply to the classes already analyzed. An extended metric remains open.
