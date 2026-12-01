# Collective access, cut horizons and compatibility

Use the PR #9 pair stages $0,m,b,r$, two capacity units per vertex, and $\hbar=1$. Write $\lambda_N=\kappa/\sqrt{N-1}$ for diffuse reservation, and $\eta,\mu,\nu,p$ for recorded-wedge assistance, conversion, writing and blank-bond pivots. The following conclusions use the specified dynamics and preparations.

## Orthogonal destinations can carry a collective signal

The single-reservation control gives the matrix element an operational meaning. The sender encodes a bit by preparing a local sector that permits one reservation, or a sector that leaves the exterior vacuum unchanged. The enabled sector has exterior destination states $|j\rangle$ for $j=1,\ldots,M=N-1$. After reservation the sender holds the same spent state for every $j$. The Hamiltonian couples the starting state to the normalized sum of the destinations with amplitude $g$. This is a controlled star sector with supplied sender access.

After tracing the sender, the exterior state for the enabled input is

$$
(1-P)|0\rangle\langle0|+P|W\rangle\langle W|,
\qquad P=\sin^2(gt),\qquad |W\rangle=M^{-1/2}\sum_j|j\rangle.
$$

The other input gives exterior vacuum. On a receiver group $S$ the trace distance is $|S|P/M$. The joint event of any occupied destination attains it. Dephasing the different occupied destinations preserves this contrast. The collective advantage in detecting the reservation is therefore present even when the receiver can only read occupation. A receiver with access to the destination registers is assumed. Sending a probe in the full PR #9 system is a different encoding.

For $D_T=\sup_{0\le t\le T}D(t)$, the time to reach $\epsilon$ is $\tau_\epsilon=g^{-1}\arcsin\sqrt{\epsilon M/|S|}$ if $\epsilon\le|S|/M$ and infinite otherwise. For $M=64$ and $gt=\pi/4$, one receiver gets $0.0078125$, four jointly get $0.03125$, and all get $0.50$.

## A bound for any initially saturated written cut

Let $A$ contain $n_A$ vertices. Initially both units of every vertex in $A$ are committed to written, internal edges, so the induced network is a collection of simple cycles. The exterior has $B=N-n_A$ vertices with arbitrary allowed preparation. Let $P$ freeze the cross registers to the empty sector, and let $H_{\rm sep}=PHP+(1-P)H(1-P)$. Write $F_i$ for the projector onto free capacity at $i$.

The only departure from $P$ is a diffuse reservation. The output for each new cross edge is orthogonal to the outputs for other cross edges, and each reservation is a partial isometry on the eligible configurations. For $\psi\in P$,

$$
\|(1-P)HP\psi\|^2
=\lambda_N^2\sum_{i\in A,j\notin A}\langle F_iF_j\rangle_\psi
\le \lambda_N^2B\sum_{i\in A}\|F_i\psi\|^2.
$$

To bound vacancy at a given $i$ under the separated generator, count changes to at most four original pair registers: those touching $i$ or its two original neighbors. All are initially written. With no changes the local vacancies are blocked. To make a first vacancy at $i$ by dissociation takes $r\to b\to m\to0$. A pivot requires erasing an original $i$ bond first and using another original $i$ bond as anchor, since $i$ has room for no new anchor before its first vacancy. Its receiving neighbor must already have a vacancy. Two changes to the designated registers cannot accomplish that: one is needed for the erasure and one for the pivot, and an erasure by itself does not release a unit. This argument does not require freezing the rest of $A$.

The operator $V_i$ that changes any of the designated registers has row-sum norm at most

$$
v_N=4(\lambda_N+\eta+\mu+\nu+4p).
$$

For each pair the one-stage terms have the stated amplitudes, with at most one enabled closure witness at capacity two. A pivot changing the pair has at most two choices of moving endpoint and two choices of the common vertex. The bound includes their reverses through the same row count. Expanding about $H_{\rm sep}-V_i$, the terms with fewer than three $V_i$ insertions cannot contribute to the vacancy projection. The norm of the three-insertion Duhamel remainder is at most $v_N^3t^3/6$. Hence

$$
\|(e^{-iHt}-e^{-iH_{\rm sep}t})\psi\|
\le \delta(t)=\frac{\lambda_N\sqrt{n_AB}\,v_N^3|t|^4}{24}.
$$

This bounds joint exterior effect contrast against the separated reference. Two allowed sender inputs with the same exterior reduced state have joint exterior trace distance at most $2\delta(t)$, by contractivity and the identical separated reference exterior. For a single probe prepared in $A$ versus vacuum, the receiver distance is its arrival probability and is bounded by $\delta(t)^2$. The bounds can be capped at one. With $B/(N-1)$ of order one, the guaranteed horizon for a fixed contrast scales as $n_A^{-1/8}$ under this general estimate. This gives a uniform-in-exterior-size guarantee for fixed $n_A$. The measured lifetime for larger $n_A$ remains a separate question.

## Triangle-free cycles have a stronger guarantee

Freeze the *presence* of all $n_A$ original internal edges while allowing each to change among $m,b,r$. Within this frozen graph every internal site is still saturated. With no triangles, a recorded wedge cannot assist removal of an original edge. A pivot cannot create the first vacancy. The first departure from the frozen graph must be the weak transition from a reserved original edge to empty.

In the frozen graph, the probability amplitude of the reserved stage of any particular original edge is bounded by $\mu\nu t^2/2$. Indeed the norm in nonwritten stages is at most $\nu |t|$ starting from written, and the reserved stage can be fed only through the established stage at rate $\mu$. Two block-diagonal comparisons give these bounds even with probes whose Hamiltonian preserves the stages. Distinct first deletions are orthogonal. Comparing the full and frozen evolutions thus gives

$$
\delta_{\rm free}(t)=\frac{\lambda_N\sqrt{n_A}\,\mu\nu|t|^3}{6}
$$

as an additional bound when the saturated region has no triangles. The corresponding joint fixed-contrast horizon is guaranteed for times of order $\big((N-1)/n_A\big)^{1/6}$ at fixed couplings and threshold. This dependence comes from the suppression of the first opening. Propagation within the region requires its own bound. Both estimates tolerate extra block-diagonal probe or resource terms that preserve the stage registers and have no communication across the separated cut.

For a blank exterior, the first coefficient of any cross reservation or bond is also exact:

$$
P_{\rm cross}(t)
=\frac{2B\lambda_N^2\mu^2\nu^2}{(4!)^2}
\sum_{e\in E(A)}(\lambda_N+\eta\,\mathbf1_{\{e\text{ in a triangle}\}})^2\,t^8
+O_N(t^{10}).
$$

The order-four amplitude follows three reversals and a cross reservation through either endpoint of the opened edge. The resulting graph states are orthogonal. The real generator gives an even probability. With $N=5$, the coefficient is $6.985\times10^{-10}$ for a triangle with two exterior sites and $5.174\times10^{-11}$ for a square with one exterior site, a factor of 13.5 in this comparison. After dividing out $n_AB$, the coefficient per exposed pair is a factor of nine smaller for the square. Both cases have first exterior probe orders six and seven. The replay verifies the leading coefficients and the joint bounds on the declared grids.

## What transporting compatibility can accomplish

Suppose a law moves compatibility resources only inside current components and every elementary birth requires its endpoints to be in one of those components. Let $P_\Pi$ impose absence of links across the partition $\Pi$ of initially separate components. A basis transition under this law can only move within components or split them, so its output remains in $P_\Pi$. Hermiticity then gives $[H,P_\Pi]=0$. The result also holds with internal representation degrees of freedom if every term for them obeys the same support premise. It excludes a first merger at any time, including virtual sequences. In the concrete PR #9 catalog, all **71,680** directed nondiffuse transitions checked preserve the partition exactly.

If another sector can prepare compatibility across the initial partition, its support becomes part of the causal structure. A finite ladder on every admissible remote pair can delay the first nonzero transfer by a constant number of steps. A polynomially small leading coefficient at any such fixed order still excludes a size-uniform exponential tail in the initial path distance. In detail, suppose a chosen first nonzero matrix element of $H_N^k$ is at least $cN^{-a}$ in magnitude, and $\|H_N\|\le C N^b$ with $k,a,b$ fixed. At $t_N=N^{-u}$ for $u>a+b(k+1)$, the norm remainder of order $k+1$ is smaller than the leading amplitude. The resulting probability is at least a constant times $N^{-2(a+uk)}$. It is incompatible with a uniform exponential bound for a receiver at distance proportional to $N$. This applies to the order-three PR #9 shortcut and leaves fixed-threshold arrival times open.

For these constructions, representation selection can restrict which transitions exist. A causal role for the representation theory also needs a dynamical explanation of which constituents can access each other's compatibility carriers. The exact first-merger condition and the fixed-order shortcut give constraints on opposite choices of that support. They do not select an emergent metric, or establish a linear causal cone for the complete family.
