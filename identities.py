"""Exact pointwise and coefficient checks, not a PDE discretization."""

import sympy as s

t, x, y, a, D = s.symbols("t x y a D", real=True)
T = s.Rational(3, 2)


def grad(w):
    return s.Matrix([w.diff(x), w.diff(y)])


def lap(w):
    return w.diff(x, 2) + w.diff(y, 2)


g = s.Function("g")(t, x - a * t, y)
phase = a * x - a * a * (1 + t / 2)
w = g * s.exp(phase)
r = s.simplify((w.diff(t) + lap(w) / 2) * s.exp(-phase))
assert s.simplify(r - (g.diff(t) + a * g.diff(x) + lap(g) / 2)) == 0
terminal = -((x - 2 * a) ** 2 + y * y)
assert s.expand(terminal - phase.subs(t, T) + (x - a * T) ** 2 + y * y) == 0
print("tilt and variance-1/2 terminal Gaussian: exact")
v = s.Function("v")(t, x, y)
f = (x * x + y * y) / (4 * (t + D))
h = s.exp(f) * v
lhs = (-h.diff(t) - lap(h) / 2) * s.exp(-f)
expect = (
    -v.diff(t)
    - lap(v) / 2
    - (x * v.diff(x) + y * v.diff(y) + v) / (2 * (t + D))
    + (x * x + y * y) * v / (8 * (t + D) ** 2)
)
assert s.simplify(lhs - expect) == 0
print("lens: drift plus half divergence; quadratic coefficient +1/8 on left")
u = s.Function("u")(x, y)
q = s.Function("q")(x, y)
d = grad(u).dot(grad(u)) + grad(q).dot(grad(q))
b = grad(s.sqrt(u * u + q * q))
flux = u * grad(q) - q * grad(u)
assert s.simplify((u * u + q * q) * (d - b.dot(b)) - flux.dot(flux)) == 0
print("two-field gradient deficit: exact")
pi = s.pi
norm = s.integrate(2 * pi * x * (2 / pi) * (1 - x * x), (x, 0, 1))
m = s.integrate(2 * pi * x**3 * (2 / pi) * (1 - x * x), (x, 0, 1))
j = s.integrate(2 * pi * x * ((2 / pi) * (1 - x * x)) ** 2, (x, 0, 1))
assert (norm, m, j) == (1, s.Rational(1, 3), 4 / (3 * pi))
assert s.simplify((1 - 8 * m / 8) ** 2 * 8 / (2 * j) - 4 * pi / 3) == 0
B, K = s.symbols("B K", positive=True)
R = s.sqrt(B + K * t * (1 - t / 2))
G = K**2 / 8 + K * B / 4
assert s.simplify(R.diff(t, 2) * R**3 + 2 * G) == 0
print("lower tail: norm, moment, squared norm", norm, m, j, "; Riccati scale exact")
