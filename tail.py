"""Compare the two length regimes with direct high precision integrals."""

import mpmath as m

m.mp.dps = 63
for delta in [m.mpf(1) / 8, m.mpf(1), m.mpf(4)]:
    J = m.quad(lambda x: 1 / (delta / 2 + x - x * x / 2), [0, 1])
    rate = (1 + delta) / 8
    assert abs(J - 2 * m.atanh(1 / m.sqrt(1 + delta)) / m.sqrt(1 + delta)) < m.mpf(
        "1e-56"
    )
    coeff = m.pi / (6 * rate * J**2)
    # Dual coefficient: [(1-M)D]^2 / (2 ||P||² I), D=1
    m2 = m.quad(lambda r: 4 * r**3 * (1 - r * r), [0, 1])
    norm = m.quad(lambda r: 8 * r * (1 - r * r) ** 2 / m.pi, [0, 1])
    test = (1 - m2) ** 2 / (2 * norm * rate * J**2)
    assert abs(test - coeff) < m.mpf("1e-56")
    print("Gaussian variance", delta, "coefficient", m.nstr(coeff, 22))
for K in [10, 100, 1000, 10000]:
    val = m.quad(lambda s: 1 / (1 + K * s * (1 - s / 2)), [0, 1 / m.mpf(K), 1])
    print("compact disk", K, "K I - log K", m.nstr(K * val - m.log(K), 9))
