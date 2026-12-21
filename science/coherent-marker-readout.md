# Coherent marker readout and the fixed-batch separation

A joint measurement on two noncommuting markers always rules out one false local Pauli axis while retaining the true one. The [local programmed receiver](local-programmed-readout.md) gives a different, cap-one construction by measuring each marker jointly with its paired payload instead of reading markers first. An independent two-marker measurement at each site converts this into a preplanned, two-specimen protocol for the signed contrast. The protocol uses logarithmically many total specimens at fixed accuracy and confidence. For the same source, reading each marker individually before measuring the payload requires exponentially many specimens at any fixed batch cap. The converse allows adaptive readout order and arbitrary collective measurement of the ensuing payloads.

## Source and access

Keep the [signed Pauli task](model.md), with an unknown word $`a\in\{X,Y,Z\}^n`$ fixed across all specimens and payload state $`2^{-n}(I+cP_a)`$. At each site, encode its axis by $`j\in\{0,1,2\}`$, in that order. Replace the classical marker by this qubit, with $`\omega=e^{2\pi i/3}`$.

```math
|\psi_j\rangle=\frac{\sqrt{3}}2|0\rangle+\frac12\omega^j|1\rangle .
```

Conditional on the word, markers are product states across sites and specimens, and are independent of the payload. The three marker projectors are distinct and noncommuting. The complete specimen is separable because the payload is diagonal in its word-dependent product Pauli basis.

The learner fixes its blocks in advance, possibly using a source-independent random seed. Operations within a block can depend on that block's results. No classical outcome or quantum system from a previous block can affect a later block's measurement. Classical outputs from every block are available to the final decoder.

The attaining receiver keeps two markers from each site of one signal block long enough to measure them jointly. The comparison receiver reads a marker into a classical record at most once and discards it. It may adapt the site, the copy and the one-qubit POVM to the entire within-block marker transcript. It finishes reading markers before touching the payload. It may then choose any POVM on all of that block's payloads. The comparison therefore includes collective payload processing and classical communication across sites.

## Two-copy exclusion measurement

On the symmetric subspace ordered as $`|00\rangle,(|01\rangle+|10\rangle)/\sqrt2,|11\rangle`$, the two-copy marker has amplitudes $`w_k\omega^{jk}`$, with real amplitudes

```math
(w_0,w_1,w_2)=\left(\frac34,\sqrt{\frac38},\frac14\right).
```

These three lengths form a triangle. An explicit set of unit-modulus phases closing it is

```math
(z_0,z_1,z_2)=\left(1,\frac{-7+i\sqrt5}{3\sqrt6},\frac{-2-i\sqrt5}{3}\right),
\qquad \sum_{k=0}^2 w_k z_k=0.
```

Measure in the orthonormal basis whose $`j`$-th vector has coordinates $`z_k\omega^{jk}/\sqrt3`$. Orthogonality is the finite Fourier sum because each $`z_k`$ has unit modulus. Complete the measurement by adding the antisymmetric vector, which occurs with probability zero for each supplied state. On the two copies of marker $`j`$, outcome $`j`$ has amplitude $`\sum_k w_k\overline{z_k}/\sqrt3=0`$. Each other outcome therefore safely excludes its corresponding axis. Summing the Born probabilities for the two remaining outcomes gives one.

For each two-specimen signal block, perform this measurement independently at every site and retain the two axes not excluded. Drop the first payload. Randomly choose the even or odd class of $`Y`$ parity after mapping the retained pairs to $`X,Y`$ with recorded local Clifford operations. Measure the second payload in the corresponding [GHZ stabilizer basis](noisy-markers.md#measuring-with-two-retained-axes-at-every-site). Every retained pair contains its true axis. Exactly one class contains the true Pauli word, so each block is eligible with probability one half. Its decoded parity has mean $`c`$ when eligible, since the class and exclusion outcomes are independent of the payload at fixed word. The individual marker measurements in a signal block are across copies at one site. They need no quantum operation between sites.

Use a separate, predetermined group of $`M`$ specimens for word identification. Measuring $`Y`$ on each marker gives means $`0,+3/4,-3/4`$ for the three axes. Choose the known mean nearest to the empirical mean at each site. For any $`0\lt\alpha\le1/3`$, Hoeffding and the union bound give error at most $`\alpha/3`$ if

```math
M=\left\lceil\frac{128}{9}\log\frac{6n}{\alpha}\right\rceil.
```

These marker-only specimens can all be singleton blocks. Set

```math
m=\left\lceil\max\left\{4\log\frac{3}{\alpha},\,
     2\epsilon^{-2}\log\frac{6}{\alpha}\right\}\right\rceil
```

and use $`4m`$ two-specimen signal blocks. At final decoding, use the identified word to find the eligible blocks. For the true word the eligible count has mean $`2m`$ and is below $`m`$ with probability at most $`e^{-m/4}`$. Given enough eligible records, the first $`m`$ signs give absolute error above $`\epsilon`$ with probability at most $`2e^{-m\epsilon^2/2}`$. Each event fits its share of $`\alpha`$. The unconditional specimen budget is $`M+8m`$, including all discarded payloads and ineligible records. It is $`O(\log(n/\alpha)+\epsilon^{-2}\log(1/\alpha))`$. The receiver uses local joint readout of marker pairs and one GHZ measurement per signal block. Its batch cap is two.

## One-marker exclusion and adaptive local readout

For one marker, the optimal exclusion error under the uniform prior is

```math
e_1=\frac{(\sqrt3/2-1/2)^2}{3}=\frac{1-\sqrt3/2}{3}.
```

To see this, combine all outcomes of a one-marker decision into three exclusion effects. Average the test over the cyclic unitary $`\mathrm{diag}(1,\omega)`$ and relabel the effects correspondingly. The average has the same uniform risk. Its effects are cyclic conjugates of a seed effect whose two diagonal entries are $`1/3`$ by completeness. Positivity bounds the off-diagonal magnitude by $`1/3`$. The negative real off-diagonal saturates that bound and minimizes the overlap with $`|\psi_0\rangle`$. This proves the formula. The attaining covariant test equalizes the risk across the three states.

Now let $`w_j`$ be any distribution over the axis of one site, and let $`p_j(y)`$ be the outcome law of any allowed single-marker POVM. The optimum exclusion after reading $`y`$ is to omit the least likely axis. Its average risk satisfies

```math
\sum_y \min_j w_j p_j(y)
  \ge \left(\min_j w_j\right)\sum_y\min_j p_j(y)
  \ge 3e_1\min_j w_j.
```

The same inequality holds with an integral for a general outcome space, using the trace measure of the POVM to give the three densities. In the last inequality, a decoder under a uniform prior can always choose the least likely axis after the outcome, and its error is bounded below by $`e_1`$. Thus even an adaptively chosen single-marker readout cannot lower the expected posterior minimum by a factor below $`3e_1`$. Iterating from the uniform prior, any adaptive readout of at most $`b`$ markers at a single site has exclusion error at least

```math
q_b=\frac{(3e_1)^b}{3}>0.
```

A readout that stops early is included by padding with uninformative measurements. The proof uses the IID markers at fixed axis. A previously measured marker cannot be reused as a quantum register.

## Product coverage under adaptive choices of site

Draw each site axis independently and uniformly once. Conditional on each full marker transcript, the posterior still factors over sites. Indeed, a new outcome likelihood only depends on the axis at the chosen site. The chosen site and POVM depend on already observed outcomes and independent randomness, so they contribute no additional word-dependent likelihood at that step.

For a one-site posterior $`w`$ with $`r`$ markers available, let $`F_r(w)`$ be the supremal expected terminal coverage $`1-\min_j w_j^{\rm final}`$ under allowed one-site readout. Let $`F_0(w)=1-\min_j w_j`$. Using a marker and then optimizing the remaining actions gives the Bellman inequality $`\mathbb E[F_{r-1}(w')\mid w]\le F_r(w)`$. One may use approximations to the supremum for a continuation. Equivalently, $`F_r`$ is a bounded convex, continuous function of the prior, as a supremum of success probabilities linear in the prior for fixed measurement and terminal decision. A countable dense set of attainable success vectors in the three-axis probability cube supplies measurable near-optimal continuations.

Multiply the site potentials $`F_{r_i}(w_i)`$ throughout the marker stage. At each step, only the chosen site factor changes. All other factors are nonnegative, so the product is a supermartingale under any selection of the next unread marker and its POVM. At a stopping time within the finite block, each factor still dominates $`F_0(w_i)`$ because the learner can ignore any remaining marker. Starting from a cap of at most $`b`$ at every site and applying the one-site risk bound gives

```math
\mathbb E\!\left[\prod_{i=1}^n(1-\min_j w_i(j))\right]
\le (1-q_b)^n .
```

This step permits cross-site classical feedback during marker readout, without requiring the final site posteriors to be independent as random variables.

## Finite signed-contrast converse

Fix $`0\lt c_0\lt 1`$ and compare contrasts $`+c_0`$ and $`-c_0`$. At fixed word the marker transcript has the same law under the two signs. Once that transcript is classical, the ensuing payload sees the same conditional experiment as in the [posterior-weighted bound](noisy-markers.md#the-posterior-bound-for-arbitrary-joint-measurements). Its odd-Pauli argument bounds the posterior-averaged relative entropy for a block of size $`s`$ by $`A_s(c_0)\prod_i(1-\min_j w_i(j))`$, where

```math
A_s(c_0)=\frac{[(1+c_0)^s-(1-c_0)^s]^2}{(1-c_0)^s}.
```

In particular the argument conditions only on the posterior product distribution, so it bounds any joint POVM on the payload copies after marker readout. Averaging the transcript now reduces the bound to $`A_s(c_0)(1-q_b)^n`$. For a fixed word and fixed partition seed, block records are independent under either sign. Reveal the word and seed at decoding, add relative entropy across blocks, and use the [monotonicity bound](collective_converse.md#5-one-hidden-word-across-every-block) for $`A_s/s`$. The expected divergence over words for $`N`$ charged specimens is at most $`NA_b(c_0)(1-q_b)^n/b`$.

If the learner has worst-case sign error at most $`\alpha\lt1/2`$, the two augmented laws must have total variation at least $`1-2\alpha`$. Pinsker therefore yields

```math
N\ge \frac{2b(1-2\alpha)^2}{A_b(c_0)(1-q_b)^n}.
```

An estimator with error tolerance $`\epsilon\lt c_0`$ on an interval containing these two contrasts supplies such a sign test. At every fixed $`b`$, the lower bound grows exponentially in $`n`$. In particular $`q_2=(1-\sqrt3/2)^2/3`$, giving the exponential comparison at the same cap of two. Measuring each marker in $`Y`$ also gives three distinct finite classical laws, so the [classical protocol](noisy-markers.md#measuring-with-two-retained-axes-at-every-site) provides an exponential-order upper bound for this comparison class at a fixed cap and fixed accuracy. The lower bound above gives a uniform positive exponent, with no claim of a sharp sequential exponent.

For the two-marker protocol the advantage enters through zero-error exclusion, which is weaker than identifying the marker. The markers remain nonorthogonal, and the final decoder separately learns the word. The lower bound applies to marker-first classical readout only. The [one-specimen receiver](local-programmed-readout.md) falls outside this converse and achieves logarithmic specimen cost with a fixed local joint marker–payload measurement; it does not generalize the lower bound to arbitrary joint processing.

[Related work](../references/RELATED_WORK.md#coherent-marker-exclusion) credits the existing state-exclusion criteria and the original marked learning task. The [finite verifier](../verification/README.md) checks the explicit POVM, word-identification signal, posterior bound and payload decoding.
