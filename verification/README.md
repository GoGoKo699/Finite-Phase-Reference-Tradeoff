# Reproduce the finite checks

From the repository root, run the standard-library verifier with Python 3.

```sh
python3 verification/check_tradeoff.py
```

For equal signal count and span, also run

```sh
python3 verification/check_diagonal.py
```

This standard-library check tests the [grid argument](../science/diagonal.md), the four-copy values and the finite identities used in the energy estimate. The asymptotic claim follows from the proof. The [return calculation](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference/blob/main/verification/README.md) provides a separate exact check of the unrestricted four-copy converse.

## Fixed-span checks

The verifier uses exact rational arithmetic for the finite charge identities and return constraints. It uses double precision for measurement probabilities, one-dimensional convex minimization, and Gaussian constants.

| Check | What is reproduced |
| --- | --- |
| Binary sector receiver | A filter followed by a two-outcome measurement achieves the formula for unconditional error at the chosen rejection rate. The checks include identical and orthogonal input states. |
| Rejection budget across sectors | The common-price allocation uses the available budget and passes pairwise reallocation checks for a finite reference profile. |
| Conditional polynomials | Convolution equals the Krawtchouk expression for sector mass and signed overlap, checked at every total charge for signal counts 1 through 12 and reference spans 1 through 6. |
| Two-qubit reference | Exact binomial counting finds the weighted median for zero-error readout. The scaled finite results approach the analytic endpoint constants. Direct Gaussian integration evaluates the product-token benchmark and samples other admissible quadratics. |
| Finite two-qubit tradeoff | A convex scalar search over reflected reference profiles minimizes the error at several rejection budgets. It reproduces the zero-error weighted-median endpoint and the strict improvement at intermediate budgets. |
| Exact return | The zero-error shift construction obeys the sector Gram constraints and the oscillation bound. A mixture with a random-label identity receiver gives a feasible example with wrong labels. Exact polynomial cancellation recovers the mandatory-label constraint. |
| Finite return tradeoff | With two signals and a balanced span-one reference, an exact Gram construction includes wrong labels. The verifier reproduces the error of 0.021446609 at rejection probability 0.25 and compares the formula with a grid of other feasible allocations. |

The final rows of the two-qubit endpoint check use `N` for the number of signal qubits. The product column uses the balanced product reference. The best rejection column optimizes over all two-qubit charge profiles.

| N | N² times error, balanced product | N times optimal zero-error rejection | N times zero-error rejection, balanced product |
| ---: | ---: | ---: | ---: |
| 100 | 0.485686547 | 0.848391211 | 0.952173684 |
| 1000 | 0.498507208 | 0.856208726 | 0.966667300 |
| 4096 | 0.499634221 | 0.857124145 | 0.967457152 |
| Limit | 0.500000000 | 0.857348165 | 0.967882898 |

The analytic arguments establish optimality over continuous families and justify the fixed-span limits. The finite checks exercise their formulas and feasible constructions.
