"""Exact rational certificates for the angular obstruction, not the full flow."""

from fractions import Fraction as Q
from decimal import Decimal, localcontext


def need(ok, label):
    if not ok:
        raise ValueError(label)


def phi(alpha, t):
    need(
        isinstance(alpha, Q) and isinstance(t, Q) and 0 <= alpha <= 1 and 0 <= t <= 1,
        "domain",
    )
    c = (1 + alpha) / 2
    d = c * (2 - c)
    v = max(1 - c, t)
    z = (1 - v * v) / d
    A = 2 * (1 - v**3) / (3 * d) - t * z
    B = 2 * c / 3 - t + t**3 / (3 * c**2) if t < c else 0
    return A + B - (1 - t)


def bracket(alpha):
    lo, hi = Q(0), Q(3, 8)
    for i in range(80):
        mid = (lo + hi) / 2
        if phi(alpha, mid) > 0:
            lo = mid
        elif phi(alpha, mid) < 0:
            hi = mid
        else:
            return mid - Q(1, 2**82), mid + Q(1, 2**82)
    return lo, hi


def verify(alpha, lo, hi):
    need(all(isinstance(z, Q) for z in (alpha, lo, hi)), "rational inputs")
    need(0 <= alpha <= 1 and 0 < lo < hi < 1, "interior")
    need(hi - lo < Q(1, 10**22), "width")
    need(phi(alpha, lo) > 0 and phi(alpha, hi) < 0, "signs")


def decimal(x):
    with localcontext() as ctx:
        ctx.prec = 21
        return Decimal(x.numerator) / x.denominator


if __name__ == "__main__":
    margin = Q(2, 3) * (Q(4, 9) - Q(27, 64))
    need(margin == Q(13, 864), "derivative bound")
    print("d Phi / dc on [0,3/8] at least", margin)
    print("alpha : midpoint of rational bracket (rounded); strict signs; width < 1e-22")
    for alpha in map(
        Q, ["0", "0.1", "0.25", "0.5", "0.7", "0.9", "0.98", "0.999", "1"]
    ):
        lo, hi = bracket(alpha)
        verify(alpha, lo, hi)
        print(alpha, ":", decimal((lo + hi) / 2))
        if alpha == 1:
            need((2 * lo + 1) ** 2 < 3 < (2 * hi + 1) ** 2, "elastic split")
    print("alpha=0,1 are split-law endpoints only")
