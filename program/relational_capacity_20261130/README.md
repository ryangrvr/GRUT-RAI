# Conserved endpoint capacity and the emergence of locality

**GRUT catalyst calculation · 30 November 2026 · Builder verified, independent RAI review pending**

A link can be a physical degree of freedom that uses a conserved resource at both endpoints. That is enough to explain why a vertex cannot activate arbitrarily many links. It leaves open which links can activate. Unbiased changes respecting every vertex’s degree introduce shortcuts even in a completely chordless initial ring. A hard rule requiring an existing alternative path controls these additions at the price of making the partition into connected components exactly conserved. For the catalyst, the missing mechanism is how an internally assembled organization changes the dynamics of *future link formation*. It must permit assembly and then suppress new bypasses in the assembled state.

The new test starts from the acquired-routing result and the earlier CP-12 shortcut finding. PR #3 demonstrated that a physical record can change later access on a supplied set of couplings. CP-12 found that a host link already present outside a retained ring could dominate its response. The calculation below starts without such a link and calculates how forming it changes the first nonzero arrival probability. Dynamical edge variables and permutation-invariant graph Hamiltonians also have a precedent in Quantum Graphity. State-dependent communication under ordinary dynamics is already demonstrable in Layer II. The foundational target is the formation and dynamic protection of a shared geometry. [Acquired routing](https://github.com/ryangrvr/GRUT-RAI/pull/3) · [CP-12 source-resolved response](https://github.com/ryangrvr/TestingGRUT/blob/codex/grut-s2-final-synthesis-20261128/research/reality_framework/cp12_source_resolved_propagation_20261015/REPORT.md) · [Konopka, Markopoulou and Severini](https://arxiv.org/abs/0801.0861)

## A physical conservation principle

Let $n_{ij}=|1\rangle_{ij}\langle1|$ describe whether a link is bound. At vertex $i$ let $b_i$ remove one free unit of binding capacity. Define

$$
C_i=b_i^\dagger b_i+\sum_{j\ne i}n_{ij}.
$$

The candidate formation operator is $W_{ij}=\sigma^+_{ij} b_i b_j$ with $\sigma^+_{ij}=|1\rangle_{ij}\langle0|$. The commutators $[n_{ij},\sigma^+_{ij}]=\sigma^+_{ij}$ and $[b_i^\dagger b_i,b_i]=-b_i$ cancel for each endpoint. Thus $[C_k,W_{ij}]=0$ for every $k$. The same holds for $W_{ij}^\dagger$. Dissolving the bond returns both units. An independent propagating species can hop across occupied links while commuting with $C_k$. Matter-assisted formation can use $W_{ij}B_{ij}+\mathrm{h.c.}$ with a neutral matter operator $B_{ij}$ that commutes with the capacities. A bare $X_{ij}$ flip changes the capacity count unless another degree of freedom compensates.

Taking the same capacity $C_i=q$ everywhere gives $\deg(i)\le q$ with no vertex assigned a geometric role. This is a binding-resource constraint on finite registers. The space of all possible pairs and the vertex factors remain supplied. Nothing here identifies the constraint with an oriented electric Gauss law or sets a spatial dimension. The matter-assisted term would have to be checked for its own influence channels between initially unlinked systems.

### Saturation slows link changes without selecting which changes occur

For a simple closed control put a cost $\Delta>0$ on each free unit and take $V=-\kappa\sum_{i<j}(W_{ij}+W_{ij}^\dagger)$. Consider two saturated graphs related by replacing two disjoint links with a new pairing on the same four vertices. Their lowest connecting process must remove both old links, then bind both new links. The four possible operation orders have intermediate costs $2\Delta,4\Delta,2\Delta$. The second-order term is diagonal on the saturated sector. The leading off-diagonal term is

$$
\langle G'|H_{\rm eff}|G\rangle=-\frac{\kappa^4}{4\Delta^3}+O(\kappa^6/\Delta^5).
$$

This is an expansion at fixed finite size and with matter coupling absent during the calculation of the coefficient. The fourth-order virtual process treats all such legal pairings equally. It can be slow relative to matter hopping, yet it supplies no preference for preserving a neighborhood. The exact ten-state calculation for four vertices with $q=1$ and $\Delta=1$ found a singlet–doublet splitting of $7.49924965\times10^{-9}$ at $\kappa=0.01$. Dividing by $\kappa^4$ gives $0.74992497$, approaching the predicted $0.75$. This check concerns the microscopic reservoir Hamiltonian. The transport control below uses its own declared neutral swap Hamiltonian including its chosen diagonal.

## A shortcut with exact degree conservation

Give every legal degree-preserving two-switch the same off-diagonal matrix element $-\lambda$. The one-particle hopping across an occupied edge has amplitude $-g$. Use units $\hbar=1$. Prepare a graph $G$ and a particle at $i$. For a receiver $j$ with initial graph distance at least four, every choice of one neighbor $a$ of $i$ and one neighbor $b$ of $j$ gives a valid switch

$$
\{i,a\},\{j,b\}\longmapsto\{i,j\},\{a,b\}.
$$

The four vertices are distinct and both new edges are absent by the distance condition. The two actions that move the particle in the required graph branch are the switch followed by a hop across the newly formed link. For each choice of $a,b$, the order-$t^2$ amplitude is $-\lambda g t^2/2$. The resulting graphs are distinct and their probabilities add when the graph is unobserved. For this real Hamiltonian and basis preparation the probability is even in time. If $d_i,d_j$ are the endpoint degrees, then

$$
P_{i\to j}(t)=\frac{d_i d_j}{4}\lambda^2g^2 t^4+O(t^6),\qquad d_G(i,j)\ge4.
$$

This also applies across initially disconnected components with nonzero endpoint degrees. Diagonal energy terms cannot remove the leading coefficient in this class. They can affect finite-time transport and resonant transition probabilities. The formula is a finite-system, short-time probability, with no assumption of uniformity in system size. With a frozen graph, the first possible term has order $t^{2d_G(i,j)}$ when $j$ is reachable. The full generator admits a two-action route even when the prepared graph does not.

For the numerical test I used the unweighted Laplacian $L_{\rm swap}$ on the reachable graph class and the block particle Laplacian $L_G$. The Hamiltonian $\lambda L_{\rm swap}\otimes I+g\sum_G |G\rangle\langle G|\otimes L_G$ is permutation invariant. The initial eight-cycle is a retention stress test. All 3,507 two-regular hosts in its reachable class were included, for a joint dimension of 28,056. The exact first nonzero coefficients were 1 and $1/144$ for the dynamic and frozen Hamiltonians at $g=\lambda=1$. Direct evolution at $t=0.002$ gave $P_{\rm dynamic}/t^4=0.99998311$ and $P_{\rm frozen}/t^8=0.0069444333$. In this neutral Laplacian control the uniform graph and uniform particle product is also an exact zero-energy ground state. Each positive term annihilates it. The mere coupling of matter to the graph is insufficient to bias that control toward one topology.

An extensive graph also presents a counting problem. For a specified first edge of a bounded-degree regular host, there are $qN-O_q(1)$ swap alternatives with another edge. At most $q|B_G(i,r)|$ can put a new edge from a specified endpoint $i$ inside its old radius-$r$ ball. Thus if the ball contains $o(N)$ vertices, an unbiased swap typically reaches outside it. Slowing every move together changes the clock rate of this process and leaves that branching ratio unchanged. At fixed $r$, a comparable summed short-time weight for inside and outside changes would require the root-mean-square amplitude per outside alternative to be at most order $N^{-1/2}$ times that per inside alternative, as long as the alternatives remain available. This comparison assumes a prepared graph and concerns the initial $t^2$ weight of graph changes. Energy detuning can affect which changes are visible on a longer time window.

## A hard path rule conserves the components

Consider multiplying $W_{ij}+W_{ij}^\dagger$ by a projector onto the presence of a path of length at most $R$ between $i,j$ in the graph with the link $ij$ removed. This projector commutes with the change of that link. A permitted addition joins vertices already connected. A permitted deletion leaves the alternate path intact. The full connected-component partition is consequently invariant under every matrix element of the link Hamiltonian and under its unitary evolution. Starting with no edges leaves zero possible link changes. The finite check enumerated all 253 five-vertex hosts of degree at most two and checked 120 legal directed toggles for the common-neighbor case $R=2$. Each preserved the partition.

The obstacle is specific to a hard condition that requires a pre-existing alternate path in both directions. Allowing long-range formation with an energetic or kinetic suppression in a developed state is a different hypothesis. It would have to account for component mergers in the formation regime and show that remote bypass channels fall below a held-out access threshold in the later regime under the same microscopic law.

## What would discriminate a stronger catalyst

The next calculation worth doing is to derive the change in link-formation spectral weight from a specified physical coupling to matter. Start from the same host and a matched stored-energy budget, with the physical correlations intact or removed in the comparison state. Compute transitions under the full Hamiltonian, including dormant links. Resolve the weight of near and remote rewires in the energy window used by the probe over increasing sizes. An operator in the Hamiltonian can couple to a matter excitation or bond correlation. A rate that simply reads information from the global state would be an added dynamical assumption. In a thermal reduced model, changing both directions of a transition by the same factor preserves its detailed-balance ratio. A change in stationary graph weights needs a physical change of state energy or a specified nonequilibrium resource. A closed assembly model also has to carry the released binding energy in its remaining degrees of freedom.

A viable geometry should then survive during repeated probe tests. Use physically distinct probes with independently derived couplings. Excitation arrival and state transfer on the same hopping mode can share a propagator, so agreement there alone is a weak test. Calibrate any conversion factors once, compare pairwise arrival fronts on held-out pairs and sizes, and record failures to arrive as well as successes. Test the extent of a scaling regime for volume and the separation of signal, record and graph-rearrangement times. An exchangeable description can retain relational order in permutation-invariant correlations or in internal records, even with uniform labelled link marginals. [CP-12 exchangeability analysis](https://github.com/ryangrvr/TestingGRUT/blob/codex/grut-s2-final-synthesis-20261128/research/reality_framework/cp12_exchangeability_selection/REPORT.md)

The capacity principle and the shortcut and component results are conventional Hamiltonian statements. They place constraints on a future generator of geometry. Shared emergent geometry, universality across probes, and distinctive empirical consequences remain open. The foundational verdict is **B/C**.

## Reproduction and review

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B program/relational_capacity_20261130/relational_capacity.py
```

The specification was recorded before execution. The reference used Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. A fresh replay matched the complete reference JSON byte for byte. RAI can independently recompute the fourth-order virtual paths, the graph-resolved $H^2$ matrix elements and the partition invariant before comparing to the stored output. [Test specification](TEST_SPEC.md) · [Recorded output](RESULTS.json)
