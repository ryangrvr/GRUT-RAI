# U₁ · Collective constituents and historical recovery

1 December 2026 · Work · Layer II

The four-spin singlet code can carry a historical bit through the finite renewal cycle of PR #11. The same code gives a useful obstruction to interpreting protected subspaces as constituents on their own. Alternative singlet partitions can share physical states, and two staged cross contacts are enough to couple their encoded observables through virtual transitions. An occupied-link record can identify the partition in the prepared examples.

## Capacity and spin in the same algebra

At each vertex keep the capacity register and a spin half. Let $s_{ij}$ be the stage of a link, taking values $0,m,b,r$ for empty, reserved, established and written. Then

$$
C_i=q_i+\sum_{j\ne i}\mathbf 1_{s_{ij}\ne 0},\qquad
H_{\rm spin}=J\sum_{i<j}\mathbf 1_{s_{ij}\in\{b,r\}}\,\mathbf s_i\cdot\mathbf s_j.
$$

The charge-balanced stage operators can act as the identity on spin. The spin interaction preserves each $C_i$ and global spin, and the sum over all pairs is permutation invariant. In a sector with an isolated usable four-clique, its internal exchange reduces to $J\mathbf S^2/2$ up to a constant. The energies above the ground sector are $0,J,3J$ with multiplicities $2,9,5$. Two swaps of physical spins generate the matrix algebra of the two-dimensional singlet. This construction realizes capacity conservation and the V1 singlet together, with spin and its interaction supplied.

Eight spins admit 35 partitions into two unordered four-cliques. The rank-four product singlet projectors sum to ten times the projector onto the 14-dimensional total singlet. The sum is permutation invariant, so it is a scalar on the irreducible eight-spin singlet multiplicity space, and its trace fixes the scalar. Particular supports have the following overlaps. The trace distances compare normalized product-code projectors.

| Number of shared sites between the compared four-site supports | Principal cosines | Spin-only trace distance | With orthogonal occupation records |
|---:|---|---:|---:|
| 3 | $1/2,1/2,1/2,1/2$ | 0.86603 | 1 |
| 2 | $1,1/3,0,0$ | 0.73570 | 1 |

In the two-site-overlap case, a physical state belongs to both candidate partitions. Thus knowing that the spins are in a product singlet code need not identify which four sites form a constituent. In the prepared occupation sectors, usable-link membership does identify the factorization independently of a propagation test. Reading that information still requires physical access to the occupation record.

## Recovering the historical bit

Use two written contents $r_0,r_1$ that have the same committed capacity. A stationary writer replaces the PR #11 transition between the established blank state $b$ and a written state by

$$
H_{\rm write}=-\nu\sum_{h=0}^1
\bigl(|r_h\rangle\langle b|+|b\rangle\langle r_h|\bigr)\otimes |h_L\rangle\langle h_L|,
$$

where $|h_L\rangle$ is a logical basis state of the singlet backup. The writer's selectors have a physical expression in the spin Casimir and a pair exchange. The route, detuning and audit respond to the written-stage projector summed over both labels. In a definite backup sector, the isometry that substitutes $r_h$ for the single written stage intertwines every term of the PR #11 Hamiltonian, including the feed, bank, sink and audit. This gives the same raw audited renewal probability for either historical bit. After replaying the parent, the exact lift gives **43.9301%** for the correct restored label with the charged bank and audit at time 60 from a written start. The value for the blank start is **0.07073%**. The wrong-label event vanishes in each matched backup sector.

The damaged-state control directly evolves the 1,360-dimensional one-packet Hamiltonian. Both histories start in the same established blank state with identical donor and bank preparations. The controls differ only in the surviving singlet. The mixed-backup arm follows by linearity from the two pure backup evolutions. The full energy expectation is four units in each arm.

| Backup at time zero | Correct label and charged at time 12 | Wrong label and charged at time 12 |
|---|---:|---:|
| Correct | 17.2505% | 0 |
| Inverted | 0 | 17.2505% |
| Equally mixed | 8.6252% | 8.6252% |

All entries are absolute probabilities. The resource supports the same write and protection process for both values. The surviving singlet determines the recovered content. More generally, for equally likely damaged states with accessible trace distance $D$, any common recovery channel and readout have success probability at most $(1+D)/2$. If no accessible history survives, the label is no better than a guess. The experiment restores either of two classical contents from an intact backup. It supplies the backup and finite fuel, and leaves damaged backups and arbitrary quantum-state recovery open.

## Virtual access and fixed-rate protection

One capacity-stage contact cannot act on the singlet multiplicity, even through virtual spin excitations. Two staged contacts to different sites of each clique produce a mixed logical coupling. Its first nonzero Schur-complement coefficient is $-0.0279728182\,t^8$ at zero reference energy, with $t$ the stage hopping strength. Exact rational arithmetic confirms all lower coefficients vanish. In the full 224-state total-singlet calculation at $t=1/8$, two exchange observables in the second clique detect the coupling. At the specified long-time diagnostic, their input-code commutator norms both reach 1.47148 on a scale from zero to two. The worst-case probability of leaving the code at that time is 9.817%. The one-contact control is exactly dark to these encoded readouts.

On a prepared chain of these codes, fixed Ising and transverse couplings give an exponentially suppressed history-flip bound. With $K=1$ and $h=1/2$, 32 blocks keep the certified flip probability below 1% out to approximately $4.96\times10^8$ model time units. This uses a history observable concentrated near an end of the prepared chain. [Schur complement, physical readouts and fixed-rate bound](EFFECTIVE_INTERACTIONS.md)

## Consequence for U₁C

Occupation can identify an effective constituent, the singlet can preserve information within it, and the contact algebra determines which of its logical distinctions can influence another constituent. The contact example gives a fixed-order virtual interaction for any eligible pair of cliques in the fixture. For an emergent geometry, an independent account of the support of those contacts is still required. The prepared-chain memory guarantee gives increasing protection at fixed rates on that support. Fixed-rate operational autonomy under graph changes or growing exterior access remains unresolved, as do spontaneous formation of the encoded constituents and shared extended geometry. Foundational verdict **B/C**.

## Reproduction

Run from the repository root using Python with NumPy, SciPy and SymPy. The first command prints the floating-point replay as JSON. The second uses a separate rational spin basis to verify the virtual coupling and compares it with the archived result.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B \
  program/relational_constituents_20261201/constituents_replay.py
python3 -B program/relational_constituents_20261201/exact_virtual.py
```

The PR #11 replay and the new numerical replay matched their respective archives. The exact calculation reproduced the leading coefficient and the lower-order zeros. Independent RAI review remains pending. [Specification fixed before replay](TEST_SPEC.md) · [Replay results](RESULTS.json)
