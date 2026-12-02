# From quantum reference frames to fixed-span phase readout

A batch of qubits encodes one sign in its equatorial phase. A finite quantum reference sets the phase origin shared by the batch. The receiver has both systems and can compare them using operations that conserve their total charge. This project asks how frequently that comparison is wrong or inconclusive when the batch grows and the reference stays the same size.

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
