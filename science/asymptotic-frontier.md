# The fixed-span asymptotic frontier

Keep $`M\ge1`$ fixed and let $`N`$ grow. Write $`Z`$ for a standard normal random variable and $`\mathcal P_M`$ for the real monic polynomials of degree $`M`$. For every $`f\ge0`$, the [disposable minimum error](finite-frontier.md) satisfies

```math
\lim_{N\to\infty}N^M E_{N,M}(fN^{-M/2})=
\frac14 \min_{P\in\mathcal P_M}
\inf_{\substack{v(Z)\ge0\\\mathbb E v(Z)\le f}}
\mathbb E[(|P(Z)|-v(Z))_+^2].
```

For a fixed polynomial, allocate rejection above a common threshold. Take $`v=(|P|-\lambda)_+`$ with $`\mathbb E(|P|-\lambda)_+=f`$, or $`v=|P|`$ when the budget suffices. At $`f=0`$ set $`v=0`$. Thus the mandatory-answer error is asymptotic to $`M!/(4N^M)`$, and the smallest zero-error rejection is asymptotic to $`C_M N^{-M/2}`$, where

```math
C_M=\min_{P\in\mathcal P_M}\mathbb E|P(Z)|.
```

[Exact return](exact-return.md) places a separate constraint on the conclusive branches.

## From charge weights to polynomials

Write $`b_L(t)=2^{-L}\binom Lt`$ and $`n=N+M`$. For a string with $`t`$ minus signs among $`L`$ entries, let $`K_d(t;L)`$ be the degree-$`d`$ elementary symmetric sum of the signs, with generating function

```math
\sum_{d=0}^L K_d(t;L)y^d=(1+y)^{L-t}(1-y)^t .
```

Under $`b_L`$ the Krawtchouk polynomials are orthogonal with squared norms $`\binom Ld`$. Each monomial in independent unbiased signs has zero expectation except when paired with itself. Expand the reference weights as

```math
q_j=b_M(j)\sum_{\ell=0}^M a_\ell K_\ell(j;M),\qquad a_0=1 .
```

Multiplying by token parity $`(-1)^j`$ complements each set of sign factors and sends $`K_\ell(j;M)`$ to $`K_{M-\ell}(j;M)`$. Conditional on total charge $`t`$ among all $`n`$ unbiased bits, all subsets of a given size are equivalent. The conditional mean of a token symmetric sum of degree $`d`$ is $`\binom Md K_d(t;n)/\binom nd`$. The parity-adjusted overlap is therefore

```math
\frac{c'_t}{b_n(t)}
=\sum_{\ell=0}^M a_\ell
 \frac{\binom M{M-\ell}}{\binom n{M-\ell}}K_{M-\ell}(t;n).
```

Put $`z_t=(n-2t)/\sqrt n`$. In the generating function, the logarithm at $`y=u/\sqrt n`$ tends coefficientwise to $`z_t u-u^2/2`$ as a polynomial series in $`u`$ with coefficients in $`z_t`$. Consequently $`d!n^{-d/2}K_d(t;n)`$ converges as a polynomial in $`z_t`$ to the probabilists' Hermite polynomial $`H_d(z_t)`$. The random variable $`z_t`$ under $`b_n`$ tends to $`Z`$ and has uniformly bounded moments of every fixed order, from the moment generating function bound $`\cosh(u/\sqrt n)^n\le e^{u^2/2}`$.

Set $`A_\ell=n^{\ell/2}\binom M\ell a_\ell`$, including $`A_0=1`$, and $`x_t=n^{M/2}c'_t/b_n(t)`$. Then

```math
x_t=\sum_{\ell=0}^M A_\ell
  \frac{n^{(M-\ell)/2}}{\binom n{M-\ell}}K_{M-\ell}(t;n).
```

Bounded convergent coefficients $`A_\ell`$ yield the monic polynomial $`P=H_M+\sum_{\ell=1}^M A_\ell H_{M-\ell}`$ in the limit. Conversely every $`P\in\mathcal P_M`$ has this expansion. Choosing its coefficients at finite $`n`$ gives positive $`q_j`$ for all large $`n`$ because $`a_{\ell>0}`$ tend to zero on a fixed finite charge range.

## Compactness and the optimum

If the error is $`O(n^{-M})`$ and the rejection is $`O(n^{-M/2})`$, the finite inequality $`\sum_t|c_t|\le Q+2\sqrt E`$ bounds $`\mathbb E_{b_n}|x_t|`$ uniformly. On polynomials of degree at most $`M`$ in $`z_t`$, this expectation uniformly controls the coefficient norm for large $`n`$. Otherwise a subsequence of unit coefficient vectors with expectations tending to zero would converge to a nonzero polynomial. The binomial limit and uniform moment bounds would give a strictly positive Gaussian absolute expectation. The finite polynomial basis above converges to a basis. Thus the $`A_\ell`$ remain bounded, and

```math
W_t=\frac{w_t}{b_n(t)}=1+O(n^{-1/2})
```

uniformly in $`t`$. This last ratio is the conditional mean of $`q_J/b_M(J)`$, whose values are uniformly $`1+O(n^{-1/2})`$.

For rejection mass $`F_t`$ put $`v_t=n^{M/2}F_t/b_n(t)`$. By the finite error bound,

```math
n^M E\ge\frac14\mathbb E_{b_n}\frac{(|x_t|-v_t)_+^2}{W_t},
\qquad \mathbb E_{b_n}v_t\le n^{M/2}Q.
```

To pass the allocation optimization through the limit, fix $`\lambda\ge0`$. The infimum of $`(r-v)_+^2+2\lambda v`$ over $`v\ge0`$ equals $`r^2`$ for $`r\le\lambda`$ and $`2\lambda r-\lambda^2`$ for $`r\ge\lambda`$. Its expectation minus $`2\lambda f`$ gives a lower bound on the limiting allocation cost along any convergent coefficient subsequence. Optimization over $`\lambda`$ attains that cost by the threshold rule when $`f>0`$. If $`f=0`$, send $`\lambda`$ to infinity and use monotone convergence. The polynomial moment bounds justify taking each finite-$`\lambda`$ expectation through the binomial limit. The Gaussian objective attains its minimum in $`P`$ because bounded objective and budget bound $`\mathbb E|P|`$ and hence its coefficients.

For the upper bound take the positive finite reference profile from any fixed $`P`$ and threshold the finite $`|x_t|`$ to the allowed budget. This gives $`F_t\le|c_t|`$. The exact sector error differs from $`(|c_t|-F_t)^2/(4w_t)`$ by at most a constant times $`w_t(|c_t|/w_t)^3`$. For $`|c_t|/w_t\le1/2`$ this follows from Taylor expansion, using $`F_t\le |c_t|`$. For larger ratios both terms are bounded by a constant times $`w_t`$. The sum of the remainders is $`O(n^{-3M/2})`$ by uniform polynomial moments and the uniform bound on $`W_t`$. The finite threshold costs converge by moment bounds and the budget equation. If the budget reaches $`\mathbb E|P|`$, a threshold tending to zero suffices. Replacing $`n`$ by $`N`$ does not change the limit at fixed $`M`$.

## Endpoint constants and reference design

At zero rejection, Hermite orthogonality to all lower degrees makes $`H_M`$ the unique minimizing monic polynomial, with squared norm $`M!`$. Its profile is binomial, realized by $`M`$ independent equatorial reference qubits. Every asymptotically optimal scaled overlap converges to this polynomial.

At zero error the finite optimum is $`\min_q\sum_t|c_t|`$. Multiplying by $`n^{M/2}`$ makes it $`\min_q\mathbb E_{b_n}|x_t|`$. The same coefficient compactness and attainability give the Gaussian $`L^1`$ minimum directly. This argument works at exactly zero error for each $`N`$. The [two-qubit reference](two-qubit-reference.md) gives explicit optimal profiles and shows how a small change in the weights changes the leading rejection constant.

