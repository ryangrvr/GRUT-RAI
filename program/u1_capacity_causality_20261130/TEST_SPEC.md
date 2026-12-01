# U₁ capacity, causal continuity and operational boundaries

30 November 2026. Record these controls before the full replay. Analysis of the tree schedules, including small exploratory motif searches, preceded this specification.

## Pivot depth

Work with simple labelled trees on the vertices of a prepared path of length $L$. A pivot $(i,k,j)$ keeps $kj$, removes $ik$ and adds $ij$ when the edges to keep and remove exist, $ij$ is absent, the vertices are distinct, and $d_j<Q$. In one layer allow vertex-disjoint pivots enabled before that layer. Check capacity and connectivity at each layer. Report constructive depths for $Q=3,4$ for $L=2^m$, $1\le m\le10$, and representative nonpowers of two. Check the $Q=2$ reachable subspace for small $L$. Prove lower bounds for each case and state whether the controls are scheduled or autonomous.

For $U\sum_v(d_v-2)^2$, check the constant-barrier schedule that creates one defect, propagates it resonantly, and removes it on reaching the far end. Report its depth and the maximum diagonal energy above the starting path. Analyze exactly resonant dynamics in the path energy band. For the autonomous tree Hamiltonian with pivots and active-edge hopping, check the earliest nonzero arrival order on small trees and derive a size-uniform bound for receiver arrival from a prepared path. Keep Taylor order and finite-threshold propagation separate.

## PR #7 generalized to capacity two

Keep four interchangeable vertices and all initially blank pair records. Lift the capacity sector from $C_i=1$ to $C_i=2$. Each simple hard-core bond spends one unit at each endpoint. Blank bonds can form and dissociate across any pair with coupling $\kappa=1/32$ and records can toggle on any occupied bond with $w=1/32$. Add each incidence-gated pivot with matrix element $-p$, where $p=1/32$, if the moved bond is blank. A pivot retains the incidence edge, including its record, and creates the new bond blank. All terms remain active during readout. Use no diagonal capacity penalty. Compare pivot-on and pivot-off formation to report the dynamical effect of the new term. Check the $C_i=1$ zero-pivot limit against the PR #7 organization matrix.

Use the original two probe couplings with two interpretations of their free-unit factor $f_i$. Run both $f_i=q_i/2$ (proportional availability) and $f_i=\mathbf{1}_{q_i=2}$ (the free channel requires two units). Both agree with the original probe law at $C_i=1$ when one unit is required. Hold all other ingredients fixed. Keep the original complete uniform floors, coupling strengths and probe operators. Check all 24 permutations on the organization and full readout matrices.

Start with the all-free organization state, scan $\kappa t=0,1/8,\ldots,8$, and use the first maximum of the probability of exactly a fully written matching. The original formation threshold was 0.10. Report whether the higher-capacity case clears it. On the PR #7 grids, measure within-pair and joint exterior $D_T$ from a recorded pairing, before binding, and after erasing the record on that pairing. Retain the full bipartite cut at the receiver. A bounded pairing witness needs the two partner distances over 0.90, the two exterior distances under 0.02, and formation over 0.10. Determine whether the probes infer the same pairing from their individual source-to-site matrices. For the full formation state, inject a source symmetric under permutation with a uniformly matched source reference. Report joint probabilities of complete record and partner or exterior arrival with no intermediate record selection.

With the uniform floors removed, compute exact Taylor orders for the two probes with and without restoration of the original organization. Test the expectation that a cross pair can form directly using spare capacity, so the two-unit free-channel case first allows hops across it at order three (writing needed) and order two (binding suffices). Report the case with proportional availability as a control. Evaluate the continuous-time record-survival bound with all departure channels included.

## Coherence readout

On the original $C_i=1$ model, compare the normalized coherent component with two written records and its mixture over the three labelled matchings. Calculate the effect of tracing out incomplete bond and record supports. Test a global phase witness using the original stationary Hamiltonian followed by an all-free, all-blank test. This is an access comparison on prepared states.

The experiments use defined Hamiltonians within standard quantum mechanics. The test fixtures supply the path for propagation, the probe couplings for readout, and the record operator. The ledger must distinguish those inputs from algebraic consequences, simulated results and open foundational claims.
