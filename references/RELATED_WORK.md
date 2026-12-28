# Relation to earlier work

[Scientific model](../science/model.md) · [Collective converse](../science/collective_converse.md) · [Attaining measurements](../science/attaining_measurements.md) · [Phase boundary](../science/phase_boundary.md) · [Bibliography](references.bib)

## What this account adds

The task is to estimate a signed Pauli contrast with a fixed hidden word and known, independently noisy classical markers. Earlier observations cannot choose a later block's measurement. The [noisy-marker theorem](../science/noisy-markers.md) identifies the minimax local hypothesis-exclusion error as the parameter controlling the full batch exponent. A posterior-weighted odd-Pauli bound and a two-axis GHZ measurement give the two sides. The [erasure case](../science/phase_boundary.md) gives a worked specialization.

## Marker information and single-copy feedback

Goldar, Qin, Zhu, Gong and Wakin, [arXiv:2610.38922v1](https://arxiv.org/abs/2610.38922v1), already construct a ternary hidden-Pauli marker–signal family with a scalar parameter, separable inputs, a one-round adaptive local protocol, and an exponential separation from nonadaptive arbitrary global **single-copy** measurements. Their Theorems V.1 and V.10 distinguish the local-asymptotic and finite-accuracy statements. Section II-B excludes measurements joining different copies; Section VIII-C explicitly raises the multicopy question.

The present [finite-accuracy theorem](../science/noisy-markers.md#polynomial-budgets-and-goldars-noisy-qubit-markers) applies to their original commuting qubit markers. It gives the exact single-copy exponential base, the growing-block polynomial threshold, and an attaining protocol. Their local-asymptotic minimax problem uses a separate accuracy criterion.

Mishra, Nussbaum and Wilde define classical antidistinguishability (hypothesis exclusion) and identify its asymptotic error exponent as a multivariate Chernoff divergence in Theorem 7. Here the finite-block minimax exclusion problem supplies a parameter for another task: estimating a signed quantum signal. [Primary paper](https://arxiv.org/abs/2309.03723v2)

## Coherent marker exclusion

[Johnston, Russo and Sikora](https://doi.org/10.22331/q-2025-02-04-1622) give an eigenvalue criterion for antidistinguishability of pure states with circulant Gram matrices. [Roy et al.](https://arxiv.org/abs/2601.14410) establish finite-copy exclusion for sets of distinct pure states. Their task ends at ruling out a state. The Fourier-basis construction in the [cyclic-marker protocol](../science/coherent-marker-readout.md) gives the specific two-copy measurement used here and pays separately to identify each marker for final decoding.

[Peres and Wootters](https://doi.org/10.1103/PhysRevLett.66.1119) give a collective advantage for identifying repeated quantum signals. The distinct claim here is a separation in signed-Pauli specimen cost for one fixed source with noncommuting marker qubits. Once the markers become classical records, the lower bound allows arbitrary later payload measurements and adaptive readout order across sites. The collective receiver uses only two copies per signal block and performs its pure-state exclusion measurement separately at each site. Goldar et al. supply the marked-learning task and the original comparison for commuting markers.

## Sharp programming with late axis information

[Heinosaari, Miyadera and Tukiainen](https://doi.org/10.1007/s11128-017-1541-y), *Limitations on post-processing assisted quantum programming* ([arXiv:1610.07319v2](https://arxiv.org/abs/1610.07319v2)), establish that different sharp observables can be programmed by nonorthogonal states if the classical output maps may depend on the desired observable. Their Section 3 quaternion example programs three orthogonal spin axes with program fidelity $`1/\sqrt2`$ (the unsquared pure-state overlap). Example 2, equation (27), gives this fidelity as a universal upper bound for programming two orthogonal spin axes. Applied to the tilted-trine pairwise fidelity $`\sqrt{1-3t(1-t)}`$, it supplies the necessity of the stated local sharpness interval. The [explicit forbidden-kernel construction](../science/local-programmed-readout.md) proves sufficiency for this particular marker family and links the joint measurement to the marked-learning task by an unconditional cap-one specimen upper bound. The program is supplied by the source, and the missing word is identified from counted specimens; no desired axis is given to the measurement apparatus at signal time.

[Heinosaari and Tukiainen](https://arxiv.org/abs/1412.0419) prove orthogonality of pure programs for distinct sharp observables in the absence of observable-dependent post-processing. There is no conflict: the three-bit output is a common refinement and the selected bit depends on the actual axis only during final classical decoding. Inherited programmable-measurement ideas are distinct from the demonstrated singleton-block learning consequence of this source.

## Spatial measurements and programmed interference

[Ippoliti, *Quantum* **8**, 1293 (2024)](https://doi.org/10.22331/q-2024-03-21-1293), Section 4, evaluates GHZ-basis classical shadows for compatible Pauli observables. For a suitable restricted family of weight-$`k`$ strings the squared shadow norm scales as $`(3/2)^k`$ at large $`k`$. The experiment has no tilted quantum markers. A GHZ basis alone need not give a bounded score for an arbitrary full-support word.

Here the [site instrument](../science/spatial-readout.md#a-local-instrument-with-a-qubit-output) uses the supplied marker to make two amplitudes differ by the desired Pauli and a phase. Summing signed GHZ effects and decoding with the late word yields a bounded first moment for every axis word at fixed group count. The [converse](../science/spatial-readout.md#a-bound-that-works-across-different-partitions) allows different spatial partitions in different terms of one effect. It bounds sample cost even when each site can access marker and payload jointly. The local sharp-program obstruction above only excludes exact reproduction of each local projective measurement. Goldar et al.'s Section V uses markers diagonal in a common basis, so those markers cannot supply the interference used here.

The same GHZ readout can run with one persistent control qubit. This separates the number of sites entangled in an effect from the memory surviving a site boundary. The restriction is one pass within each specimen, with no entangled resource shared in advance and no feedback between specimens.

## Signed Pauli information and two-copy adaptation

Chen, Gong and Zhang, [arXiv:2412.19022v1](https://arxiv.org/abs/2412.19022v1), Theorem 1.2, prove that nonadaptive two-copy measurements require $`\Omega(2^{n/2})`$ copies for signed Pauli shadow tomography, whereas adaptive two-copy measurements suffice with $`O(n)`$ copies at constant accuracy. Their proof compares the hidden families $`(I+P_a)/2^n`$ and $`(I-P_a)/2^n`$ through a measurement-information budget.

Thus failure to recover Pauli signs with a fixed two-copy primitive is already known. Our result concerns a different scalar task with explicit marker information, a block cap growing with system size, and the point at which nonadaptive learning becomes polynomial. The Pauli information-allocation method is shared prior machinery.

Chen, Gong and Ye, [arXiv:2404.19105](https://arxiv.org/abs/2404.19105), provide the broader measurement/memory taxonomy and optimal Pauli-estimation tradeoffs. Their adaptive signed-observable protocols are also relevant context; a memory-width tradeoff is a different resource statement from the batch-size theorem proved here.

## Conjugate-state access is a different resource

King, Wan and McClean, [arXiv:2403.03469v1](https://arxiv.org/abs/2403.03469v1), published in [PRX Quantum 5, 040301 (2024)](https://doi.org/10.1103/PRXQuantum.5.040301), study displacement-amplitude learning. Theorem 1 gives a prime-dimension lower bound for measurements on $`K`$ ordinary copies under $`K\leq1/(12\varepsilon)`$. Theorems 2 and 5 instead exploit supplied conjugate states $`\rho^*`$, with Theorem 5 also resolving signs through a hypothesis-dependent procedure.

We assume neither conjugate-state preparation nor a controlled unknown-state oracle. Their result already shows that the type of quantum access can matter more than a small copy-count overhead. Our marker-conditioned block threshold neither supplies nor simulates that access.

## Existing multicopy hierarchies

Nöller, Tran, Gachechiladze and Kueng, [arXiv:2510.08070v2](https://arxiv.org/abs/2510.08070v2), establish an infinite hierarchy of multicopy learning tasks. The current full text's Result 4, Theorem 9 and Corollary 12 cover each local dimension $`d\geq2`$ not divisible by four: Weyl–Heisenberg amplitude estimation is hard for **adaptive** measurements on fewer than $`d`$ copies and efficient with $`d`$ copies, at fixed nontrivial accuracy. The local dimension and observable family change with the degree. These are amplitudes of linear expectation values; “degree” denotes the required number of simultaneous copies, not the polynomial degree of a state functional.

This is prior art for sharp multicopy thresholds. Our distinction is a fixed qubit signal with classical markers, one signed parameter, and a feedback-versus-batch-size boundary: feedback already makes the single-copy experiment efficient. The hierarchy's adaptive lower bound therefore does not transfer to this marked source. The full v2 statement is broader than the prime/square-free summary still visible on some abstract pages.

## Foundations used without a novelty claim

Premeasurement versus postmeasurement side information and its connection to incompatibility are established themes; see Carmeli, Heinosaari and Toigo, [Physical Review A 98, 012126 (2018)](https://doi.org/10.1103/PhysRevA.98.012126). Gill and Massar's [information-budget analysis](https://doi.org/10.1103/PhysRevA.61.042312) is related background for the single-copy antecedent. Pauli orthogonality, purity bounds, trace-norm duality, classical relative-entropy bounds and binary testing reductions are standard tools.

The GHZ state, its stabilizers and its preparation/measurement circuits are also standard; see [Greenberger–Horne–Zeilinger (1989)](https://doi.org/10.1007/978-94-017-0849-4_10) and [Nielsen–Chuang](https://doi.org/10.1017/CBO9780511976667). The project-specific calculation is their use to attain marker-averaged signed-observable coverage. Entanglement in this measurement construction does not make the input source entangled, and the theorem gives no necessity claim for that particular attaining measurement.

The comparisons above identify inspected versions and controlling statements. They credit inherited mechanisms and delimit the supported difference; they are not an exhaustive priority claim.
