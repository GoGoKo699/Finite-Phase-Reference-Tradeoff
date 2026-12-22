# When the signal count and charge span grow together

Set $`N=M=n\ge1`$ in the [aligned phase model](model.md). One pure token on charges $`0,\ldots,n`$ accompanies $`n`$ copies of the same equatorial sign. A charge-conserving receiver may abstain and must never report a wrong sign. Let $`D_n`$ be the minimum abstention probability for disposable readout and $`R_n`$ the minimum when either conclusive answer must return the original pure token. Failure may consume the token. Optimize the weights separately in the two problems.

**Exact return costs at most a constant factor on this diagonal.** For both parities, put $`r_*=2/(3\sqrt3)`$. Then

```math
\begin{aligned}
D_n&=\Theta(\sqrt n\,r_*^n),\\
R_n&=\Theta(\sqrt n\,r_*^n),\\
\limsup_{n\to\infty}\frac{R_n}{D_n}&\le24\sqrt2 .
\end{aligned}
```

The constant is an upper bound. Whether the ratio tends to one remains open here. The [fixed-span limit](asymptotic-frontier.md) keeps the degree of a polynomial fixed. Here that degree grows with the size of its grid. We derive the disposable bound on the grid and then use the [exact-return construction](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference/blob/main/science/diagonal-return.md) for one explicit token.

## Two receiver constraints

On this page $`w_j`$ denotes the token probability called $`q_j`$ in the model, $`B_t`$ denotes the total-charge probability and $`p_\ell`$ is a conclusive shift mass. Write

```math
\begin{aligned}
W(z)&=\sum_{j=0}^n w_j z^j,\\
B_t&=2^{-n}[z^t](1+z)^n W(z),\\
Y_t&=[z^t](1-z)^n W(z).
\end{aligned}
```

Signal charge $`k`$ contributes opposite phases on the two hypotheses when $`k`$ is odd. Their unnormalized inner product at total charge $`t`$ is therefore $`2^{-n}Y_t`$. A random signal parity flip with the corresponding label exchange balances the signs without changing equal-prior success. This also equates equal-prior and worst-sign optima.

In each sector the largest balanced, error-free success mass is $`B_t-2^{-n}|Y_t|`$, the smaller eigenvalue of the input Gram matrix. The [disposable receiver](finite-frontier.md) can saturate these budgets independently. Since $`\sum_t B_t=1`$,

```math
D_n=2^{-n}\min_w\sum_{t=0}^{2n}|Y_t|.
```

The [return test](exact-return.md) instead requires one set of nonnegative masses $`p_1,\ldots,p_{n-1}`$ to fit every sector at once. With zero extension of $`w`$, the condition and objective are

```math
\begin{aligned}
\sum_{\ell=1}^{n-1}p_\ell w_{t-\ell}
&\le B_t-2^{-n}|Y_t|,\\
R_n&=1-\max_{w,p}\sum_{\ell=1}^{n-1}p_\ell .
\end{aligned}
```

The shift range follows from the first and last occupied charges, even if there are gaps. These inequalities are bilinear in the two variables. Balancing the input signs does not justify imposing reflection symmetry on both variables.

## A grid formula for the disposable optimum

Every profile obeys the same moment identity. For any polynomial $`L`$ of degree at most $`n`$,

```math
\sum_{t=0}^{2n}Y_t L(t)=(-1)^n n![x^n]L(x).
```

Indeed, each term $`w_j z^j`$ of the token contributes $`w_j`$ times the signed forward difference of order $`n`$ starting at $`j`$. This difference is constant in the starting point and vanishes on all degrees below $`n`$.

Let $`E_n`$ be the smallest maximum absolute value on $`0,\ldots,2n`$ of a monic polynomial of degree $`n`$. Then

```math
D_n=\frac{n!}{2^n E_n}.
```

The lower bound follows by testing the moment identity against a minimizer. Such a polynomial exists since the grid norm bounds all coefficients in this finite-dimensional space. For equality we need a signed vector attaining the bound and a physical token that produces it.

**Alternation.** Among the grid points of maximum absolute value there must be $`n+1`$ ordered points $`x_0\lt\cdots\lt x_n`$ with alternating signs. Otherwise put a root between each successive pair of opposite-sign runs of extremal points. A polynomial with just those roots has degree below $`n`$ and can be signed to agree with the minimizer at every extremal point. Subtracting a small positive multiple would lower the grid norm. On the alternating nodes set

```math
v_{x_i}=\frac{(-1)^n n!}{\prod_{k\ne i}(x_i-x_k)}
```

and put zero elsewhere. By Lagrange interpolation these weights satisfy the moment identity. Their signs alternate too, so the identity on the minimizer gives $`E_n\sum_t|v_t|=n!`$.

**Positive token realization.** If the nodes are not consecutive, insert a missing integer $`u`$ strictly between the first and last nodes. From this enlarged set, form two new vectors by the same formula, deleting the last and first node respectively. Combine them with weights

```math
\frac{u-x_0}{x_n-x_0},\qquad
\frac{x_n-u}{x_n-x_0}.
```

This matches the original endpoint entries. The difference from the original vector is supported on the remaining $`n`$ nodes and annihilates all polynomials of degree below $`n`$. Interpolation forces it to vanish. Repeating the operation shortens the span in every branch. A consecutive set of $`n+1`$ nodes gives exactly the coefficients of $`z^{x_0}(1-z)^n`$. Thus the original vector comes from a convex combination of allowed token monomials.

## Four copies and the price of fixing the weights

At $`n=4`$ the polynomial

```math
L(x)=(x-4)^4-16(x-4)^2+63/2
```

has grid norm $`63/2`$. It certifies $`D_4\ge1/21`$. Equality holds with

```math
\begin{aligned}
84w&=(9,20,26,20,9),\\
84Y&=(9,-16,0,0,14,0,0,-16,9).
\end{aligned}
```

Equality requires $`Y_2=Y_3=Y_5=Y_6=0`$ since the dual polynomial has smaller absolute value at those points. The four rows of the difference matrix in that order, followed by the normalization row, have determinant 1176. Thus this disposable optimizer is unique.

If that token must be returned, reflection averaging is valid for the **shifts alone** with this symmetric token fixed. Write $`8(p_1,p_2,p_3)=(t,b,t)`$. The charge-one and central inequalities give $`9t\le20`$ and $`26b\le20(8-2t)`$. Hence success is at most $`35/39`$, attained by $`(p_1,p_2,p_3)=(65,80,65)/234`$ by direct substitution.

The [unrestricted four-copy proof](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference/blob/main/science/four-copy.md) permits asymmetric weights and shifts. Reoptimizing reduces return failure from $`4/39`$ to $`R_4=0.06367065409\ldots`$. The ratio therefore drops from $`28/13`$ to $`1.33708373598\ldots`$.

## An explicit token for growing batches

The exact grid formula need not be solved at each size. Define

```math
\begin{aligned}
b_j&=\binom{n+j}{n}\binom{2n-j}{n},\\
B&=\binom{3n+1}{n},\qquad C=\binom{2n}{n},\\
w_j&=b_j/B,\qquad s_n=2^{-n}\sqrt{C/B}.
\end{aligned}
```

Here $`B=\sum_{j=0}^n b_j`$ by taking the coefficient of $`z^n`$ in the square of $`(1-z)^{-n-1}`$. We will show

```math
\begin{aligned}
\frac{\sqrt n}{4+o(1)} s_n &\le D_n,\\
D_n\le 2^{-n}\sum_t|Y_t|&\le\sqrt{2n+1}\,s_n
\end{aligned}
```

with $`Y`$ from this token. Both the lower and upper bounds matter because an extra factor of $`\sqrt n`$ could hide an unbounded penalty for return.

**Upper bound.** Set $`U_t=B Y_t`$. The polynomial defining $`b_j`$ has degree $`2n`$ and vanishes at the integers from $`-n`$ through $`-1`$ and from $`n+1`$ through $`2n`$. Its backward difference of order $`n`$ therefore gives $`U_t`$ throughout the grid without boundary corrections. This polynomial has degree $`n`$ and leading coefficient $`(-1)^n C/n!`$. The moment identity gives orthogonality to lower degrees and, on testing against $`U`$ itself,

```math
\sum_{t=0}^{2n} U_t^2=BC.
```

Thus $`U`$ is a discrete Gram polynomial, orthogonal for the uniform grid. Cauchy–Schwarz gives the upper bound.

## A lower bound for every token

We need a polynomial with a large leading coefficient relative to its grid norm. The normalized Gram polynomial $`P=U/\sqrt{BC}`$ has a useful leading coefficient. Averaging neighboring values will control its peaks while retaining that coefficient.

Write $`P_j=P(j)`$, $`\Delta P_j=P_{j+1}-P_j`$, $`A_j=(j+1)(2n-j)`$ and $`\lambda=n(n+1)`$. Then

```math
A_j\Delta P_j-A_{j-1}\Delta P_{j-1}=-\lambda P_j.
```

The operator on the left is symmetric by summation by parts since $`A_{-1}=A_{2n}=0`$. It preserves each polynomial degree bound, with coefficient $`-k(k+1)`$ on $`x^k`$ when applied to $`x^k`$. Orthogonality therefore gives the equation.

**Interior.** For $`0\le j\lt 2n`$ set

```math
F_j=A_j(\Delta P_j)^2+\lambda P_jP_{j+1}.
```

Substituting the recurrence gives

```math
F_j-F_{j-1}=(A_{j-1}-A_j)\Delta P_j\Delta P_{j-1}.
```

The initial value is $`F_0=\lambda P_0^2=\lambda C/B=o(n)`$. Since $`P_{2n-j}=(-1)^nP_j`$, the squared differences have equal sums on the two halves. Their total is at most $`4\sum P_j^2=4`$. Summing the increment identity through any $`j\le n-1`$ costs at most $`2n\cdot2`$ by Cauchy–Schwarz and $`|A_j-A_{j-1}|\le2n`$. Reflection gives the same bound on the other half. Consequently, wherever $`A_j\ge\lambda/4`$,

```math
\begin{aligned}
\tfrac{\lambda}4(P_j+P_{j+1})^2
&=F_j-(A_j-\lambda/4)(\Delta P_j)^2\\
&\le (4+o(1))n .
\end{aligned}
```

**Edges.** Let $`m`$ be the first index with $`A_m\ge\lambda/4`$. Put $`a_j=(-1)^jP_j`$, $`a_{-1}=0`$ and $`h_j=a_{j+1}-a_j`$. The recurrence becomes

```math
\begin{aligned}
A_j(h_j-h_{j-1})
&=(\lambda-3A_j-A_{j-1})a_j\\
&\quad +(A_j-A_{j-1})a_{j-1}.
\end{aligned}
```

For $`0\le j\lt m`$ both multipliers on the right are nonnegative. Starting with $`h_{-1}=a_0>0`$, the differences stay positive and nondecreasing. If $`m>0`$, the crossing has $`A_{m-1}\lt\lambda/4\le A_m`$ and $`A_m-A_{m-1}\le 2n`$. The two multipliers then have absolute values at most $`6n`$ and $`2n`$. Since $`|a_j|\le1`$,

```math
|h_m-h_{m-1}|\le 8n/A_m\le32/(n+1).
```

The interior estimate applies to $`|h_m|=|P_m+P_{m+1}|`$. The crossing error is $`o(n^{-1/2})`$, so monotonicity and reflection give the uniform bound

```math
\max_{0\le j\lt 2n}|P_j+P_{j+1}|
\le (4+o(1))/\sqrt n .
```

**Dual test.** Take the weighted average

```math
\begin{aligned}
Q(x)={}&\left(1-\frac{x}{2n}\right)(P(x)+P(x+1))\\
&+\frac{x}{2n}(P(x)+P(x-1)).
\end{aligned}
```

At the ends the exterior term has zero multiplier. Hence the grid norm obeys the same bound. In the expansion, $`P(x)+P(x+1)`$ contributes twice the leading coefficient of $`P`$, while $`x(P(x-1)-P(x+1))/(2n)`$ removes one copy. Thus $`Q`$ has degree $`n`$ and $`n!|[x^n]Q|=\sqrt{C/B}`$. Applying the moment identity to this test proves the claimed lower bound for **every** profile. Stirling's formula gives $`s_n=\Theta(r_*^n)`$.

## Comparing the two optima

The [return construction](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference/blob/main/science/diagonal-return.md) uses the explicit token above. Its signed difference coefficients $`d_t`$ are the $`Y_t`$ here. Before normalization by $`2^n`$, it majorizes the numbers $`|Y_t|`$ by coefficients of a polynomial divisible by $`W`$. Division leaves a quotient $`H`$ such that $`2^{-n}((1+z)^n-H)`$ is a valid shift law. For every fixed $`\rho>6`$ the majorant costs at most $`(\rho+o(1))\sum_t|Y_t|`$. The scalar parameter $`\rho`$ is independent of the shift masses.

Discarding a returned token is always possible. Combining the lower bound, this ordering, and the construction yields

```math
\begin{aligned}
\frac{\sqrt n}{4+o(1)}s_n &\le D_n\le R_n,\\
R_n &\le (\rho+o(1))\sqrt{2n+1}\,s_n.
\end{aligned}
```

Take the limit superior of the ratio for each fixed $`\rho>6`$, then the infimum over $`\rho`$. This gives the bound $`4\cdot6\sqrt2=24\sqrt2`$. The moment identity ensures $`D_n>0`$ for every finite $`n`$, so the entire sequence of ratios is bounded.

[Exact integer and rational checks](../verification/check_diagonal.py) · [Verification guide](../verification/README.md) · [Fixed-span comparison](exact-return.md)
