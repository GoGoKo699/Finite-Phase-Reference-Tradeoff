# Four signals and a two-qubit reference

Four identical signal qubits carry one unknown equatorial sign. The reference is a pair of charge-one qubits from the same phase origin. The receiver reports a sign or an inconclusive flag, using operations invariant under the common phase rotation. In this example every reported sign must be correct.

Use $`N=4`$, $`M=2`$, and $`n=N+M=6`$. The signal charge probabilities are $`p=(1,4,6,4,1)/16`$. For a reference with charge probabilities $`q=(q_0,q_1,q_2)`$, denote the sector weight by $`w_t=\sum_j p_{t-j}q_j`$ and the overlap magnitude by $`d_t=|\sum_j(-1)^j p_{t-j}q_j|`$.

## Choose the charge profile

A symmetric two-qubit reference profile can be written as $`q=(s/4,1-s/2,s/4)`$ with $`0\le s\le2`$. For a disposable reference, the minimum inconclusive probability at this profile is

```math
\sum_{t=0}^6 d_t
=\sum_{t=0}^6 2^{-6}\binom{6}{t}
  \left|s-\frac{4t(6-t)}{6\cdot5}\right|.
```

The optimal $`s`$ is a weighted median. The values of the fraction $`4t(6-t)/(6\cdot5)`$, in increasing order, are $`0,2/3,16/15,6/5`$. Their respective weights are $`2,12,30,20`$ out of 64. The cumulative weight first passes one half at $`16/15`$, giving the reference profile $`q=(4,7,4)/15`$.

A pure reference realizing this profile is

```math
\sqrt{\frac{4}{15}}\,|00\rangle+
\sqrt{\frac{7}{15}}\,\frac{|01\rangle+|10\rangle}{\sqrt2}+
\sqrt{\frac{4}{15}}\,|11\rangle .
```

A local phase rotation of each qubit by the common unknown phase gives the supplied state at that phase. The determinant of the zero-phase amplitude matrix is $`4/15-7/30=1/30`$, so this pure two-qubit state is entangled.

## Distinguish the signs in each charge

| Total charge | Weight per sector | Overlap magnitude per sector | What the receiver can do |
| --- | --- | --- | --- |
| 0 or 6 | $`1/60`$ | $`1/60`$ | The two states are proportional. Reject the sector. |
| 1 or 5 | $`23/240`$ | $`3/80`$ | Apply the binary zero-error measurement with conditional rejection $`9/23`$. |
| 2 or 4 | $`7/30`$ | $`0`$ | The two states are orthogonal. Identify the sign. |
| 3 | $`37/120`$ | $`1/24`$ | Apply the binary zero-error measurement with conditional rejection $`5/37`$. |

For example, total charge one collects a charge-zero reference with a charge-one signal batch and a charge-one reference with a charge-zero batch. Their two weights are $`16/240`$ and $`7/240`$. The sector weight is their sum. The minus hypothesis reverses only the odd signal charge, so the overlap magnitude is their absolute difference.

The total inconclusive probability is $`2(1/60+3/80)+1/24=3/20`$. The balanced product reference $`q=(1/4,1/2,1/4)`$ gives $`3/16`$ in the same four-signal experiment. This finite example compares two specified references. The [asymptotic separability proof](../science/two-qubit-reference.md) compares against all two-qubit separable preparations.

## Return the same supplied reference

Hold the profile $`(4,7,4)/15`$ fixed and add exact return on either conclusive sign. A successful operation can transfer one, two or three charges to the environment. A transfer of zero or four would need a contribution from a sector where the sign states are proportional. To preserve coherence, the output keeps the complementary charge and no register records its value.

Let the conclusive masses for the three transfers be $`(a,b,a)`$. Averaging a feasible shift plan with its reflection preserves its total success, so this parametrizes a plan of optimal value for the fixed symmetric profile. The inequalities for sectors one, two and three reduce to

```math
a\le\frac{7}{32},\qquad
7a+4b\le\frac72,\qquad
8a+7b\le4.
```

The reflected sectors give the same bounds and the endpoints are automatic. The last bound gives $`2a+b\le(4+6a)/7`$. Taking $`a=7/32`$ and $`b=9/28`$ satisfies the other two inequalities, so this profile attains conclusive probability $`85/112`$ and declines with probability $`27/112`$. The source preparation and four signals are the same as in the disposable example. The extra cost comes from the requirement to produce every charge amplitude of the original reference in each successful branch.

The [exact return theorem](../science/exact-return.md) controls the cost as the number of signals grows. The fixed four-signal cost and the large-batch leading coefficient answer different questions.

## What changes with two more reference charges?

Keep four signals and enlarge the reference span from two to four. The [equal-growth calculation](../science/diagonal.md) gives the unique disposable weights $`(9,20,26,20,9)/84`$. Their fourth differences have only five nonzero entries. Their absolute sum is $`64/84`$, so the binomial normalization gives $`64/(84\cdot16)=1/21`$.

With these weights fixed, the best return failure is $`4/39`$. A different profile, $`(3,8,10,8,3)/32`$, reaches $`1/15`$. The [full return optimization](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference/blob/main/science/four-copy.md) lowers this further to $`0.06367065409\ldots`$. The earlier calculation at span two illustrates a fixed token. Here the question compares the best tokens under two different contracts.

## Why combine two factors?

Now take nine identical signals and nine reference qubits. We want the [explicit profile](../science/preparation-depth.md) that works at every size. Its charge polynomial has four conjugate root pairs and a single root at $`-1`$. The tempting plan is to prepare four pairs and a single.

One quadratic factor has coefficients approximately $`(1,-0.07082809,1)`$. Its middle entry cannot represent a probability. There is an exact check for the sign. Take the [monic recurrence](../science/preparation-depth.md#where-the-roots-lie) with $`N=M=9`$. At $`x=1/\sqrt2`$ it gives $`P_9(x)/x^9=-5/544`$. Since the polynomial is monic, it has a larger root $`u`$. The associated quadratic has middle coefficient $`2-4u^2\lt0`$.

Multiply that quadratic by the factor with the largest positive middle coefficient. All five resulting coefficients are nonnegative. Normalizing each finished factor gives the following block probabilities, listed in increasing charge and rounded for display.

| Group | Probabilities |
| --- | --- |
| One qubit | 0.5, 0.5 |
| Four qubits | 0.13444304, 0.23994869, 0.25121653, 0.23994869, 0.13444304 |
| Two qubits | 0.35982158, 0.28035683, 0.35982158 |
| Two qubits | 0.29102898, 0.41794204, 0.29102898 |

In each block choose one basis vector of each charge and use the square roots of the exact probabilities as amplitudes. The probabilities of the total charge are the convolution of the four lists. With the exact factors the [sector rule](../science/finite-frontier.md) gives abstention $`389/618240`$. Independent balanced qubits give $`1/512`$.

This illustrates a construction at nine qubits. The claim that triples lose an exponential factor concerns growing registers and uses a [converse for all profiles](../science/root-distribution.md). See the [verification guide](../verification/README.md) for the recurrence and reconstruction checks.

[Model](../science/model.md) · [Finite decision rule](../science/finite-frontier.md) · [Learning map](MILESTONES.md)
