# Abstention when both registers grow

In the [aligned sign problem](model.md), set $`N=\lceil\gamma M\rceil`$ with fixed $`\gamma\ge1`$. As $`M`$ grows, the minimum zero-error abstention with a disposable reference is

```math
D_*=\Theta_\gamma\!\left(\sqrt M\,b(N/M)^M\right),
\qquad b(x)=\frac{(2x)^x}{(1+2x)^{x+1/2}}.
```

The subscript allows constants depending on the fixed ratio. Using $`b(N/M)`$ accounts for rounding. Replacing it with $`b(\gamma)`$ changes the expression by at most a bounded factor.

The [equal-size argument](diagonal.md) uses the same signal count, span and polynomial degree. Here the difference order is $`N`$ while the reference polynomial has degree at most $`M`$. Tracking them separately determines the rate needed for the [entanglement depth comparison](preparation-depth.md).

## A profile and a matching scale

Set $`L=N+M`$. For each pure profile $`W(z)=\sum_{j=0}^M w_j z^j`$ write $`Y_t=[z^t](1-z)^N W(z)`$. The [disposable cost](finite-frontier.md) is $`2^{-N}\sum_t|Y_t|`$. For every polynomial $`H`$ of degree at most $`N`$,

```math
\sum_{t=0}^{L}Y_t H(t)=(-1)^N N!\,[x^N]H(x).
```

Indeed the expression for a single monomial of $`W`$ is the signed forward difference of order $`N`$, independent of the starting point. The profile weights sum to one.

Choose

```math
\begin{aligned}
b_j&=\binom{N+j}{N}\binom{L-j}{N},
& w_j&=b_j/B,\\
B&=\binom{2N+M+1}{M},
& C&=\binom{2N}{N}.
\end{aligned}
```

The normalization follows by extracting the coefficient of $`z^M`$ in $`(1-z)^{-2N-2}`$. Put $`U_t=B Y_t`$ for this choice. As a polynomial in $`j`$, the expression for $`b_j`$ vanishes on the integers from $`-N`$ to $`-1`$ and from $`M+1`$ to $`M+N`$. Its backward difference of order $`N`$ therefore equals $`U_t`$ on the entire grid. It has degree $`N`$ and leading coefficient $`(-1)^N C/N!`$.

The moment identity yields orthogonality of $`U`$ to lower degrees and $`\sum_t U_t^2=BC`$. Cauchy–Schwarz now gives

```math
D_*\le D(W)\le\sqrt{L+1}\,s,
\qquad s=2^{-N}\sqrt{C/B}.
```

Stirling's formula gives $`s=\Theta_\gamma(b(N/M)^M)`$. Indeed the two binomials each have a factor of order $`M^{-1/2}`$ multiplying their exponential term, and shifting the top entry of $`B`$ by one changes it by a bounded ratio.

## Controlling peaks on the grid

A lower bound from the squared norm alone could lose a factor of $`\sqrt M`$. We obtain a test polynomial of large leading coefficient and uniformly bounded values by adding adjacent samples.

Normalize $`P=U/\sqrt{BC}`$, write $`P_j=P(j)`$ and $`\Delta P_j=P_{j+1}-P_j`$. Put $`A_j=(j+1)(L-j)`$ and $`\lambda=N(N+1)`$. Then

```math
A_j\Delta P_j-A_{j-1}\Delta P_{j-1}=-\lambda P_j .
```

The operator on the left is symmetric by summation by parts since $`A_{-1}=A_L=0`$. It takes a monomial of degree $`k`$ to a polynomial of degree at most $`k`$ with coefficient $`-k(k+1)`$ at that degree. Orthogonality gives the equation.

For $`0\le j\lt L`$ define

```math
F_j=A_j(\Delta P_j)^2+\lambda P_j P_{j+1}.
```

Substitution gives $`F_0=\lambda P_0^2`$ and

```math
F_j-F_{j-1}=(A_{j-1}-A_j)\Delta P_j\Delta P_{j-1}.
```

The endpoint is small even when $`N\ne M`$. In fact

```math
P_0^2=\frac{\binom{L}{N}^2}{BC}
=\frac{2N+1}{L+N+1}\prod_{k=1}^N\frac{M+k}{L+k}
\le e^{-N^2/(L+N)}.
```

Since $`|A_j-A_{j-1}|\le L`$ and $`\sum_j(\Delta P_j)^2\le4`$, summing the increments gives $`F_j\le F_0+4L`$. Wherever $`A_j\ge\lambda/4`$, this implies

```math
\frac{\lambda}{4}(P_j+P_{j+1})^2
=F_j-(A_j-\lambda/4)(\Delta P_j)^2
\le F_0+4L .
```

For the left edge let $`m`$ be the first index with $`A_m\ge\lambda/4`$. Such an index exists since $`L\ge N+1`$. Write $`a_j=(-1)^jP_j`$, $`a_{-1}=0`$ and $`h_j=a_{j+1}-a_j`$. The recurrence gives

```math
\begin{aligned}
A_j(h_j-h_{j-1})={}&(\lambda-3A_j-A_{j-1})a_j\\
&+(A_j-A_{j-1})a_{j-1}.
\end{aligned}
```

Before $`m`$ both multipliers are nonnegative, so $`h_{-1}=a_0\gt0`$ starts a positive nondecreasing sequence. If $`m\gt0`$, both multipliers at the crossing are $`O(L)`$ since the step in $`A_j`$ is at most $`L`$. Using $`|a_j|\le1`$ gives $`|h_m-h_{m-1}|=O_\gamma(1/M)`$. The interior bound applies to $`|h_m|=|P_m+P_{m+1}|`$. Reflection $`P_{L-j}=(-1)^N P_j`$ therefore gives

```math
\max_{0\le j\lt L}|P_j+P_{j+1}|=O_\gamma(M^{-1/2}).
```

## A test valid for every profile

Take the polynomial

```math
\begin{aligned}
H(x)={}&(1-x/L)(P(x)+P(x+1))\\
&+(x/L)(P(x)+P(x-1)).
\end{aligned}
```

At either endpoint the exterior term has zero multiplier. Thus $`H`$ obeys the adjacent-value bound on the grid. Its degree is $`N`$, with leading coefficient $`2M/L`$ times that of $`P`$. Indeed the centered difference multiplied by $`x/L`$ subtracts $`2N/L`$ copies of that coefficient from two copies.

For any other profile, apply the opening moment identity to this same $`H`$. Writing $`\|H\|_\infty`$ for the grid maximum gives

```math
D(W)\,\|H\|_\infty\ge (2M/L)s .
```

Since $`2M/L`$ stays positive in the limit, this proves the matching lower bound. The argument handles every pure profile, and the [model reduction](model.md) covers mixed references. The explicit weights attain the order without needing a finite optimality claim.

[Preparing these weights](preparation-depth.md) · [Converse for block preparations](root-distribution.md) · [Finite checks](../verification/README.md)
