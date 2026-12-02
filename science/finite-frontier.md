# Finite error and rejection

For a fixed reference profile $`q`$ use the [charge-sector data](model.md#charge-sector-data). Each nonempty sector contains two equal-prior pure hypotheses. Let $`F_t`$ denote its contribution to the overall rejection probability. At $`F_t=|c_t|`$ the sector admits zero error, so an optimal receiver at a rejection budget can take $`0\le F_t\le |c_t|`$.

## Optimal measurement in one sector

The least unconditional error contributed by a sector is

```math
e_t(F_t)=\frac{w_t-F_t-
 \sqrt{(w_t-F_t)^2-(|c_t|-F_t)^2}}{2},
 \qquad 0\le F_t\le |c_t|.
```

Multiply one sector vector by a phase to make the overlap nonnegative. Symmetrize the measurement under the reflection exchanging the hypothesis vectors. The failure map then has equal squared norm $`F_t`$ on both inputs and contributes at most $`F_t`$ to the absolute overlap. The conclusive vectors have common squared norm $`w_t-F_t`$ and overlap magnitude at least $`|c_t|-F_t`$. The binary Helstrom bound on these conclusive vectors gives the lower bound.

For equality, use the same failure vector of squared norm $`F_t`$ for both inputs. Assign the conclusive pair the Gram matrix with diagonal $`w_t-F_t`$ and off-diagonal $`|c_t|-F_t`$. Both Gram matrices are positive semidefinite and sum to the input Gram matrix. An isometry on the occupied span therefore implements the split. The Helstrom measurement on the conclusive pair attains the expression. This argument covers zero overlap and coincident hypotheses.

An explicit receiver resolves the total charge, applies the isometry for that sector, and reads the flag and Helstrom outcome. The flag can live in a neutral degeneracy. Each step acts within a charge sector and requires no phase information. The receiver uses $`N`$ supplied signals and one reference per attempt.

## Joint optimization over reference and receiver

Let $`E_{N,M}(Q)`$ be the disposable minimum error at rejection budget $`Q`$. The finite answer is

```math
E_{N,M}(Q)=
\min_{\substack{q_j\ge 0,\ \sum_j q_j=1\\
                 0\le F_t\le w_t,\ \sum_tF_t\le Q}}
\ \sum_t\frac{w_t-F_t-
 \sqrt{(w_t-F_t)^2-(|c_t|-F_t)_+^2}}{2}.
```

This form includes $`F_t>|c_t|`$ and gives a second-order cone program. Introduce $`h_t\ge0`$ with $`h_t\ge c_t-F_t`$ and $`h_t\ge-c_t-F_t`$. Minimize $`\sum_t e_t`$ subject to

```math
0\le 2e_t\le w_t-F_t,\qquad
4e_t(w_t-F_t-e_t)\ge h_t^2.
```

The second inequality is a rotated second-order cone, and the other data are affine in $`q`$. If an optimizer allocates $`F_t>|c_t|`$, lowering it to $`|c_t|`$ preserves zero error in that sector. This gives a feasible implementation of the optimum under the original budget. The classical optimization has $`M+1`$ profile weights and $`N+M+1`$ constant-size sector cones. That count concerns the optimization, separately from the physical cost of implementing the joint receiver.

With a fixed profile, the allocation can use a single scalar multiplier. For $`w_t>|c_t|`$ and an interior $`F_t`$, the derivative is

```math
e'_t(F_t)=\frac12\left(\sqrt{\frac{w_t-|c_t|}
 {w_t+|c_t|-2F_t}}-1\right).
```

Equalize this derivative in the interior sectors and use the corresponding boundary values elsewhere. For a nonempty collinear sector, $`w_t=|c_t|`$ and the derivative equals $`-1/2`$, so those sectors receive rejection first. Increasing the budget up to $`\sum_t|c_t|`$ traces the fixed-profile frontier.

## Endpoints and bounds

At zero rejection the receiver applies Helstrom in every sector. At zero error the least rejection for a profile $`q`$ is $`\sum_t|c_t|`$. Minimization over $`q`$ is a linear program with one absolute-value variable per sector. With a [two-qubit reference](two-qubit-reference.md), a weighted median solves it exactly.

Rationalization and Cauchy–Schwarz give two bounds used in the [scaled analysis](asymptotic-frontier.md):

```math
e_t(F_t)\ge\frac{(|c_t|-F_t)_+^2}{4w_t},
\qquad
\sum_t|c_t|\le Q+2\sqrt E.
```

Empty sectors contribute zero. The sector reduction and fixed-state measurement are established ingredients discussed in [Related work](../references/RELATED_WORK.md). The optimization over the supplied charge distribution is the focus here.

