# Unmarked functional boundaries

Four interchangeable vertices evolve from one symmetric, fully connected preparation. They form pairs, write the locations of the pairs into physical registers, and develop a contrast between transfer within a pair and transfer to the other pair. Both probes independently recover the recorded pairing. All six transport links remain available, including during formation and readout.

## Stationary dynamics

The conserved quantity is the binding capacity at each endpoint,

$$
C_i=f_i+\sum_{j\ne i}n_{ij}=1.
$$

Here $f_i$ is the free unit and $n_{ij}$ is the presence of a binding bond. All six unordered pairs are eligible. Binding consumes one free unit at each endpoint. The stationary Hamiltonian has matrix element $-\kappa$ for binding or unbinding on a blank pair and $-w$ for toggling its record $r_{ij}$ on an occupied bond. A written bond must return its record to blank before releasing its units. Initially all units are free and all records blank. With $\kappa=w=1/32$ and $\hbar=1$, the organization sector has 25 configurations, comprising one empty state, six possible single bonds with two record states each, and three two-bond matchings with four record states each. Four vertices are the minimum for two disjoint pairs of two.

Each probe is a conserved excitation species. The vacuum block is the organization Hamiltonian. The one-excitation block adds a hopping operator diagonal in the organization labels, so binding and writing remain active under the same full Hamiltonian.

| Probe | Operator in the site basis | Pair weight |
|---|---|---|
| Record transport | Weighted Laplacian | $\epsilon_1+f_i f_j+r_{ij}$ |
| Bond exchange | Negative weighted adjacency | $\epsilon_2+(3/8)(f_i+f_j)+(3/4)n_{ij}$ |

The uniformly available strengths are $\epsilon_1=1/1024$ and $\epsilon_2=1/512$. A formed bond uses capacity that previously made exterior transfer fast. A written record provides a strong channel specific to the first probe. Each probe has a different operator and a different response to record erasure. Their couplings share the supplied dependence on occupied capacity.

## Formation and readout

The initial state and both full generators passed exact checks for all 24 vertex permutations. Global permutation invariance therefore holds at every time. At $t=60$, the first maximum on the declared formation grid, the probability of two written bonds was **68.290984%**. Each of the three matchings had probability **22.763661%**. The component with two written bonds is the equal-amplitude coherent sum of the three matching-and-record states, up to a common phase. Selecting a record outcome identifies a boundary. The complete state retains permutation symmetry.

The first amplitude for a particular completed record has coefficient $\kappa^2w^2/4$ at order $t^4$. Each pair must bind before it can write, giving six valid interleavings of the four moves. The minimum order to replace a completed matching with another completed matching is eight, since two bonds must be erased and released and two new bonds must bind and write. The binding partition changes during evolution, while the transport graph remains connected.

For vacuum versus one excitation at the sender, receiver trace distance at time $t$ equals the arrival probability in the receiver's accessible site set. Here $D_T$ is the maximum of that distance on the declared sampling grid up through $T$. The exterior receiver accesses both nonpartner sites jointly. The trial with a definite written record uses the matching $\{01,23\}$ as a symmetry representative. Separate site-resolved readouts from all four source sites infer the partner by the largest off-diagonal $D_T$. Each probe recovers both pairs using its own arrival matrix.

| Receiver or control | Record transport | Bond exchange |
|---|---:|---:|
| Partner, first horizon, written matching | 0.99914848 | 0.99994872 |
| Joint exterior, first horizon, written matching | $4.70618\times 10^{-6}$ | $3.44601\times 10^{-5}$ |
| Joint exterior, three horizons, written matching | $4.23562\times 10^{-5}$ | $3.94050\times 10^{-4}$ |
| Joint exterior, first horizon, all free | 0.49955702 | 0.49984686 |
| Partner, same initial bonds with records erased | 0.00169535 | 0.99791466 |
| Joint exterior, free-unit channel held open | 0.49999882 | 0.49999163 |

The first horizons are $T_1=\pi/2$ and $T_2=2\pi/3$. Erasure begins with the same bonds and evolves under the full generator. The comparison with the free-unit channel held open changes only its capacity dependence. Both controls identify which parts of the mechanism are responsible for the contrast.

A separate readout retains the coherent output of formation. A classical source reference and excitation site are chosen together uniformly among the four sites, preserving permutation symmetry of the augmented preparation. The probe is prepared at the declared formation time and the joint dynamics run for its first horizon. At the final read only, the excitation site is compared with the matching indicated by the record. The unconditional joint probabilities of a complete record and partner arrival are **66.887499%** and **65.581552%**. For a complete record and exterior arrival they are **0.000313%** and **0.001946%**, respectively. These outcomes include all prepared starts, with no intermediate selection of the matching. Probe preparation and measurement times are part of the assay.

## Finite-time bounds and virtual transitions

Let $P$ project onto the initial written matching with all probe positions retained, and $Q=I-P$. The only moves from $P$ erase one of the two records, into orthogonal configurations. Hence $\|QHP\|=\sqrt 2 w$. Comparing evolution to that under $PHP+QHQ$ by Duhamel's formula gives $P_{\mathrm{same}}(t)\ge 1-2 w^2 t^2$ for every time where the bound is positive. The bounds at three horizons are **95.66%** and **92.29%**, respectively.

At zero uniform background, record transport needs both opposing endpoints freed before an exterior hop is possible. That takes at least four organization moves. Bond exchange can hop once either endpoint is free, requiring two moves. Formation of a bond across the original pairing also requires release of its endpoints first. The earliest cross-pair amplitude orders are therefore **five** and **three**. Requiring restoration of both original records and bonds at the endpoint raises them to **nine** and **five**. Direct matrix powers check these orders on the full 100-state Hamiltonians. The physical positive backgrounds restore a weak first-order amplitude.

For a probe starting with a written matching, let $m=4$ or $2$, respectively, and $V$ be the organization term with $\|V\|\le 6/32$. In a Dyson expansion relative to the zero-background probe blocks, fewer than $m$ insertions of $V$ cannot contribute exterior amplitude. Let $H_{\rm floor}$ be the uniform probe term. A second Duhamel estimate bounds its effect, giving

$$
\|P_{\rm out}U(t)|\mathrm{init}\rangle\|
\le \|H_{\rm floor}\||t|+\sum_{k\ge m}\frac{(\|V\||t|)^k}{k!}.
$$

The floor norms are $4\epsilon_1$ and $3\epsilon_2$. Squaring gives continuous-time first-horizon leakage bounds of $4.185\times10^{-5}$ and $1.011\times10^{-2}$. The bounds include paths through other configurations. They allow leakage at longer horizons.

## Scope and replay

This model generates the **locations** of writing, storage and strong transfer from identical sites under one Hamiltonian. The symmetric rules supply the kinds of operation, the endpoint capacity, the uniform transport background and the relative rates. The three pairings share the same topology. Two probes recover the same finite cut within this construction. Stable geometry across sizes and probe families, permanent recording, and work-funded operation remain open. The result is a bounded Layer II construction. Foundational verdict B/C.

The checks implement the [pre-execution specification](TEST_SPEC.md). The machine-readable [results](RESULTS.json) include the complete formation grid, both readout matrices and every control. A fresh replay matched the JSON byte for byte. Dense matrix exponentials cross-checked formation and probe evolution at the key times. Integer matrix powers cross-checked the zero-background transition orders. Independent RAI review is pending.

~~~sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B \
  program/unmarked_differentiation_20261130/unmarked_differentiation.py
~~~
