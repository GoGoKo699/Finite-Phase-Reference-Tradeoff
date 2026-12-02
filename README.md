# Finite Phase Reference Tradeoff

**How well can a fixed quantum phase reference read a growing batch of signals and still come back intact?** When every reported label must be right, a receiver can return the reference exactly without increasing the leading probability of an inconclusive answer. With a two-qubit reference, entanglement lowers that leading probability by 11.4% compared with the best separable preparation.

A source supplies $`N`$ equatorial qubits encoding the same binary phase and a reference of charge span at most $`M`$. The signals and reference share an unknown phase. The receiver conserves total charge and reports one of two labels or an inconclusive outcome. For fixed $`M\ge1`$, as $`N`$ grows:

| Receiver contract | Optimal cost |
| --- | --- |
| Mandatory answer, disposable reference | Wrong-label probability asymptotic to $`M!/(4N^M)`$ |
| Zero wrong labels, disposable reference | Inconclusive probability asymptotic to $`C_M N^{-M/2}`$ |
| Zero wrong labels, exact return on conclusive outcomes | The same leading constant $`C_M`$ |
| Mandatory answer, exact return on both labels | Wrong-label probability $`1/2`$ for every $`N`$ |

Here $`C_M`$ is the least Gaussian absolute norm of a monic degree-$`M`$ polynomial. With two charge-one reference qubits the separable optimum is $`0.967883/N`$ to leading order, and an entangled reference attains $`0.857348/N`$. For a mandatory answer with a disposable reference, independent equatorial reference qubits already attain the leading optimum.

The disposable receiver resolves total charge, filters within that sector using an inconclusive budget, then reads the sign. Its [finite optimization](science/finite-frontier.md) selects both the reference weights and the sector filters. The preserving receiver keeps the output charge blocks coherent and transfers a definite charge to a discarded system. Its [return theorem](science/exact-return.md) also shows that allowing a wrong-label probability of order $`N^{-M}`$ does not lower the leading inconclusive probability when exact return is required on every announced label.

## Read the science

| Question | Route |
| --- | --- |
| What is supplied, and which outputs count? | [Model and notation](science/model.md) |
| How does the disposable receiver attain the finite optimum? | [Finite frontier](science/finite-frontier.md) |
| Why do Gaussian polynomials govern the error and rejection? | [Fixed-span asymptotics](science/asymptotic-frontier.md) |
| How do entangled and separable two-qubit references differ? | [Two-qubit reference](science/two-qubit-reference.md) |
| What does returning the reference require? | [Exact-return receiver and converse](science/exact-return.md) |
| Which results and methods are inherited? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

[Quantum-Heralded-Phase-Reference](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference) gives the original zero-error return constraints and studies a fixed signal count with growing reference span. The fixed-span limit here makes exact return free to leading order at zero error and exposes a different obstruction for receivers that must decide every time.

## Learn the project

The educational anchor is **Stephen D. Bartlett, Terry Rudolph, and Robert W. Spekkens, “Reference frames, superselection rules, and quantum information” (2007)**. The [educational bridge](learning/BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md) connects symmetry, reference states and relative measurements to this problem. The [30-milestone map](learning/MILESTONES.md) follows the theory from charge sectors through the return theorem. The [worked example](learning/WORKED_EXAMPLE.md) illustrates how to compute the optimum for a finite batch. [llms.txt](llms.txt) maps reading routes by question.

## Reproduce the checks

```sh
python3 verification/check_tradeoff.py
```

The [verification guide](verification/README.md) describes the finite calculations. The proofs apply at fixed $`M`$ as $`N`$ grows and assume pure, phase-aligned signal qubits. The exact-return statements apply to a supplied pure reference and to every conclusive branch allowed by the stated measurement contract.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

