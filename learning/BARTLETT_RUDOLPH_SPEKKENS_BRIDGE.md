# From quantum reference frames to phase readout

A batch of qubits encodes one sign in its equatorial phase. A finite quantum reference sets the phase origin shared by the batch. The receiver has both systems and can compare them using operations that conserve their total charge. This project asks how frequently that comparison is wrong or inconclusive as the batch grows, both for a fixed reference and for one that grows with the batch.

The educational anchor is Stephen D. Bartlett, Terry Rudolph, and Robert W. Spekkens, *Reference frames, superselection rules, and quantum information*, **Reviews of Modern Physics 79**, 555–609 (2007). The section locators below refer to the published text, available in the open v3 copy. [Journal article](https://doi.org/10.1103/RevModPhys.79.555) · [Open full text](https://arxiv.org/pdf/quant-ph/0610030v3)

| Anchor sections | What to take from the source | Where it enters this project |
| --- | --- | --- |
| II.B–C, open-copy pp. 4–8 | A missing phase origin is modeled by averaging a common phase rotation. The group average leaves invariant predictions and resolves charge sectors. | [Model](../science/model.md) |
| IV.A.1 and IV.A.4, open-copy pp. 21 and 24 | A physical reference is another quantum system. A composite system can carry relative information within a fixed charge. | [Model](../science/model.md) and [worked example](WORKED_EXAMPLE.md) |
| VI.A.2, open-copy pp. 44–45 | A collective measurement of an invariant degree of freedom can implement a relative measurement. | [Finite frontier](../science/finite-frontier.md) |
| VI.B.2, open-copy pp. 46–47 | Using a bounded reference can change its future utility. The example in the review tracks degradation of a directional reference. | [Exact return](../science/exact-return.md) |

## Translate the symmetry

The review uses total photon number as one generator of a phase rotation. Here the generator is the sum of the signal and reference charges. Signal qubit charges are zero and one. Reference charges lie between zero and $`M`$. The common phase rotation multiplies any component of total charge $`t`$ by $`e^{it\phi}`$. The signal label is the relative sign $`s\in\{+1,-1\}`$.

Averaging over $`\phi`$ suppresses terms between different total charges. Two configurations inside one charge can still interfere. For example, a charge-one signal and a charge-zero reference can interfere with a charge-zero signal and a charge-one reference. A separate phase average on each input would also remove this interference, changing the supplied resource. [Model](../science/model.md)

## From charge sectors to a decision rule

With $`N`$ identical signals, the signal charge $`k`$ has binomial mass $`p_k`$. Let $`q_j`$ be the reference charge probabilities. The joint charge has mass $`w_t=\sum_j p_{t-j}q_j`$. The two candidate vectors inside sector $`t`$ have equal squared norms $`w_t`$. Their signed overlap is a parity-weighted sum over the same terms. Its magnitude tells the receiver how hard that sector is to distinguish.

For a disposable reference, the receiver can record the total charge and use the binary decision rule appropriate to that sector. A fixed global inconclusive budget lets the receiver assign more of its budget to the sectors with difficult pairs. The resulting optimization includes the reference profile as a choice of input. [Finite frontier](../science/finite-frontier.md)

## From finite sectors to a returned reference

Joint charge fluctuates on a scale of $`\sqrt N`$. The proof converts a fixed-length reference profile into coefficients of a fixed-degree Krawtchouk polynomial. Standardizing the charge turns the relevant polynomials into Hermite polynomials. The mandatory-label objective minimizes a Gaussian squared norm. Zero-error readout minimizes a Gaussian absolute norm. The different objectives explain why different reference profiles can be optimal. [Asymptotic frontier](../science/asymptotic-frontier.md) · [Two-qubit reference](../science/two-qubit-reference.md)

The return contract concerns the original reference state, including coherence between its charge levels. A conserving instrument can send input total charge $`t`$ to output charge $`t-k`$ while a definite-charge environment carries $`k`$. Coherent amplitudes from different input sectors must contribute to the same successful branch at that fixed shift. The finite return analysis uses this constraint to test whether successful outcomes can reconstruct the original profile. [Exact return](../science/exact-return.md)

The review supplies the symmetry framework, the relational interpretation and the physical importance of reference degradation. The charge-block optimization, the fixed-span Gaussian frontier, and the comparison of bounded reference profiles are developed in the linked science pages. Follow the [30 milestones](MILESTONES.md) for their dependencies or the [four-signal example](WORKED_EXAMPLE.md) for an explicit calculation.

## When the reference grows with the batch

Keep the common phase average from Section II.B of the review. Now use four signals and a reference on charges zero through four. The total charge runs from zero to eight. A disposable receiver can spend the smaller parity contribution separately in each block. A preserving receiver must also reproduce the original charge probabilities at every successful shift. That requirement couples the blocks.

The [equal-growth calculation](../science/diagonal.md) starts with this same distinction. As both resources grow, the number of differences grows too. The useful polynomial now lives on the whole grid of integer charges. Check how the bound on its values applies to every token, even though one particular token supplies the matching construction.
## From charge probabilities to physical groups

Sections II.B–C and IV.A of the review distinguish a common change of phase origin from independent changes on separate systems. Apply that distinction to a source preparing several blocks. A product of two aligned blocks can carry coherence across charges. For each total charge, the two ways of splitting that charge between the blocks can still interfere.

The charge probabilities of product blocks convolve, so their generating polynomials multiply. This gives the source a concrete design task. Factor the desired reference polynomial into small pieces, each with nonnegative coefficients. If a quadratic has a negative middle coefficient, no two-qubit state can have that list of charge probabilities. The [nine-qubit example](WORKED_EXAMPLE.md#why-combine-two-factors) shows how a second quadratic lets a four-qubit state realize the combined factor.

The review explains the symmetry and the meaning of a physical reference. The [preparation threshold](../science/preparation-depth.md) uses those ideas to separate the largest group needed at the source from the receiver's ability to process all charges. The [root distribution](../science/root-distribution.md) explains why other choices of the reference cannot evade the threshold.
