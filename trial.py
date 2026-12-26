"""Exact Gaussian-polynomial trial bounds. See the note for the analytical input."""

import json
from fractions import Fraction as F
from pathlib import Path
from math import factorial
import sys


def mul(a, b):
    r = [F(0)] * (len(a) + len(b) - 1)
    for j, x in enumerate(a):
        for k, y in enumerate(b):
            r[j + k] += x * y
    return r


def integral(a, rate=1):
    return sum(x * F(factorial(j), rate ** (j + 1)) for j, x in enumerate(a))


def test(doc):
    p = list(map(F, doc["polynomial"]))
    if not 1 <= len(p) <= 25 or not any(p):
        raise ValueError("polynomial")
    q = [(j + 1) * v - u / 2 for j, (u, v) in enumerate(zip(p, p[1:] + [F(0)]))]
    pp = mul(p, p)
    norm = integral(pp)
    moment = integral([0] + pp) / norm
    kinetic = 4 * integral([0] + mul(q, q)) / norm
    fourth = integral(mul(pp, pp), 2) / norm**2
    trial = moment * (kinetic - F(27, 32) * fourth)
    lo, hi = map(F, (doc["lower"], doc["upper"]))
    if not (
        F(1, 2) < lo < hi and (2 * lo - 1) ** 2 < F(1, 2) <= trial < (2 * hi - 1) ** 2
    ):
        raise ValueError("bounds not certified")
    return norm, kinetic, moment, fourth, trial


if __name__ == "__main__":
    d = json.loads(Path(sys.argv[1]).read_text())
    n, k, m, q, t = test(d)
    print("norm", n, "kinetic", k, "moment", m, "quartic", q)
    print("certified", d["lower"], "< beta <", d["upper"])
    print("trial upper (display)", 0.5 + 0.5 * float(t) ** 0.5)
