# GRUT acquired physical response

**Builder-verified Layer II benchmark · 30 November 2026 · Independent RAI review pending**

A physical cue changed the later quantum channel between two probes under one time-independent Hamiltonian. It did so by writing a configuration into free coordinates of a protected parity code. The completed write predicted the later channel. Cutting off the cue after writing preserved the measured access. Moving the record into an isolated register removed that access while preserving the information in the complete system.

GRUT's working question is whether the organization of one interacting reality helps determine which parts can observe, influence and develop through one another. This calculation establishes one precise mechanism in ordinary quantum mechanics. The topology of the clock and probe apparatus is supplied. Progress toward a theory of actual spacetime would require explaining the underlying interaction structure and recovering the same causal relations with independent physical probes.

## Construction

The four-cell parity code has pins $p_i$ and local parities $x_i=u_i\oplus v_i$. Its energy, in units of $j$, is $10\sum_i p_i+\sum_i(x_i\oplus x_{i+1})$. The working sector has all pins zero and all $x_i=Q$. The pair actuator $S_n=X_{u_0}X_{v_0}$ changes the routing bit $n=u_0\oplus u_1$ and preserves each local parity. The matched spectator actuator $S_s=X_{u_2}X_{v_2}$ changes $s=u_1\oplus u_2$ and preserves $n$. Both identities were checked on all 4,096 code basis configurations. The dynamics are simulated in the invariant orbit of the selected pair flip.

The sender $L$ and receiver $R$ always couple to $c$ and $d$ with the same $g=\sqrt3$. The additional bond of strength $J=2$ joins $e$ to $f$ for $n=0$ and $c$ to $d$ for $n=1$. The hidden Hamiltonians have the same spectrum $\{-J,0,0,J\}$. The connected probe Hamiltonian is the four-site perfect-transfer chain, acting in the vacuum and single-excitation sector. An excitation injected at $L$ has receiver amplitude $i\sin^3 t$ for $n=1$ and zero for $n=0$. [Christandl et al.](https://doi.org/10.1103/PhysRevLett.92.187902)

The full Hamiltonian includes the code, cue bit $w$, enable bit $b$, clock $C$ and probe. In clock periods as time units with $\hbar=1$, it is

$$
H=H_{\rm code}+H_C+f_W(\hat q)\,\theta P_{w=1}\big(P_{b=1}S_n+P_{b=0}S_s\big)
+f_P(\hat q)\frac{\pi}{2}\big(P_{n=0}H_0+P_{n=1}H_1\big).
$$

The fixed functions $f_W,f_P$ occupy disjoint positions on the ring clock and each integrates to one over a clock period. A localized clock state moves through the write window and then through the probe window. Its kinetic energies are evenly spaced, $2\pi k$. The cue and probe input begin independently prepared, and both latch bits begin at zero. Values of $w,b$ select sectors of the same generator. Readouts at clock times 0.46 and 0.94 are analysis snapshots of the same uninterrupted unitary evolution. This is a finite version of clock-controlled autonomous dynamics with the specific spectrum, windows and preparation declared in the test specification. [Woods, Silva and Oppenheim](https://arxiv.org/abs/1607.04591) · [Recorded test specification](TEST_SPEC.md)

## Measured channel

The vacuum-input calibration measures $p_h=\Pr(n=1\mid h)$ at the end of the write. In the separated-window limit the later channel, after a fixed receiver phase correction, is

$$
\mathcal N_h(\rho)=p_h\rho+(1-p_h)|0\rangle\langle0|\operatorname{tr}\rho,\qquad
D_h=p_h,\qquad F_e(h)=\frac{1+3p_h}{4}.
$$

Here $D_h$ is the receiver trace distance between vacuum and excitation inputs, and $F_e$ is entanglement fidelity against ideal transfer. The finite calculation propagates the two basis inputs, measures the actual excitation arrival and evaluates the actual vacuum–excitation overlap. Together these determine the receiver channel because the interaction conserves probe excitation number and leaves the vacuum unexcited. Occupations determine the probe-only channel in the ideal model even when the route is coherent, since tracing the orthogonal routing states removes their cross terms. This formula requires an independently prepared probe and a routing record held during the probe operation.

| Arm | $D_{h=0}$ | $D_{h=1}$ | $F_e(h=0)$ | $F_e(h=1)$ |
| --- | ---: | ---: | ---: | ---: |
| Intact cue | 0 | 0.900000 | 0.250000 | 0.925000 |
| Independent fair cue | 0.450000 | 0.450000 | 0.587500 | 0.587500 |
| Same writer applied to spectator | 0 | 0 | 0.250000 | 0.250000 |

The intact and independent-cue arms have the same unconditional channel for fair histories. History conditions the intact response through its correlation with the physical writer. The spectator arm writes its selected bit with the same 0.90 probability, without opening the route.

Two additional diagnostic interventions were run after recording the baseline. At the write snapshot, an ideal cue flip moves the state to the undriven $w=0$ sector of the same generator. The later transfer still gives $D=0.900000$ and $F_e=0.925000$. If the acquired detent is also swapped into an isolated blank register, the same receiver returns to $D=0$ and $F_e=0.25$. These interventions are diagnostic ideal operations between snapshots. The uninterrupted run uses the internal clock and has no such intervention.

For any fixed completely positive trace-preserving evolution followed by discarding inaccessible degrees of freedom, independent future inputs give a general control bound. If the history is encoded in apparatus states $\sigma_h$ and $\sigma_{h'}$, then

$$
\tfrac12\|\mathcal N_h-\mathcal N_{h'}\|_\diamond\leq\tfrac12\|\sigma_h-\sigma_{h'}\|_1.
$$

For each possible input and reference, apply trace-distance contractivity to the two tensor products with the same input. Taking the optimum gives the bound. In the ideal routing model the left side equals $|p_h-p_{h'}|$. The excitation input attains it and the two component channels have diamond distance at most two. Classical routing mixtures attain equality in the control bound when the route is the apparatus record. If the record is stored somewhere the channel cannot couple to it, its distinguishability need not carry over to a difference in response. In particular, a single-pass distinguishability threshold $D_*>0$ can be reached only if $p_h\ge D_*$. When it is reachable, the first calibrated probe time is $\arcsin[(D_*/p_h)^{1/6}]$ in the probe's time units. These are task-specific access statements on an installed graph.

## What coherent access adds

The active write prepares $\sqrt{1-p}|0\rangle-i\sqrt p|1\rangle$ before probing in the ideal limit. For an excitation input, the connected branch transfers it to $i|R\rangle$ and the disconnected branch leaves it in a superposition on $L,c$. Coherence between the configurations is present in the global state and can be tested by joint effects. Compare the evolved state with its dephased counterpart in $n$, with the clock traced out.

| Accessible system | Trace distance from the route-dephased state at readout |
| --- | ---: |
| Receiver | 0 |
| Routing bit and receiver | $<10^{-17}$ |
| Routing bit and both endpoints | 0.2738172594 |
| Routing bit and all probe sites | 0.3000000000 |

In the route-and-receiver reduction, the excitation in the discarded complement distinguishes the two configurations, causing their cross term to vanish in the ideal limit. Retaining both endpoints exposes the component that stays at $L$. The joint observable $S_n\otimes(|L\rangle\langle R|+|R\rangle\langle L|)$ then has expectation $2\sqrt{p(1-p)}\cos(\sqrt3\pi/2)\approx-0.547635$ for the coherent run and zero after routing dephasing. Evaluating this effect specifies the physical degrees of freedom a future interference readout would have to couple. The propagation apparatus implements the write and transfer, and the joint effect is evaluated mathematically at readout.

## Resources and verification

The largest clock had 257 states. Its prepared bare energy was $804.247719$ above its bare ground, with standard deviation $40.000000$, in inverse clock-period units. The peaks of the sampled writer and probe interaction norms were $13.075839$ and $43.184820$. The final clock overlaps the freely translated initial clock to numerical precision at that dimension. Over dimensions 65, 129 and 257, all recorded propagations preserved the full mean energy to within $5.6\times10^{-14}$ and preserved input-column overlaps to within $3.8\times10^{-15}$. The matrix-free and independently assembled dense propagators agreed within $1.5\times10^{-14}$ in amplitude at dimension 65. The clock costs are preparation and coupling requirements of this model. Energy conservation in the run supplies no preparation, reset or cyclic-operation efficiency result. The clock's kinetic term is nonlocal in the clock position basis. Its role is to account for sequencing in the finite model.

This provides an example of acquired responsiveness through a known interaction law. It leaves the source of the cue, the spontaneous generation of possible couplings, handoff of an independently functional writer, and a probe-independent geometry open. It fits the existing EA0 distinction between selecting a behavior of a supplied generator and deriving the accessible structure from the generator. The foundational verdict remains **B/C**. [EA0 independent verification](../../EA0_INDEPENDENT_VERIFICATION_01.md)

## Reproduction and independent review

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B program/acquired_routing_20261130/acquired_routing.py > /tmp/grut-routing-results.json
```

Reference environment is Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. The numerical acceptance checks run with the script. Two fresh runs agreed to $1.5\times10^{-14}$ across their numerical fields. The final digits can vary. [Recorded output](RESULTS.json)

For RAI, independently check the invariant sector reduction, the finite clock evolution across both windows, the distinction between input trace distance and entanglement fidelity, and the phase-sensitive effect before and after dephasing. The key causal check is the comparison between the cue cut and the cut plus record relocation. Recompute the frozen observables before comparing to the recorded numbers.
