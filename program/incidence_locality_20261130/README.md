# Causal separation from incidence-gated rewiring

**GRUT catalyst continuation · 30 November 2026 · Builder verified**

A specific graph rewrite protects exact dynamical boundaries while leaving internal bonds free to change. A physical cue writes a record that enables one such rewrite and opens a previously dark encoded channel. The active history gives receiver distinguishability 0.52756 on the declared late-probe grid. The cue-free and isolated-cue controls give zero. The joint model needs no clock term or externally timed change in the generator. [Joint routing calculation and shared receiver curves](RECORD_ROUTING.md)

On a prepared path, the incidence rule makes the first arrival order equal the path length and gives an exponential transfer bound uniform in length. A vertex Gauss law alone does not give the same isolation. A gauge-invariant neutral swap can open a bridge, transmit two charges and restore the entire graph and electric record. The distinction is in the permitted generators. [PR #5 virtual-shortcut control](https://github.com/ryangrvr/GRUT-RAI/pull/5)

## The switch and the conserved partition

On distinct vertices $a,b,c,d$, replace the occupied edges $ab,cd$ by the absent edges $ac,bd$ if the central edge $bc$ is occupied and retained. The move changes the path $a-b-c-d$ to $a-c-b-d$. The reverse has the same witness. Every transition is counted once even if it has two retained-edge witnesses. Both configurations connect the same four vertices within the support. All links to the rest of the graph stay as they were. Therefore the partition into connected components is invariant for every allowed rewrite. Every vertex degree is invariant as well.

The rule uses only the current graph and is equivariant under vertex permutations. It has no supplied coordinates or fixed list of admissible vertex tuples. For each sector of a given partition $\pi$, the projector onto all graph configurations with that partition commutes with the full generator. Particle hops also stay in their current component. Within a partition sector the particle count in each component is conserved. Thus with source in one component and receiver in another, $P_B H^k P_A=0$ for every $k$, with no record detuning. This conserves component membership as well as the number of components.

The two four-cycle fixture has three labelled layouts reachable in each cycle and nine jointly. The resulting 72-state Hamiltonian is exactly block diagonal between the possible particle locations in the two components. At $t=1/2$, the joint evolution produces a different graph with probability **0.64611772**. Cross-component arrival is exactly zero. The preserved partition here follows from the chosen rewrites. The analogy with Pachner moves concerns elementary transformations with preserved structure. A topology theorem for triangulated complexes does not give this quantum propagation bound. [Pachner 1991](https://www.sciencedirect.com/science/article/pii/S0195669813800807)

## One switch changes a distance by at most one

Take a shortest path in the new graph. If it uses one newly added edge, the old graph has a two-edge replacement through $bc$. If it uses both added edges, orient the path so it encounters $ac$ before $bd$. Between the outer endpoints of the two new-edge traversals, there are four cases:

- Outer endpoints $a,d$. The intermediate endpoints are $c,b$, which are adjacent. The new three-edge segment $a-c-b-d$ is replaced by the old three-edge segment $a-b-c-d$.
- Outer endpoints $a,b$ or $c,d$. They are adjacent in the old graph.
- Outer endpoints $c,b$. The retained edge joins them.

Consequently the old distance exceeds the new distance by at most one. The inverse move gives the same bound in the other direction. The exhaustive audit checked all 1,024 simple graphs on five vertices and all 1,440 directed allowed rewrites. The maximum change was one and every component partition was preserved.

For a basis preparation $|G,i\rangle$ and a fixed receiver vertex $j$, a particle hop changes the current distance to $j$ by at most one. The distance bound makes the same statement for every graph move with the particle label held fixed. A diagonal action changes neither. No word of length less than $d_G(i,j)$ can reach $j$. A shortest sequence of hops on the original graph attains that length. In the real Laplacian Hamiltonian here all off-diagonal weights are negative with positive magnitudes, so the shortest words have the same sign. They cannot cancel. Therefore for $g>0$ the order measured from the full Hamiltonian is

$$
\ell_H((G,i),j)=d_G(i,j).
$$

The equality holds whether the receiver accepts any final graph or only the restored graph. Its shortest-word proof uses the specified signs and generator support. In a general Hamiltonian, amplitudes from different words can cancel.

## End-to-end transfer on paths of increasing length

Start with a path of $L$ edges. The current path order is defined from the degree-one sender. A graph switch transposes two adjacent internal labels in that order. Passing one step toward the receiver can occur by an ordinary hop or by a transposition that moves the particle's vertex label one step forward in the current path. At the first and last steps only hops are available. A length-$L$ first-arrival sequence uses only advancing steps. For each internal step the choice to switch or hop fixes whether a label crossed that cut by transposition. Distinct choices of the switches leave distinct final paths. With $\hbar=1$, summing their squared amplitudes gives

$$
P_{\rm gated}(L,t)=\frac{g^4(g^2+\lambda^2)^{L-2}}{(L!)^2}t^{2L}+O(t^{2L+2}).
$$

The unrestricted rule can exchange the edges incident to the two endpoints for a direct endpoint link and a link between their former neighbors at $L\ge4$. This route gives order two and coefficient $\lambda^2g^2/4$ independently of $L$. Both calculations use the complete reachable graph sectors of their respective rules. The initial path, valences, weights, particle preparation and receiver are matched.

| Initial path length $L$ | Gated first order | Unrestricted first order | Gated arrival at $t=1/8$ | Unrestricted arrival at $t=1/8$ |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 4 | 2 | $4.08183\times10^{-10}$ | $5.83387\times10^{-5}$ |
| 5 | 5 | 2 | $5.10422\times10^{-13}$ | $5.76513\times10^{-5}$ |
| 6 | 6 | 2 | $4.43422\times10^{-16}$ | $5.65610\times10^{-5}$ |
| 7 | 7 | 2 | $2.83038\times10^{-19}$ | $5.61002\times10^{-5}$ |
| 8 | 8 | 2 | $1.38316\times10^{-22}$ | $5.56397\times10^{-5}$ |

Here $g=\lambda=1$. Matrix powers verify the exact first orders and leading coefficients. The small gated tails use order-40 Taylor propagation. Its analytic truncation bound uses the absolute row-sum norm of $H$ and a geometric bound on the remaining series. The independent matrix exponential agreed within $1.04\times10^{-9}$ relative to the receiver amplitude norm over the five tests. This checks the small receiver components separately from the total state norm.

## A bound uniform in path length

Let $X|G,i\rangle=x_G(i)|G,i\rangle$, with $x_G(i)$ the position in the **current** path measured from the sender. Decompose $H=D+T+T^\dagger$ where $D$ stays within layers of $X$ and $T$ raises $X$ by one. In each layer, a forward hop is a partial isometry with coefficient $g$. A forward switch is another with coefficient $\lambda$. Each is one-to-one on its supported basis states. The different layers have orthogonal sources and targets, so $\|T\|\le g+\lambda$, independent of $L$. This avoids a bound proportional to the norm of the entire graph Hamiltonian.

For $\mu>0$, conjugation by $e^{\mu X}$ changes $T$ to $e^\mu T$ and $T^\dagger$ to $e^{-\mu}T^\dagger$. The norm of $(\widetilde H-\widetilde H^\dagger)/(2i)$ for the conjugated generator is at most $2(g+\lambda)\sinh\mu$. Integrating the corresponding norm growth and removing the weight between layers 0 and $L$ gives

$$
\big\|P_L e^{-iHt/\hbar}P_0\big\|
\le \exp\left[-\mu L+\frac{2(g+\lambda)\sinh\mu}{\hbar}|t|\right].
$$

The squared bound applies to arrival probability. This is an exponential transmission bound for the single-particle channel in the prepared path family. Lag and distance enter in the same way for every size. The argument uses the actual transitions of the evolving graph. A Lieb–Robinson bound on general observables would require a separate operator analysis. [Lieb–Robinson context](https://arxiv.org/abs/math-ph/0603064)

## Vertex Gauss invariance leaves a neutral bridge available

Attach an electric bit $e_{ij}$ to every occupied edge and impose, in the even-total-charge sector,

$$
q_i^{(1)}+q_i^{(2)}+\sum_{j:ij\in G}e_{ij}=0\pmod 2.
$$

There is one mobile excitation of each species. A gauge-dressed hop changes the charge parity at its endpoints and flips the electric bit of the traversed edge. These changes cancel in Gauss parity at both endpoints. A swap that replaces neutral edges by neutral edges changes no Gauss parity. These are symmetric operators on the physical states. Gauge invariance therefore permits neutral link changes alongside loop operations.

In the two-cycle seed, put both species at vertex 0 and set all occupied electric bits to zero. Both constraints are satisfied at each vertex. Delete $01,45$ and add neutral edges $04,15$. A first hop along $04$ moves species one to vertex 4 and sets $e_{04}=1$. A second moves species two to 4 and restores $e_{04}=0$. Now the reverse swap restores the graph. Each step preserves the local Gauss values. The degree and both species numbers are also conserved. After the fourth action, the two original components and every flux bit are restored and the neutral pair has moved between them. No individual component was built into the Gauss operators.

The gauge replay enumerated exact off-diagonal words through order four and checked Gauss parity on every transition it used. A specified species reaches 4 at order two with the final graph unrestricted. The pair reaches 4 at order three. Restoring both the graph and flux with the pair at 4 first occurs at order four, with four available swaps and two hop orders giving eight shortest words. With unit couplings, the joint probability begins at $t^8/9$. A single net charge cannot end on the other side with the original graph and zero flux, since the sum of the Gauss law over that final component fixes its charge parity. The neutral pair satisfies the same boundary law and still crosses. Thus the charge-flux relation constrains the state without specifying all future communication channels.

## Boundary of the result

The incidence gate gives exact isolation and a distance-dependent transfer estimate while allowing internal rewiring. Its component conservation also prevents joining initially separate components. The growing paths were supplied as an initial family. The positive result establishes causal continuity for this update rule in that family. A mechanism that forms the family, derives the gate from an independently motivated conservation law, or gives agreement across several independent physical probes remains open. The gauge counterexample rules out relying on the vertex Gauss constraint alone for the same protection. The foundational verdict remains **B/C**.

## Reproduction and review

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B program/incidence_locality_20261130/incidence_locality.py
```

The script uses the graph builder from PR #4 with a selectable move generator. Its default preserves the unrestricted model. Replays of PR #4 and PR #5 reproduced their recorded JSON byte for byte. The reference environment was Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. An independent check can derive the graph-distance cases, count the advancing first-arrival words, check the norm of the layer-raising part, and reconstruct the charged-pair sequence before reading the output. [Test specification](TEST_SPEC.md) · [Recorded output](RESULTS.json)
