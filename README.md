# Finite Phase Reference Tradeoff

**How many qubits must a source entangle to prepare a good quantum phase reference?** When the signal and reference registers are equally large, groups of four attain the optimal rate of error-free readout. Restricting preparations to triples costs an exponential factor in the probability of an inconclusive answer. With enough signals per reference qubit, pairs suffice.

## Preparing a reference in small groups

A source sends $`N`$ equatorial qubits carrying one common sign and a reference of $`M`$ qubits sharing their unknown phase. A receiver can measure all of them jointly, preserving total charge. It reports the sign or abstains. Wrong labels are forbidden. The [preparation threshold](science/preparation-depth.md) counts the largest entangled group in the input reference.

Take $`N=\lceil\gamma M\rceil`$ and let $`M`$ grow at a fixed ratio $`\gamma\ge1`$. For a disposable reference, the smallest group size attaining the optimal exponential decrease in abstention is

| Signal ratio | Required entanglement depth |
| --- | --- |
| $`1\le\gamma\lt1+\sqrt2`$ | Four |
| $`\gamma\ge1+\sqrt2`$ | Two |

The construction also attains the [optimal order including the square-root factor](science/proportional-growth.md). At equal sizes, about **35.10%** of reference qubits must belong to groups of four in an optimal-rate pure preparation limited to that size. The [converse](science/root-distribution.md) explains why replacing those groups with triples fails. A [nine-qubit example](learning/WORKED_EXAMPLE.md#why-combine-two-factors) shows how to prepare the reference.

## A fixed charge span

When the reference span stays fixed, a receiver can return the reference exactly on each correct conclusive outcome without increasing the leading abstention probability at zero error. With two reference qubits, entanglement lowers that leading probability by 11.4% compared with the best separable preparation.

For a general reference of fixed charge span $`M\ge1`$, the optimal cost as $`N`$ grows depends on the required output.

| Receiver contract | Optimal cost |
| --- | --- |
| Mandatory answer, disposable reference | Wrong-label probability asymptotic to $`M!/(4N^M)`$ |
| Zero wrong labels, disposable reference | Inconclusive probability asymptotic to $`C_M N^{-M/2}`$ |
| Zero wrong labels, exact return on conclusive outcomes | The same leading constant $`C_M`$ |
| Mandatory answer, exact return on both labels | Wrong-label probability $`1/2`$ for every $`N`$ |

Here $`C_M`$ is the least Gaussian absolute norm of a monic degree-$`M`$ polynomial. With two charge-one reference qubits the separable optimum is $`0.967883/N`$ to leading order, and an entangled reference attains $`0.857348/N`$. For a mandatory answer with a disposable reference, independent equatorial reference qubits already attain the leading optimum.

The disposable receiver resolves total charge, filters within that sector using an inconclusive budget, then reads the sign. Its [finite optimization](science/finite-frontier.md) selects both the reference weights and the sector filters. The preserving receiver keeps the output charge blocks coherent and transfers a definite charge to a discarded system. Its [return theorem](science/exact-return.md) also shows that allowing a wrong-label probability of order $`N^{-M}`$ does not lower the leading inconclusive probability when exact return is required on every announced label.

## Returning the reference at equal sizes

Set $`N=M=n`$ and forbid wrong labels. Optimize the token separately for disposable readout and for exact return. Both minimum abstention probabilities have order

```math
\sqrt n\left(\frac{2}{3\sqrt3}\right)^n .
```

The [equal-growth comparison](science/diagonal.md) proves a lower bound valid for every token and identifies a profile that attains this order. [Quantum Heralded Phase Reference](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference) shows how to return that profile coherently at the same order. The same pure reference can be [prepared in groups of at most four](science/preparation-depth.md#return-at-equal-sizes). A disposable separable reference alone has minimum abstention $`2^{-n}`$. The ratio of optimal return to optimal disposable costs stays bounded for even and odd batches. Whether it tends to one is open.

At four signals and span four, disposable failure is $`1/21`$. Requiring return with that same token gives $`4/39`$. [Optimizing the token again](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference/blob/main/science/four-copy.md) reduces the return failure to $`0.06367065409\ldots`$. The optimum covers every asymmetric profile.

## Read the science

| Question | Route |
| --- | --- |
| What is supplied, and which outputs count? | [Model and notation](science/model.md) |
| How does the disposable receiver attain the finite optimum? | [Finite frontier](science/finite-frontier.md) |
| Why do Gaussian polynomials govern the error and rejection? | [Fixed-span asymptotics](science/asymptotic-frontier.md) |
| How do entangled and separable two-qubit references differ? | [Two-qubit reference](science/two-qubit-reference.md) |
| What does returning the reference require? | [Exact-return receiver and converse](science/exact-return.md) |
| What if both resources grow together? | [Proportional growth](science/proportional-growth.md) and [equal-size return comparison](science/diagonal.md) |
| Which qubits must be prepared together? | [Block preparation](science/preparation-depth.md) and [necessary root distribution](science/root-distribution.md) |
| Which results and methods are inherited? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

## Learn the project

The educational anchor is **Stephen D. Bartlett, Terry Rudolph, and Robert W. Spekkens, “Reference frames, superselection rules, and quantum information” (2007)**. The [educational bridge](learning/BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md) connects symmetry, reference states and relative measurements to this problem. The [30-milestone map](learning/MILESTONES.md) connects charge sectors to return and preparation cost. The [worked examples](learning/WORKED_EXAMPLE.md) cover finite readout and group preparation. [llms.txt](llms.txt) maps reading routes by question.

## Reproduce the checks

```sh
python3 verification/check_tradeoff.py
python3 verification/check_diagonal.py
python3 verification/check_depth.py
```

The [verification guide](verification/README.md) describes the finite calculations. The Gaussian limit fixes $`M`$ as $`N`$ grows. The equal-growth bound sets $`M=N`$. The preparation threshold allows a fixed signal ratio of at least one. All three regimes assume pure, phase-aligned signal qubits. The exact-return statements apply to a supplied pure reference and to every conclusive branch allowed by the stated measurement contract.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
