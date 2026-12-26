# Why triples cannot replace four-qubit groups

The [preparation method](preparation-depth.md) combines quadratic factors whose individual coefficients would be unphysical. A different reference could in principle avoid such factors. We show that **every** reference achieving the optimal exponential rate has the same limiting distribution of roots after a change of variables. This determines how many factors must be combined.

Use $`M`$ reference qubits and $`N=\lceil\gamma M\rceil`$ signals with fixed $`\gamma\ge1`$. For any pure profile $`W`$, let $`D(W)`$ be the optimal disposable zero-error abstention. The [proportional growth bound](proportional-growth.md) gives the optimal base $`b(\gamma)`$. In this proof we only assume

```math
D(W)^{1/M}\longrightarrow b(\gamma)
=\frac{(2\gamma)^\gamma}{(1+2\gamma)^{\gamma+1/2}} .
```

The profile may depend on $`M`$ and need not be symmetric. The argument works along any subsequence tending to infinity.

## Turn the coefficient bound into an integral

The absolute sum of coefficients dominates the modulus on the unit circle. Use the Cayley transform to express that circle as a line. Set

```math
z=\frac{x-i}{x+i},\qquad
P(x)=(x+i)^M W(z).
```

The polynomial $`P`$ is monic of degree $`M`$ since $`W(1)=1`$. Each degree missing from $`W`$ contributes a root at $`-i`$. For real $`x`$, the [charge-sector formula](preparation-depth.md#from-a-block-state-to-a-polynomial) implies

```math
D(W)\ge \frac{|P(x)|}{(1+x^2)^{(N+M)/2}}.
```

Place mass $`1/M`$ at each complex root of $`P`$, with multiplicity, to obtain $`\nu_M`$. Put $`A=\sqrt{2\gamma+1}/\gamma`$ and $`x=A\cos\theta`$. Taking natural logarithms gives a nonnegative function

```math
\begin{aligned}
s_M(\theta)={}&\frac{\ln D(W)}{M}
-\int \ln|x-u|\,d\nu_M(u)\\
&+(1+N/M)\ln|x-i| .
\end{aligned}
```

At real roots the logarithmic singularities are integrable. We use the uniform average $`\langle\cdot\rangle`$ over $`0\le\theta\le\pi`$.

## The mean fixes the support

For a complex number $`u`$, choose $`w`$ with $`|w|\ge1`$ satisfying $`u=A(w+w^{-1})/2`$. Both choices on the interval $`[-A,A]`$ give the same real parts below. Factoring

```math
x-u=-\frac{Aw}{2}
(1-e^{i\theta}/w)(1-e^{-i\theta}/w)
```

and expanding the logarithms gives

```math
\begin{aligned}
\langle\ln|x-u|\rangle&=\ln(A/2)+\ln|w|,\\
\langle\ln|x-u|\cos(k\theta)\rangle
&=-\frac{\Re(w^{-k})}{k},\qquad k\ge1.
\end{aligned}
```

The expansion initially uses $`|w|\gt1`$. At the boundary take radial limits. For $`1/2\le r\le1`$ the identity $`|1-r e^{iv}|^2=(1-r)^2+4r\sin^2(v/2)`$ bounds the absolute logarithm by a constant plus $`|\ln|v||`$ for $`-\pi\le v\le\pi`$. After translation this is an integrable majorant.

At $`u=i`$ we have $`w=i\sqrt{2\gamma+1}`$. The choice of $`A`$ gives

```math
\ln(A/2)-(1+\gamma)
\ln\frac{1+\sqrt{1+A^2}}2=\ln b(\gamma).
```

Indeed this choice maximizes the left side over positive interval radii, as differentiation shows. Averaging $`s_M`$ and using the assumed rate yields

```math
\langle s_M\rangle+\int\ln|w(u)|\,d\nu_M(u)
\longrightarrow 0 .
```

Both terms are nonnegative. Since $`\ln|w|`$ vanishes precisely on $`[-A,A]`$ and grows without bound at infinity, the measures are tight and every weak limit is supported on that interval. This step allows roots away from the unit circle in the original variable.

## All cosine moments are forced

The mean of the nonnegative function $`s_M`$ tends to zero, so each cosine coefficient also tends to zero. The functions $`\Re(w^{-k})`$ are bounded and continuous in $`u`$, even across the interval where the two choices of $`w`$ are conjugates. On the interval they equal the Chebyshev polynomial $`T_k(u/A)`$, defined by $`T_k(\cos\theta)=\cos(k\theta)`$.

Thus every weak limit $`\mu`$ satisfies, for $`k\ge1`$,

```math
\int T_k(t/A)\,d\mu(t)
=(1+\gamma)\Re\!\left((i\sqrt{2\gamma+1})^{-k}\right).
```

These moments and normalization determine the measure by polynomial approximation on a compact interval. To identify it, set $`t=A\cos\theta`$. The density with respect to $`d\theta/\pi`$ with these moments has the absolutely convergent series

```math
1+2(1+\gamma)\sum_{j\ge1}
\frac{(-1)^j\cos(2j\theta)}{(2\gamma+1)^j}.
```

Summing the geometric series gives $`\gamma(A^2-t^2)/(1+t^2)`$. This is nonnegative and its mean is one. Changing variables proves that the whole sequence converges weakly to the atomless probability measure

```math
d\mu_\gamma(t)=
\frac{\gamma\sqrt{A^2-t^2}}{\pi(1+t^2)}\,dt,
\qquad |t|\le A .
```

## What the roots cost in qubits

A product preparation gives a product of the corresponding transformed polynomials, using the actual block size for each power of $`x+i`$. Thus each block contributes exactly as many roots as it has qubits.

- **One or three qubits.** A real polynomial of full odd degree has a real root. Under $`t=i(1+z)/(1-z)`$ that root is purely imaginary. A degree shortfall also supplies a purely imaginary root at $`-i`$. Since $`\mu_\gamma`$ gives zero mass to the closed imaginary axis, the number of odd blocks is $`o(M)`$. This already rules out depth one.
- **Two qubits.** A quadratic with nonnegative coefficients has no root in the open right half-plane. Real roots are nonpositive, and a conjugate pair has nonpositive sum. Lower degrees obey the same restriction. Thus every transformed root has $`|t|\le1`$.
- **Four qubits.** At most two transformed roots can have $`|t|\gt1`$, which is equivalent to $`\Re z\gt0`$. There are no positive real roots. Two conjugate pairs in the right half-plane would force a positive root sum, contrary to the sign of the cubic coefficient. Lower degrees cannot contain two pairs.

If $`1\le\gamma\lt1+\sqrt2`$, then $`A\gt1`$ and the limiting mass outside the unit disk is positive. Its boundary has zero limiting mass. Depth three cannot supply these roots, since the odd blocks cover only $`o(M)`$ qubits. In a depth-four preparation with $`K_M`$ quartets, counting gives

```math
\liminf_{M\to\infty}\frac{4K_M}{M}
\ge 2\mu_\gamma(\{|t|\gt1\}).
```

The [construction](preparation-depth.md#preparing-the-reference) uses one quartet per pair of these roots and attains equality. At larger signal ratios pairs already suffice.

Finally, if a smaller depth had lower limit of its optimal cost to the power $`1/M`$ equal to $`b(\gamma)`$, take an optimizing pure preparation along that subsequence. Pure optimizers exist by compactness of the finitely many block families and continuity of $`D(W)`$. The [mixture argument](preparation-depth.md#from-a-block-state-to-a-polynomial) also covers mixed inputs. The forbidden root distribution would follow, so the lower limit is strictly larger. That proves an exponential loss without assuming an exponent exists for every restricted family.

[Preparation threshold](preparation-depth.md) · [Optimal cost](proportional-growth.md) · [Finite checks](../verification/README.md)
