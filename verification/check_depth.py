"""Verify the proportional-growth token and its block preparation with Python 3."""

from fractions import Fraction
from math import ceil, comb, pi, sqrt


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def weights(m, n):
    return [comb(n + j, n) * comb(n + m - j, n) for j in range(m + 1)]


def convolve(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] += x * y
    return result


def check_grid(m, n):
    """Form the charge overlaps directly, then test the difference equation."""
    token = weights(m, n)
    length = n + m
    B, C = comb(2 * n + m + 1, m), comb(2 * n, n)
    require(sum(token) == B, (m, n, "profile"))
    signed = [(-1) ** k * comb(n, k) for k in range(n + 1)]
    U = convolve(token, signed)
    require(U[0] == comb(length, n), (m, n, "left endpoint"))
    require(sum(u * u for u in U) == B * C, (m, n, "Gram norm"))
    # Scale the test polynomial H by length * sqrt(BC). Exterior
    # values have zero multiplier and can be replaced by zero.
    test = []
    for j, u in enumerate(U):
        previous = U[j - 1] if j else 0
        following = U[j + 1] if j < length else 0
        lhs = (j + 1) * (length - j) * (following - u)
        lhs -= j * (length - j + 1) * (u - previous)
        require(lhs == -n * (n + 1) * u, (m, n, "recurrence", j))
        test.append((length - j) * (u + following) + j * (u + previous))
    # Every monomial reference z^r must give the same dual pairing.
    for r in range(m + 1):
        pairing = sum(x * y for x, y in zip(signed, test[r:]))
        require(pairing == 2 * m * C, (m, n, "dual pairing", r))
    if n == m:
        balanced = [comb(m, j) for j in range(m + 1)]
        require(sum(map(abs, convolve(balanced, signed))) == 2 ** m,
                (m, n, "separable equality"))


def scaled_determinant(m, n):
    """Monic characteristic polynomial divided by x^m at x^2=1/2."""
    previous, current = 1, 1
    for j in range(1, m):
        ratio = Fraction(j * (j + 2 * n + 1), 2 * (j + n) * (j + n + 1))
        previous, current = current, current - ratio * previous
    return current


def squared_entries(m, n):
    return [j * (j + 2 * n + 1) / (4 * (j + n) * (j + n + 1))
            for j in range(1, m)]


def count_above(entries, x):
    """Sturm sign changes of leading principal determinants of xI-J."""
    previous, current = 1.0, x
    last_sign = 1
    changes = 0
    for square in entries:
        previous, current = current, x * current - square * previous
        if current != 0:
            sign = 1 if current > 0 else -1
            changes += sign != last_sign
            last_sign = sign
        if max(abs(previous), abs(current)) < 1e-80:
            previous *= 1e80
            current *= 1e80
    return changes


def factor_profile(m, n):
    entries = squared_entries(m, n)
    cosines = []
    for index in range(m // 2):
        # Positive eigenvalues in descending order.
        lo, hi = 0.0, 1.0
        for _ in range(55):
            mid = (lo + hi) / 2
            if count_above(entries, mid) > index:
                lo = mid
            else:
                hi = mid
        cosines.append(2 * ((lo + hi) / 2) ** 2 - 1)

    pairs_needed = sum(c > 0 for c in cosines)
    require(sum(c <= -0.5 for c in cosines) >= pairs_needed, (m, n, "partners"))
    if n >= (1 + sqrt(2)) * m:
        require(pairs_needed == 0, (m, n, "pairs suffice"))
    blocks = [[1, 1]] if m % 2 else []
    for index in range(pairs_needed):
        c, b = cosines[index], -cosines[-1 - index]
        blocks.append([1, 2 * (b - c), 2 - 4 * b * c, 2 * (b - c), 1])
    for c in cosines[pairs_needed:len(cosines) - pairs_needed]:
        blocks.append([1, -2 * c, 1])
    profile = [1.0]
    for block in blocks:
        require(min(block) >= 0, (m, n, "negative probability"))
        profile = convolve(profile, [a / sum(block) for a in block])
    require(len(profile) == m + 1, (m, n, "charge range"))
    exact = weights(m, n)
    total = sum(exact)
    error = max(abs(x - y / total) for x, y in zip(profile, exact))
    require(error < 1e-12, (m, n, "profile error", error))
    return error, blocks


def quartet_limit(gamma):
    """Use t=A sin(theta) to remove the endpoint square root."""
    from math import asin, cos, sin
    radius = sqrt(1 + 2 * gamma) / gamma
    if radius <= 1:
        return 0.0
    left, right = asin(1 / radius), pi / 2
    intervals = 20000
    width = (right - left) / intervals
    integral = 0
    for j in range(intervals):
        theta = left + (j + 0.5) * width
        integral += (radius * cos(theta)) ** 2 / (1 + (radius * sin(theta)) ** 2)
    return 4 * gamma * width * integral / pi


def main():
    tested = 0
    for m in range(1, 35):
        for n in range(m, 4 * m + 1):
            check_grid(m, n)
            tested += 1
    print(f"{tested} exact grid, endpoint and dual checks passed.")
    nine = weights(9, 9)
    overlaps = convolve(nine, [(-1) ** k * comb(9, k) for k in range(10)])
    cost = Fraction(sum(map(abs, overlaps)), 2 ** 9 * sum(nine))
    require(cost == Fraction(389, 618240), "nine-qubit profile cost")
    print(f"Nine-qubit profile abstention {cost}")
    det = scaled_determinant(9, 9)
    require(det == Fraction(-5, 544), "nine-copy determinant")
    print(f"M=N=9, scaled determinant {det}")
    _, blocks = factor_profile(9, 9)
    require(sorted(len(block) - 1 for block in blocks) == [1, 2, 2, 4],
            "nine-qubit partition")
    print("Nine-qubit block probabilities")
    for block in blocks:
        print("  ", " ".join(f"{x / sum(block):.8f}" for x in block))

    worst = 0
    tested = 0
    for m in [1, 2, 3, 4, 7, 8, 9, 10, 16, 23, 32, 49, 64, 81]:
        for g in [1, 1.1, 1.5, 2, 2.4, 1 + sqrt(2), 3, 8]:
            error, _ = factor_profile(m, ceil(g * m))
            worst = max(worst, error)
            tested += 1
    print(f"{tested} reconstructions, maximum absolute error {worst:.3g}.")
    for g in [1, 1.5, 2, 1 + sqrt(2), 3]:
        m = 2000
        n = ceil(g * m)
        fraction = 4 * count_above(squared_entries(m, n), sqrt(0.5)) / m
        limit = quartet_limit(g)
        require(abs(fraction - limit) < 0.003, (g, "quartet fraction"))
        print(f"N={n}, M={m}, quartet fraction {fraction:.6f}, limit {limit:.6f}")


if __name__ == "__main__":
    main()
