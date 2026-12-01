# Causality under capacity-conserving pivots

## Microscopic rules

Use a hard-core link $n_{ij}$ and a free occupation $q_i\in\{0,\ldots,Q\}$, with a finite unit shift $s_i^\pm$. The constraint is $C_i=q_i+\sum_{j\ne i}n_{ij}=Q$. Link birth $L^+_{ij}=b_{ij}^\dagger s_i^-s_j^-$ and its adjoint commute with every $C_v$. The incidence-conditioned birth $n_{ik}n_{kj}L^+_{ij}$ and its reverse conserve component membership. In particular, removal by that reverse needs the two-edge bypass to exist.

For distinct $i,k,j$, the pivot adding $ij$, removing $ik$, and keeping $kj$ has operator

$$
P(i,k,j)=n_{kj}b_{ij}^\dagger b_{ik}s_j^-s_k^+.
$$

$P(i,k,j)^\dagger=P(i,j,k)$. A uniform sum is Hermitian and invariant under relabelling. All local $C_v$, edge number and component membership are conserved by pivots. When record bits are present, invariant projectors impose that the moved bond is blank in each direction. The record on the incidence edge remains unchanged.

With $H_p=-p\sum_{i,j,k\ \mathrm{distinct}}P(i,k,j)$, an orientation of the free-capacity current is

$$
J_{kj}=-\frac{ip}{\hbar}\sum_{i\ne k,j}\big[P(i,k,j)-P(i,j,k)\big],
\qquad
\dot q_k\big|_{p}+\sum_j J_{kj}=0 .
$$

The factor $n_{kj}$ makes this an operator on presently available incidence links. Each pivot releases one unit at $k$ and spends one at $j$. Birth and death add local source terms to the free-capacity equation. The full conservation law is $\dot q_k+\sum_j\dot n_{kj}=0$.

## Scheduled folding

Take a prepared labelled path of length $L$ between two distinguished endpoints. Depth counts layers of vertex-disjoint pivots enabled before the layer. The pivot unitaries in one layer commute on the enlarged register space because their vertex and link register supports are disjoint. Each eligible pivot can be pulsed to exchange the two configurations. The depth is a controlled-circuit result with prescribed scheduling.

| Capacity | Minimum depth as $L$ grows | Explanation |
|---|---|---|
| $Q=2$ | Infinite for $L\ge4$ | Only the end vertex and its path neighbor can exchange positions at each end. |
| $Q=3$ | $\Theta(\sqrt L)$ | Branches can grow along the path. Combining two occupied branches requires an endpoint. |
| $Q\ge4$ | $\Theta(\log L)$ | Two interval trees can be combined in at most three pivot layers. |

At $Q=2$, when the receiving site is a leaf, the lost edge and kept edge belong to its first two path segments. Each pivot exchanges the first two or last two vertices in path order. For $L\ge4$ the two pairs of positions are disjoint and the original endpoints stay at least $L-2$ apart. The minimum depths for $L=1,2,3$ are $0,1,2$.

For any $Q$, a new edge spans two edges of the preceding graph. Expanding each edge of a final shortest path gives a walk at most twice as long in the preceding graph. Direct adjacency therefore needs at least $\lceil\log_2 L\rceil$ layers.

### Capacity three lower bound

Fix the original endpoints and call their current unique path the backbone. Removing the backbone leaves hanging trees. An interior backbone vertex can support one hanging tree. An endpoint can support two. Mark each vertex the first time it belongs to a hanging tree attached to either endpoint.

To check the update, cut both old edges of a pivot conceptually, giving sides containing $i,k,j$. If both endpoints lie on the same side, the backbone is unchanged. Combining two hanging trees through a backbone vertex requires two existing hanging branches there, which occurs only at an endpoint. If the endpoints lie on the $i,j$ sides, the pivot removes $k$ from the backbone. The new hanging tree contains $k$ and its single prior hanging tree, if any. If the endpoints lie on the $i,k$ sides, the pivot brings $j$ onto the backbone, consuming a vertex of the hanging tree. If the endpoints lie on the $k,j$ sides, the pivot moves the hanging $i$ side between backbone vertices. A receiving interior vertex with a hanging branch already has degree three, so it cannot accept another in this last case.

Consequently, away from the endpoints a hanging tree can inherit unmarked vertices from at most one old hanging tree and acquire at most one newly off-backbone vertex per layer. Vertex-disjoint supports preserve this count. A pivot that removes a vertex from the backbone includes the new attachment vertex, and no second pivot in that layer can alter that attachment. Rearrangements wholly inside a hanging tree preserve its size. Each endpoint can receive at most one such new tree in a layer. Trees already attached to an endpoint contain marked vertices.

After layer $t$ a hanging tree therefore contains at most $t$ still-unmarked vertices, and at most $2t$ vertices can be marked in that layer. At completion all $L-1$ interior vertices are marked, so $L-1\le D_3(L)(D_3(L)+1)$. The proof permits endpoint branches to leave and return because a mark is counted only once.

### Capacity three upper bound

Divide the prepared path into disjoint intervals of width $b$ and, if needed, one shorter interval. Within an interval with left endpoint $l$, pivot the moving edge at $l$ past successive rightward vertices. The skipped vertices form one hanging chain rooted at the right endpoint. Targets have an available unit because the next vertex has yet to receive the moving edge. The intervals can work in parallel, in at most $b-2$ layers for $b\ge2$.

The reduced backbone has at most $2\lceil(L+1)/b\rceil$ vertices. Sweep from the original left endpoint. Skip the next backbone vertex, attaching it and its hanging tree to the left endpoint. It has just lost a backbone edge and its degree is at most two. Use that spare unit to attach the previously stored hanging tree to it, leaving one free unit at the left endpoint for the next step. Each skipped vertex uses at most two layers. Taking $b$ of order $\sqrt L$ proves the upper bound.

### Capacity four upper bound

Represent an interval by a link between its two ends, with all other vertices in a single tree attached to the left end. Size-two intervals initialize this representation. For a merge, let the backbone be $l-u-v-r$, with stored trees rooted at $a$ off $l$ and $b$ off $v$, when present. Apply $(l,u,v)$ and $(r,v,l)$. The edge $lr$ exists, $v$ stores $u$ and the former right payload, and $l$ still has its old payload. If $a$ exists, apply $(a,l,v)$ to join it to $v$. Even with both payloads, all degrees stay at most four. The output again has just one tree attached to the left end. Merge disjoint pairs of intervals in parallel at each level and attach a final unpaired vertex in one extra pivot if needed.

The replay checks disjointness, capacity and connectivity through length 1,024 and validates the small minimum depths by exhaustive search. At $L=1024$ the two constructed depths are 123 and 27. They are upper bounds for that finite length.

These asymptotic depths also hold for layers of globally commuting full pivot pulses with overlapping supports. Each pulse either fixes a basis graph or exchanges it with its unique pivot partner, up to phase. A pulse that fixes the initial graph can be omitted from a commuting layer. An active pulse stays active after any subset of the other commuting pulses, since those unitaries preserve orthogonality of its two graph images. The enabled pulse supports have bounded overlap at fixed $Q$: at most $3Q(Q-1)$ contain any vertex. Greedy coloring by support overlap splits the layer into a number of disjoint layers bounded solely by $Q$. This argument concerns full deterministic pulses.

## Energy and resonant folding

In a tree, $n_1=2+\sum_{d\ge3}(d-2)n_d$ and

$$
H_{\rm cap}=2U+U\sum_{d\ge3}(d-2)(d-1)n_d.
$$

With degree cap four the excess is $2Un_3+6Un_4$. The pivot energy change is $2U(d_j-d_k+1)$. Within the projected path energy band, every resonant pivot is an end exchange of the $Q=2$ kind. Once a single degree-three defect exists, it can move resonantly across an arbitrarily long path.

Specifically apply $(0,j-1,j)$ for $j=2,\ldots,L$. The first step costs $2U$, the middle steps cost zero, and the final step returns $2U$. The labelled original endpoints become adjacent in $L-1$ pivots, at a barrier of just $2U$ independent of length. In an exactly resonant layer a distance-reducing pivot at an interior receiver must remove a degree-three or higher vertex from the backbone. A layer can shorten the path by at most $B+2$ if at most $B$ such defects exist. Constant-defect resonant folding takes linear depth. This is a scheduled construction, including the initial and final off-resonant controls. Finite-$U$ stationary amplitudes and a thermodynamic-limit protection bound remain open.

## Autonomous evolution on prepared trees

For a single excitation at $x$ and receiver $b$, let $d=d_G(x,b)$. Pivots and active-edge hops change $d$ by at most one. A Taylor word connecting distance $L$ to zero thus needs at least $L$ factors. The word of $L$ hops along the initial path exists and, with the negative off-diagonal couplings used here, cannot cancel at leading order. This gives exact first order $L$, independent of the folding schedules. Arbitrary diagonal energies preserve this order.

A finite-threshold bound follows using the positive diagonal observable $M=(1+d)^{-1}$. The normalized commutator $M^{-1/2}(i[H,M]/\hbar)M^{-1/2}$ has entries of absolute size $|H_{ss'}|/\big(\hbar\sqrt{(1+d)(1+d')}\big)$ on the transitions with $|d-d'|=1$. Its other entries vanish. A distance-changing pivot touches the current $x$–$b$ path. Per path vertex at most $3Q(Q-1)$ oriented length-two pivots can be enabled, counting the three roles of that vertex. At most $Q$ hops are available. The maximum absolute row sum of this Hermitian matrix is bounded by

$$
\Gamma=\frac{\sqrt2}{\hbar}\big[3|p|Q(Q-1)+|g|Q\big],
$$

where $g$ is the single-hop strength. Integrating $d\langle M\rangle/dt\le\Gamma\langle M\rangle$ yields

$$
P_{\rm receiver}(t)\le \langle M\rangle_t
\le \frac{e^{\Gamma |t|}}{L+1}.
$$

This bound gives a logarithmic lower bound on time to a fixed detectable arrival probability, with size-independent microscopic couplings. The controlled schedules establish a generator-level obstruction to uniform linear propagation for $Q\ge3$. The autonomous estimate leaves linear propagation undecided. Standard Lieb–Robinson bounds give a point of comparison when microscopic interactions have fixed geometric locality. Relativistic symmetry would require additional evidence. [Bravyi, Hastings and Verstraete](https://doi.org/10.1103/PhysRevLett.97.050401)

## Allowing relationship birth changes the conclusion

The tree proofs use pivots and hopping only. If unconditioned link birth is also enabled, two endpoints with free units can acquire an edge in one matrix element no matter how far apart they were. With bond-sensitive transport this gives an order-two arrival by birth then hop. Record-sensitive transport can instead use birth, writing, then hopping. This obstruction exists in the elementary Hamiltonian, before considering parallel control or its Lie closure. At a fixed uniform transport floor the elementary arrival order is one. A scalable model needs a physical law for link nucleation and a size-controlled background.

For fixed birth and hop amplitudes $\kappa,g>0$ and no uniform floor, the bond-sensitive obstruction also excludes a size-uniform exponential arrival tail in the initial path distance. Start in $|G,a\rangle$ and project onto $|G+ab,b\rangle$. With hopping on occupied links only, the first matrix element is $\langle G+ab,b|H^2|G,a\rangle=\kappa g$. At fixed capacity and couplings, the norm of the full generator in the physical sector is $O(N^2)$ for $N=L+1$. The birth terms account for the quadratic bound, and the pivot row sum grows at most linearly. Taking $t=N^{-7}$ in fixed units makes the norm of the third-and-higher Taylor remainder $O(N^{-15})$, while the leading amplitude has magnitude $\kappa gN^{-14}/(2\hbar^2)$. Thus receiver probability is bounded below by a constant times $N^{-28}$ at these short times. A bound of the form $Ae^{-\mu(L-v|t|)}$ with $A,\mu,v$ independent of $N$ is incompatible with this family. This short-time obstruction leaves fixed-threshold arrival times open.

Requiring both endpoints to be isolated at birth leaves an exact second obstruction. From all isolated vertices, such births create pairs, and incidence pivots and closures preserve component membership. No larger bound component can then form. The same microscopic theory still needs a merger mechanism that supports extended organization with a size-uniform bound on remote influence.
