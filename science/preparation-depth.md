# How many reference qubits must be entangled?

Suppose a source can prepare entangled pairs, or perhaps groups of three or four qubits. It supplies one reference built from those groups. A receiver compares the reference to many qubits carrying **one common sign**, and must abstain whenever a conclusive answer could be wrong. How large must the groups be to keep the optimal exponential decrease in abstention?

## Threshold and cost

Use the [aligned model](model.md) with $`M`$ ordinary reference qubits of charges zero and one, and $`N=\lceil\gamma M\rceil`$ signal qubits for fixed $`\gamma\ge1`$. The receiver has access to all of them and may make an arbitrary charge-conserving joint measurement. The reference may be consumed. The cost is the unconditional probability of abstention at zero wrong labels.

At a fixed source phase, a pure preparation of entanglement depth at most $`d`$ factors into blocks of at most $`d`$ qubits. Mixed preparations can be convex combinations with different partitions. Depth counts the size of the largest entangled group in the **input reference**. It leaves the measurement unrestricted within the charge sectors. Every block shares the source phase.

Let $`D_*`$ be the optimal cost with unrestricted preparation and $`D_d`$ the optimum with depth at most $`d`$. Write

```math
b(x)=\frac{(2x)^x}{(1+2x)^{x+1/2}} .
```

The [proportional growth bound](proportional-growth.md) gives

```math
D_*=\Theta_\gamma\!\left(\sqrt M\, b(N/M)^M\right).
```

The least depth that attains this order is

```math
d_*=
\begin{cases}
4 & 1\le\gamma\lt 1+\sqrt2,\\
2 & \gamma\ge1+\sqrt2 .
\end{cases}
```

For every smaller depth, $`\liminf_{M\to\infty} D_d^{1/M}\gt b(\gamma)`$. Thus a source limited to triples pays an **exponential** penalty at equal sizes. Raising the signal count to three times the reference size lets pairs attain the full order. The separation concerns fixed ratios as the registers grow. It gives no uniform gap when approaching the transition.

At equal sizes the best separable cost is exactly $`2^{-M}`$. The four-qubit construction attains order $`\sqrt M\,(2/(3\sqrt3))^M`$. It also permits [exact return on either conclusive outcome](#return-at-equal-sizes) at that order for a pure reference.

## How much of the source needs four-qubit groups?

Among pure block preparations of depth at most four attaining the optimal exponent, the minimum limiting fraction of **qubits** in four-qubit groups is

```math
\begin{aligned}
f_\gamma &= 2\mu_\gamma(\{|t|\gt1\}),\\
d\mu_\gamma(t) &=
\frac{\gamma\sqrt{A^2-t^2}}{\pi(1+t^2)}\,dt,
\qquad |t|\le A,\\
A&=\frac{\sqrt{2\gamma+1}}{\gamma}.
\end{aligned}
```

Every such sequence has lower limit at least $`f_\gamma`$, and the construction below converges to that fraction. When $`\gamma=1`$ this is approximately **35.10%**. The source can use pairs and at most one single qubit for the rest. When $`A\le1`$ the fraction vanishes. The [root distribution proof](root-distribution.md) explains why the change occurs at $`A=1`$.

## From a block state to a polynomial

For a pure block of $`k`$ qubits, let $`p_j`$ be its probability of charge $`j`$. Its polynomial is $`\sum_{j=0}^k p_j z^j`$. Every nonnegative coefficient list summing to one is physical. Choose a unit vector $`|v_j\rangle`$ of each charge and prepare

```math
\sum_{j=0}^k\sqrt{p_j}\,e^{ij\phi}|v_j\rangle .
```

A product of blocks multiplies their polynomials, since total reference charge is the sum of the independent block charges. Write the product as $`W(z)`$. Multiple ways to obtain the same charge combine into one occupied vector in that sector. The [sector receiver](finite-frontier.md) can use this vector directly. The optimal disposable cost for the state is

```math
D(W)=2^{-N}\sum_{j=0}^{N+M}
\left|[z^j](1-z)^N W(z)\right| .
```

For a mixture, the wrong-label probability of any measurement is the corresponding average of nonnegative probabilities. A zero-error measurement must therefore have zero error on each component of positive weight. Its cost is at least the minimum over pure block inputs, even when the components have different partitions. This justifies using pure inputs for the optimum.

For example, each single-qubit factor $`1-p+pz`$ has modulus at least $`1/\sqrt2`$ at $`z=i`$. When $`N=M`$, evaluation at $`i`$ bounds the coefficient norm from below and yields $`D(W)\ge2^{-M}`$. Balanced single qubits give $`W(z)=((1+z)/2)^M`$. The polynomial $`(1-z^2)^M`$ has absolute coefficient sum $`2^M`$, proving the separable equality.

## Preparing the reference

Use the profile from the [proportional growth proof](proportional-growth.md),

```math
w_j=\frac{\binom{N+j}{N}\binom{N+M-j}{N}}
             {\binom{2N+M+1}{M}},
\qquad W(z)=\sum_{j=0}^M w_j z^j.
```

Let $`B=\binom{2N+M+1}{M}`$. Factoring the generating function $`(1-2u s+s^2)^{-N-1}`$ at $`u=\cos x`$ into powers of $`1-e^{\pm ix}s`$ gives the Gegenbauer identity

```math
B e^{-iMx}W(e^{2ix})=C_M^{N+1}(\cos x).
```

A positive root $`u=\cos x`$ together with its negative gives one real quadratic factor

```math
q_c(z)=1-2cz+z^2,\qquad c=2u^2-1.
```

An odd degree adds $`1+z`$ from the zero root. Normalize the final factors at $`z=1`$. A quadratic with $`c\le0`$ is already a two-qubit profile. A positive $`c`$ would require a negative probability. Pair that factor with a distinct $`q_{-b}`$ where $`b\ge1/2`$. In increasing powers the resulting coefficients are

```math
\big(1,\ 2(b-c),\ 2-4bc,\ 2(b-c),\ 1\big).
```

They are nonnegative since $`c\lt1/2`$ and $`b\le1`$, as shown below. This produces **one four-qubit state** for the combined factor. No operation prepares the negative coefficients separately. The [nine-qubit example](../learning/WORKED_EXAMPLE.md#why-combine-two-factors) illustrates the step.

### Where the roots lie

The [Gegenbauer recurrence](https://dlmf.nist.gov/18.9) gives a real symmetric tridiagonal matrix with zero diagonal and off-diagonals

```math
a_j=\frac12\sqrt{\frac{j(j+2N+1)}{(j+N)(j+N+1)}},
\qquad 1\le j\lt M .
```

Indeed the monic polynomials satisfy $`P_{j+1}(u)=uP_j(u)-a_j^2P_{j-1}(u)`$ with $`P_0=1`$, $`P_1=u`$. These are the leading principal determinants of $`uI`$ minus the matrix. Nonzero off-diagonals make an eigenvector determined by its first entry, giving simple real roots. Symmetry about zero follows by changing signs on alternating coordinates.

For $`M\ge2`$ the entries increase with $`j`$ since $`4a_j^2=1-N(N+1)/((j+N)(j+N+1))`$. The largest absolute row sum bounds the root magnitudes. Consequently

```math
|u|\le 2a_{M-1}\lt
\sqrt{1-\left(\frac{N}{N+M}\right)^2}.
```

For $`N\ge M`$ this implies $`c\lt1/2`$. For $`N/M\ge1+\sqrt2`$ it gives $`c\lt0`$, so pairs and at most one single suffice. For $`M=1`$ the only root is zero.

### Why there are enough partners

It remains to handle $`M\le N\lt (1+\sqrt2)M`$. The factors needing partners have $`x\in(\pi/6,\pi/4)`$. Eligible partners have $`x\in[\pi/3,\pi/2)`$. The [Gegenbauer differential equation](https://dlmf.nist.gov/18.8) for $`y(x)=(\sin x)^{N+1}C_M^{N+1}(\cos x)`$ takes the form

```math
y''+Q(x)y=0,\qquad
Q(x)=(N+M+1)^2-\frac{N(N+1)}{\sin^2 x}.
```

Here $`Q`$ increases strictly on $`(0,\pi/2)`$. If the first interval contains $`k\ge2`$ zeros, translate its $`k-1`$ consecutive open gaps by $`\pi/6`$ and also by $`\pi/4`$. The two families lie in disjoint halves of the partner interval. Each translated gap contains a zero by strict Sturm comparison, giving at least $`2(k-1)\ge k`$ partners.

For the comparison, let $`f`$ be the translated solution positive between consecutive zeros and suppose the actual solution $`y`$ has no interior zero. Choose its sign positive there. Then $`f'y-fy'`$ has strictly positive derivative because the actual coefficient is larger. But its value is nonnegative at the left end and nonpositive at the right end, a contradiction.

For $`k=1`$ and $`M\ge4`$, on the partner interval

```math
Q(x)\ge (N+M+1)^2-\tfrac43 N(N+1)
\ge \tfrac83 M(M+1)+1\gt36.
```

The middle expression increases with $`N`$ in this range. Compare with a sine of frequency six vanishing at the endpoints. This gives an interior zero. For $`M=2,3`$ the largest positive root squared is respectively $`1/(2(N+2))`$ or $`3/(2(N+3))`$, both at most $`1/2`$. Thus no factor lacks a partner.

### Resources and optimality

Compute the distinct factors from the tridiagonal matrix, combine each positive-$`c`$ factor with one partner, and prepare the normalized block states at the source. This uses $`M`$ reference qubits and at most $`M`$ groups with at most five amplitudes per group. It assumes exact profiles, phase alignment and ideal control. The analysis makes no finite-precision or gate-count claim. All $`N`$ signals and one reference are charged per attempt. A disposable receiver can resolve any of $`N+M+1`$ total charges and apply the sector filter.

The [converse](root-distribution.md) shows that the asymptotic proportion of roots with positive real part is $`\mu_\gamma(\{|t|\gt1\})`$ for every preparation attaining the exponent. This construction uses one quartet per conjugate pair of such roots. That saturates the lower bound on the fraction of qubits in quartets.

## Return at equal sizes

At $`N=M`$ the prepared state has precisely the charge probabilities used in the [coherent return construction](https://github.com/GoGoKo699/Quantum-Heralded-Phase-Reference/blob/3a7d97c1428b28e1420b6f79d61d3b712fb67bf6/science/diagonal-return.md). Identify its known occupied unit vector in each charge with the corresponding ladder basis vector using a charge-preserving isometry. Apply the return receiver, then undo that identification coherently on either conclusive branch. The unknown common phase factors are unchanged. This restores the original pure state including all block coherences. Abstention may consume it.

The disposable lower bound still applies when return is required. The preparation threshold and minimum quartet fraction therefore hold for this pure return problem on the diagonal too. For unequal sizes the theorem here addresses disposable readout only. Even at equal sizes the [limiting ratio of optimal costs](diagonal.md) remains open.

[Model](model.md) · [Root distribution](root-distribution.md) · [Verification](../verification/README.md) · [Attribution](../references/RELATED_WORK.md)
