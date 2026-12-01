# Stable graph records and virtual shortcuts

**GRUT catalyst continuation · 30 November 2026 · Builder verified**

An internal record can make a graph highly persistent while leaving a channel across it. In the test here, the probability of the original graph is at least **99.82% at every time** for a prepared component-wide excitation. At a calculable longer time, the same bound applies to finding the excitation in the other component and the graph in its original disconnected configuration. The transfer uses virtual graph changes and a resonance between two identical components. Separately, an exact hard constraint on recorded edges leaves a zero-cost shortcut whenever both distant endpoints still have spare unrecorded edges.

The question is whether histories that stabilize material organization also stabilize an operational geometry. PR #3 showed that a record can control access under one fixed generator. PR #4 showed that an unweighted degree-preserving swap can introduce a previously absent shortcut. Here an earlier link record supplies a binding penalty to the same swap model. The test concerns a record already present in the state and a supplied initial graph. Its formation and the convergence of independent probes to a common geometry remain open. [Acquired routing](https://github.com/ryangrvr/GRUT-RAI/pull/3) · [Endpoint-capacity and neutral-swap controls](https://github.com/ryangrvr/GRUT-RAI/pull/4)

## The record enters the energy

Give each potentially occupied edge $e$ a record bit $r_e$ and add

$$
H_{\rm rec}=\Delta\sum_e r_e(1-n_e)
$$

to the joint graph and particle Hamiltonian from PR #4. A graph state $G'$ costs $\Delta |R\setminus G'|$ in the sector with recorded edges $R$. Each $r_e$ is conserved during the probe, and every graph update preserves the degree of every vertex. The sum uses the same coefficient on every pair. There are no coordinates or preferred pairs in the generator. A particular record $R$ is part of the prepared state. This energy term could model binding support written by past links. The run supplies that support and its preparation is outside the accounting.

Start with two disconnected four-cycles $G=A\cup B$ on eight vertices and probe transport from vertex 0 in $A$ to vertex 4 in $B$. Include all 3,507 two-regular graph configurations, giving 28,056 joint states. An empty record and a full record $R=G$ on this initial graph give the same first action of the Hamiltonian on the initial state. The mean energy and variance are both 38 in the chosen units $g=\lambda=\hbar=1$, where $g$ is the particle hopping coefficient and $\lambda$ the swap coefficient. This matches those initial energy moments. The two record preparations store different information.

## Short-time statistics resolve the return of the graph

For a pair $i,j$ at initial graph distance at least four, including across disconnected components, choose one neighbor of $i$ and one of $j$. There are $d_i d_j$ degree-preserving swaps that open $ij$. The $t^2$ particle amplitude to each such changed graph is $-\lambda g t^2/2$. When the graph is unobserved, the resulting probabilities add. There is also a third action. The reverse swap returns the graph to $G$ after the hop. These paths end in the same graph and particle state, and their amplitudes add. For the real Hamiltonian the probabilities are even, so

$$
\begin{aligned}
\Pr(j,t)&=\frac{d_i d_j\lambda^2g^2}{4}t^4+O(t^6),\\
\Pr(G,j,t)&=\frac{(d_i d_j\lambda^2g)^2}{36}t^6+O(t^8).
\end{aligned}
$$

For these leading matrix elements, the diagonal record energy uses an extra action and changes neither coefficient. This expansion takes $t\to0$ at fixed $\Delta$. At later times a detuning can substantially change the probability of transport. Fixed-graph evolution on the two cycles gives zero probability of crossing the cut at any time.

| Penalty per missing recorded edge | Original graph at $t=1$ | Receiver at $t=1$ | Original graph and receiver at $t=1$ |
| ---: | ---: | ---: | ---: |
| $0$ | 0.04709991 | 0.05775556 | $1.42849\times10^{-4}$ |
| $40$ | 0.98573107 | $2.01267\times10^{-4}$ | $3.86691\times10^{-7}$ |
| $160$ | 0.99875648 | $1.14343\times10^{-5}$ | $3.37423\times10^{-10}$ |

Each row uses the full joint Hamiltonian. The two projectors in the final column commute at readout. The system evolves without intermediate graph measurements.

## The subgap transition survives

With the full record let $P$ project onto graph $G$ and $Q=I-P$. Any other graph with the same degrees must remove at least two old edges. Positivity of the graph and particle Laplacians then gives $QHQ\ge 2\Delta I$ on $Q$. At any energy $z<2\Delta$, elimination of $Q$ gives the energy-dependent operator

$$
H_{\rm eff}(z)=PHP-V^\dagger(QHQ-zI)^{-1}V,\qquad V=QHP.
$$

For each allowed first swap, $V$ acts as $-\lambda I$ on matter. Write $QHQ-zI=\Delta D+QH_{\rm neutral}Q-zI$, where $D$ counts missing recorded edges. Each singly swapped graph has $D=2$. The leading term of its inverse is diagonal in matter. The next term contains the matter hop inside the changed graph. A return through the reverse swap gives, for $d_G(i,j)\ge4$ and fixed size and $z$,

$$
\langle G,j|H_{\rm eff}(z)|G,i\rangle
=-\frac{d_i d_j\lambda^2g}{4\Delta^2}+O(\Delta^{-3}).
$$

This is a Schur complement of the full dynamics. It retains excursions with further graph moves inside the inverse. There is an exact sign result at finite $\Delta$ in this model. The matrix $D_z=QHQ-zI$ is positive definite and has nonpositive off-diagonal entries. For $c>\|D_z\|$, the geometric series for its inverse in powers of $I-D_z/c$ is entrywise nonnegative. It contains a positive first-power contribution between the two particle sites in every switched graph carrying $ij$. Both graph couplings into this matrix have the same sign. The effective cross-component element is therefore strictly negative at every declared subgap energy and finite detuning. At $z=38$ and $\Delta=2560$, the computed value of $-\Delta^2\langle G,4|H_{\rm eff}(z)|G,0\rangle$ was 1.00392224, approaching the coefficient 1. [Feshbach–Schur method](https://arxiv.org/abs/2105.02058)

## Resonance yields a strong long-time channel

This spectral extension follows from the symmetry of the two identical cycles. It was added after the original test specification. In the single-particle sector define

$$
|A\rangle=\tfrac12\sum_{i\in A}|G,i\rangle,\qquad
|B\rangle=\tfrac12\sum_{i\in B}|G,i\rangle,\qquad
|p_\pm\rangle=(|A\rangle\pm|B\rangle)/\sqrt2.
$$

Each $p_\pm$ is the only vector in $P$ invariant under within-cycle automorphisms and with the specified parity under cycle exchange. The full record and Hamiltonian have those symmetries. The projected energies for both modes are $k_0=36$, the initial swap degree. For each parity solve the scalar equation

$$
k_0-E_\pm-\langle Vp_\pm|(QHQ-E_\pm I)^{-1}|Vp_\pm\rangle=0.
$$

When $2\Delta>k_0$, positivity of the full Hamiltonian and strict monotonicity of the scalar function give a unique root in $[0,k_0]$ for each parity. These are full-Hamiltonian energies. Every cross-cycle site pair has the same Schur element, so the effective cross term between the uniform cycle modes is four times that between individual sites. At a common subgap energy the two scalar functions therefore differ by $8/\Delta^2+O(\Delta^{-3})$. Their slopes are $-1+O(\Delta^{-2})$ on $[0,k_0]$. The root separation consequently obeys $\Delta^2(E_--E_+)\to 8$ in the chosen units.

The squared overlap $w_\pm$ of $p_\pm$ with its low eigenstate obeys an exact bound

$$
w_\pm=\big[1+\|(QHQ-E_\pm I)^{-1} Vp_\pm\|^2\big]^{-1}
\ge w_* = \left[1+\frac{36}{(2\Delta-36)^2}\right]^{-1}.
$$

For an initial $|A\rangle$, the amplitude in each parity mode has a low-eigenstate term of weight $w_\pm$ and a remainder of modulus at most $1-w_\pm$. Therefore at any time the graph survival probability is at least $(2w_*-1)^2$ when $w_*>1/2$. At $T=\pi/(E_--E_+)$, the two low modes have opposite phases, and the same bound applies to transfer into $|B\rangle$. That target includes the original graph. This statement concerns the probability at any chosen readout time in the uninterrupted evolution.

At $\Delta=160$ the analytic lower bound for both probabilities was **0.99821623**. The scalar roots give $T\approx 9555.89$ in inverse hopping units. At $\Delta=2560$, the measured scaled splitting is $8.02506157$. The time estimate comes from the spectrum. The probability bound follows analytically at the exact half-beat time. This strong transfer uses a prepared uniform excitation and a resonance between identical components. It makes no assertion about high-fidelity transfer at a short experimental horizon or with a generic detuning between components.

The limits in time and detuning matter. At any fixed time the transfer vanishes as $\Delta\to\infty$ because the two eigenphases converge and $w_\pm\to1$. If the observation time follows $T\propto\Delta^2$, the transfer probability tends to one. The bound on original graph survival tends to one uniformly in time in the same limit.

## Partial record protection preserves remote rearrangements

Now take the hard limit in which no recorded edge can be removed. Use the compression of the neutral Hamiltonian to all graphs containing $R$, with its full diagonal. If $u_i=d_i-\deg_R(i)$ edges at vertex $i$ are unrecorded, any two vertices $i,j$ at old distance at least four with $u_i,u_j>0$ can still form the direct bypass through $u_i u_j$ swaps entirely inside the retained sector. The short-time arrival coefficient at order $t^4$ is $u_i u_j\lambda^2g^2/4$. This is a resonant change that violates no record.

The paired four-record check gave coefficient $1/4$ when the records left one unprotected edge at each probe, and zero at that order when they covered both edges at the source. More generally, eliminating all such one-swap bypasses requires the set of vertices with $u_i>0$ to have old graph diameter at most three. For uniformly bounded degree that set has a size bounded independently of the total number of vertices. Since membership is fixed by the conserved degrees and the retained record, persistent rewiring in this hard sector is then confined to those vertices. This is a restriction on the uniform swap class with additive protection of existing edges. It leaves open collective constraints and interference mechanisms that alter the allowed matrix elements themselves.

## Consequence for the catalyst

The time scale for a graph to change visibly and the time scale to transmit through virtual changes are physically different. A large gap limits real excursions and delays the virtual transfer. It can leave the full graph highly persistent even during a successful transfer between its recorded components. A partial record can preserve much of the graph while allowing changes that cost no record energy at all. These controls identify what a stronger relational principle must explain. It must constrain both real and virtual link formation in the assembled state, across the energy and time windows used by independently coupled probes. A candidate would need a collective selection rule or a derived suppression of these amplitudes with size and distance. The result supplies a test for that mechanism. It remains within ordinary finite quantum dynamics. Shared emergent geometry and a distinctive fundamental prediction remain open. Verdict **B/C**.

For exact isolation of two orthogonal subspaces of a finite closed model, the appropriate selection rule is $P_B H^k P_A=0$ for every $k$, with $P_A$ and $P_B$ the physical preparation and receiving projectors. Taylor expansion gives equivalence with $P_B e^{-iHt}P_A=0$ for all times. The same analyticity means an exact interval of zero amplitude for a given pair in a finite model would imply zero at every time. Finite probes for an emergent propagation front should therefore measure a leakage scale and its convergence with system size. Here the order-three matrix element already rules out exact isolation of the two recorded components.

## Replay and independent review

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B program/record_locked_relations_20261130/record_locked_relations.py
```

The replay uses the graph code from its PR #4 base. The reference used Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. A fresh replay reproduced the JSON byte for byte. The one-time-unit states from a Chebyshev expansion with analytic truncation bounds were checked against `expm_multiply`. In the $\Delta=160$ row the two state vectors differed by $4.70\times10^{-11}$ in norm. The Chebyshev squared-norm defect was $3.19\times10^{-14}$. Reported pole errors use the solve residual and the analytic $Q$ gap as diagnostics and are not outward-rounded floating-point intervals. RAI can replay the neutral graph class, derive the return matrix element and check the two symmetry sectors and spectral lower bound independently. [Test specification](TEST_SPEC.md) · [Recorded output](RESULTS.json) · [Chebyshev propagation method](https://doi.org/10.1063/1.448136)
