"""Check the example and the sorting claim using independent variance propagation."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import exp, isclose, log, sqrt
from random import Random

from solve import EXAMPLE, solve, work_terms, evaluate


def direct_work(menu, holds, *, exact=False, mobility=1.0, theta=1.0):
    """holds are (setting index, duration) pairs, or integer slot counts in exact mode."""
    previous = menu[0]
    unit = Q(1) if exact else theta
    variances = [unit / k for k in previous]
    work = 0
    for index, duration in [*holds, (len(menu) - 1, 0)]:
        current = menu[index]
        work += sum((b - a) * v for a, b, v in zip(previous, current, variances)) / 2
        for axis, k in enumerate(current):
            factor = rational_decay(k, duration) if exact else exp(-2 * mobility * k * duration)
            equilibrium = unit / k
            variances[axis] = equilibrium + (variances[axis] - equilibrium) * factor
        previous = current
    return work


@lru_cache(maxsize=None)
def rational_decay(stiffness, slots):
    # One time slot has width log(9/8)/2, making the exact factor (8/9)^k.
    return Q(8, 9) ** (stiffness * slots)


def exact_grid():
    # Exact prefix states are shared, but each complete sequence is scored separately.
    slot_count = 8
    seen = 0
    strictly_improved = 0
    best = None
    best_sequence = None

    @lru_cache(maxsize=None)
    def sorted_value(n1, n2):
        # Holding either endpoint in its sorted position costs no work.
        return direct_work(EXAMPLE, [(1, n1), (2, n2)], exact=True)

    def visit(sequence, previous, variances, work):
        nonlocal seen, strictly_improved, best, best_sequence
        if len(sequence) == slot_count:
            total = work + sum((b - a) * v for a, b, v in zip(previous, EXAMPLE[-1], variances)) / 2
            reordered = sorted_value(sequence.count(1), sequence.count(2))
            assert total >= reordered, sequence
            seen += 1
            strictly_improved += total > reordered
            if best is None or total < best:
                best, best_sequence = total, sequence
            return
        for index, current in enumerate(EXAMPLE):
            at_jump = work + sum((b - a) * v for a, b, v in zip(previous, current, variances)) / 2
            after = []
            for k, v in zip(current, variances):
                target = Q(1, k)
                after.append(target + (v - target) * rational_decay(k, 1))
            visit(sequence + (index,), current, after, at_jump)

    visit((), EXAMPLE[0], [Q(1, k) for k in EXAMPLE[0]], Q(0))
    assert seen == 4 ** slot_count
    ordered_grid = min(sorted_value(i, slot_count - i) for i in range(slot_count + 1))
    assert ordered_grid == best
    continuous, value, gap = solve(EXAMPLE, slot_count * log(9 / 8) / 2)
    assert value <= float(best) + 1e-12
    print(f"Exhaustive rational check: {seen} sequences; violations=0; strict improvements={strictly_improved}")
    print(f"Best grid sequence={best_sequence}; grid work={float(best):.12f}; exact fraction={best}")
    print(f"Same deadline with free switch times: holds={continuous}; work={value:.12f}; tangent_gap={gap:.2e}")


def analytic_example():
    q = (sqrt(14) - 2) / 5
    half_duration = -log(q) / 4
    predicted = 3 / 4 + 5 / 8 * (q + q*q) + 17 / 16 * q**3
    direct = direct_work(EXAMPLE, [])
    holds, result, _ = solve(EXAMPLE, 2 * half_duration)
    assert abs(5*q*q + 4*q - 2) < 1e-14
    assert all(abs(t - half_duration) < 1e-12 for t in holds)
    assert isclose(result, predicted, abs_tol=1e-13, rel_tol=0)
    assert isclose(direct_work(EXAMPLE, [(1, holds[0]), (2, holds[1])]), predicted, abs_tol=1e-13)
    assert direct == 49 / 16
    threshold = -log((sqrt(1537) - 1) / 64) / 4
    for time in [0.01, 0.1, threshold * 0.99, threshold * 1.01, 0.5, 1.0]:
        times, _, _ = solve(EXAMPLE, time)
        assert (times[0] > 1e-10) == (time > threshold)
    print(f"Closed-form case: duration={2*half_duration:.12f}; each hold={half_duration:.12f}")
    print(f"Direct work={direct:.12f}; optimal={predicted:.12f}; reduction={100*(1-predicted/direct):.8f}%")
    print(f"Second hold becomes a two-hold protocol above duration={threshold:.12f}")


def unequal_holds():
    rng = Random(676)
    count = 1200
    max_difference = 0.0
    for _ in range(count):
        levels = rng.randint(3, 7)
        n_axes = rng.randint(2, 5)
        axes = []
        for _axis in range(n_axes):
            a = sorted(rng.uniform(0.4, 10) for _ in range(levels))
            if rng.randrange(2):
                a.reverse()
            axes.append(a)
        menu = list(zip(*axes))
        word = [(rng.randrange(levels), rng.uniform(0, 0.6)) for _ in range(rng.randint(2, 20))]
        totals = [sum(t for j, t in word if j == i) for i in range(levels)]
        mu, theta = rng.uniform(0.3, 2), rng.uniform(0.4, 3)
        arbitrary = direct_work(menu, word, mobility=mu, theta=theta)
        ordered = direct_work(menu, list(enumerate(totals)), mobility=mu, theta=theta)
        assert ordered <= arbitrary + 1e-12
        base, terms = work_terms(menu, mu, theta)
        formula, _ = evaluate(base, terms, totals[1:-1])
        max_difference = max(max_difference, abs(formula - ordered))
    assert max_difference < 1e-12
    print(f"Seeded variable-duration/multiaxis checks={count}; violations=0; largest formula discrepancy={max_difference:.3e}")


if __name__ == "__main__":
    analytic_example()
    exact_grid()
    unequal_holds()

