# Phase readout with a finite charge span

A source encodes one sign in a batch of equatorial qubits. It supplies one physical phase reference of bounded charge span. We ask how many inconclusive or wrong answers this restriction forces, and how often a conclusive answer can leave the reference intact.

## Input and outcomes

The two signs $`s\in\{+1,-1\}`$ have equal prior probabilities. All $`N`$ signals in an attempt are in the same state and share an unknown phase $`\phi`$ with the reference:

```math
|s_\phi\rangle=\frac{|0\rangle+s e^{i\phi}|1\rangle}{\sqrt 2},\qquad
|R_\phi\rangle=\sum_{j=0}^{M}\sqrt{q_j}e^{ij\phi}|j\rangle,\qquad
|\Psi_{s,\phi}\rangle=|R_\phi\rangle|s_\phi\rangle^{\otimes N}.
```

The cutoff $`M`$ bounds the reference charge span. Translating all its charges by the same integer has no observable effect here. The profile $`q`$ is chosen in advance and is known to the receiver. Its phases within the template can be absorbed into the charge basis. It can depend on $`N`$ and is independent of the sign and unknown phase.

The receiver can use joint charge-conserving operations, invariant auxiliary systems and invariant classical flags. It reports $`+`$, $`-`$ or $`?`$. Write $`E`$ for the unconditional wrong-sign probability and $`Q`$ for the unconditional probability of $`?`$. Every attempt counts. Signal parity exchanges the hypotheses, so sign symmetrization gives equal conditional error and rejection probabilities without changing the equal-prior values.

In the disposable model the receiver may consume the reference. In the exact-return model every conclusive branch returns the same pure reference orbit, for either input sign whenever that branch occurs. The inconclusive branch may consume it. At $`E=0`$ the exact-return condition concerns just the correct branches. The model permits ideal joint control within each charge sector. It counts the supplied signals, charge span and outcome probabilities separately from state preparation, hardware connectivity and gate synthesis.

## Charge-sector data

The symmetric signal vector of charge $`k`$ is $`|D_k^{(N)}\rangle`$. Put $`p_k=2^{-N}\binom Nk`$ and extend $`p`$ and $`q`$ by zero. In total charge $`t`$ the unnormalized hypothesis vector is

```math
|\psi_{s,t}\rangle=\sum_{j=0}^{M}s^{t-j}
\sqrt{q_jp_{t-j}}\;|j\rangle|D_{t-j}^{(N)}\rangle.
```

An invariant measurement sees the direct sum over $`t`$. The common weight $`w_t`$, signed overlap $`c_t`$ and parity-adjusted overlap $`c'_t`$ are

```math
w_t=(p*q)_t,\qquad
c_t=\sum_j(-1)^{t-j}p_{t-j}q_j,\qquad
c'_t=(-1)^t c_t=\sum_j(-1)^j p_{t-j}q_j .
```

The normalized overlap of a nonempty sector is $`c_t/w_t`$. Disposable measurements depend only on its magnitude. The [exact-return problem](exact-return.md) keeps the sign across sectors.

Allowing mixed references or degeneracy within a charge does not improve the disposable optimum. Purify a mixed reference with a neutral auxiliary system. Ignoring it reproduces the original score. The resulting pure vector has only one occupied vector per charge, so a charge-preserving isometry identifies its support with a pure ladder of the same span. The exact-return theorems concern the pure-reference contract defined above.

At $`M=0`$ the two inputs are collinear in each sector. A mandatory answer has error $`1/2`$ for every $`N`$. The Gaussian limits assume $`M\ge1`$ and take $`N\to\infty`$ at fixed $`M`$.

## Reading the results

1. [Finite frontier and receiver](finite-frontier.md) reduces the disposable optimization to a convex problem.
2. [Fixed-span asymptotics](asymptotic-frontier.md) gives the limiting frontier and optimal endpoint laws.
3. [Two-qubit reference](two-qubit-reference.md) compares the entangled and separable preparations.
4. [Exact return](exact-return.md) constructs the preserving instrument and gives the obstruction for receivers that allow wrong answers.
5. [Equal signal count and span](diagonal.md) treats the zero-error case $`M=N`$. Here the polynomial degree grows along with the charge grid.
6. [Proportional growth](proportional-growth.md) sets $`N=\lceil\gamma M\rceil`$, $`\gamma\ge1`$. The [preparation threshold](preparation-depth.md) then prices the largest entangled block of an $`M`$-qubit reference. Each qubit has charges zero and one. The source can prepare different blocks but must align all of them to the signals. The [converse](root-distribution.md) permits any charge-conserving joint receiver.

Perfect alignment within a batch is an input promise. An unobserved relative offset with positive continuous density on an interval makes the two sector mixtures have identical support. This follows from linear independence of the distinct charge frequencies on the interval. Such a model has no conclusive zero-error outcomes.
