"""Exact certificate for the four-setting tilted trap. Standard library only."""
from fractions import Fraction as F
from math import comb


# Work in the principal-axis basis shared by intermediate settings A and B.
# Each symmetric matrix is (xx, xy/sqrt(3), yy), so the trace product
# has cross term 6 * left[1] * right[1]. Thermal energy and mobility are 1.
START = (F(25, 4), F(7, 4), F(11, 4))
A = (F(2), F(0), F(4))
B = (F(4), F(0), F(2))
END = (F(11, 4), F(-7, 4), F(25, 4))
EQUILIBRIUM = (F(11, 32), F(-7, 32), F(25, 32))


def trace_product(left, right):
    return left[0]*right[0] + 6*left[1]*right[1] + left[2]*right[2]


def jump_work(before, after, cov):
    delta = tuple(b-a for a, b in zip(before, after))
    return trace_product(delta, cov) / 2


def work(sequence):
    """Each hold uses z=exp(-t). z=0 also evaluates the infinite-hold limit."""
    cov = EQUILIBRIUM
    previous = START
    total = F(0)
    for current, z in sequence:
        total += jump_work(previous, current, cov)
        kx, _, ky = current
        ex, ey = z**int(kx), z**int(ky)
        cov = (1/kx + (cov[0]-1/kx)*ex**2, cov[1]*ex*ey,
               1/ky + (cov[2]-1/ky)*ey**2)
        previous = current
    return total + jump_work(previous, END, cov)


# Each integer is the coefficient of x^a y^b in 256 times forward work.
# x=exp(-2u), y=exp(-2v), where u and v are times at A and B.
POWER = [(0, 0, 528), (2, 0, -40), (4, 0, -136), (0, 4, -40),
         (0, 2, -136), (2, 4, 25), (4, 2, 289), (3, 3, 294)]


def forward_formula(x, y):
    return sum(F(w, 256)*x**a*y**b for a, b, w in POWER)


def bernstein_coefficient(i, j):
    return sum(F(w, 256)*F(comb(i, a), comb(4, a))*F(comb(j, b), comb(4, b))
               for a, b, w in POWER if a <= i and b <= j)


if __name__ == "__main__":
    # Both representations have degree at most four in each of x and y.
    # Agreement at five distinct points in each variable identifies the polynomial.
    samples = [F(i, 4) for i in range(5)]
    for z_a in samples:
        for z_b in samples:
            assert work([(A, z_a), (B, z_b)]) == forward_formula(z_a**2, z_b**2)

    grid = [[bernstein_coefficient(i, j) for j in range(5)] for i in range(5)]
    lower = min(min(row) for row in grid)
    reverse = work([(B, F(1, 2)), (A, F(1, 2))])
    forward = work([(A, F(1, 2)), (B, F(1, 2))])
    assert lower == F(699, 512) and reverse == F(9833, 8192) and lower > reverse
    assert jump_work(START, END, EQUILIBRIUM) == F(49, 16)
    print("Direct jump =", F(49, 16))
    print("Forward order with equal holds =", forward, "=", float(forward))
    print("Reverse order with equal holds =", reverse, "=", float(reverse))
    print("Uniform lower bound for every forward schedule =", lower, "=", float(lower))
    print("Guaranteed gap =", lower-reverse)
    print("25 exact interpolation checks passed; 25 rational Bernstein coefficients:")
    for row in grid:
        print("  " + " ".join(map(str, row)))

