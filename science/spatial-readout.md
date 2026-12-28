# How many sites must a single measurement join?

[Scientific overview](README.md) · [Sharp local programming](local-programmed-readout.md) · [Resource costs](resources.md#one-qubit-between-sites) · [Finite checks](../verification/README.md)

At marker tilt $`t=5/6`$, a detector acting on one site cannot exactly program the three Pauli measurements. Yet a detector that keeps one qubit as the sites arrive can learn the signed contrast from logarithmically many specimens. The detector makes **two amplitudes** interfere across the sites. Their relative phase becomes known at final decoding, so the detector need never identify an axis during the measurement.

## The spatial threshold

Use the [signed task and preplanned schedule](model.md#the-learning-task) at **one specimen per experiment**. The fixed hidden word $`w`$ has $`n`$ letters $`j=0,1,2`$ standing for $`X,Y,Z`$. A site consists of one [tilted-trine marker](local-programmed-readout.md#a-sharp-local-receiver) and one payload qubit. Set $`q=1-t`$ on this page, with known $`t`$. Write $`\omega=e^{2\pi i/3}`$. The marker states are independent across sites and independent of the payload at a fixed word. The marker and payload states are

```math
|\psi_j\rangle=\sqrt t\,|0\rangle+\sqrt q\,\omega^j|1\rangle,
\qquad \rho_{w,c}=2^{-n}(I+cP_w).
```

Here $`P_w`$ is the tensor product of the selected Pauli axes. No previous specimen controls this measurement. The final decoder may pool every classical record.

An effect is **k-producible** if it is a sum of tensor products of positive operators on disjoint groups of at most $`k`$ sites covering the specimen. Different terms, effects and specimens may use different partitions. A measurement qualifies if every effect qualifies. This definition includes the closed cone of mixtures, since the trace-one factors form compact sets in finite dimension. The cap $`1\le k\le n`$ counts sites in these factors. It places no gate or adaptivity restriction inside a group.

**Theorem.** Fix $`1/\sqrt3\lt |2t-1|\le2/3`$, accuracy $`0\lt\epsilon\lt c_{\max}`$ and failure allowance $`0\lt\delta\le1/3`$. For preplanned one-specimen measurements with k-producible effects,

```math
\text{polynomial specimen cost}
\quad\Longleftrightarrow\quad k=\Omega(n/\log n).
```

More precisely, put $`r=\lceil n/k\rceil`$ and choose $`\epsilon\lt c_0\le c_{\max}`$. Define

```math
a=1/\sqrt3,\quad b=\sqrt{2/3},\quad
d=1-a|2t-1|-2b\sqrt{tq}.
```

Here $`b`$ is a matrix entry. The spatial theorem keeps the specimen cap at one. The minimum hard budget $`N`$ satisfies

```math
\frac{1-2\delta}{c_0}\exp\left(\frac{nd^2}{4k}\right)
\le N\le M+T,
```

```math
M=\left\lceil\frac{8}{3tq}\log\frac{4n}{\delta}\right\rceil,
\quad
T=\left\lceil\frac{2\cdot4^r}{\epsilon^2}
\log\frac{4}{\delta}\right\rceil .
```

The upper bound works on the whole interval $`1/6\le t\le5/6`$. On its central part $`|2t-1|\le1/\sqrt3`$ the [sharp local detector](local-programmed-readout.md) already gives logarithmic cost at $`k=1`$. In the outer bands of the theorem, $`d>0`$ by strict Cauchy–Schwarz for the two unit vectors $`(a,b)`$ and $`(|2t-1|,2\sqrt{tq})`$. The lower bound then forces $`n/k=O(\log n)`$ for any polynomial budget. The upper bound suffices for every such sequence of caps. At $`k=n`$, the cost throughout $`1/6\le t\le5/6`$ is $`\Theta(\log n)`$ by the [complementary lower bound](#a-complementary-lower-bound-on-total-specimens).

## A local instrument with a qubit output

Use a known payload frame in which the three Pauli axes are

```math
P_j=\begin{pmatrix}a&b\omega^{-j}\\b\omega^j&-a\end{pmatrix}.
```

The Bloch vectors are orthonormal and right-handed, with $`P_{0}P_{1}=iP_{2}`$, so one fixed change of basis suffices. Marker coordinates stay unchanged. In marker–payload order define

```math
\begin{aligned}
U_0&=|00\rangle, & V_0&=b|01\rangle+a|10\rangle,\\
U_1&=|11\rangle, & V_1&=b|10\rangle-a|01\rangle.
\end{aligned}
```

Take $`F=\mathrm{diag}(\sqrt t,\sqrt q)`$, $`p_0=(t-1/6)/(2/3)`$ and $`p_1=1-p_0`$. Use the following eight Kraus operators, with $`h=0,1`$ and $`Q\in\{I,P_0,P_1,P_2\}`$. Record both indices and keep the output qubit.

```math
K_{h,Q}=\sqrt{p_h/4}
\big(|0\rangle\langle U_h|+|1\rangle\langle V_h|\big)
(F^{-1}\otimes Q).
```

The inverse is part of the complete instrument. There is no separate filter or conditioning on success. To check completeness, sum $`K_{h,Q}^\dagger K_{h,Q}`$ over $`Q`$. Averaging Pauli conjugations takes a joint operator to its marker reduction tensored with $`I/2`$. The reduction of $`|U_0\rangle\langle U_0|+|V_0\rangle\langle V_0|`$ is $`\mathrm{diag}(1+b^2,a^2)`$. The other pair reverses these entries. Their weighted average with coefficients $`p_h`$ is $`2F^2`$, so the sum of all eight effects is the identity.

Contract each ket with the marker bra $`\langle\psi_j|F^{-1}=(1,\omega^{-j})`$. Denote the resulting payload vectors by $`u_h,v_h`$. Direct substitution gives

```math
\begin{aligned}
u_0&=|0\rangle, & v_0&=\omega^{-j}P_j u_0,\\
u_1&=\omega^{-j}|1\rangle, & v_1&=\omega^j P_j u_1 .
\end{aligned}
```

Thus the two branches have unit norm and differ by the desired Pauli up to phase. Conjugation contributes another sign $`\chi(Q,j)`$ defined by $`QP_jQ=\chi(Q,j)P_j`$. It is positive for the identity and the matching axis, negative otherwise.

## Decode interference across a group

Measure the $`m`$ output qubits of one group in the GHZ basis

```math
\frac{|x\rangle+z|\bar x\rangle}{\sqrt2},
\qquad x\in\{0,1\}^m,\quad x_1=0,\quad z=\pm1 ,
```

where $`\bar x`$ complements all bits. Given the letters at final decoding, calculate

```math
\gamma=\prod_{i=1}^m\left[\chi(Q_i,j_i)
\,\omega^{-(-1)^{h_i+x_i}j_i}\right],
\qquad g=\frac{z}{\mathrm{Re}\,\gamma}.
```

The real part is always one of $`\pm1,\pm1/2`$. For example, if all Pauli signs are positive and the phase is $`\omega`$, the score is $`-2z`$. This compensates for measuring only the real part of a complex interference term.

**First moment.** The score-weighted sum of the evaluated payload effects is exactly the Pauli product $`P`$ on this group. To prove it, fix the $`h_i,Q_i`$ and $`x`$. Form the tensor $`A`$ of the rotated vectors $`Q_i u_{h_i}`$ or $`Q_i v_{h_i}`$ selected by the bits of $`x`$. Switching a bit from one to zero inverts its phase. The complementary tensor is therefore $`\gamma P A`$. The two evaluated effect kets, apart from the common factor $`\prod_i\sqrt{p_{h_i}/4}`$, are $`(A+z\gamma P A)/\sqrt2`$. Summing their projectors weighted by $`g`$ gives

```math
\frac{\gamma P|A\rangle\langle A|
+\overline\gamma |A\rangle\langle A|P}
{\mathrm{Re}\,\gamma}.
```

The ratio $`\gamma/\mathrm{Re}\,\gamma`$ is independent of the Pauli signs. The $`4^{-m}`$ factor in the effects therefore averages $`|A\rangle\langle A|`$ to $`I/2^m`$. This leaves $`P/2^{m-1}`$ for each $`x`$. Summing over $`2^{m-1}`$ strings and the $`h_i`$ with their weights yields $`P`$. This calculation sums the actual effects. Their outcome labels need not be uniformly distributed.

For each of the $`T`$ signal specimens partition the sites into $`r`$ groups of size at most $`k`$ and multiply the scores. By the operator identity the product has mean $`c`$ for the true word, including on correlated payloads. Its magnitude is at most $`2^r`$. Hoeffding's inequality bounds the ideal decoder's error probability by $`2\exp(-T\epsilon^2/(2\cdot4^r))\le\delta/2`$.

Use the other $`M`$ specimens only for [word identification](local-programmed-readout.md#the-singleton-block-learning-protocol). The three marker $`Y`$ means are $`0,\pm\sqrt{3tq}`$. Rounding each empirical mean to the nearest value gives word error at most $`2n\exp(-3Mtq/8)\le\delta/2`$. On correct identification the actual and ideal scores agree, proving the budget by a union bound.

## A bound that works across different partitions

Let $`\tau_w`$ be the product of the marker projectors for a word on $`m`$ sites. For each table of signs $`s(w)=\pm1`$ define

```math
B_w=\tau_w\otimes P_w/2^m,\quad
S_m(s)=3^{-m}\sum_w s(w)B_w,\quad
D=F^2\otimes I/2.
```

Here we reorder tensor factors into sites. Averaging the markers gives $`D^{\otimes m}\succeq S_m(s)`$ since $`I\succeq s(w)P_w`$. We need a bound with trace strictly less than one.

**One site.** On the upper band $`t>(1+a)/2`$ set

```math
H=\mathrm{diag}(tu,qv)\otimes I/2,\quad
u=a+b\sqrt{q/t},\quad v=b\sqrt{t/q}-a .
```

For $`t\lt(1-a)/2`$, exchange $`t,q`$ in the formulas for $`u,v`$ and then exchange $`u,v`$. All eight sign tables arise from the two constant signs by conjugation on the payload by a Pauli. For the positive table, with $`Z`$ diagonal in the chosen frame,

```math
S_1(+)=\frac12
\begin{pmatrix}
atZ&b\sqrt{tq}\,|1\rangle\langle0|\\
b\sqrt{tq}\,|0\rangle\langle1|&aqZ
\end{pmatrix}.
```

The two scalar blocks and the two-dimensional block of $`H\pm S_1(+)`$ require $`u,v\ge a`$ and $`(u\pm a)(v\mp a)\ge b^2`$. At the upper tilt $`v\ge u\ge a`$ since $`b(t-q)\ge2a\sqrt{tq}`$, and $`(u-a)(v+a)=b^2`$. At the lower tilt the two determinant inequalities exchange roles. Thus $`H\succeq S_1(s)`$ for every table, with $`\mathrm{Tr}\,H=1-d`$.

**One substitution in a group.** Replace any one factor of $`D^{\otimes m}`$ by $`H`$. The result still dominates every $`S_m(s)`$. Fix the other letters and split their Pauli product into its positive and negative eigenspaces. On each eigenspace its sign can be absorbed in the remaining one-site table. Apply the one-site bound, sum the two spectral projections to the identity and average the other markers. This gives the claimed substitution even if $`s`$ depends jointly on all letters.

**A common tensor bound.** It would be unjustified to replace every factor by $`H`$ at once. Instead put

```math
\alpha=d/(2k),\quad
G=(1-\alpha)D+\alpha H,\quad
\Gamma=e^{k\alpha^2}G.
```

In $`G^{\otimes m}`$ the terms with zero or one substitution dominate $`c_m S_m(s)`$, where $`c_m`$ is the probability of at most one success in $`m`$ independent Bernoulli trials of parameter $`\alpha`$. All other terms are positive. For $`m\le k`$, a union bound over pairs gives

```math
c_m\ge1-m^2\alpha^2/2\ge e^{-mk\alpha^2}.
```

Indeed $`m^2\alpha^2/2\le1/8`$ and $`1-y\ge e^{-2y}`$ for $`0\le y\le1/2`$. Consequently $`\Gamma^{\otimes m}\succeq G^{\otimes m}/c_m\succeq S_m(s)`$. Also

```math
\mathrm{Tr}\,\Gamma=e^{k\alpha^2}(1-\alpha d)
\le e^{-d^2/(4k)}.
```

**From groups to observations.** For a positive group factor $`E`$, the average over words of $`|\mathrm{Tr}(E B_w)|`$ equals the maximum of $`\mathrm{Tr}(E S_m(s))`$ over sign tables. It is at most $`\mathrm{Tr}(E\Gamma^{\otimes m})`$. For a tensor product effect this average is the product of the group averages because the letters are uniform and independent. The right side uses the same $`\Gamma^{\otimes n}`$ for every partition. The triangle inequality therefore extends the bound to every k-producible effect, including mixtures over partitions.

Sum over the complete POVM. Since the two specimen states at opposite contrasts differ by $`2c_0 B_w`$, their mean output total variation is at most $`c_0(\mathrm{Tr}\,\Gamma)^n`$. For continuous records one may first bin outcomes by the signs of the finitely many word-dependent differences of densities relative to the POVM trace measure. This preserves every such total variation.

Condition on a single uniform word and any independent design seed. The laws across specimens are products and their total variation is at most the sum of the individual distances by telescoping. Reveal word and seed at final decoding and average. A sign test with worst-case error at most $`\delta`$ needs total variation at least $`1-2\delta`$. Comparing with $`Nc_0 e^{-nd^2/(4k)}`$ proves the lower bound.

## One qubit between sites

Take $`k=n`$. Process the sites of a specimen once in order. Keep the first instrument output as control. As each new output arrives, apply a CNOT from the control to that output and measure the target immediately in $`Z`$. This records the bit relative to the first bit. A final $`X`$ measurement of the control supplies $`z`$. The CNOTs send each GHZ basis vector to that product of recorded relative bits and the corresponding $`X`$ eigenstate. Only classical records survive into another specimen.

Conversely, without quantum storage across site boundaries or preshared entanglement, a one-pass receiver has a product effect for every fine transcript, even with adaptive classical control inside a specimen. Forgetting transcript details gives a sum of products. Thus $`k=1`$ applies. In the theorem's outer bands, one carried qubit is the **minimum for polynomial specimen cost** under this streaming rule. Fresh local workspace and classical records are charged separately in the [resource account](resources.md#one-qubit-between-sites).

## A complementary lower bound on total specimens

Even a joint measurement of **all** $`N`$ specimens requires $`\Omega(\log n)`$ specimens for fixed accuracy and confidence. In this comparison the decoder receives no external copy of the word. In fact, with $`u=1-3tq`$, every successful estimator satisfies

```math
1-2\delta\le (1+c_0)^N\exp(-n u^N/6).
```

To prove it, draw one uniform word and keep it fixed for the entire batch. Let $`\Omega_\pm`$ be the two averaged batch states at $`c=\pm c_0`$. A successful sign test requires their half trace distance to be at least $`1-2\delta`$. Expand the payload tensor powers in $`(\Omega_+-\Omega_-)/2`$. Only terms selecting a Pauli product on an odd number $`l`$ of specimens survive. For any such subset, averaging the letters independently factors that term over the $`n`$ sites. Apart from its coefficient $`c_0^l`$ and unused maximally mixed payloads, each site contributes

```math
D_l=\frac{1}{3\cdot2^l}\sum_{j=0}^2 \rho_j\otimes P_j^{\otimes l},
\qquad
\rho_j=(|\psi_j\rangle\langle\psi_j|)^{\otimes N}.
```

For odd $`l`$ the first two Pauli powers anticommute and square to the identity. They act as $`X,Y`$ on a qubit tensored with a common identity of dimension $`2^{l-1}`$. Indeed one reflection exchanges the two eigenspaces of the other, so pairing their basis vectors gives identical qubit blocks up to a fixed rotation. Thus after dividing by $`2^l`$ the first two terms together have trace norm $`\Vert \rho_0-i\rho_1\Vert _1`$, by the two off-diagonal blocks. The squared overlap of the two marker vectors is $`u^N`$. On their span the squared singular values of $`\rho_0-i\rho_1`$ sum to two and their product is $`(1-u^N)^2`$, by the determinant in a basis starting with the first marker vector. The coincident case follows by continuity. Adding the third term by the triangle inequality gives

```math
\Vert D_l\Vert _1\le\frac{1+2\sqrt{1-u^N/2}}{3}\le1-u^N/6 .
```

Trace norms multiply over sites. Summing over the odd subsets and bounding the coefficient sum by $`(1+c_0)^N`$ proves the inequality. Since $`u\ge1/4`$, even $`N\le(\log n)/(2\log 4)`$ would make its right side vanish as $`n`$ grows. Thus logarithmic specimen cost for the one-qubit stream is optimal in order even against a joint receiver with the same source and no extra word information.

## A limit even for unrestricted measurements

When the three marker states nearly coincide, even $`k=n`$ cannot give a polynomial budget. Write $`q`$ for the smaller population here, choosing the marker basis in that order. Swapping basis states replaces $`\omega`$ by its conjugate up to global phases and leaves the following absolute values unchanged.

For $`0\lt x\lt1`$, let $`\phi_j=(1,\sqrt{x}\,\omega^j)^{\mathsf T}`$ and use product vectors $`\phi_w`$. Set

```math
A=3^{-n}\sum_w s(w)|\phi_w\rangle\langle\phi_w|\otimes P_w,
\qquad R=\mathrm{diag}(1-q,q/x)\otimes I/2.
```

Then $`S_n(s)=(R^{\otimes n})^{1/2} A (R^{\otimes n})^{1/2}`$. In the fourth trace moment only local quadruples of identical letters or two equal pairs contribute. The corresponding Pauli trace has modulus two. Equal marker letters have overlap $`1+x`$ and unequal letters have overlap modulus $`\sqrt{1-x+x^2}`$. On the four-position cycle there are three constant patterns, twelve with the pairs adjacent and six with alternating letters. Taking absolute values removes all dependence on the sign table and makes the sum factor across sites. With $`u=1+x`$ and $`v=1-x+x^2`$,

```math
\Vert A\Vert _\infty^4\le\mathrm{Tr}(A^4)\le L(x)^n,\qquad
L(x)=\frac{2}{81}(3u^4+12u^2v+6v^2).
```

Project the marker onto strings of weight at most $`pn`$ for $`q\lt p\lt1`$, with projector $`\Pi`$ extended by the payload identity. The omitted squared norm is $`\eta=\Pr\{\mathrm{Bin}(n,q)>pn\}`$ for each marker word. Replacing its projector by the unnormalized projection changes it in trace norm by at most $`2\sqrt\eta`$ by subtracting one ket or bra at a time. The payload factor $`P_w/2^n`$ has trace norm one. On the retained space every signed operator is bounded above by $`L(x)^{n/4}\Pi R^{\otimes n}\Pi`$, whose trace is at most $`L(x)^{n/4}x^{-pn}`$ by the binomial expansion. Summing effects as above bounds mean single-specimen total variation by

```math
c_0\left(2\sqrt\eta+L(x)^{n/4}x^{-pn}\right).
```

At $`x=1/4`$, $`L(x)=2263/3456`$. The binomial tail satisfies $`\eta\le e^{-2n(p-q)^2}`$. Both contributions decay exponentially by choosing $`p`$ strictly between $`q`$ and

```math
q_*=\frac{\log(3456/2263)}{4\log4}\approx0.07635833.
```

Thus for smaller population below $`q_*`$ the signed problem costs exponentially many specimens even with global one-specimen measurements. An exponential upper bound needs no markers. Measure each of the $`3^n`$ Pauli words on a separate preplanned set of specimens. Only the true word can have nonzero mean, by Pauli orthogonality. Use $`\lceil18\epsilon^{-2}\log(2\cdot3^n/\delta)\rceil`$ specimens per setting so that all empirical means are within $`\epsilon/3`$ of their targets except with probability at most $`\delta`$. Return the signed mean of largest absolute value. If a false word wins, that value has magnitude at most $`\epsilon/3`$ and the true contrast has magnitude at most $`2\epsilon/3`$. This also supplies an upper bound for the zero-carry stream, including at the pole where markers reveal nothing.

Between $`q_*`$ and $`1/6`$ the exact unrestricted transition remains open. The [related work](../references/RELATED_WORK.md#spatial-measurements-and-programmed-interference) and [checks](../verification/README.md) separate the ingredients of this argument from the finite examples.
