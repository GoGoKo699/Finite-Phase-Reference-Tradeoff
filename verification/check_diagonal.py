"""Exact checks for equal signal count and charge span. No external dependencies."""

from fractions import Fraction
from itertools import combinations
from math import comb, factorial, prod


def require(condition, message):
    """Keep all mathematical checks active under python -O."""
    if not condition:
        raise AssertionError(message)


def convolution(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] += x * y
    return result


def differences(n):
    return [(-1) ** k * comb(n, k) for k in range(n + 1)]


def grid_optimum(n):
    """Realize each divided difference, then certify the best with its dual."""
    grid = range(2 * n + 1)
    diff = differences(n)
    best = None
    for nodes in combinations(grid, n + 1):
        denominators = [prod(x - y for y in nodes if y != x) for x in nodes]
        values = [0] * (2 * n + 1)
        for x, den in zip(nodes, denominators):
            values[x] = Fraction((-1) ** n * factorial(n), den)

        # Divide by 1-z repeatedly. Each discarded leading term must vanish.
        token = values[:]
        for _ in range(n):
            for k in range(1, len(token)):
                token[k] += token[k - 1]
            require(token.pop() == 0, f"divisibility at {nodes}")
        require(min(token) >= 0 and sum(token) == 1, f"token at {nodes}")
        require(convolution(token, diff) == values, f"overlaps at {nodes}")

        norm = sum(map(abs, values))
        if best is None or norm < best:
            best = norm
            extremal = nodes
            denoms = denominators
            profile = token

    # The interpolant with alternating signs has grid norm one. Testing
    # every shift proves the lower bound for all mixtures of shifts.
    def dual(x):
        return sum(Fraction((-1) ** i * prod(x - y for y in extremal if y != a), den)
                   for i, (a, den) in enumerate(zip(extremal, denoms)))

    test = [dual(x) for x in grid]
    require(max(map(abs, test)) == 1, f"dual grid norm at n={n}")
    for k in range(n + 1):
        pairing = sum(a * b for a, b in zip(diff, test[k:]))
        require(pairing == best, f"dual cost at n={n}, shift={k}")
    return best / 2 ** n, profile


def determinant(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1) ** k * a * determinant([row[:k] + row[k + 1:] for row in rows[1:]])
               for k, a in enumerate(rows[0]))


def four_copy_check():
    raw = [9, 20, 26, 20, 9]
    diff = differences(4)
    overlap = convolution(raw, diff)
    require(overlap == [9, -16, 0, 0, 14, 0, 0, -16, 9], "four-copy overlaps")
    test = [2 * (x - 4) ** 4 - 32 * (x - 4) ** 2 + 63 for x in range(9)]
    require(max(map(abs, test)) == 63, "twice the grid norm")
    require(sum(abs(x) for x in overlap) * 21 == 84 * 16, "disposable optimum")
    zeros = [j for j, x in enumerate(test) if abs(x) < 63]
    require(zeros == [2, 3, 5, 6], "strict dual entries")
    system = [[diff[j - i] if 0 <= j - i <= 4 else 0 for i in range(5)] for j in zeros]
    require(determinant(system + [[1] * 5]) == 1176, "uniqueness")

    # The fixed-token optimum follows by averaging just the reflected
    # shifts. The two displayed constraints give a tight upper bound.
    shifts = [0, 65, 80, 65, 0]
    for parity in ([1, 0, 6, 0, 1], [0, 4, 0, 4, 0]):
        slack = convolution(raw, [234 * x - 8 * y for x, y in zip(parity, shifts)])
        require(min(slack) >= 0, "conclusive shifts on the disposable token")
    t, b = [Fraction(8 * x, 234) for x in shifts[1:3]]
    require(9 * t == 20 and 26 * b == 20 * (8 - 2 * t), "tight return bounds")
    require(1 - (2 * t + b) / 8 == Fraction(4, 39), "fixed-token return")


def gram_check(n):
    """Use integer U instead of normalized P to clear the square roots."""
    weights = [comb(n + j, n) * comb(2 * n - j, n) for j in range(n + 1)]
    B, C = comb(3 * n + 1, n), comb(2 * n, n)
    U = convolution(weights, differences(n))
    require(sum(weights) == B, f"weight normalization at n={n}")
    require(sum(x * x for x in U) == B * C, f"Gram norm at n={n}")
    lam = n * (n + 1)
    A = [(j + 1) * (2 * n - j) for j in range(2 * n + 1)]
    grad = [y - x for x, y in zip(U, U[1:])] + [0]
    # A[-1] = A[2n] = 0 accounts for both free ends.
    for j in range(2 * n + 1):
        require(A[j] * grad[j] - A[j - 1] * grad[j - 1] == -lam * U[j],
                f"Gram recurrence at n={n}, j={j}")
    F = [A[j] * grad[j] ** 2 + lam * U[j] * U[j + 1] for j in range(2 * n)]
    require(F[0] == lam * C ** 2 and F == F[::-1], f"energy symmetry at n={n}")
    require(sum(x * x for x in grad[:n]) <= 2 * B * C, f"half gradient at n={n}")
    for j in range(1, 2 * n):
        require(F[j] - F[j - 1] == (A[j - 1] - A[j]) * grad[j] * grad[j - 1],
                f"energy increment at n={n}, j={j}")
    require(max(map(abs, F)) <= F[0] + 4 * n * B * C, f"energy bound at n={n}")
    m = next(j for j, a in enumerate(A) if 4 * a >= lam)
    outer = [(-1) ** j * U[j] for j in range(m + 1)]
    increments = [outer[0]] + [b - a for a, b in zip(outer, outer[1:])]
    require(increments == sorted(increments) and increments[0] > 0, f"edge at n={n}")
    # Q times 2n sqrt(BC). Only differences on the grid are needed.
    padded = [0] + U + [0]
    Q = [(2 * n - j) * (x + padded[j + 2]) + j * (x + padded[j])
         for j, x in enumerate(U)]
    for _ in range(n):
        Q = [b - a for a, b in zip(Q, Q[1:])]
    require(Q == [2 * n * (-1) ** n * C] * (n + 1), f"dual leading term at n={n}")


def main():
    for n in range(1, 7):
        loss, profile = grid_optimum(n)
        if n == 4:
            require(loss == Fraction(1, 21), "grid result at n=4")
            require(profile == [Fraction(x, 84) for x in [9, 20, 26, 20, 9]],
                    "grid optimizer at n=4")
        print(f"n={n}, {comb(2 * n + 1, n + 1)} node sets checked, D_n={loss}")
    four_copy_check()
    print("Unique four-copy disposable token verified, with exact-return failure 4/39.")
    for n in range(1, 101):
        gram_check(n)
    print("Verified the Gram, energy, edge and dual identities for n=1 through 100.")


if __name__ == "__main__":
    main()
