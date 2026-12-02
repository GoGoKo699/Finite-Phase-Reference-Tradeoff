# Related work

## Relative phase and charge sectors

Bartlett, Rudolph and Spekkens review the phase average, the associated charge superselection rule, and measurements of relational quantities in §§II, IV and VI. The [educational bridge](../learning/BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md) connects those ingredients to a source that supplies both a reference and an equatorial sign batch. [Review](https://doi.org/10.1103/RevModPhys.79.555)

Ahmadi, Jennings and Rudolph formulate conservation-constrained measurement as discrimination of twirled states. They use total-charge blocks to analyze unambiguous and minimum-error discrimination for a single signal qubit with finite or coherent reference states. This project uses their symmetry reduction and optimizes a fixed-span reference while the number of signals grows. [Primary paper, §§II–III](https://doi.org/10.1088/1367-2630/15/1/013057)

Van Enk quantifies the resource supplied by phase-aligned refbits and uses them in communication tasks with unambiguous discrimination. Fiurášek and Dušek derive the optimal error–inconclusive tradeoff for a phase-covariant multimeter with one equatorial data qubit and a product program of aligned qubits. Interchanging those two registers and shifting the common phase by half a turn on the minus hypothesis recovers the balanced one-qubit reference case here. The reference optimization at larger fixed span is the additional question. [Van Enk](https://doi.org/10.1103/PhysRevA.71.032339) · [Fiurášek and Dušek, §II](https://doi.org/10.1103/PhysRevA.69.032302)

Sentís, Bagan, Calsamiglia and Muñoz-Tapia solve multicopy programmable discrimination with separate program registers for the two unknown states under their Haar model. The inputs here use one common phase variable, a prescribed antipodal relation, and one reference with freely chosen charge probabilities. [Primary paper](https://doi.org/10.1103/PhysRevA.82.042312)

## Error and inconclusive probability

Bagan and coauthors derive minimum error at fixed inconclusive probability for two pure states. This supplies the normalized decision rule inside a populated charge block. The [finite optimization](../science/finite-frontier.md) accounts for the sector probabilities and optimizes the inconclusive allocation and reference together. In the [fixed-span limit](../science/asymptotic-frontier.md), the Krawtchouk-to-Hermite polynomial limit is a standard ingredient. The constraint on the leading polynomial coefficient and the simultaneous optimization over the reference and rejection are derived here. [Bagan et al., two pure states](https://doi.org/10.1103/PhysRevA.86.040303) · [Minabutdinov, §1](https://arxiv.org/pdf/1508.07421)

## Returning the reference

[Quantum-Heralded-Phase-Reference](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference/tree/cf3542f5454a393f2bfdae18370fc5ae6df49d8b) supplies the zero-error charge-shift program and the disposable signed-overlap formula in its receiver and parity-law pages. It holds the signal count fixed and grows the reference. The [exact-return analysis here](../science/exact-return.md) uses the same zero-error program in a different limit. The reference span stays fixed, and the success window grows with the number of signals.

Bartlett, Rudolph, Spekkens and Turner study the cumulative degradation of a directional reference through repeated measurement. Lostaglio and Müller prove finite-dimensional constraints on broadcasting asymmetry. In this phase-readout task the label is an invariant classical record, the incoming batch already carries phase coherence, and the zero-error return guarantee is conditional on the outcome. [Reference degradation](https://doi.org/10.1088/1367-2630/8/4/058) · [No-broadcasting of asymmetry](https://doi.org/10.1103/PhysRevLett.123.020403)

See the [bibliography](references.bib) for structured citation metadata.
