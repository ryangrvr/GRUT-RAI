# U₁B · Relationship establishment and operational boundaries

1 December 2026 · Work · Layer II

A conserved capacity register can support a physical establishment process. In this model a pair first reserves capacity, then becomes a usable link, then acquires a record. The same stationary, permutation-invariant Hamiltonian forms components larger than pairs and gives newly formed triangles finite-horizon operational boundaries. It still contains a weak direct encounter between any eligible pair. That term leaves a polynomial long-distance tail on a prepared path.

## A capacity-bearing witness

Each vertex has two units. Each unordered pair has states $0,m,b,r$, with capacity constraint

$$
C_i=q_i+\sum_{j\ne i}
\bigl(P^m_{ij}+P^b_{ij}+P^r_{ij}\bigr)=2 .
$$

The empty pair is available for a potential encounter. State $m$ is a physical reservation that uses one unit at each endpoint. A probe sees a link only in $b$ or $r$, according to the probe. State $r$ stores the written occupation. The original units remain committed while these stages interconvert.

| Elementary transition | Physical action |
|---|---|
| $0\leftrightarrow m$ at $\lambda_N=\kappa/\sqrt{N-1}$ | Weak paired reservation that can join distinct components |
| Additional $0\leftrightarrow m$ at $\eta\sum_k P^r_{ik}P^r_{kj}$ | Two written bonds enable closure of their own wedge |
| $m\leftrightarrow b$ at $\mu$ | Convert a reservation into a usable, blank bond |
| $b\leftrightarrow r$ at $\nu$ | Write or erase the bond record |
| Blank-bond pivot at $p$ | Transfer the endpoint of a blank established bond along an established or written anchor |

All five amplitudes in the replay are $1/8$ before scaling the weak encounter. Diagonal organization energies are zero. The Hamiltonian uses a transition and its adjoint for each stage. The underlying encounter prevents exact Hamiltonian factorization across arbitrary cuts. If the encounter term is zero, the completely blank state is stationary, and the incidence operations cannot merge components. No geometry, prepared compatibility records or timers are used in blank-start formation.

There is an Abelian representation of the construction. The $m,b,r$ stages carry the same charge at each of their two endpoints. The unit shifts of $q_i,q_j$ cancel the changes at reservation birth. The other operators are charge-preserving intertwiners as well. This is sufficient for a concrete U₁B realization. A representation-theoretic account of why those charges, stages and couplings occur would require additional physics. Dynamical graph registers have a precedent in quantum graphity. [Konopka, Markopoulou and Severini](https://doi.org/10.1103/PhysRevD.77.104029)

## Assembly and the effect of a record

The blank-start simulation computes the expected fraction of vertices in fully written triangles. A color-decorated path or cycle describes each connected component because the capacity is two. The replay reduces these states by permutation symmetry and checks the reduced Hamiltonian against exact orbit multiplicities and against the full labelled calculation at $N=4$.

| Vertices | Full model at $\kappa t=3$ | Wedge assistance off at $\kappa t=3$ | Inverse-size encounters at $\kappa t=3$ |
|---:|---:|---:|---:|
| 3 | 61.51% | 63.56% | 21.72% |
| 4 | 17.24% | 19.25% | 5.61% |
| 5 | 8.17% | 9.58% | 2.42% |
| 6 | 6.54% | 7.36% | 1.29% |
| 7 | 5.48% | 6.08% | 0.78% |
| 8 | 4.68% | 5.17% | 0.51% |

Two prepared written dimers reach a fully written four-vertex path with **8.00%** probability at their grid maximum under the same law. For a separate two-edge wedge control, changing the two records while holding the bonds and free capacity fixed raises the magnitude of the closing reservation matrix element from **0.072169** to **0.197169**. Written history thereby changes which interactions are strong. The no-wedge arm has a higher triangle fraction at the chosen common readout time in all six finite sizes. A larger matrix element for one transition can reduce the later yield of a reversible coherent process.

The falling values in the finite scan do not decide the asymptotic question. [The derivation](BOUNDS.md) proves that for sufficiently short fixed times the expected fraction has a positive lower bound independent of $N$. Two weak reservations and a wedge-assisted closure give a size-independent leading coefficient after summing over possible partners. A connected-word estimate controls the Taylor remainder uniformly in $N$. The bound is an existence result at early times. It does not fix the large-$N$ yield at $\kappa t=3$. With inverse-size encounters $\kappa/(N-1)$, the participating fraction goes to zero in any bounded time window.

## Boundaries and history-dependent access

At $N=5$, prepare one written triangle and two empty sites. The record probe uses a Laplacian on written pairs. The bond probe uses negative adjacency on established and written pairs. Only the occupied channels for that probe contribute, with unit hopping strength. The measured $D_T$ is the maximum of receiver trace distance on the grid through $T=\pi/3$, for vacuum versus an excitation on one triangle member. The internal receiver reads the other two members jointly. Both exterior sites are read jointly. All organization terms remain active.

| First-horizon measure | Record probe | Bond probe |
|---|---:|---:|
| Within the written triangle | 0.886435 | 0.888884 |
| Exterior to the written triangle | $2.253\times10^{-18}$ | $6.448\times10^{-15}$ |
| Within the same triangle with erased records | 0.007274 | 0.886926 |
| Exterior from the all-free preparation | $4.251\times10^{-9}$ | $3.992\times10^{-6}$ |

The all-free system has only weak access on this short readout interval. The formed triangles create strong internal access and further reduce exterior access. Erasure leaves the immediate bond channel available while stripping the record channel. Neither effect requires an externally selected preferred triple.

In a separate assay, retain the complete blank-start formation state at its $N=5$ grid maximum $\kappa t=7.5$. Prepare an excitation with a uniform source reference, evolve for $T$, and compare terminal position with the terminal recorded triangle containing the source if one exists. Without selecting intermediate outcomes, complete-triangle and partner arrival have joint probabilities **13.3183%** for the record probe and **13.2111%** for the bond probe. Complete-triangle and exterior arrival are approximately $7.23\times10^{-21}$ and $6.38\times10^{-19}$, respectively. The source preparation and terminal measurement are part of the assay.

Analytic bounds control arrival from a written triangle uniformly in the size and initial state of the exterior. At $T$, within-triangle probability exceeds **0.662** and exterior probability is below **0.0034** for both probes, for every size. The sharper continuous-time exterior bound at $N=5$ is $8.57\times10^{-4}$. The first cross reservation must use the weak encounter coupling and waits for a local edge to reverse through all three stages to release a capacity unit. The probe then needs the new reservation to mature, and the record probe also needs it to write. Exact support orders for unrestricted final organization are seven and six, respectively. They rise to thirteen and eleven if the original organization is restored. Over three readout intervals, original record retention drops to minima of **73.68%** and **62.51%** on the declared grid. The write and erase dynamics remain reversible.

The same Hamiltonian gives a different answer on a prepared long path with spare units at the ends. Weak reservation, conversion and hopping give an order-three remote amplitude with coefficient proportional to $1/\sqrt{N-1}$. This stationary shortcut excludes a size-uniform exponential tail in the initial path distance. It leaves fixed-threshold transport times open. The different limits for externally scheduled pivots and autonomous propagation from PR #8 continue to apply to their own generators. [Prior causality derivations](../u1_capacity_causality_20261130/CAUSALITY.md)

## A two-quantum transport vertex

A separate frozen-capacity control realizes the PR #8 occupation selection rule without a piecewise classical switch. Let $a_i,a_j$ be probe modes and $v_{ij}$ a detuned intermediate that carries one probe quantum and two units of capacity from each endpoint. Use truncated bosonic lowering operators $s_i,s_j$ for free capacity and the pair process

$$
H_{\rm pair}=\Delta v_{ij}^\dagger v_{ij}
+\frac{\Omega}{2}\left[v_{ij}^\dagger(a_i+a_j)s_i^2s_j^2+\mathrm{h.c.}\right].
$$

Each endpoint charge includes $2v_{ij}^\dagger v_{ij}$ in this assay. For bare occupations $q_i,q_j$, the coupling from either probe site to the intermediate is $\Omega\sqrt{f(q_i)f(q_j)}$ with $f(q)=q(q-1)/2$. If either endpoint has fewer than two free units both legs are exactly dark. Eliminating the intermediate at energy $E\ne\Delta$ gives the exact energy-dependent operator on the two probe sites

$$
H_{\rm eff}(E)=
-\frac{\Omega^2}{\Delta-E} f(q_i)f(q_j)
(|i\rangle+|j\rangle)(\langle i|+\langle j|).
$$

The low-energy exchange has the required occupation factor. With $\Omega=1$ and readout at $t=\pi\Delta/2$, the full three-level probabilities for transfer with $(q_i,q_j)=(2,2)$ are **0.966915**, **0.997626** and **0.999850** at $\Delta=4,8,16$. All other occupation pairs give zero transfer exactly. The auxiliary's charge and its interaction are supplied. Capacity conservation also allows one-unit mechanisms if other modes carry the corresponding charge. This control realizes the cooperative selection rule in an explicit Hamiltonian and remains separate from the growth replay.

## Status and replay

For this substrate, capacity consumption, dynamical reservation, record-assisted closure and bounded-horizon permeability fit into one stationary model. The $1/\sqrt{N-1}$ normalization is supplied as a family of symmetric generators. Its scaling is tied to bounded anchored action and nonvanishing assembly. A microscopic origin of the weak encounter law remains open, as do an extended common geometry, a relativistic limit and the resource accounting needed for work-funded protection. The previously demonstrated PR #7 pairing coherence and PR #8 access control retain their own scope. Foundational verdict **B/C**.

[Pre-replay specification](TEST_SPEC.md) · [Complete curves and controls](RESULTS.json)

~~~sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B \
  program/relational_establishment_20261201/replay.py
~~~

Builder checks include exact leading orders, a labelled versus permutation-reduced replay, a direct Taylor evaluation of both small exterior first-horizon probabilities, and the PR #8 replay. A fresh replay matches the archived JSON. Independent RAI review is pending.
