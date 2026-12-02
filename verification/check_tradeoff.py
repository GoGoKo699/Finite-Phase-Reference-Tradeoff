"""Reproduce the finite checks for the phase-reference tradeoff."""

from fractions import Fraction
from math import comb, exp, fsum, isclose, pi, sqrt
from random import Random
from statistics import NormalDist


def binomial_counts(size):
    counts = [1]
    for index in range(size):
        counts.append(counts[-1] * (size - index) // (index + 1))
    return counts


def fair_binomial(size):
    return [count / 2**size for count in binomial_counts(size)]


def convolve(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def sector_data(signal, reference):
    signed_signal = [(-1)**k * p_k for k, p_k in enumerate(signal)]
    return convolve(signal, reference), convolve(signed_signal, reference)


def sector_error(weight, overlap, rejected):
    """Unconditional wrong-label mass in a sector."""
    remaining = weight - rejected
    residual_overlap = max(0.0, abs(overlap) - rejected)
    if residual_overlap == 0:
        return 0.0
    # Rationalize the difference of square roots for small overlaps.
    discriminant = max(0.0, (remaining - residual_overlap) * (remaining + residual_overlap))
    return residual_overlap**2 / (2 * (remaining + sqrt(discriminant)))


def check_sector_measurement():
    for weight in (0.125, 0.42, 1.0):
        for relative_overlap in (0.0, 0.001, 0.17, 0.8, 1.0):
            even = (1 + relative_overlap) / 2
            odd = (1 - relative_overlap) / 2
            for target_rejection in (0, relative_overlap / 2, relative_overlap, 1):
                # Construct an invariant filter and then measure X inside the sector.
                # If rejection exceeds the USD threshold, add an independent coin.
                filtered_rejection = min(target_rejection, relative_overlap)
                additional_acceptance = (
                    (1 - target_rejection) / (1 - filtered_rejection)
                    if filtered_rejection < 1 else 0
                )
                even_amplitude = sqrt(even - filtered_rejection)
                odd_amplitude = sqrt(odd)
                correct_mass = weight * additional_acceptance * (even_amplitude + odd_amplitude)**2 / 2
                wrong_mass = weight * additional_acceptance * (even_amplitude - odd_amplitude)**2 / 2
                assert isclose(correct_mass + wrong_mass, weight * (1 - target_rejection), abs_tol=1e-14)
                assert isclose(
                    wrong_mass,
                    sector_error(weight, weight * relative_overlap, weight * target_rejection),
                    abs_tol=1e-14,
                )


def rejected_at_price(weight, overlap, price):
    if overlap == weight:
        return overlap
    slope_factor = 1 - 2 * price
    rejected = (weight + overlap - (weight - overlap) / slope_factor**2) / 2
    return max(0.0, min(overlap, rejected))


def allocate_rejection(weights, overlaps, budget):
    magnitudes = [abs(overlap) for overlap in overlaps]
    usd_budget = fsum(magnitudes)
    if budget >= usd_budget:
        return magnitudes
    if budget == 0:
        return [0.0] * len(weights)
    collinear = [magnitude if magnitude == weight else 0.0 for weight, magnitude in zip(weights, magnitudes)]
    collinear_total = fsum(collinear)
    if budget <= collinear_total:
        return [mass * budget / collinear_total for mass in collinear]
    low, high = 0.0, 0.5
    for _ in range(55):
        price = (low + high) / 2
        if price == 0.5:
            break
        candidate = [rejected_at_price(w, c, price) for w, c in zip(weights, magnitudes)]
        if fsum(candidate) > budget:
            low = price
        else:
            high = price
    assert high < 0.5
    return [rejected_at_price(w, c, high) for w, c in zip(weights, magnitudes)]


def check_budget_allocation():
    generator = Random(1327)
    signal = fair_binomial(12)
    weights, overlaps = sector_data(signal, [0.25, 0.5, 0.25])
    usd_budget = fsum(abs(overlap) for overlap in overlaps)
    previous = 1.0
    for fraction in (0.0, 0.001, 0.13, 0.35, 0.8, 1.0):
        budget = fraction * usd_budget
        rejected = allocate_rejection(weights, overlaps, budget)
        error = fsum(sector_error(w, c, f) for w, c, f in zip(weights, overlaps, rejected))
        assert abs(fsum(rejected) - budget) < 3e-15
        assert error <= previous + 1e-15
        previous = error
        # A feasible transfer from one sector to another must not improve the optimum.
        for _ in range(100):
            first, second = generator.sample(range(len(weights)), 2)
            moved = 0.3 * min(rejected[first], max(0.0, abs(overlaps[second]) - rejected[second]))
            before = (
                sector_error(weights[first], overlaps[first], rejected[first])
                + sector_error(weights[second], overlaps[second], rejected[second])
            )
            after = (
                sector_error(weights[first], overlaps[first], rejected[first] - moved)
                + sector_error(weights[second], overlaps[second], rejected[second] + moved)
            )
            assert after + 2e-15 >= before
    assert previous == 0.0


def krawtchouk(order, charge, size):
    """Coefficient of x**order in (1+x)**(size-charge) * (1-x)**charge."""
    low = max(0, order - (size - charge))
    high = min(charge, order)
    return sum((-1)**k * comb(charge, k) * comb(size - charge, order - k) for k in range(low, high + 1))


def check_conditional_polynomials():
    generator = Random(2026)
    for signal_size in range(1, 13):
        signal = [Fraction(count, 2**signal_size) for count in binomial_counts(signal_size)]
        for span in range(1, 7):
            raw = [generator.randint(1, 17) for _ in range(span + 1)]
            reference = [Fraction(value, sum(raw)) for value in raw]
            total_size = signal_size + span
            base = [Fraction(count, 2**total_size) for count in binomial_counts(total_size)]
            weights, overlaps = sector_data(signal, reference)
            coefficients = [
                sum(q * krawtchouk(order, charge, span) for charge, q in enumerate(reference))
                / comb(span, order)
                for order in range(span + 1)
            ]
            for charge in range(total_size + 1):
                transformed_weight = sum(
                    a * Fraction(comb(span, order), comb(total_size, order))
                    * krawtchouk(order, charge, total_size)
                    for order, a in enumerate(coefficients)
                )
                transformed_overlap = sum(
                    a * Fraction(comb(span, span - order), comb(total_size, span - order))
                    * krawtchouk(span - order, charge, total_size)
                    for order, a in enumerate(coefficients)
                )
                assert weights[charge] == base[charge] * transformed_weight
                assert (-1)**charge * overlaps[charge] == base[charge] * transformed_overlap


def two_qubit_median(signal_size):
    """Use exact binomial counts to choose an optimizer at the USD endpoint."""
    total_size = signal_size + 2
    counts = binomial_counts(total_size)
    numerator_mass = sorted(
        (4 * charge * (total_size - charge), count) for charge, count in enumerate(counts)
    )
    accumulated = 0
    for numerator, count in numerator_mass:
        accumulated += count
        if 2 * accumulated >= 2**total_size:
            return Fraction(numerator, total_size * (total_size - 1))
    raise AssertionError("Binomial count mass should contain its median")


def two_qubit_reference(parameter):
    return [parameter / 4, 1 - parameter / 2, parameter / 4]


def symmetric_two_qubit_sector_data(base, parameter):
    total_size = len(base) - 1
    weights, overlaps = [], []
    for charge, weight in enumerate(base):
        x = 4 * charge * (total_size - charge) / (total_size * (total_size - 1))
        weights.append(weight * (parameter + (1 - parameter) * x))
        overlaps.append(weight * (parameter - x))
    return weights, overlaps


def two_qubit_endpoints(signal_size, parameter):
    weights, overlaps = symmetric_two_qubit_sector_data(fair_binomial(signal_size + 2), parameter)
    error = fsum(sector_error(w, c, 0.0) for w, c in zip(weights, overlaps))
    return error, fsum(map(abs, overlaps))


def two_qubit_optimal_error(signal_size, budget):
    """Numerically minimize the convex fixed-budget risk over symmetric profiles."""
    base = fair_binomial(signal_size + 2)

    def risk(parameter):
        weights, overlaps = symmetric_two_qubit_sector_data(base, parameter)
        rejected = allocate_rejection(weights, overlaps, budget)
        return fsum(sector_error(w, c, f) for w, c, f in zip(weights, overlaps, rejected))

    low, high = 0.0, 2.0
    for _ in range(60):
        left = low + (high - low) / 3
        right = high - (high - low) / 3
        if risk(left) < risk(right):
            high = right
        else:
            low = left
    return risk((low + high) / 2)


def standard_density(value):
    return exp(-value**2 / 2) / sqrt(2 * pi)


def quadratic_absolute_mean(shift, radius):
    """Integrate |(Z+shift)^2-radius^2| analytically over the Gaussian."""
    lower, upper = -shift - radius, -shift + radius
    probability = NormalDist().cdf(upper) - NormalDist().cdf(lower)
    first = standard_density(lower) - standard_density(upper)
    second = probability + lower * standard_density(lower) - upper * standard_density(upper)
    negative = (radius**2 - shift**2) * probability - 2 * shift * first - second
    return 1 + shift**2 - radius**2 + 2 * negative


def check_two_qubit_benchmarks():
    a = NormalDist().inv_cdf(0.75)
    entangled_constant = 4 * a * standard_density(a)
    product_constant = 4 * standard_density(1)
    assert isclose(quadratic_absolute_mean(0, a), entangled_constant, abs_tol=1e-15)
    assert isclose(quadratic_absolute_mean(0, 1), product_constant, abs_tol=1e-15)
    for center in (0, 0.01, 0.1, 0.4, 1, 2):
        for half_gap in (1, 1.01, 1.1, 1.4, 2, 3):
            assert quadratic_absolute_mean(center, half_gap) >= product_constant - 1e-14
    assert isclose(1 - entangled_constant / product_constant, 0.114203, abs_tol=1e-6)
    print("N      N^2 error(product)  N rejection(best)  N rejection(product)")
    for signal_size in (4, 10, 100, 300, 1000, 4096):
        median = two_qubit_median(signal_size)
        product_error, product_rejection = two_qubit_endpoints(signal_size, 1.0)
        _, optimized_rejection = two_qubit_endpoints(signal_size, float(median))
        assert optimized_rejection <= product_rejection + 1e-15
        if signal_size == 4096:
            assert abs(signal_size**2 * product_error - 0.5) < 5e-4
            assert abs(signal_size * optimized_rejection - entangled_constant) < 5e-4
            assert abs(signal_size * product_rejection - product_constant) < 5e-4
        print(
            f"{signal_size:4d}   {signal_size**2 * product_error:16.9f}"
            f"   {signal_size * optimized_rejection:17.9f}"
            f"   {signal_size * product_rejection:20.9f}"
        )
    print(f"Limit  {0.5:16.9f}   {entangled_constant:17.9f}   {product_constant:20.9f}")


def check_two_qubit_frontier():
    print("N      N^2 E*(Q=0)      N^2 E*(Q=0.25/N)  N^2 E*(Q=0.50/N)")
    for signal_size in (10, 25, 100):
        values = [signal_size**2 * two_qubit_optimal_error(signal_size, f / signal_size)
                  for f in (0.0, 0.25, 0.5)]
        assert values[0] > values[1] > values[2] > 0
        product_error, _ = two_qubit_endpoints(signal_size, 1.0)
        assert values[0] <= signal_size**2 * product_error + 1e-12
        _, zero_error_budget = two_qubit_endpoints(signal_size, float(two_qubit_median(signal_size)))
        assert two_qubit_optimal_error(signal_size, zero_error_budget) < 1e-14
        print(f"{signal_size:4d}   " + " ".join(f"{value:16.9f}" for value in values))


def successful_shifts(signal, reference):
    weights, overlaps = sector_data(signal, reference)
    ratio = [abs(c) / w if w else 0 for w, c in zip(weights, overlaps)]
    rejected = [
        p_k * max(ratio[k:k + len(reference)])
        for k, p_k in enumerate(signal)
    ]
    return [p_k - f_k for p_k, f_k in zip(signal, rejected)]


def remove_reference_factor(product, reference, expected_size):
    """Recover coefficients of an exact, finite convolution."""
    quotient = []
    for index in range(expected_size):
        known = sum(reference[j] * quotient[index - j] for j in range(1, min(index + 1, len(reference))))
        quotient.append((product[index] - known) / reference[0])
    assert convolve(quotient, reference) == product
    return quotient


def check_return_sector_grams():
    examples = ((2, [Fraction(1, 2), Fraction(1, 2)]), (5, [Fraction(1, 4), Fraction(3, 4)]))
    examples += tuple(
        (size, two_qubit_reference(two_qubit_median(size))) for size in (4, 7, 16, 100)
    )
    for signal_size, reference in examples:
        signal = [Fraction(count, 2**signal_size) for count in binomial_counts(signal_size)]
        weights, overlaps = sector_data(signal, reference)
        successful = successful_shifts(signal, reference)
        assert successful[0] == successful[-1] == 0
        assert all(mass >= 0 for mass in successful)
        for weight, overlap, mass in zip(weights, overlaps, convolve(successful, reference)):
            # Success Gram has equal diagonal mass and zero off-diagonal.
            # Residual Gram positive means these effects extend to an instrument.
            assert mass <= weight - abs(overlap)
        ratios = [abs(c) / w if w else 0 for w, c in zip(weights, overlaps)]
        oscillation = sum(
            p * (max(ratios[k:k + len(reference)]) - min(ratios[k:k + len(reference)]))
            for k, p in enumerate(signal)
        )
        assert 0 <= 1 - sum(successful) - sum(map(abs, overlaps)) <= oscillation

        # Mix a conclusive-label USD receiver with the identity on the token and
        # a random label. This gives a feasible exact return with wrong answers.
        mixture = Fraction(1, 7)
        u = [(1 - mixture) * success + mixture * p for success, p in zip(successful, signal)]
        v = [mixture * (-1)**k * p for k, p in enumerate(signal)]
        for weight, overlap, success, cross in zip(
            weights, overlaps, convolve(u, reference), convolve(v, reference)
        ):
            assert weight - success >= abs(overlap - cross)
        for mass, cross in zip(u, v):
            # Correct/wrong label Gram for this mixture has diagonals a,b
            # and off-diagonal cross/2. Check positivity in exact arithmetic.
            wrong = abs(cross) / 2
            assert wrong * (mass - wrong) >= cross**2 / 4

        # With mandatory labels, the residual Gram is zero. Its vanishing fixes
        # the success Gram by cancellation of the common reference polynomial.
        no_rejection_u = remove_reference_factor(weights, reference, len(signal))
        no_rejection_v = remove_reference_factor(overlaps, reference, len(signal))
        assert no_rejection_u == signal
        assert all(abs(cross) == mass for mass, cross in zip(no_rejection_u, no_rejection_v))


def check_two_signal_exact_return():
    signal = [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)]
    reference = [Fraction(1, 2), Fraction(1, 2)]
    weights, overlaps = sector_data(signal, reference)
    for rejected in (Fraction(index, 64) for index in range(33)):
        endpoint = max(Fraction(0), Fraction(1, 4) - rejected)
        middle = 1 - rejected - 2 * endpoint
        cross = rejected - Fraction(1, 2)
        u = [endpoint, middle, endpoint]
        v = [endpoint, cross, endpoint]
        assert all(abs(cross_mass) <= mass for mass, cross_mass in zip(u, v))
        for weight, overlap, mass, cross_mass in zip(
            weights, overlaps, convolve(u, reference), convolve(v, reference)
        ):
            assert weight - mass >= abs(overlap - cross_mass)
        error = endpoint + sector_error(float(middle), float(cross), 0.0)
        predicted = (1 - rejected - sqrt(middle**2 - cross**2)) / 2
        assert isclose(error, predicted, abs_tol=1e-15)
        # Compare with a grid of feasible endpoint masses, minimizing the
        # middle-shift error independently over its allowed overlap interval.
        for trial_endpoint in (Fraction(index, 128) for index in range(33)):
            trial_middle = 1 - rejected - 2 * trial_endpoint
            slack = Fraction(3, 4) - trial_endpoint - trial_middle
            center = -Fraction(1, 4) - trial_endpoint
            if slack < 0:
                continue
            lower = max(-trial_middle, center - slack)
            upper = min(trial_middle, center + slack)
            if lower > upper:
                continue
            trial_cross = max(lower, min(0, upper))
            trial_error = trial_endpoint + sector_error(float(trial_middle), float(trial_cross), 0.0)
            assert trial_error >= error - 1e-15
    print(f"N=2, M=1, exact return at Q=0.25: E={((0.75 - sqrt(0.5)) / 2):.9f}")


def main():
    check_sector_measurement()
    check_budget_allocation()
    check_conditional_polynomials()
    check_two_qubit_benchmarks()
    check_two_qubit_frontier()
    check_return_sector_grams()
    check_two_signal_exact_return()
    print("All finite checks passed.")


if __name__ == "__main__":
    main()
