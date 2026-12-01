# Assembly, cut permeability and long-distance influence

Use simple pair registers at capacity two with stages $0,m,b,r$ for empty, reserved, established and written. The nonempty stages each carry one capacity unit per endpoint. Write $\lambda_N=\kappa/\sqrt{N-1}$, with $\eta,\mu,\nu,p$ the wedge, establishment, writing and pivot couplings. Take $\hbar=1$. Rates in this note are Hamiltonian matrix elements. The dynamics are unitary.

## The scaling required by orthogonal reservations

Let $T^+_{ij}=|m\rangle_{ij}\langle0|s_i^-s_j^-$ where $s_i^-$ is the unit-amplitude truncated lowering shift. In the physical occupation basis, $\sum_{j\ne i}T^+_{ij}$ has column sum at most $N-1$ and row sum at most two. The induced-norm inequality therefore gives

$$
\left\|\sum_{j\ne i}T^+_{ij}\right\|\le\sqrt{2(N-1)} .
$$

Applied to the all-free state, the left side generates $N-1$ orthogonal outcomes and its action has norm exactly $\sqrt{N-1}$. The weak encounter action at a vertex is bounded uniformly for the chosen scaling. The complete weak generator has norm $O(N)$ by summing the anchored bounds. Conversion, writing and pivots also have $O(N)$ norm from their row sums at fixed degree cap. For wedge terms, the number of active length-two walks is $O(N)$, giving the same estimate. A single probe with bounded hopping on the actual graph contributes $O(1)$.

For any fixed cut $A\mid A^c$, let $P$ be the projection onto initially absent cross registers, including absent reservations. On the range of $P$, wedge closure and pivots cannot create the first crossing. Conversions and writing require an occupied register, and probe hopping requires an established link. The only outgoing maps are weak reservations. Their images for distinct cross pairs are orthogonal. Thus

$$
\|(1-P)HP\|\le \lambda_N\sqrt{|A|(N-|A|)}.
$$

Comparing with the block-diagonal Hamiltonian by Duhamel's formula bounds the probability of any cross reservation or bond by $\lambda_N^2 |A|(N-|A|)t^2$ for a state initially in $P$. For a singleton, inverse-size scaling gives an upper bound $\kappa^2t^2/(N-1)$ on acquiring any incident reservation or bond in bounded time. From the fully blank start the expected participating fraction under this scaling vanishes. More generally $\lambda_N=\kappa/(N-1)^\alpha$ with $\alpha>1/2$ has the same obstruction. $\alpha<1/2$ gives a divergent anchored action on the blank state. $\alpha=1/2$ is the power that permits both uniformly bounded anchored action and a nonzero short-time assembly fraction for this interaction.

## A positive assembly fraction at a fixed short time

Let $O_i$ project onto the event that site $i$ belongs to a fully written triangle. In the degree-two sector the triangle is saturated and each site belongs to at most one. Start from all free units and empty registers. For a particular labelled triangle, the first nonzero written amplitude uses nine transitions: one reservation, one establishment and one write per edge. At this order no pivot can contribute because the nine steps already exhaust the necessary increments in occupied, established and written edge counts.

With all weak reservations, $9!/(3!)^3$ interleavings contribute. A wedge-assisted last reservation requires the first two edges fully written. There are three choices of closing edge and $\binom{6}{3}$ interleavings of the first two edge histories. The subsequent three steps occur in sequence. With all signs aligned, the modulus of the leading amplitude coefficient is

$$
c_N=\mu^3\nu^3\left(\frac{\lambda_N^3}{216}
   +\frac{\eta\lambda_N^2}{6048}\right).
$$

The paths finish with just the three selected edges written at this order. Orthogonality of the distinct terminal triangles containing $i$ gives

$$
\langle O_i\rangle_t=\binom{N-1}{2}c_N^2\,t^{18}+O(t^{20}).
$$

All matrices and the initial basis state are real, so the probability is even in time. The displayed leading coefficient is at least

$$
\beta=\frac{\kappa^4\eta^2\mu^6\nu^6}{4(6048)^2}>0
\qquad (N\ge3).
$$

The coefficient with $\eta=0$ is of order $1/N$. The nonzero large-$N$ leading coefficient by itself would only be a formal expansion. The following uniform remainder makes it an existence result at fixed time.

### Size-independent remainder

For any fixed order $k$, $\|\operatorname{ad}_H^k(O_i)\|$ is bounded independently of $N$. To see this, expand $O_i=\sum_{\{j,l\}}r_{ij}r_{il}r_{jl}$ and expand the commutators into elementary ordered products. Each commutator that survives touches a vertex in previous supports. Every support is a pair or a connected three-vertex motif. The union of the abstract vertices and the pair registers in each product is connected and rooted at $i$. It suffices to bound one abstract pattern of coincident vertex labels and one operator order at a time, since their number depends only on $k$.

In a fixed ordered product, each elementary map is a partial one-to-one graph transition. Projectors testing a record are included as maps that leave the stage unchanged. Identify the registers required to be nonempty before their first use, or nonempty after their last use. These form graphs $E_{\rm in},E_{\rm out}$ on the same abstract vertices, with component counts $c_{\rm in},c_{\rm out}$. An unused isolated vertex is counted as a component in this step. Sweeping through the product, every new active pair formed without a weak reservation already has its endpoints connected through the active witness or pivot motif. In the cumulative union of edges, only weak reservations can join two of the initial components. Therefore the product must contain at least $c_{\rm in}-1$ weak births. The reverse sweep needs at least $c_{\rm out}-1$ weak deaths. If $h$ is the total count of weak operations,

$$
h\ge c_{\rm in}+c_{\rm out}-2 .
$$

For a fixed initial labelled graph, embeddings of the pattern are bounded by $N^{c_{\rm in}-1}2^{v-c_{\rm in}}$, with $v$ the number of abstract vertices. Choose a root for each component other than the one containing $i$, then follow a spanning tree of occupied edges with at most two choices per step. The same bound for the final graph uses $c_{\rm out}$. These count the column and row sums of the absolute entries of the aggregate matrix for the product, after multiplying by its couplings. The factor $\lambda_N^h$ cancels the $N^{(c_{\rm in}+c_{\rm out}-2)/2}$ factor in the geometric mean of the bounds, up to a constant at fixed $k$. This proves the norm bound. The argument also permits the pivot, which changes two occupied flags while keeping its incidence edge.

The twentieth time derivative of the probability is consequently bounded uniformly in $N$, since unitary conjugation preserves the commutator norm. Taylor's theorem gives a uniform remainder constant $M$ in the displayed expansion. For $0<t\le t_0$ with $M t_0^2\le\beta/2$, the probability is at least $\beta t^{18}/2$ for every $N\ge3$. Permutation invariance identifies this probability with the expected fraction of sites in fully written triangles. This is an existence bound. It supplies no estimate of useful density at the finite replay's calibration times or of concentration around the expectation.

## A uniform bound around a saturated triangle

Prepare the three internal pairs of a set $A$ of size three in the written stage. The exterior can be in any allowed state. The triangle occupies both units at every site of $A$, so all cross registers are empty. Let $H_{\rm sep}=PHP+(1-P)H(1-P)$ for the cut projection above. Within $P$ the only terms changing an internal triangle stage are its own births, conversions, writing and pivots. Their sum $V$ obeys

$$
\|V\|\le v_N=3(\lambda_N+\eta+\mu+\nu)+2p.
$$

Each of the three pair ladders uses at most one recorded-wedge witness, and the pivot block on three vertices has row sum at most $2p$. The probe Hamiltonian is diagonal in the organization labels and can be retained in $H_{\rm sep}-V$.

To create a free unit anywhere in $A$, one original edge must reverse through $r\to b\to m\to0$. A pivot cannot produce the first vacancy in $A$. Terms with fewer than three insertions of $V$ in the Dyson expansion cannot reach a state with spare capacity in $A$. The three-insertion remainder therefore bounds the norm at time $s$ of the projection onto states with any such vacancy by $v_N^3 |s|^3/6$. On that projection the norm of the outgoing cross term is at most $a_N=\lambda_N\sqrt{3(N-3)}$. Duhamel comparison of the full evolution and separated evolution yields

$$
\left\|(e^{-iHt}-e^{-iH_{\rm sep}t})\psi\right\|
 \le \frac{a_N v_N^3 |t|^4}{24}.
$$

This bounds the trace distance between the two full pure-state evolutions and hence any measurement effect's contrast. A probe initially in the triangle stays there under $H_{\rm sep}$. Its actual exterior arrival probability obeys the square of this bound, capped at one. The bound is uniform because $a_N\le\kappa\sqrt3$ and $v_N\le3(\kappa+\eta+\mu+\nu)+2p$.

For the projection onto the original three records, the only initial departures are three orthogonal record erasures, with coupling norm $\sqrt3\nu$. A block-diagonal comparison gives $P(\mathrm{same\ records},t)\ge1-3\nu^2t^2$. In that comparison evolution both probes propagate on a frozen triangle, giving joint partner arrival $8/9$ at $T=\pi/(3g)$. The same norm difference bounds the error of the internal receiver effect, giving

$$
P_{\rm in}(T)\ge \frac89-\sqrt3\nu T.
$$

These estimates hold for a conditioned written triangle produced by the assembly law, since they allow any exterior state. At the stated rates the internal bound exceeds $0.662$ and the exterior bound is below $0.0034$ at $T$, uniformly in $N$. Scaling all organization couplings together by a factor $\xi$ multiplies the assembly time by $\xi^{-1}$ at the same dimensionless time. The internal error bound scales as $\xi$ and the exterior probability bound as $\xi^8$ at fixed probe horizon. The scale controlling permeability can thus be chosen independently of exterior size, at the cost of a proportionately slower assembly.

The exact first exterior arrival order includes the three steps to release capacity, one weak cross reservation, conversion to an established link and the hop. The record-sensitive probe needs another write. This gives orders six and seven. Returning to all the original graph and record registers adds the reversal of the used cross channel and restoration of the released original edge, giving eleven and thirteen. The replay checks these orders on the complete joint supports, including alternate pivot and wedge histories. The analytic cut estimate works at all times and is only useful while its right side is small.

## A remaining autonomous shortcut

Prepare a written path $G$ of length $L=N-1\ge4$. Its original endpoints $a,b$ each have a spare unit and share no recorded wedge. On the bond-sensitive single-excitation sector, the amplitude from $|G,a\rangle$ to the channel whose only graph change is a new established $ab$ link and whose probe is at $b$ starts as

$$
\left|\langle G+ab,b|e^{-iHt}|G,a\rangle\right|
=\frac{\kappa\mu g\,|t|^3}{6\sqrt{N-1}}+O(t^4)
$$

at each $N$. The three steps are a weak reservation, conversion and hop. Here $g$ is the hopping energy. The $O(N)$ Hamiltonian norm permits an explicit sequence of times $t_N=N^{-5}$. The fourth-order remainder has norm $O(N^{-16})$, while the leading amplitude has order $N^{-31/2}$. Thus the receiver probability is bounded below by a positive constant times $N^{-31}$ along that sequence. This rules out a size-uniform exponential arrival bound in the initially prepared path distance under this stationary Hamiltonian. Fixed-threshold propagation times remain open. The saturated-triangle bound concerns a different preparation with no spare units.

The two results locate the remaining problem precisely. The same law can form finite operational boundaries at nonzero expected density and suppress their finite-horizon permeability uniformly in the exterior size. A spatially uniform causal cone would require additional structure in the law that generates compatibility, since the present weak encounter term is a direct pair process.
