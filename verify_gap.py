"""Independently enclose the optimized dimer gap, not just the common-trial bound."""

from collections import Counter
from fractions import Fraction
from itertools import product

from mpmath import iv, mp


SHELLS = 12
TERMS = 256


def require(condition, reason):
    if not condition:
        raise ArithmeticError(reason)


def enclosure(label, value, digits):
    scale = 10**digits
    first = int((value * scale).a)
    last = int((value * scale).b) + 1
    require(iv.mpf(first) / scale < value and value < iv.mpf(last) / scale, "Unsafe decimal conversion")
    require(last == first + 1, "Enclosure too wide")
    print(f"0.{first:0{digits}d} < {label} < 0.{last:0{digits}d}")


def combined_kernel(radius_squared):
    argument = iv.pi * radius_squared
    if argument.b > 120:
        return iv.mpf([(-iv.exp(-argument) / argument).a, 0])
    term = iv.mpf(1)
    partial = iv.mpf(0)
    for index in range(512):
        partial += term
        term *= -argument * (2 * index + 1) / ((index + 2) * (2 * index + 3))
    return 1 / iv.sqrt(radius_squared) - 1 / argument - partial - iv.mpf([0, term.b])


def lattice_sum(bcc):
    counts = Counter()
    for first, second, third in product(range(-SHELLS, SHELLS + 1), repeat=3):
        if bcc:
            allowed = first % 2 == second % 2 == third % 2
        else:
            allowed = (first + second + third) % 2 == 0
        norm = first**2 + second**2 + third**2
        if allowed and norm:
            counts[norm] += 1
    spacing = iv.exp(-iv.log(2) * (4 if bcc else 2) / 3)
    return sum(count * combined_kernel(norm * spacing) for norm, count in counts.items())


def madelung():
    start = SHELLS + 1
    rate = iv.mpf(3) / 4
    tail = (iv.mpf(104) / 3 * iv.exp(-rate * start**2) / (1 - iv.exp(-rate * (2 * start + 1))))
    difference = lattice_sum(False) - lattice_sum(True) + iv.mpf([-tail.b, tail.b])
    return iv.exp(iv.log(3 / (4 * iv.pi)) / 3) * difference / 2


def coefficients():
    moment = Fraction(1)
    for index in range(TERMS + 1):
        following = moment * Fraction(2 * index + 1, 2 * index + 13)
        yield moment * following / 32
        moment = following


def locate(attraction, factors):
    approximate = [mp.mpf(value.numerator) / value.denominator for value in factors[:80]]

    def residual(point):
        return mp.polyval([(2 * index + 2) * value for index, value in enumerate(approximate)][::-1],
                          point**2) * point - attraction

    estimate = mp.findroot(residual, (mp.mpf("0.8"), mp.mpf("0.9")))
    scale = 10**23
    return iv.mpf(int(estimate * scale)) / scale


def optimized(label, attraction, estimate, factors):
    point = locate(estimate, factors)
    require(0 < point and point < iv.mpf("0.9"), "Not an admissible dimer")
    square = point**2
    kinetic = derivative = iv.mpf(0)
    for index in reversed(range(TERMS)):
        value = factors[index]
        factor = iv.mpf(value.numerator) / value.denominator
        kinetic = square * (factor + kinetic)
        derivative = square * derivative + (2 * index + 2) * factor
    omitted = iv.mpf(factors[-1].numerator) / factors[-1].denominator
    tail = omitted * square**(TERMS + 1) / (1 - square)
    slope_tail = 2 * tail / point * (TERMS + 1 + square / (1 - square))
    trial = kinetic + iv.mpf([0, tail.b]) - attraction * point
    slope = derivative * point + iv.mpf([0, slope_tail.b]) - attraction
    radius = 208 * abs(slope).b
    bracket = point + iv.mpf([-radius.b, radius.b])
    require(0 < bracket and bracket < iv.mpf("0.9"), "Stationary point not isolated in the interior")
    enclosure(f"lambda_{label}", bracket, 21)
    return trial - iv.mpf([0, (104 * slope**2).b])


def main():
    iv.dps = 115
    mp.dps = 55
    factors = list(coefficients())
    classical = madelung()
    enclosure("M_F - M_B", classical, 44)
    fcc = optimized("F", 3 / (169 * iv.pi * iv.sqrt(2)), 3 / (169 * mp.pi * mp.sqrt(2)), factors)
    bcc = optimized("B", 4 / (169 * iv.pi * iv.sqrt(3)), 4 / (169 * mp.pi * mp.sqrt(3)), factors)
    require(fcc > bcc, "Cannot identify the minimizing density endpoint")
    gap = classical + (fcc - bcc) / iv.sqrt(150)
    require(gap > iv.mpf("0.000080161930226867") and gap < iv.mpf("0.000080161930226870"),
            "Gap outside the expected interval")
    enclosure("minimum scaled gap", gap, 44)


if __name__ == "__main__":
    main()
