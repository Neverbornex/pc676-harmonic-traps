"""Finite shared stiffness settings. No third-party dependencies.

Import solve(settings, duration, mobility, thermal_energy) or run this file
for the four-setting example. Rows are settings, columns are fixed axes.
Returned energies and the tangent gap are floating-point approximations.
"""
from math import exp, fsum, isfinite, log, sqrt


def work_terms(settings, mobility=1.0, thermal_energy=1.0):
    if len(settings) < 2 or not settings[0]:
        raise ValueError("Give at least two settings and one axis.")
    if any(len(row) != len(settings[0]) for row in settings):
        raise ValueError("All settings must have the same number of axes.")
    constants = [mobility, thermal_energy, *(x for row in settings for x in row)]
    if any(not isfinite(x) or x <= 0 for x in constants):
        raise ValueError("Stiffnesses, mobility and thermal energy must be finite and positive.")
    scale = thermal_energy / 2
    base = 0.0
    terms = []
    for levels in zip(*settings):
        steps = [b - a for a, b in zip(levels, levels[1:])]
        if min(steps) < 0 < max(steps):
            raise ValueError("The stiffness of each axis must be monotone in menu order.")
        base += scale * fsum(step / k for step, k in zip(steps, levels))
        for j in range(1, len(levels) - 1):
            inverse_step = 1 / levels[j - 1] - 1 / levels[j]
            rates = []
            for i in range(j, len(levels) - 1):
                rates.append(2 * mobility * levels[i])
                coefficient = scale * steps[i] * inverse_step
                if coefficient > 0:
                    terms.append((j - 1, tuple(rates), coefficient))
    return base, terms


def evaluate(base, terms, times):
    value = base
    gradient = [0.0] * len(times)
    for start, rates, coefficient in terms:
        lag = coefficient * exp(-fsum(rate * times[start + i] for i, rate in enumerate(rates)))
        value += lag
        for i, rate in enumerate(rates, start):
            gradient[i] -= lag * rate
    return value, gradient


def solve(settings, duration, mobility=1.0, thermal_energy=1.0, tolerance=1e-11):
    """Minimize on the dwell-time simplex by pairwise descent and bisection."""
    if not isfinite(duration) or duration < 0 or not isfinite(tolerance) or tolerance <= 0:
        raise ValueError("Give a nonnegative finite duration and a positive finite tolerance.")
    base, terms = work_terms(settings, mobility, thermal_energy)
    count = len(settings) - 2
    if not count:
        return [], base, 0.0
    times = [duration / count] * count
    for _ in range(20000):
        value, gradient = evaluate(base, terms, times)
        receiver = min(range(count), key=gradient.__getitem__)
        gap = max(0.0, fsum(t * (g - gradient[receiver]) for t, g in zip(times, gradient)))
        if gap <= tolerance:
            return times, value, gap
        donor = max((i for i, t in enumerate(times) if t > 0), key=gradient.__getitem__)

        def slope(amount):
            point = times.copy()
            point[donor] -= amount
            point[receiver] += amount
            _, grad = evaluate(base, terms, point)
            return grad[receiver] - grad[donor]

        capacity = times[donor]
        if slope(capacity) <= 0:
            moved = capacity
        else:
            low, high = 0.0, capacity
            for _ in range(55):
                mid = (low + high) / 2
                if slope(mid) < 0:
                    low = mid
                else:
                    high = mid
            moved = (low + high) / 2
        times[donor] -= moved
        times[receiver] += moved
    raise ArithmeticError("The requested tangent-gap tolerance was not reached.")


EXAMPLE = [(1, 8), (2, 4), (4, 2), (8, 1)]


if __name__ == "__main__":
    q = (sqrt(14) - 2) / 5
    for deadline in (0.1, -log(q) / 2, 1.0):
        holds, energy, gap = solve(EXAMPLE, deadline)
        print(f"duration={deadline:.10f}  holds={holds}  work={energy:.10f}  tangent_gap={gap:.2e}")

