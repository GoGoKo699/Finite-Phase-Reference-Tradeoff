# The two-qubit reference

Take a reference made from two physical qubits, each of charge zero or one. When no wrong label is allowed, the optimal large-$`N`$ abstention probability has leading constant $`0.8573481645`$ over arbitrary two-qubit preparations and $`0.9678828981`$ over separable preparations. Entanglement lowers the leading abstention probability by $`11.4203\%`$. The same constants apply when the reference must come back exactly on conclusive zero-error outcomes. These are probabilities per batch of $`N`$ signals and one reference.

## Finite optimum with a disposable reference

For a pure token let $`q_j`$ denote the probabilities of the three total charges. Every profile is realizable as a superposition of normalized symmetric charge states. The disposable zero-error abstention is $`\sum_t|c_t|`$ by the [block discrimination formula](finite-frontier.md#endpoints-and-bounds). It is convex in $`q`$ and invariant under reflection $`q_j\mapsto q_{2-j}`$. In fact, $`p_k=p_{N-k}`$ makes reflection reverse the charge index of the signed overlap up to a global sign. Averaging a profile with its reflection therefore preserves optimality or improves it. It suffices to consider

```math
(q_0,q_1,q_2)
=\left(\frac{s}{4},1-\frac{s}{2},\frac{s}{4}\right),
\qquad 0\le s\le 2.
```

With $`n=N+2`$ and $`T\sim b_n=\mathrm{Bin}(n,1/2)`$, the exact objective simplifies to

```math
Q_{\rm disp}(s)
=\mathbb E\left|s-\frac{4T(n-T)}{n(n-1)}\right|.
```

To obtain this identity, divide $`(-1)^t c_t=\sum_{j=0}^2(-1)^j q_j p_{t-j}`$ by $`b_n(t)`$ and use the three ratios of binomial coefficients. A weighted median of $`4T(n-T)/(n(n-1))`$ therefore gives an optimal token at finite $`N`$. The argument includes endpoints and ties. Positivity and purification for a disposable reference, as in the [input model](model.md), mean that arbitrary mixed preparations cannot give a lower value.

## Large-batch optimum

Writing $`Z_t=(n-2t)/\sqrt n`$ gives

```math
\frac{4t(n-t)}{n(n-1)}=1+\frac{1-Z_t^2}{n-1}.
```

The median of $`Z_T^2`$ tends to the median of $`Z^2`$ for $`Z\sim\mathcal N(0,1)`$. Set $`a=\Phi^{-1}(3/4)`$, where $`\Phi`$ and $`\varphi`$ are the standard normal distribution and density functions. Then the limiting median is $`a^2`$. The centered binomial variables have bounded fourth moment, so the normalized finite objective converges in absolute first moment. Equivalently, the minimizing monic quadratic in the [Gaussian variational problem](asymptotic-frontier.md) is $`Z^2-a^2`$. Its norm is

```math
C_2=\mathbb E|Z^2-a^2|=4a\varphi(a)
=0.8573481645\ldots .
```

Here $`\Pr(|Z|\le a)=1/2`$ and integration by parts gives $`\mathbb E[Z^2\mathbf 1_{|Z|\le a}]=1/2-2a\varphi(a)`$. A realizing token is the symmetric pure state

```math
\sqrt{q_0}\,|00\rangle
+\sqrt{q_1/2}\,(|01\rangle+|10\rangle)
+\sqrt{q_2}\,|11\rangle,
\qquad s=1+\frac{1-a^2}{n-1}.
```

The determinant of its two-by-two amplitude matrix is $`(s-1)/2`$, so it is entangled. The $`O(N^{-1})`$ adjustment of the balanced token matters because the zero-error overlap is itself of order $`N^{-1}`$ in the typical charge sectors.

## Best separable token

A zero-error POVM used on a mixed separable token has zero wrong-label probability on every pure product component in a separable decomposition. For either sign the wrong-label probability is linear in the input state and nonnegative on each component. The abstention probability of the mixture consequently cannot be lower than the best pure product value.

Let $`\beta_i`$ be the charge bias of a pure qubit, given by its probability of charge zero minus its probability of charge one. On a product token, the two charge signs are independent with means $`\beta_1,\beta_2`$. The charge distribution admits the expansion

```math
\frac{q_j}{b_2(j)}
=1+\frac{\beta_1+\beta_2}{2}K_1(j;2)
+\beta_1\beta_2 K_2(j;2),
```

where $`K_d`$ is the elementary symmetric sign polynomial of degree $`d`$. The one-particle phases do not affect disposable sector overlaps.

The balanced product is a trial state with $`Q=O(N^{-1})`$. By the [bounded-coefficient reduction](asymptotic-frontier.md), every competing product sequence with this rate has bounded $`\sqrt n(\beta_1+\beta_2)`$ and $`n\beta_1\beta_2`$. The scaled biases $`\sqrt n\,\beta_i`$ are the roots of a monic quadratic with bounded coefficients and are thus bounded individually. On a convergent subsequence with limits $`u,v`$, the signed-overlap polynomial converges to

```math
Z^2-1+(u+v)Z+uv
=(Z+y)^2-d^2,
\qquad
y=\frac{u+v}{2},\qquad d^2=1+\frac{(u-v)^2}{4}\ge1 .
```

Every fixed real pair $`u,v`$ is physically approximable by these biases. The product constant is therefore the minimum of $`\mathbb E|(Z+y)^2-d^2|`$ over real $`y`$ and $`d\ge1`$.

By symmetry it suffices to take $`y\ge0`$. For fixed $`y`$, write $`d(y)^2`$ for the larger of 1 and the median of $`(Z+y)^2`$. Let $`P(y,d)=\Pr(|Z+y|\lt d)`$. The derivative of the minimized objective in $`y`$ equals

```math
2y\bigl(1-2P(y,d)\bigr)
+4\bigl[\varphi(d-y)-\varphi(d+y)\bigr]
\quad\text{at }d=d(y).
```

This follows by differentiating the absolute deviation at fixed $`d`$, then using either the fixed boundary $`d=1`$ or the zero derivative in $`d`$ at a median. The expressions agree at the transition. At an interior median, $`P(y,d)=1/2`$ and the derivative is positive for $`y>0`$. At the boundary $`d=1`$, $`P(y,1)\ge1/2`$ implies $`y<1`$ because $`P(y,1)`$ decreases for $`y>0`$ and $`P(1,1)<1/2`$. Use $`P(y,1)\le P(0,1)`$ and

```math
\varphi(1-y)-\varphi(1+y)
=2\varphi(1)e^{-y^2/2}\sinh y
\ge 2\varphi(1)e^{-1/2}y.
```

The derivative is again positive since $`1-2P(0,1)+4\varphi(1)e^{-1/2}>0`$. For example, $`P(0,1)<0.7`$ by integrating the quadratic Taylor bound for $`e^{-z^2/2}`$ as a function of $`z^2/2`$, and $`4\varphi(1)e^{-1/2}>0.5`$. The minimizer is $`y=0,d=1`$, realized by two balanced equatorial qubits. The separable constant is $`\mathbb E|Z^2-1|=4\varphi(1)=0.9678828981\ldots`$.

## Consequences for return and mandatory decisions

Any exact-return zero-error receiver also qualifies as a disposable receiver when its reference output is ignored. The disposable constants are therefore lower bounds. The pure entangled profile above and the balanced product profile each admit the [return construction](exact-return.md), with at most $`O(N^{-3/2})`$ additional abstention over their disposable receivers. The two leading constants thus hold for both contracts in the zero-error setting.

For mandatory labeling with a disposable reference, the same balanced product token attains the optimum leading error $`1/(2N^2)`$ by the [Gaussian quadratic norm calculation](asymptotic-frontier.md). The entanglement requirement depends on the decision objective. The zero-error comparison assumes exact phase alignment between signals and reference.

[Model](model.md) · [Asymptotic frontier](asymptotic-frontier.md) · [Exact return](exact-return.md)
