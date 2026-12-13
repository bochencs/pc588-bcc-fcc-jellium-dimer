"""Find and bracket the last admissible correlation tick by rational comparisons."""

import json
from fractions import Fraction
from math import isqrt
from pathlib import Path


TICKS = 10**12
TERMS = 32


def atan_inverse(denominator):
    partial = sum(Fraction((-1)**index, (2 * index + 1) * denominator**(2 * index + 1))
                  for index in range(32))
    return partial, partial + Fraction(1, 65 * denominator**65)


def fcc_bounds():
    left, right = atan_inverse(5)
    small, large = atan_inverse(239)
    pi_lower, pi_upper = 16 * left - 4 * large, 16 * right - 4 * small
    scale = 10**45
    root = isqrt(2 * scale**2)
    return (3 * scale / (169 * pi_upper * (root + 1)),
            3 * scale / (169 * pi_lower * root))


def derivative(tick):
    point = Fraction(tick, TICKS)
    square = point**2
    moment = Fraction(1)
    power = point
    total = Fraction(0)
    for index in range(TERMS + 1):
        following = moment * Fraction(2 * index + 1, 2 * index + 13)
        factor = moment * following * power / 16
        if index == TERMS:
            tail = factor * (index + 1 - index * square) / (1 - square)**2
            return total, total + tail
        total += (index + 1) * factor
        moment = following
        power *= square


def main():
    lower, upper = fcc_bounds()
    good, bad = 0, 9 * TICKS // 10
    while bad - good > 1:
        middle = (good + bad) // 2
        if derivative(middle)[1] <= lower:
            good = middle
        else:
            bad = middle
    if not derivative(good)[1] < lower < upper < derivative(bad)[0]:
        raise ArithmeticError("The last feasible tick was not isolated")
    certificate = {"correlation_ticks": good, "kinetic_terms": TERMS, "ewald_shells": 12}
    output = Path(__file__).resolve().parent / "submission" / "certificate.json"
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(certificate, indent=2) + "\n", encoding="utf-8")
    print(f"Last certified tick: {good}; derivative upper minus Q_F <= {float(derivative(good)[1] - lower):.8g} (approx.)")
    print(f"Next tick: {bad}; derivative partial minus Q_F >= {float(derivative(bad)[0] - upper):.8g} (approx.)")


if __name__ == "__main__":
    main()
