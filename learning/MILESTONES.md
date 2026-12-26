# Project understanding map

The first 12 milestones build the common-phase decision model. The remaining 18 develop the finite and asymptotic tradeoffs, the role of entanglement in preparing a reference, and the effect of exact reference return. The map starts with individual state components and ends by combining the preparation and receiver constraints.

The single educational anchor is Bartlett, Rudolph and Spekkens's review of quantum reference frames. The [bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md) identifies the relevant sections and maps their notation to this project. The [four-signal example](WORKED_EXAMPLE.md) shows how the exact finite expressions determine a receiver.

| Milestones | Connection |
| --- | --- |
| M01–M05 | Phase rotations, charge sectors and relational interference |
| M06–M12 | Signal and reference profiles, decisions and the full model |
| M13–M15 | Weighted binary decisions and finite joint optimization |
| M16–M23 | Polynomial coordinates and the Gaussian frontier |
| M24–M25 | Median optimization and two-qubit separability |
| M26–M28 | Coherent return and the constraints on each label |
| M29–M30 | Growing registers, entanglement depth and synthesis |

## Phase I · Background and preliminaries

### M01 Equatorial signals

**Central question.** What information does one signal carry?

**Understanding target.** Represent the candidates as opposite points on the qubit equator. Identify the common angle and the unknown relative sign as separate variables.

**Prerequisites.** None within this map.

**Conceptual connection.** The sign becomes readable from one qubit if the phase origin is supplied classically, defining the unrestricted point of comparison.

**Canonical sources.** [Model](../science/model.md) · [Reference-frame bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md)

### M02 A common phase shift

**Central question.** How does a change of phase origin act on the inputs?

**Understanding target.** Describe a charge-zero basis state as unchanged and a charge-one basis state as multiplied by the phase. Translate the reference levels using the same rule.

**Prerequisites.** [M01](#m01-equatorial-signals).

**Conceptual connection.** A simultaneous phase shift rotates the reference and all signals together while preserving their relative label.

**Canonical sources.** [Reference-frame bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md) · [Model](../science/model.md)

### M03 Total charge

**Central question.** Which components acquire the same overall phase?

**Understanding target.** Add the signal and reference charges to identify the phase factor shared by a sector. Distinguish a basis configuration from the sector containing it.

**Prerequisites.** [M02](#m02-a-common-phase-shift).

**Conceptual connection.** Charge conservation still allows interference between different configurations with the same total.

**Canonical sources.** [Reference-frame bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md) · [Model](../science/model.md)

### M04 Averaging the unknown phase

**Central question.** Which density-matrix terms survive a common phase average?

**Understanding target.** Evaluate the average of a phase factor whose exponent is the difference of two integer charges. Infer that the surviving terms lie within charge sectors.

**Prerequisites.** [M03](#m03-total-charge).

**Conceptual connection.** The average implements the prediction of every invariant measurement without selecting a particular unknown phase.

**Canonical sources.** [Reference-frame bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md) · [Model](../science/model.md)

### M05 Relational interference

**Central question.** Why can two inputs have more readable information together?

**Understanding target.** Show how placing the single excitation in the signal or the reference gives two ways to reach total charge one. Track how the relative sign changes their interference.

**Prerequisites.** [M01](#m01-equatorial-signals), [M04](#m04-averaging-the-unknown-phase).

**Conceptual connection.** A single common phase average preserves relational coherence. Independent phase averages remove the paths' interference.

**Canonical sources.** [Reference-frame bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md) · [Model](../science/model.md) · [Four-signal example](WORKED_EXAMPLE.md)

### M06 Signal charge statistics

**Central question.** Why do identical signal copies give binomial charge weights?

**Understanding target.** Group computational-basis strings by their number of ones. Identify the normalized symmetric vector and its norm before normalization.

**Prerequisites.** [M01](#m01-equatorial-signals), [M03](#m03-total-charge).

**Conceptual connection.** One symmetric vector per signal charge gives a small description of the collective signal input.

**Canonical sources.** [Model](../science/model.md) · [Four-signal example](WORKED_EXAMPLE.md)

### M07 The finite reference profile

**Central question.** What resource does a span bound permit?

**Understanding target.** Describe a reference by charge probabilities on the integer ladder from zero through M. Distinguish span from mean charge, variance, and signal count.

**Prerequisites.** [M02](#m02-a-common-phase-shift), [M03](#m03-total-charge).

**Conceptual connection.** Choosing one normalized vector in each populated charge realizes its probabilities and exposes which property is optimized.

**Canonical sources.** [Model](../science/model.md) · [Reference-frame bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md)

### M08 The two vectors within a sector

**Central question.** How does one joint charge collect different signal charges?

**Understanding target.** Construct the two sector vectors by multiplying amplitudes for charge pairs with the same total. Recognize that both hypotheses have the same squared norm in the sector.

**Prerequisites.** [M05](#m05-relational-interference), [M06](#m06-signal-charge-statistics), [M07](#m07-the-finite-reference-profile).

**Conceptual connection.** The common sector weight is a convolution, so the observed total charge alone has the same law for either sign.

**Canonical sources.** [Model](../science/model.md) · [Finite frontier](../science/finite-frontier.md) · [Four-signal example](WORKED_EXAMPLE.md)

### M09 Parity and the signed overlap

**Central question.** Where does the difference between the two sector vectors come from?

**Understanding target.** Track the sign change on the odd signal charges. Express the overlap as the even weight minus the odd weight and interpret its absolute value.

**Prerequisites.** [M08](#m08-the-two-vectors-within-a-sector).

**Conceptual connection.** Sector discrimination depends on one parity imbalance even when many charge pairs are present.

**Canonical sources.** [Model](../science/model.md) · [Finite frontier](../science/finite-frontier.md) · [Four-signal example](WORKED_EXAMPLE.md)

### M10 Three possible reports

**Central question.** How do errors and inconclusive reports enter the same experimental cost?

**Understanding target.** Define conditional block probabilities and unconditional probabilities per attempt. Relate a global budget to the sum of sector contributions.

**Prerequisites.** [M08](#m08-the-two-vectors-within-a-sector), [M09](#m09-parity-and-the-signed-overlap).

**Conceptual connection.** The task specifies an output contract as well as a source and a symmetry. An inconclusive report retains its probability cost.

**Canonical sources.** [Model](../science/model.md) · [Finite frontier](../science/finite-frontier.md)

### M11 Binary decisions inside a block

**Central question.** What makes two sector vectors easy or hard to distinguish?

**Understanding target.** Use normalized overlap to connect the orthogonal and proportional limits to their attainable reports. Identify minimum-error and zero-error measurements as endpoints of one tradeoff.

**Prerequisites.** [M09](#m09-parity-and-the-signed-overlap), [M10](#m10-three-possible-reports).

**Conceptual connection.** Each populated block is a two-pure-state decision even though the original experiment has many qubits.

**Canonical sources.** [Finite frontier](../science/finite-frontier.md) · [Four-signal example](WORKED_EXAMPLE.md) · [Related work](../references/RELATED_WORK.md)

### M12 The complete fixed-span model

**Central question.** What stays fixed as the experiment collects a larger signal batch?

**Understanding target.** Combine the common phase, equal priors, invariant collective operations, fixed support span, report probabilities, and return convention into one model.

**Prerequisites.** [M04](#m04-averaging-the-unknown-phase), [M07](#m07-the-finite-reference-profile), [M10](#m10-three-possible-reports), [M11](#m11-binary-decisions-inside-a-block).

**Conceptual connection.** The framework locates all subsequent optimization choices in a single experiment and identifies which conclusions require a disposable reference.

**Canonical sources.** [Model](../science/model.md) · [Reference-frame bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md)

## Phase II · Narrative and innovation

### M13 Weighted sector discrimination

**Central question.** How does a normalized binary formula become a total error contribution?

**Understanding target.** Rescale the conditional formula using the sector weight and overlap magnitude. Interpret an empty sector and the point at which additional rejection stops reducing wrong labels.

**Prerequisites.** [M09](#m09-parity-and-the-signed-overlap), [M10](#m10-three-possible-reports), [M11](#m11-binary-decisions-inside-a-block).

**Conceptual connection.** The rescaling makes different sectors comparable under one unconditional rejection budget.

**Canonical sources.** [Finite frontier](../science/finite-frontier.md)

### M14 Allocate the inconclusive budget

**Central question.** Which sectors should absorb more rejection?

**Understanding target.** Hold the reference profile fixed and relate each sector's rejection to its marginal decrease in wrong-label probability. Explain why excess rejection can be omitted after the zero-error threshold.

**Prerequisites.** [M10](#m10-three-possible-reports), [M13](#m13-weighted-sector-discrimination).

**Conceptual connection.** A global budget couples independent charge-block decisions through a single resource constraint.

**Canonical sources.** [Finite frontier](../science/finite-frontier.md)

### M15 Optimize the finite reference too

**Central question.** Why is a joint optimization over the quantum input and the decision possible?

**Understanding target.** Recognize that block weights and signed overlaps are affine in the charge probabilities. Relate a second-order cone to the requirement that each block's error is physically achievable.

**Prerequisites.** [M07](#m07-the-finite-reference-profile), [M13](#m13-weighted-sector-discrimination), [M14](#m14-allocate-the-inconclusive-budget).

**Conceptual connection.** A finite convex program chooses both the reference profile and the sector decisions under the same report budget.

**Canonical sources.** [Finite frontier](../science/finite-frontier.md) · [Finite checks](../verification/README.md)

### M16 Standardize the joint charge

**Central question.** Why does the many-signal limit use a Gaussian variable?

**Understanding target.** Center the total binomial charge at half its number of qubits and divide by its standard deviation. Distinguish a limiting distribution from the finite integer grid.

**Prerequisites.** [M06](#m06-signal-charge-statistics), [M12](#m12-the-complete-fixed-span-model).

**Conceptual connection.** Since the reference has a bounded charge span, the broad binomial signal statistics determine the scale of the joint fluctuations.

**Canonical sources.** [Asymptotic frontier](../science/asymptotic-frontier.md)

### M17 Krawtchouk coordinates

**Central question.** Why represent the token profile by polynomials of charge?

**Understanding target.** Interpret a Krawtchouk polynomial as the elementary symmetric sum of independent fair signs. Use the binomial-weighted polynomial basis to write the ratio of a reference profile to the balanced profile.

**Prerequisites.** [M07](#m07-the-finite-reference-profile), [M16](#m16-standardize-the-joint-charge).

**Conceptual connection.** Parity multiplies one basis element into the element of complementary degree, converting charge contrast into a polynomial expansion.

**Canonical sources.** [Asymptotic frontier](../science/asymptotic-frontier.md)

### M18 Condition on the common total

**Central question.** What happens to a polynomial of the reference signs when only total charge is fixed?

**Understanding target.** Apply exchangeability of the fair signs given their sum. Identify the combinatorial ratio between subsets of reference coordinates and subsets of the entire input.

**Prerequisites.** [M08](#m08-the-two-vectors-within-a-sector), [M16](#m16-standardize-the-joint-charge), [M17](#m17-krawtchouk-coordinates).

**Conceptual connection.** The conditional identity places every allowable signed overlap in one fixed-dimensional polynomial family on the total-charge grid.

**Canonical sources.** [Asymptotic frontier](../science/asymptotic-frontier.md) · [Finite checks](../verification/README.md)

### M19 The limiting polynomial is monic

**Central question.** How can varying the reference tune lower coefficients while fixing the highest one?

**Understanding target.** Combine the reference normalization with the fixed-degree Krawtchouk-to-Hermite limit. Relate small N-dependent changes of the charge probabilities to finite choices of lower limiting coefficients.

**Prerequisites.** [M16](#m16-standardize-the-joint-charge), [M17](#m17-krawtchouk-coordinates), [M18](#m18-condition-on-the-common-total).

**Conceptual connection.** Normalization fixes the leading Hermite coefficient. The other coordinates encode choices of physical reference design.

**Canonical sources.** [Asymptotic frontier](../science/asymptotic-frontier.md)

### M20 Control optimizing sequences

**Central question.** Why does the limiting optimization cover references that change with signal count?

**Understanding target.** Use the block error bound and Cauchy–Schwarz to bound the absolute signed-overlap norm. Relate that bound to bounded coefficients in the finite-dimensional polynomial family.

**Prerequisites.** [M13](#m13-weighted-sector-discrimination), [M16](#m16-standardize-the-joint-charge), [M19](#m19-the-limiting-polynomial-is-monic).

**Conceptual connection.** A sequence of competitive references has a limiting polynomial along a subsequence even when the individual profiles depend on N.

**Canonical sources.** [Asymptotic frontier](../science/asymptotic-frontier.md)

### M21 Clip the residual overlap

**Central question.** What shape does optimal rejection take in the Gaussian limit?

**Understanding target.** At a fixed limiting polynomial, spend rejection on excess absolute overlap above a threshold. Interpret the remaining squared overlap as leading wrong-label probability.

**Prerequisites.** [M14](#m14-allocate-the-inconclusive-budget), [M19](#m19-the-limiting-polynomial-is-monic), [M20](#m20-control-optimizing-sequences).

**Conceptual connection.** The limiting frontier optimizes the polynomial and a nonnegative rejection allocation jointly.

**Canonical sources.** [Asymptotic frontier](../science/asymptotic-frontier.md) · [Finite frontier](../science/finite-frontier.md)

### M22 Mandatory labels and the squared norm

**Central question.** Why does the balanced product reference attain the leading mandatory-label optimum?

**Understanding target.** Use orthogonality of the probabilists' Hermite polynomials under the standard Gaussian. Identify the least squared norm of a monic polynomial of degree M as M factorial.

**Prerequisites.** [M19](#m19-the-limiting-polynomial-is-monic), [M20](#m20-control-optimizing-sequences), [M21](#m21-clip-the-residual-overlap).

**Conceptual connection.** This produces the sharp error exponent and constant when the total rejection budget is zero.

**Canonical sources.** [Asymptotic frontier](../science/asymptotic-frontier.md)

### M23 Zero wrong labels and the absolute norm

**Central question.** Why does forbidding wrong outcomes change the objective?

**Understanding target.** Require all residual overlap to be covered by rejection. Identify the minimum Gaussian absolute norm of a monic degree-M polynomial as the leading cost.

**Prerequisites.** [M13](#m13-weighted-sector-discrimination), [M19](#m19-the-limiting-polynomial-is-monic), [M21](#m21-clip-the-residual-overlap).

**Conceptual connection.** The endpoint penalizes absolute overlap instead of squared overlap, allowing a different optimum reference design.

**Canonical sources.** [Asymptotic frontier](../science/asymptotic-frontier.md) · [Two-qubit reference](../science/two-qubit-reference.md)

### M24 Two qubits and the median

**Central question.** How can a two-qubit reference be optimized explicitly?

**Understanding target.** Use reflection to symmetrize the three charge probabilities. Identify a weighted median in finite size and the median of a standard Gaussian square in the limit.

**Prerequisites.** [M15](#m15-optimize-the-finite-reference-too), [M19](#m19-the-limiting-polynomial-is-monic), [M23](#m23-zero-wrong-labels-and-the-absolute-norm).

**Conceptual connection.** The four-signal example exposes the same profile optimization through actual report probabilities.

**Canonical sources.** [Two-qubit reference](../science/two-qubit-reference.md) · [Four-signal example](WORKED_EXAMPLE.md)

### M25 The separable reference constraint

**Central question.** Why does a two-qubit entangled reference gain under zero error?

**Understanding target.** Relate the product reference's two local charge biases to the gap between the roots of its limiting quadratic. Explain why mixtures cannot improve zero-error performance beyond their best pure component.

**Prerequisites.** [M22](#m22-mandatory-labels-and-the-squared-norm), [M23](#m23-zero-wrong-labels-and-the-absolute-norm), [M24](#m24-two-qubits-and-the-median).

**Conceptual connection.** The separable family excludes the absolute-norm minimizing quadratic while it contains the squared-norm optimum. For more qubits the allowed group size similarly restricts the factors of the charge probability polynomial.

**Canonical sources.** [Two-qubit reference](../science/two-qubit-reference.md) · [Block polynomials](../science/preparation-depth.md#from-a-block-state-to-a-polynomial)

### M26 Coherent return by charge transfer

**Central question.** What additional constraint appears when the reference must come back intact?

**Understanding target.** Describe a conclusive operation with a fixed charge transfer to the environment and coherent output across reference charges. Express how its conclusive mass is spread across input sectors by the reference profile.

**Prerequisites.** [M08](#m08-the-two-vectors-within-a-sector), [M12](#m12-the-complete-fixed-span-model), [M13](#m13-weighted-sector-discrimination).

**Conceptual connection.** The allowed shifts couple sector feasibility while maintaining the original reference's phase relation.

**Canonical sources.** [Exact return](../science/exact-return.md) · [Reference-frame bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md)

### M27 Return at the zero-error endpoint

**Central question.** Why does the cost of exact return become lower order at fixed span?

**Understanding target.** Bound rejected shift masses using the maximum normalized overlap across the reference's finite charge window. Compare that maximum with the overlap average and use smoothness on the standardized charge grid.

**Prerequisites.** [M19](#m19-the-limiting-polynomial-is-monic), [M20](#m20-control-optimizing-sequences), [M23](#m23-zero-wrong-labels-and-the-absolute-norm), [M26](#m26-coherent-return-by-charge-transfer).

**Conceptual connection.** The asymptotically optimal reference reaches the same leading zero-error coefficient with or without coherent return.

**Canonical sources.** [Exact return](../science/exact-return.md) · [Asymptotic frontier](../science/asymptotic-frontier.md)

### M28 Compare the return contracts

**Central question.** What changes when a reported sign can be wrong?

**Understanding target.** Identify why requiring exact return on every reported sign removes information from a mandatory label. Trace how the charge-shift Gram bounds imply a leading inconclusive threshold when asymptotically small wrong-label probability is allowed.

**Prerequisites.** [M10](#m10-three-possible-reports), [M21](#m21-clip-the-residual-overlap), [M26](#m26-coherent-return-by-charge-transfer), [M27](#m27-return-at-the-zero-error-endpoint).

**Conceptual connection.** A wrong label that still returns the reference has an extra coherence constraint. At the disposable error scale, it does little to reduce the leading inconclusive cost.

**Canonical sources.** [Exact return](../science/exact-return.md) · [Finite frontier](../science/finite-frontier.md) · [Model](../science/model.md)

### M29 Read the evidence and model limits

**Central question.** What changes when the reference span grows in proportion to the signal count?

**Understanding target.** Use the fourth difference and a bounded grid polynomial to certify disposable failure $`1/21`$ at four signals and span four. Explain how the discrete Gram polynomial gives a profile at a fixed signal ratio and how the adjacent-value estimate bounds every profile. Trace the physical pairing of two quadratic factors when one has a negative coefficient.

**Prerequisites.** [M12](#m12-the-complete-fixed-span-model), [M15](#m15-optimize-the-finite-reference-too), [M20](#m20-control-optimizing-sequences), [M25](#m25-the-separable-reference-constraint), [M27](#m27-return-at-the-zero-error-endpoint), [M28](#m28-compare-the-return-contracts).

**Conceptual connection.** The fixed-degree Gaussian limit no longer applies. The grid bound fixes the optimal rate, and the root distribution forces a minimum group size for any preparation reaching it.

**Canonical sources.** [Equal growth](../science/diagonal.md) · [Proportional growth](../science/proportional-growth.md) · [Root distribution](../science/root-distribution.md) · [Worked examples](WORKED_EXAMPLE.md) · [Finite checks](../verification/README.md)

### M30 The complete scientific story

**Central question.** How do symmetry, reference design, and the return contract determine what can be reported?

**Understanding target.** Join the charge-block description, the Gaussian frontier, the two-qubit entanglement result and the coherent-return theorem. Explain why triples cannot replace four-qubit groups at equal sizes and why pairs suffice at a sufficiently large signal ratio. State what is held fixed in each limit and distinguish equality of leading constants from a bounded ratio when both resources grow.

**Prerequisites.** [M12](#m12-the-complete-fixed-span-model), [M22](#m22-mandatory-labels-and-the-squared-norm), [M23](#m23-zero-wrong-labels-and-the-absolute-norm), [M25](#m25-the-separable-reference-constraint), [M27](#m27-return-at-the-zero-error-endpoint), [M28](#m28-compare-the-return-contracts), [M29](#m29-read-the-evidence-and-model-limits).

**Conceptual connection.** The same finite coherence resource supports different optimal designs depending on whether wrong, inconclusive, or reference-consuming outcomes are permitted.

**Canonical sources.** [Model](../science/model.md) · [Asymptotic frontier](../science/asymptotic-frontier.md) · [Two-qubit reference](../science/two-qubit-reference.md) · [Exact return](../science/exact-return.md) · [Equal growth](../science/diagonal.md) · [Preparation threshold](../science/preparation-depth.md)
