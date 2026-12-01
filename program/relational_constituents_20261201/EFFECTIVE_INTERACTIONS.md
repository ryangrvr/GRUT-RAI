# Interactions and fixed-rate protection of encoded constituents

## Physical contacts with capacity stages

The code of an isolated four-clique is the total-spin-zero space of its four spin halves. For two cliques $A,B$ the organization Hamiltonian, in units with $\hbar=1$, is

$$
H_0=\frac12(\mathbf S_A^2+\mathbf S_B^2).
$$

The product singlet code has energy zero. In total spin zero its complement at empty contacts contains $(S_A,S_B)=(1,1)$ at energy two and $(2,2)$ at energy six. This gives 14 spin states in total, four in the code. This is the same four-spin child code used in the V1 exchange construction.

The fixture keeps the internal cliques established and supplies enough spare capacity for the designated cross contacts. Every microscopic spin site can have four slots, of which three are used internally and one remains free. An allowed cross contact spends a unit at both endpoints when it changes from empty to reserved. Its $0,m,b,r$ ladder has hopping magnitude $t$, a unit excitation price for any nonempty stage, and exchange $g\,\mathbf s_{A,i}\cdot\mathbf s_{B,i}$ only in the usable stages $b,r$. We set $g=1/2$. The one-contact arm uses $i=1$. The two-contact arm uses $i=1,2$ with disjoint endpoints. The internal graph and eligible cross pairs are supplied. All contact states and the full total singlet sector are retained. The two-contact model has $16\cdot14=224$ states.

For this fixture let $P$ be the product singlet at empty contacts and $Q=I-P$. Write $H=H_{\rm fixed}+tT$, with $T$ the stage changes and $H_{\rm fixed}$ including the exchange on usable contacts. Define $D=QH_{\rm fixed}Q$, $T_Q=QTQ$ and $B=QTP$. Then

$$
H_{\rm eff}(0)=-t^2 B^\dagger(D+tT_Q)^{-1} B .
$$

The spectrum of $D$ is bounded below by $1-3g/4$. Every occupied contact contributes its unit price and its exchange can lower that by at most $3g/4$. In the empty complement the cost is at least two. The norm of $T_Q$ is at most twice the number of contacts. Thus at $t=1/8$ a positive lower bound on the complement stays in force, and the Neumann expansion about $t=0$ has a controlled domain. The actual minimum of the two-contact complement at this rate is 0.783717.

### What requires resolving more than one spin

The exact one-contact Schur complement on the code is scalar. To see this, separate the accessed spin in each clique. The three spectator spins must have total spin one half in any initial singlet, with a two-dimensional multiplicity. The internal Casimir and all terms touching only the accessed spin act as the identity on that multiplicity. The contact stages preserve it as well. This argument is all orders and allows virtual spin excitations. The graph may couple a physical spin without gaining access to the encoded degree of freedom.

The two-contact model is different. A contribution to the mixed logical-$ZZ$ term must use both contacts in their usable stages. Terms that resolve only one contact have the spectator argument above. Entering and leaving a usable stage from empty requires at least four stage changes per contact. The mixed term therefore first becomes possible at order eight.

For the declared $g=1/2$, the coefficient of that order is nonzero. Independent rational elimination in a nonorthogonal eight-spin singlet basis gives

$$
[t^8]\;\frac14\operatorname{tr}(ZZH_{\rm eff}(0))
=-\frac{2056423813376}{73515074470827}
\simeq-0.02797282 .
$$

All coefficients at orders two through seven are exactly zero. No higher contact or spin sectors from the declared fixture were deleted to compute the coefficient. The finite-$t$ replay confirms the approach to the coefficient.

| Stage rate | Exact-matrix Schur mixed $ZZ$ | Mixed $ZZ/t^8$ |
|---:|---:|---:|
| $1/8$ | $-2.08480\times10^{-9}$ | $-0.0349771$ |
| $1/12$ | $-7.17482\times10^{-11}$ | $-0.0308504$ |
| $1/16$ | $-6.87988\times10^{-12}$ | $-0.0295488$ |

### A readout under the full unitary

At $t=1/8$ the exact four low levels form a code band separated from the remaining spectrum. The untouched pair in each clique conserves its swap eigenvalue, so the levels have independent physical labels. Their mixed combination $J_{\rm spec}=(E_{00}-E_{01}-E_{10}+E_{11})/4$ is $-1.67517\times10^{-9}$. Use the declared diagnostic time $T=\pi/(4|J_{\rm spec}|)\simeq4.68846\times10^8$. This is a long-time phase test.

Use a physical swap of spins 1 and 3 in $A$ as the sender. The readouts in $B$ are the swaps of 1 and 3 and of 1 and 4. The measured norm is that of the commutator of the sender and the Heisenberg receiver, compressed to $P$ at the input. This is obtained from the complete unitary acting on the input code. It includes leakage and performs no normalization on a final projected state. In the two-contact arm the two norms are approximately **1.47148** on a scale from zero to two, with worst-case code leakage **9.817%** at that readout time. The one-contact norms vanish analytically by spectator multiplicity. Diagonalization at the same long time has residuals below $3\times10^{-7}$. The use of exact spectral splittings keeps the observable test distinct from propagation with the energy-dependent Schur matrix evaluated at zero.

This gives a restriction on an encoded route to geometry. The representation can remove the effect of some microscopic contacts, while a fixed finite sequence of legal capacity and spin operations couples two protected factors once two spins are resolved. The sequence length eight in this fixture does not grow with an independently proposed separation. Weak stage couplings can make this example very slow. With $t\propto N^{-1/2}$ and other fixture parameters fixed, its leading Schur coefficient only decays as $N^{-4}$. This is a result for the specified contact family. A size-uniform causal bound needs a further reason that such cross-contact patterns are absent or sufficiently suppressed at large separation in the full model. The accessible physical pair operators are supplied, and the probes do not infer a metric here.

## A fixed-rate protection mechanism on a prepared chain

The same isolated four-spin code realizes two noncommuting Pauli operators through exchange. Take $Z=-\Pi_{12}$ on the code, where $\Pi$ swaps two spins. In the singlet-pair and triplet-pair basis, $\Pi_{13}=\frac12 Z+\frac{\sqrt3}{2}X$ for the choice of $X$ in the replay. Both swaps preserve the clique spin Casimir. Thus the logical chain

$$
H=-K\sum_{j=1}^{M-1}Z_j Z_{j+1}-h\sum_{j=1}^M X_j
$$

can be implemented by spin exchange polynomials that preserve each code sector. The chain and its interblock terms are supplied. The model in this section holds the constituent support fixed.

For $r=h/K<1$, define $A_j=X_1\cdots X_{j-1}Z_j$ and $B_j=X_1\cdots X_{j-1}Y_j$. The $A_j$ square to the identity and anticommute. With $\mathcal N_M=\sqrt{(1-r^2)/(1-r^{2M})}$, the history observable is

$$
\Gamma_M=\mathcal N_M\sum_{j=1}^M r^{j-1}A_j .
$$

It squares to the identity. In the commutator, the field produces $2ih B_j$ and the preceding Ising bond produces $-2iK B_{j-1}$. They cancel in the sum except at the final site. Thus

$$
\|[H,\Gamma_M]\|=2K\mathcal N_M r^M.
$$

This is the strong-zero-mode mechanism for an open Ising chain. A truncation of the sum after $\ell$ blocks, renormalized to square to the identity, differs in norm by $\sqrt{2(1-\mathcal N_M/\mathcal N_\ell)}$. The history observable can be approximated near one end with exponentially decreasing error in $\ell$. [Strong zero modes and eigenstate phase transitions](https://arxiv.org/abs/1512.03441)

Let the two historical labels be the signs of $\Gamma_M$. For a state in either eigenspace, the norm of the amplitude to the other is at most $|t|\|[H,\Gamma_M]\|/2$, by the integrated commutator. The probability bound is the square of that expression. For $K=1$ and $h=1/2$ it certifies a time of at least $4.96\times10^8$ before a one-percent flip probability at 32 blocks. All microscopic parameters in this encoded chain are fixed across sizes. Explicit matrices through eight blocks check the commutator; the bound at 32 follows analytically.

The growth of a protected history time therefore has a simple fixed-rate realization on prepared support. Extending this bound to changing occupancy, recharge histories and the residual cross contacts would require a new control of $\|[H,\Gamma_M]\|$ for that full law. The chain calculation alone supplies no bound on exterior influence or on the operational autonomy ratio.

For comparison, general linked-cluster statements for Schrieffer–Wolff effective dynamics use the support of the interactions as input. The staged contact calculation here illustrates why the admissible cross support remains important even in a protected sector. [Bravyi, DiVincenzo and Loss](https://doi.org/10.1016/j.aop.2011.06.004)
