# Quantum Learning Batch Threshold

**How many specimens must a preplanned experiment pool to replace feedback during quantum learning?** A source encodes a signed scalar in a hidden Pauli string. Each site's marker registers give noisy information about which Pauli axis to measure. The learner may read a block's own markers before measuring its payload, and an arbitrary joint measurement is allowed inside each block. Measurements in different blocks are fixed independently of earlier outcomes. The decoder can combine all classical records at the end.

The answer depends on what the markers encode. With classical markers, pooling observations helps rule out an incorrect axis. With quantum markers, one specimen can suffice per experiment even when the measurement must join a growing number of sites. At one such setting, [a single qubit carried between sites](science/spatial-readout.md#one-qubit-between-sites) changes the cost from exponential to logarithmic.

## How many specimens per experiment?

Let $`n`$ be the number of payload qubits and $`b`$ the block cap. At each site, let $`e_b`$ be the smallest worst-case probability of mistakenly ruling out the true axis after reading $`b`$ markers. For three distinct finite classical marker laws and fixed accuracy and confidence,

```math
\text{polynomial specimen cost}
\quad\Longleftrightarrow\quad
ne_b=O(\log n).
```

| Marker model | What the batch law gives |
|---|---|
| Finite classical markers | At fixed b with positive omission error, the optimal specimen count has matching exponential order with base $`1/(1-e_b)`$ per payload qubit. |
| Goldar et al.'s noisy-qubit markers | For fixed strength u, the logarithmic transition has coefficient $`1/C_u`$, where $`C_u=-\tfrac12\log(1-u^2)`$. The lower edge for polynomial cost is shifted by $`-\tfrac32\log\log n`$ in $`C_u b`$. The single-copy base is $`(3-u)/2`$. |
| Erasure markers revealing the axis with probability q | The omission error is $`(1-q)^b/3`$, recovering the erasure threshold. |

## How many sites per measurement?

For [noncommuting tilted-trine markers](science/coherent-marker-readout.md), the measurement interface changes the specimen law.

| Reader access at the original marker tilt | Predetermined specimen cost at fixed accuracy and confidence |
| --- | --- |
| Measure each marker jointly with its paired payload qubit | **Logarithmic at cap one**, without coupling sites or specimens |
| Joint marker pairs, followed by a GHZ payload measurement | Logarithmic at cap two |
| Read individual markers into classical records before touching payloads | Exponential at every fixed cap, even with adaptive marker readout and arbitrary subsequent payload POVMs |

The [singleton receiver](science/local-programmed-readout.md) reports three candidate Pauli signs using one local eight-outcome POVM. Later word identification selects the true sign, exactly reproducing the intended Pauli measurement. For markers with zero-basis population $`t`$, a sharp local receiver exists exactly on the following interval, including the original tilt $`t=3/4`$.

```math
\frac12-\frac{\sqrt3}{6}\le t\le\frac12+\frac{\sqrt3}{6}.
```

At $`t=5/6`$, outside this interval, a [streaming receiver](science/spatial-readout.md) measures each marker and its payload together, records a classical label and passes one output qubit to a GHZ measurement. The measurement can run as the sites arrive, retaining just the first output qubit between arrivals. The final decoder uses the hidden word inferred from separately counted specimens to turn each GHZ sign into a score of magnitude at most two. Its mean with the true word is the signed contrast.

For fixed tilt in the bands $`1/\sqrt3\lt |2t-1|\le2/3`$, let $`k`$ cap the number of sites in each factor of a measurement effect, allowing sums of products with different partitions. At cap one and fixed accuracy and confidence,

```math
\text{polynomial specimen cost}
\quad\Longleftrightarrow\quad
k=\Omega(n/\log n).
```

Thus an effect spanning many sites can be implemented with little persistent memory. In a one-pass stream without preshared entanglement, classical memory alone requires exponentially many specimens. One qubit between sites suffices for logarithmic cost. For [nearly identical markers](science/spatial-readout.md#a-limit-even-for-unrestricted-measurements), even unrestricted one-specimen measurements can require exponential cost.

## Run the preplanned contrast estimator

For the [spatial protocol](science/spatial-readout.md#decode-interference-across-a-group), divide the sites into groups of size at most $`k`$. Record the instrument labels, the bits relative to the first output and the final control sign for each group. Decode the phases after word identification, multiply the group scores and average across signal specimens. All specimens count.

Within the sharp interval the [singleton protocol](science/local-programmed-readout.md#the-singleton-block-learning-protocol) measures each marker and its paired payload locally, records all three signs, and decodes with the late word estimate. The [two-marker protocol](science/coherent-marker-readout.md#two-copy-exclusion-measurement) retains its separate readout and sample budget.

The following steps apply to the classical-marker source.

1. **Set the specimen budget.** Use the known marker laws, block cap $`b`$, accuracy $`\epsilon`$ and failure probability $`\delta`$ to [choose the working block size and sample counts](science/noisy-markers.md#measuring-with-two-retained-axes-at-every-site). Fix `T` signal blocks of $`r\le b`$ specimens each and a separate set of $`M`$ marker-only specimens. Read the marker-only set in the known common basis and save its results for final word identification.
2. **Measure one payload per signal block.** Read that block's markers and use the known-law omission rule at each site to retain two axes. Map those axes to X and Y with local Clifford gates and record the signs. Toss a fair coin for even or odd Y parity. For the odd class, include a Clifford that exchanges X and Y at one site, recording its sign. Apply the inverse GHZ preparation circuit to the payload, then measure each qubit in Z. With all-to-all connectivity this takes $`n-1`$ CNOTs and one Hadamard after the local basis changes. Save the basis and outcomes. Each setting depends only on that block's markers and independent random choices.
3. **Decode after collection.** Use per-site maximum likelihood on the marker-only records to identify the hidden word. Keep the signal records whose measured stabilizer contains its Pauli observable. Multiply the corresponding generator outcomes with the stabilizer and recorded Clifford signs to recover one signed parity per eligible record. Average the first $`m`$ eligible parities, using the [prescribed sample count](science/noisy-markers.md#measuring-with-two-retained-axes-at-every-site), to estimate the signed contrast $`c`$ within $`\epsilon`$ with probability at least $`1-\delta`$. The failure allowance includes word-identification errors and too few eligible records.

The general procedure charges all `M + rT` specimens, including unused payloads and rejected records, along with marker processing, basis selection and classical decoding. The receiver only entangles qubits within one payload at a time. The [erasure-specialized version](science/attaining_measurements.md#read-the-blocks-markers-then-measure-one-payload) measures revealed axes locally and applies the GHZ readout to unresolved sites. In the separate [one-feedback-round comparison](science/attaining_measurements.md#one-feedback-round-with-local-single-copy-measurements), marker localization followed by local Pauli measurements uses logarithmically many specimens at fixed accuracy.

## Read the science

Start with the [scientific overview](science/README.md).

| Question | Authoritative account |
|---|---|
| What is supplied, what must be learned, and which feedback is allowed? | [Model](science/model.md) |
| How do noisy markers set the batch threshold? | [Marker exclusion theorem and Goldar example](science/noisy-markers.md) |
| What changes when markers are noncommuting? | [Coherent two-marker readout and sequential lower bound](science/coherent-marker-readout.md) |
| Can a single marker and its paired payload replace a batch? | [Sharp local programmed receiver and singleton specimen bound](science/local-programmed-readout.md) |
| How can one qubit realize a many-site measurement, and how many sites are necessary? | [Spatial threshold, instrument and converse](science/spatial-readout.md) |
| Why does the classical-marker lower bound cover arbitrary collective block measurements? | [Finite converse](science/collective_converse.md) |
| How do GHZ stabilizers attain the exponential coverage factor? | [Attaining measurements](science/attaining_measurements.md) |
| Where is the logarithmic batch threshold, including its transition scale? | [Phase boundary](science/phase_boundary.md) |
| How does one complete two-qubit experiment work? | [Worked example](science/worked_example.md) |
| What do preparation, gates, records and final decoding cost? | [Resources](science/resources.md) |
| Which ingredients and earlier separations are inherited? | [Related work](references/RELATED_WORK.md), [bibliography](references/references.bib) |

Goldar and coauthors established the original [single-copy separation](https://arxiv.org/abs/2610.38922v1) and asked what changes when multicopy measurements are allowed. The [noisy-marker theorem](science/noisy-markers.md) gives the finite-accuracy batch boundary for their source. The [comparison with earlier work](references/RELATED_WORK.md) credits the inherited Pauli and classical hypothesis-exclusion tools.

## Learn the argument

The educational anchor is **John Watrous, *The Theory of Quantum Information* (2018)**. The [source-to-project bridge](learning/WATROUS_BRIDGE.md) identifies the needed sections, translates notation and logarithm conventions, and supplies the steps from textbook distinguishability to this batch theorem.

The [30-milestone map](learning/MILESTONES.md) has 11 background milestones and 19 narrative milestones. It connects single-qubit measurements and classical instructions to the collective converse, the GHZ construction and the complete resource boundary. Start with the [learning guide](learning/README.md); the [two-qubit experiment](science/worked_example.md) provides a concrete source, measurement and decoding example.

## Reproduce the finite checks

From this directory:

```bash
python3 -m pip install -r verification/requirements.txt
OPENBLAS_NUM_THREADS=1 python3 verification/check_science.py --output /tmp/batch-threshold-checks.json
```

The [verification guide](verification/README.md) covers exact stabilizer and probability checks, finite joint measurements, the streaming circuit, the one- and two-site bounds and their limits. The analytical proofs establish the general theorem; numerical checks do not certify asymptotics or priority. [llms.txt](llms.txt) maps targeted scientific questions to their proof sources.

## Scope

The source supplies IID specimens with one fixed hidden word and conditionally independent markers. The classical batch law assumes markers in a known common basis. For noncommuting markers, the spatial law concerns entanglement in the measurement effects within one specimen. The minimum memory statement concerns the quantum system that survives site boundaries in a one-pass stream. Temporary local workspace, classical records and signal specimens are accounted for separately. The exact transition for unrestricted one-specimen measurements at smaller marker population between about $`0.07636`$ and $`1/6`$ remains open, as do noisy hardware costs.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
