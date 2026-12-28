# One specimen suffices for coherent marker–payload readout

[Scientific overview](README.md) · [Two-marker exclusion and marker-first converse](coherent-marker-readout.md) · [Resource account](resources.md#local-markerpayload-readout)

Even one copy of a noncommuting marker can specify a sharp measurement if its label will be learned later and the outcome is allowed to depend on that late label. The receiver makes a fixed joint measurement of the marker and its own payload qubit. It reports three candidate signs, one for each of the three Pauli axes. Only the sign associated with the true marker axis must have the statistics of the sharp Pauli measurement (and be deterministic on its corresponding eigenstate). No hidden-word information is supplied to the measurement device.

This removes the need to pool two specimens or make a GHZ measurement across payload sites for the existing tilted-trine source. It gives a separation from reading the marker into classical data before accessing the payload.

## A sharp local receiver

At each site let $`j\in\{0,1,2\}`$ specify $`X,Y,Z`$, respectively. The marker and its parameter are

```math
|\psi_j(t)\rangle=\sqrt t\,|0\rangle+\sqrt{1-t}\,\omega^j|1\rangle,
\quad \omega=e^{2\pi i/3},\quad 0\le t\le1.
```

The parameter $`t`$ is supplied. The [original cyclic source](coherent-marker-readout.md#source-and-access) has $`t=3/4`$. For the Pauli axis $`j`$ write $`P_{j,s}=(I+s\sigma_j)/2`$ for its sign projectors. A fixed eight-outcome POVM $`\{E_s:s\in\{-1,+1\}^3\}`$ acts on the marker and payload, in that order. Its sharpness condition is

```math
\sum_{s:s_j=u}(\langle\psi_j(t)|\otimes I)E_s
     (|\psi_j(t)\rangle\otimes I)=P_{j,u}
\quad (j=0,1,2;\ u=\pm1).
```

**Theorem.** Such a receiver exists exactly when

```math
\frac12-\frac{\sqrt3}{6}\ \le\ t\ \le\
\frac12+\frac{\sqrt3}{6}.
```

The interval is closed, and in its interior a mixture of two finite symmetry orbits gives a receiver. The result includes the original marker source. The obstruction outside the interval applies to exact local sharp programming, not to arbitrary global learning.

A measurement with other outcomes and label-dependent stochastic classical post-processing can be refined to the same eight sign outcomes. For each initial outcome, generate the three signs independently according to its three post-processing laws. The resulting POVM has the same marginals.

## The forbidden-eigenvector kernels

Positivity implies that sharpness forces

```math
E_s\bigl(|\psi_j(t)\rangle\otimes|j,-s_j\rangle\bigr)=0
\quad (j=0,1,2),
```

where the ket on the right is a normalized eigenvector of $`\sigma_j`$ with eigenvalue $`-s_j`$. Conversely, for a complete POVM these three annihilation conditions suffice: at fixed $`j`$, the effect for a given sign after evaluating the program vanishes on the opposite eigenspace; the two sign effects sum to the identity.

For $`0\lt t\lt1`$, the three forbidden vectors are independent for every sign tuple. It is enough to check the all-positive and all-negative tuples because conjugating the payload by a Pauli changes an even number of signs and takes each seed tuple to the entire corresponding parity class. At $`t=1/2`$, their conjugate-transpose rows, up to nonzero row scales, are

```math
B_+=\begin{pmatrix}
1&-1&1&-1\\
1&i&\overline{\omega}&i\overline{\omega}\\
0&1&0&\overline{\omega}^2
\end{pmatrix},\qquad
B_-=\begin{pmatrix}
1&1&1&1\\
1&-i&\overline{\omega}&-i\overline{\omega}\\
1&0&\overline{\omega}^2&0
\end{pmatrix}.
```

The signed vector of the four three-column minors spans the respective kernel. Writing it as $`(v_{\pm,0},v_{\pm,1})`$ in its two marker components, direct expansion gives

```math
v_{\pm,0}^\dagger v_{\pm,0}=9\mp3\sqrt3,\qquad
v_{\pm,1}^\dagger v_{\pm,1}=9\pm3\sqrt3.
```

In particular the minors are nonzero. Changing $`t`$ multiplies the two column blocks of the forbidden row matrix by nonzero factors proportional to $`\sqrt t`$ and $`\sqrt{1-t}`$. Thus its rank is unchanged and one kernel vector is

```math
w_\pm(t)=\left(\frac{v_{\pm,0}}{\sqrt t},
                 \frac{v_{\pm,1}}{\sqrt{1-t}}\right).
```

Its normalized projector $`Q_\pm(t)`$ has marker-zero probability

```math
p_\pm(t)=\frac{(2\mp\sqrt3)(1-t)}
                    {t+(2\mp\sqrt3)(1-t)}.
```

The probability is unchanged by conjugating the payload by any unitary. It is also unchanged by a diagonal phase on the marker.

## Completeness fixes the interval

Every nonzero effect is a nonnegative multiple of its corresponding one-dimensional kernel projector. Every sign tuple belongs to one of the two parity classes above; its projector has marker-zero probability $`p_+`$ or $`p_-`$. The identity on the four-dimensional joint system has trace four and marker-zero trace two. Therefore completeness requires $`1/2`$ to lie between these two probabilities. Their formulas give precisely the interval in the theorem. At $`t=0`$ or $`t=1`$ all program states are identical up to global phase. Different coarse-grainings of a single payload POVM cannot give two incompatible sharp Pauli measurements: all its effects would have to commute with both projectors. Thus those endpoints are also excluded.

For sufficiency, choose weights $`\lambda,1-\lambda`$ on the positive- and negative-parity seed projectors so that

```math
\lambda p_+(t)+(1-\lambda)p_-(t)=1/2.
```

Let $`U=\mathrm{diag}(1,\omega)`$ act on the marker and let $`C`$ be the known payload unitary rotating the axes cyclically, $`X\mapsto Y\mapsto Z\mapsto X`$. Conjugate each seed by the three powers of $`U\otimes C`$. Each conjugate still annihilates the forbidden vectors for its all-equal sign tuple. Averaging over the three powers removes the off-diagonal entries of the marker marginal. Conjugate further by each of the four Pauli operators (including identity) on the payload, which preserves the forbidden constraints with the corresponding sign flips and twirls the payload to maximally mixed. The convex mixture with the two chosen weights then averages to the joint identity divided by four.

To obtain the measurement, multiply the averaged projectors by four, retaining their sign labels, and sum terms with the same label. Every resulting effect is positive, the sum is exactly the identity, and the annihilation conditions give the sharpness equation. This specifies all effects using fixed known parameters. A finite Naimark dilation, or equivalently a known isometry to an outcome register followed by computational-basis measurement, implements this POVM without another specimen. The weights and ideal gates need not belong to a discrete exact gate set.

At $`t=3/4`$, the two seed probabilities are

```math
p_+=\frac{7-3\sqrt3}{22},\qquad
p_-=\frac{7+3\sqrt3}{22}.
```

They straddle one half. At either boundary of the interval one orbit alone suffices. This theorem uses prior post-processing-assisted quantum programming rather than contradicting the no-programming theorem with fixed post-processing; see [attribution](../references/RELATED_WORK.md#sharp-programming-with-late-axis-information).

## The singleton-block learning protocol

Retain the signed payload and IID word-fixed model. Each specimen has one marker and one payload qubit per site. Use two predetermined groups of singleton experiments:

1. On the first $`M`$ specimens measure every marker in $`Y`$ and discard those payloads. The three possible means are $`0,+\Delta,-\Delta`$, where $`\Delta=\sqrt{3t(1-t)}`$. Infer the axis nearest to each empirical mean, but do not use the inferred word to control any later measurement.
2. On the remaining $`T`$ specimens measure every marker jointly with its own payload qubit using the fixed eight-outcome local POVM. Record the three candidate signs per site. No operation couples different sites or different source specimens.

At final decoding use the estimated word $`\widehat a`$ to choose the appropriate local sign from each recorded triple, multiply the chosen signs, and average the $`T`$ resulting parities.

If the word were supplied to the decoder, the sharpness equation makes this parity distribution exactly that of measuring $`P_a`$ on each payload, even though the payload sites need not be independent. Indeed, the tensor product of evaluated and coarsened local effects is the product of the stipulated Pauli projectors. Each parity has mean $`c`$, and all parities on distinct specimens are independent.

For failure allowance $`0\lt\delta\le1/3`$, the hard specimen budget can be taken as

```math
M=\left\lceil\frac{8}{\Delta^2}\log\frac{4n}{\delta}\right\rceil,
\qquad
T=\left\lceil\frac{2}{\epsilon^2}\log\frac{4}{\delta}\right\rceil.
```

Hoeffding's inequality and the union bound give whole-word error at most $`\delta/2`$ by controlling every identification mean to within $`\Delta/2`$. Applying Hoeffding again to the ideal-decoder parities gives error at most $`\delta/2`$ at accuracy $`\epsilon`$. On correct word recovery the two decoders coincide, so their union bound proves the asserted worst-case accuracy. All $`M+T`$ specimens are charged, including the discarded identification payloads. No signal block is rejected. The bound is uniformly

```math
O\left(\log\frac n\delta+\epsilon^{-2}\log\frac1\delta\right)
```

over the allowed tilt interval because $`\Delta^2\ge1/2`$. At the original tilt $`3/4`$, the marker-first lower bound is exponential in $`n`$ at every fixed cap, including one, while the coherent local cap-one protocol is logarithmic at fixed accuracy and confidence. The lower bound also holds for each fixed tilt in the interval other than $`1/2`$: the same covariant one-marker calculation gives $`e_1(t)=(\sqrt t-\sqrt{1-t})^2/3`$, and the existing product-posterior argument applies without alteration. At $`t=1/2`$ that exclusion error vanishes, so no strict exponential separation is claimed.

The two-copy marker exclusion and its GHZ measurement remain a distinct protocol that reads markers before touching any payload. The singleton receiver instead retains the relationship between a marker and the paired payload until their joint measurement. Outside the sharp interval, the [spatial receiver](spatial-readout.md) uses a bounded score in place of a sharp sign. It reaches logarithmic specimen cost up to $`t=5/6`$ and down to $`t=1/6`$. Its converse quantifies the necessary size of the groups in a measurement effect. A separate [fourth-moment bound](spatial-readout.md#a-limit-even-for-unrestricted-measurements) treats unrestricted one-specimen measurements at extreme tilt.
