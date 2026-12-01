# U₁ · Finite renewal, operational autonomy and interaction support

1 December 2026 · Work · Layer II

The record-gated bank can load a second packet after the first has drained. A stationary two-packet test registers an intervening bank-empty interval with a missing record and observes a rewritten, refuelled channel later. The parent stage dynamics rewrites it. The second packet supports subsequent retention. This extends the finite maintenance mechanism of PR #10.

The geometry effort has a separate result. A comparison of internal arrival with the joint exterior bound certifies operational time separation for prepared cycles. An extra choice of coupling and dilution scaling yields a growing ratio. An exact algebraic support identity explains why unrestricted local matrix-factor probes in a permutation-symmetric generator cannot by themselves pick a sparse geometry. [Autonomy and algebra derivations](AUTONOMY.md)

## Protection bound for the full PR #10 sector

Let $Q$ be the projection onto a charged bank with its record absent, across all banks in the one-packet sector. In $H(U)=H(0)+UQ$, let $A$ bound the top energy of the unpenalized $1-Q$ block and $-B$ bound the bottom energy of the unpenalized $Q$ block. These are after subtracting the common bare packet energy. Let $c=\|QH(0)(1-Q)\|$. With $U-A-B>2c$, the two spectral bands separate. The PR #10 spectral projection estimate gives

$$
P_{\rm charged,\ erased}
\le \frac{4c^2}{(U-A-B-c)^2}
$$

at all times for a state initially outside $Q$. A sufficient detuning for charged erasure at most $\epsilon\in(0,1)$ is $U\ge A+B+c+2c/\sqrt{\epsilon}$. This uses the full kinetic bands rather than a two-level gap. With the calibrated row bounds $A+B=6.30855$ and $c=0.125$, the sufficient values are approximately 7.224 for 10% and 8.934 for 1%. These values apply to the charged-erasure event under the stated assumptions.

For a particular record $e$, the total erasure probability includes trials where its bank is empty:

$$
\Pr(\bar r_e,t)
\le (1-\langle W_e\rangle_t)+\frac{4c^2}{(U-A-B-c)^2}.
$$

This turns bank occupancy into an explicit additional requirement. If its absence is bounded by $\ell_0$ on a time window, the same sufficient detuning formula can use the residual error budget $\epsilon-\ell_0>0$. The estimate alone gives no bound on $\ell_0$.

| PR #10 at $U=8$ | Probability |
|---|---:|
| Isolated two-state fixed-bank erasure envelope | 0.09756% |
| Full one-packet charged-erasure upper bound | 2.5471% |
| Target bank absent at time 8 | 1.3445% |
| Full target erasure upper bound using that bank probability | 3.8916% |
| Actual total target erasure at time 8 | 1.3651% |
| Actual target both charged and erased at time 8 | 0.0220% |

The first row is the user's isolated analytic reduction with $J=c$. The full-sector bound is sufficient and conservative. In this sample most erasure weight is on the uncharged branch. More stored packets would change the physical sector and could change the bandwidth and erase channels, so this calculation does not assign a linear protection law in packet count. [PR #10 spectral bound](../relational_regulation_20261201/README.md#an-energy-bound-on-charged-erasure)

## Two packets and an internal history witness

Use the $N=2$ stage sector, so the single possible pair still has the full $0\leftrightarrow m\leftrightarrow b\leftrightarrow r$ ladder. A finite input lead extends the symmetric donor channel of PR #10, and a finite sink extends its bank. There are 128 input modes, 16 bank modes and 128 sink modes. All packet hopping is nearest-neighbor within this device. The input-to-bank hop requires a written record. Bank-to-sink hops remain allowed. Two prepared packets of bare energy four occupy the input lead at different distances. They cannot pass, and the bank can hold at most one. At bank occupancy the absent record incurs energy eight. The bank, leads, packet preparations, exclusion and detuning are supplied. The $293{,}888$-state sector includes the organization, both packets and an audit bit.

The audit bit starts empty. Its flip term is enabled only while the leading packet is in the sink, the trailing packet remains in the input lead, and the record is unwritten. These conditions imply an empty bank. The bit can flip back. It is an internal coherent witness with the same coupling in every arm.

To have the terminal event **leading packet in sink, trailing packet in bank, record written and audit bit set**, a nonzero transition history must include the leading packet passing the written entrance into the bank, draining to the sink, and a depleted, unwritten stage in which the audit can be set. The later packet must pass the written entrance as well. This is a support statement for histories contributing to a terminal quantum effect. The replay reports the raw terminal probability and performs no intermediate measurement or record selection.

The first directed support order into the audited effect is 123 from the written start and 126 from blank. The leading packet needs at least 17 hops to the sink and the trailing packet 103 hops to the bank, from the rightmost sites in their initial supports. Erasure, audit and rewriting add three steps. Blank formation adds another three. This minimum uses a unique pair of starting positions and the off-diagonal amplitudes have a common sign, so there is no leading cancellation.

| Readout | Active | Reserve blocked | Detuning disabled | Active from blank |
|---|---:|---:|---:|---:|
| Written and first packet in bank at 8 | 75.50% | 75.50% | 52.94% | 0.1221% |
| Drained and unwritten at 28 | 71.99% | 71.99% | 73.07% | 0.1192% |
| Written and second packet in bank with first in sink at 60 | 52.39% | 0% | 10.68% | 0.08373% |
| Audited subset of that terminal event at 60 | **43.93%** | **0%** | **9.73%** | **0.07073%** |
| Total target record probability at 60 | 66.63% | 59.83% | 26.49% | 24.63% |

Blocking only the reserve packet leaves two packets in the closed energy ledger and forbids its passage to the bank. The record can return on its own under the original stage ladder, as the blocked arm shows. The audited and funded effect measures what reloading adds. At time 68 that effect has fallen to **0.824%** in the active arm. The second packet also leaves the bank. This is a finite replenishment cycle with genuine emptying and reappearance of a written stage. It leaves restoration of arbitrary logical contents and repeated fuel regeneration open.

Total excitation number is two. The bare feed, bank and sink contributions at time 60 in the active arm are **2.42700**, **2.53391** and **3.03909**. The expectation of the complete Hamiltonian, including stage motion, hopping, detuning and the audit term, stays at eight. The sink retains degrees of freedom inside the closed model and can return a packet. This experiment supplies a finite reserve, timing through stationary transport, and a reversible internal audit. It performs no thermodynamic reset or renewable work production.

## Scope and replay

The occupation algebra supports finite renewal of an existing relation and a small all-blank witness under one stationary law. The causal front still needs a microscopic account of compatibility support. The two-front comparison locates where new physics would have to enter without requiring an extension of ordinary quantum dynamics for the renewal demonstration. Extended space, fixed-coupling autonomy at increasing size, and a representation-theoretic derivation of the factorization remain open. Foundational verdict **B/C**.

[Pre-replay specification](TEST_SPEC.md) · [Results and energy ledger](RESULTS.json)

~~~sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B \
  program/relational_renewal_20261201/renewal_replay.py
~~~

The PR #10 replay matches its archive. Repeated runs matched the two-packet and autonomy series. A separately built dense four-cycle model reproduces both probe curves at the checked times. The analysis separates projected numerical inner transport from the inequalities on larger exteriors. Independent RAI review is pending.
