"""Radial trial cross-check, without polynomial expansion or factorials."""

import mpmath as mp
from trial import test
from pathlib import Path
import json

mp.mp.dps = 67
d = json.loads(Path("example.json").read_text())
n, k, m, q, z = test(d)


def g(r):
    return mp.exp(-r * r / 2) * (1 + mp.mpf("0.03") * (1 - 2 * r * r + r**4 / 2))


def radial(f):
    return 2 * mp.quad(lambda r: r * f(r), [0, 1, 3, 8, mp.inf])


u = radial(lambda r: g(r) ** 2)
values = [
    u,
    radial(lambda r: mp.diff(g, r) ** 2) / u,
    radial(lambda r: r * r * g(r) ** 2) / u,
    radial(lambda r: g(r) ** 4) / u**2,
]
errs = []
for val, rat in zip(values, [n, k, m, q]):
    errs.append(abs(val - rat.numerator / mp.mpf(rat.denominator)))
print("maximum difference", mp.nstr(max(errs), 5))
assert max(errs) < mp.mpf("1e-58")
print(
    "independent trial upper",
    mp.nstr(
        (1 + mp.sqrt((values[1] - mp.mpf(27) / 32 * values[3]) * values[2])) / 2, 22
    ),
)
