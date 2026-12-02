# Returning the phase reference exactly

A receiver can report a sign or abstain. Every reported sign, including a wrong one, must return the supplied reference in its original pure state, for either input sign and every common phase. The reference may be disturbed or discarded on abstention. This contract lets another receiver use an exactly preserved reference without knowing whether the previous label was correct.

For fixed reference charge span $`M\ge1`$, exact return preserves the leading zero-error abstention constant $`C_M`$ of the [disposable receiver](asymptotic-frontier.md). Allowing an error of order $`N^{-M}`$ cannot lower that leading cost. A receiver that always reports and returns the reference exactly gives identical label distributions on the two inputs at every finite $`N`$.

## Finite receiver

Use the [input model](model.md) and write $`|R_\phi\rangle=\sum_j r_j e^{ij\phi}|j\rangle`$, with $`q_j=|r_j|^2`$. Let $`|\psi_{s,t}\rangle`$ be the total-charge-$`t`$ component of the two possible inputs at phase zero, ordered by signs $`s=+,-`$. Their Gram matrix is

```math
B_t =
\begin{pmatrix}
w_t & c_t\\
c_t & w_t
\end{pmatrix},
\qquad
w_t=(p*q)_t,\qquad
c_t=(p^{\rm alt}*q)_t,\qquad
p^{\rm alt}_k=(-1)^k p_k .
```

For a fixed token, exact-return receivers are characterized by matrices $`G_{a,\ell}\succeq0`$ of size two, one for each reported sign $`a\in\{+,-\}`$ and transfer $`0\le \ell\le N`$. The constraints and sign-conditioned reporting probabilities are

```math
B_t-\sum_{a,\ell}q_{t-\ell}G_{a,\ell}\succeq0
\quad (0\le t\le N+M),\qquad
\Pr(a\mid s)=\sum_\ell (G_{a,\ell})_{ss}.
```

These give a finite semidefinite program for the receiver with a fixed token. Minimizing error adds a linear objective and an upper bound on the total abstention probability. The two endpoint transfers can carry conclusive outcomes when wrong labels are allowed.

To see necessity, split each covariant conclusive map into Kraus operators of definite charge transfer. For a Kraus operator $`K`$ of label $`a`$ and transfer $`\ell`$, purity of the returned state gives $`K|\Psi_{s,0}\rangle=\kappa_{K,s}|R_0\rangle`$, allowing zero output. Since the transfer is definite, $`K|\psi_{s,t}\rangle=\kappa_{K,s}r_{t-\ell}|t-\ell\rangle`$ with zero output when $`q_{t-\ell}=0`$. If the occupied token endpoints are $`j_{\min},j_{\max}`$, the input endpoints are $`j_{\min},N+j_{\max}`$. Any nonzero return uses both token endpoints, so $`0\le\ell\le N`$. Summing the Kraus amplitude Gram matrices within each $`(a,\ell)`$ gives $`G_{a,\ell}`$. The sum of the conclusive effects is bounded by the identity, which gives the constraint on each pair of block vectors.

Conversely, factor each $`G_{a,\ell}`$ as the Gram matrix of two vectors $`g_{a,\ell,s}`$. In input block $`t`$, map $`|\psi_{s,t}\rangle`$ to the orthogonal sum over label and transfer of $`r_{t-\ell}|t-\ell\rangle\otimes g_{a,\ell,s}`$. Give the environment vector charge $`\ell`$ and the label charge zero. A missing token level contributes the zero vector. The Gram inequalities guarantee that this assignment is well-defined on the span of the two inputs, including when they are linearly dependent, and gives a contraction there. Set it to zero on the orthogonal complement in the block. The residual positive effect completes the contraction to an isometry with an invariant abstention flag. One can store the remaining block information in an environment carrying charge $`t`$ with the output ladder in its charge-zero level. The isometry preserves total charge and extends to a charge-conserving unitary with invariant workspace. Upon summing over input charges, each conclusive environment component factors from the original $`|R_\phi\rangle`$ with an overall $`e^{i\ell\phi}`$. The receiver leaves the input charge block unmeasured.

## Deterministic exact return

If abstention is zero under the equal prior, it is zero on each input. Each positive semidefinite block defect in the receiver constraints must vanish, since its diagonals sum to the two zero abstention probabilities. Thus finite convolutions satisfy

```math
q*\sum_a G_{a,\cdot} = q*\left[
p_\ell\begin{pmatrix}1&(-1)^\ell\\(-1)^\ell&1\end{pmatrix}
\right]_{\ell=0}^{N}.
```

Multiplication by the nonzero finite polynomial with coefficients $`q_j`$ is injective. Each sum $`\sum_a G_{a,\ell}`$ is therefore the rank-one matrix on the right. Its positive semidefinite summands have that same one-dimensional support and equal diagonals. Consequently $`\Pr(a|+)=\Pr(a|-)`$ for each label, so the error under the equal prior is $`1/2`$. This holds for arbitrary gaps and phases in the pure token. Covariance gives the same conclusion pointwise in $`\phi`$.

## Zero-error return at fixed span

For zero error, symmetrize by randomly applying signal parity and relabeling the sign. Parity swaps the two hypotheses, commutes with charge and acts trivially on the reference. For each shift the conclusive Gram matrices are diagonal, and their sum is $`P_\ell I`$ for a nonnegative mass $`P_\ell`$. Thus the conclusive success probability is $`\sum_\ell P_\ell`$, with the single scalar constraint per sector

```math
(P*q)_t\le w_t-|c_t|.
```

Nonzero $`P_0,P_N`$ fail this constraint at an extreme occupied block, which explains the restricted transfer range of the [earlier zero-error receiver](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference/blob/cf3542f5454a393f2bfdae18370fc5ae6df49d8b/science/receiver.md).

A construction for large signal batches follows from the disposable uncertainty in neighboring charge sectors. Define $`h_t=|c_t|/w_t`$ at occupied sectors, and zero elsewhere. Put

```math
F_k=p_k\max_{0\le j\le M}h_{k+j},
\qquad P_k=p_k-F_k
\quad (0\le k\le N).
```

Then $`P_k\ge0`$, and $`(F*q)_t\ge h_t(p*q)_t=|c_t|`$ verifies the constraints. For a fully occupied token both endpoint transfers are zero directly because $`h_0=h_{N+M}=1`$. For the same token, the disposable zero-error receiver abstains with probability $`\sum_t |c_t|`$. Hence

```math
0\le \sum_k F_k-\sum_t|c_t|
\le
\mathbb E_{K\sim p}\left[
\max_{0\le j\le M}h_{K+j}-\min_{0\le j\le M}h_{K+j}
\right].
```

In the [polynomial scaling](asymptotic-frontier.md), let $`n=N+M`$, $`b_n(t)=2^{-n}\binom nt`$ and $`z_t=(n-2t)/\sqrt n`$. For a reference profile with bounded scaled coefficients, $`n^{M/2}(-1)^t c_t/b_n(t)`$ is a degree-$`M`$ polynomial in $`z_t`$ with uniformly bounded coefficients. Also, $`w_t/b_n(t)=1+O(n^{-1/2})`$ uniformly on all charges, so its reciprocal stays bounded and lies within $`O(n^{-1/2})`$ of one. Shifting $`t`$ by at most $`M`$ changes $`z_t`$ by $`O(n^{-1/2})`$. The absolute-value map is Lipschitz. The polynomial difference and the change in the reciprocal denominator therefore bound each $`|h_{K+j}-h_{K+j'}|`$ by $`O(n^{-(M+1)/2})(1+|z_K|^M)`$. The standardized moments under $`K\sim p`$ are bounded for fixed $`M`$. The construction adds at most $`O(n^{-(M+1)/2})`$ abstention for each such token family.

Choose the reference associated with a Gaussian absolute-moment minimizer. Its disposable abstention is $`(C_M+o(1))n^{-M/2}`$, and the construction retains that leading constant. The disposable optimum is a lower bound for exact return, so the leading constant agrees for both receivers. This comparison concerns fixed span. The earlier receiver holds signal count fixed and grows the ladder, where exact return can change the exponent. [Earlier parity law](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference/blob/cf3542f5454a393f2bfdae18370fc5ae6df49d8b/science/parity-law.md)

## Exact return with small wrong-label error

Let $`E`$ and $`Q`$ denote the unconditional error and abstention probabilities. Symmetrize again by signal parity and label exchange. This preserves both probabilities and exact return. Write $`U_\ell`$ for the common diagonal and $`v_\ell`$ for the real off-diagonal of $`\sum_a G_{a,\ell}`$. If $`E_\ell`$ is the wrong-label mass for either sign at that shift, then

```math
\sum_\ell U_\ell=1-Q,\qquad
\sum_\ell E_\ell=E,\qquad
|v_\ell|\le 2\sqrt{E_\ell(U_\ell-E_\ell)}
\le 2\sqrt{E_\ell U_\ell}.
```

The inequality comes from the determinant bound on each label's positive semidefinite Gram matrix. The real off-diagonal follows because label exchange conjugates the symmetric off-diagonal entries. The total residual block constraint yields $`w_t-(U*q)_t\ge |c_t-(v*q)_t|`$. On summing and testing against $`\operatorname{sgn}(c_t)`$ with $`\operatorname{sgn}(0)=0`$,

```math
Q\ge\sum_t |c_t|
-
\left|\sum_\ell (-1)^\ell v_\ell
  \sum_{j=0}^{M} q_j(-1)^j
   \operatorname{sgn}\!\left((-1)^{\ell+j}c_{\ell+j}\right)
\right|.
```

Suppose $`E=O(n^{-M})`$ and $`Q=O(n^{-M/2})`$. The [disposable converse](asymptotic-frontier.md) applies to this receiver's classical outputs. It forces bounded scaled polynomial coefficients and $`q_j\to b_M(j)`$. The values $`(-1)^t c_t`$ have the sign of a degree-$`M`$ polynomial in $`z_t`$. For all but $`O_M(1)`$ shifts $`\ell`$, the charge interval $`[\ell,\ell+M]`$ avoids all real roots, so the inner sum is at most $`|\sum_j q_j(-1)^j|=o(1)`$ in magnitude. Over those shifts the correction is $`o(\sqrt E)`$.

On a shift whose interval meets a root, the inner sum has magnitude at most one. Take a $`j_*`$ for which $`q_{j_*}\ge 1/(M+1)`$. The residual diagonal at $`t=\ell+j_*`$ gives $`U_\ell q_{j_*}\le w_{\ell+j_*}\le\max_k p_k=O(n^{-1/2})`$. Accordingly, summing $`|v_\ell|`$ over the exceptional shifts costs at most $`O(\sqrt E\,n^{-1/4})`$ by Cauchy–Schwarz. The two corrections are $`o(n^{-M/2})`$.

Since $`\sum_t|c_t|`$ is the optimal disposable zero-error abstention for that token, the exact-return receiver must have

```math
Q\ge (C_M-o(1))\,n^{-M/2}.
```

Thus if a fixed scaled budget $`f<C_M`$ is imposed as $`Q\le f n^{-M/2}`$, no sequence of exact-return receivers keeps $`n^M E`$ bounded. Every fixed $`f>C_M`$ permits zero error for all sufficiently large $`N`$ by the explicit return construction. This threshold statement leaves the finite corrections at $`f=C_M`$ open. It uses the contract that a wrong conclusive label returns the same pure reference as a correct label.

[Model](model.md) · [Disposable frontier](asymptotic-frontier.md) · [Two-qubit benchmark](two-qubit-reference.md)
