"""Independent split-law bounds using the outgoing relative direction."""

from math import isqrt
from fractions import Fraction as Q
from verify import bracket, verify, need


def enclose(alpha, t, n=32768):
    # Conditional on a head-on energy fraction y=(1-cos gamma)/2, uniform.
    # Integrate by lower/upper rectangles. Each speed is monotone separately.
    c = (1 + alpha) / 2
    d = c * (2 - c)
    unit = 10**12

    def positive(v):
        return max(0, v - (t.numerator * unit // t.denominator))

    need(unit % t.denominator == 0, "grid")

    def speed(i, z, descending):
        D = n * z.denominator
        p = i * z.numerator
        return isqrt((D - p if descending else p) * unit**2 // D)

    left = sum(
        positive(speed(i, d, True)) + positive(speed(i, c * c, False)) for i in range(n)
    )
    corrA = positive(speed(n, d, True)) - positive(speed(0, d, True))
    corrB = positive(speed(n, c * c, False)) - positive(speed(0, c * c, False))
    return Q(left + corrA, n * unit) + t - 1, Q(left + corrB + 2 * n, n * unit) + t - 1


def reject(label, *args):
    try:
        verify(*args)
    except ValueError as err:
        if str(err) == label:
            print("rejected", label)
            return
        raise
    raise ArithmeticError("false acceptance")


for a, ref in [(Q(0), 11304), (Q(1, 2), 20511), (Q(9, 10), 32501), (Q(1), 36603)]:
    low = Q(ref - 10, 100000)
    high = Q(ref + 10, 100000)
    below = enclose(a, low)
    above = enclose(a, high)
    need(below[0] > 0 > above[1], "independent split sign")
    print("alpha", a, "positive at", float(low), "negative at", float(high))

a = Q(1, 2)
lo, hi = bracket(a)
reject("interior", a, Q(1) - Q(1, 10**26), Q(1))
reject("width", a, Q(1, 10), Q(3, 10))
reject("signs", Q(9, 10), lo, hi)
reject("signs", a, lo + Q(1, 10**6), hi + Q(1, 10**6))
reject("rational inputs", float(a), lo, hi)
