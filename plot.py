"""Analytic scales only, not a numerical solution of the PDE."""

import numpy as np
from matplotlib import pyplot as plt

navy, pine, rust = "#15324e", "#096950", "#b54423"
fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 3.7), layout="constrained")
H = 144
s = 1 / H
v = np.sqrt(H)
t = np.linspace(2 * s, 1, 501)
for sign in (-1, 1):
    c = sign * v * t
    a.fill_between(t, c - np.sqrt(t), c + np.sqrt(t), color="#bde6da")
    a.plot(t, c, color=pine, lw=2.2)
    a.plot([1, 1], [c[-1], sign * 2 * v], ls=":", color=navy)
    a.scatter([1], [sign * 2 * v], s=40, c=navy)
a.scatter([s / 2], [0], color=rust, zorder=3)
a.annotate(
    "shared peak",
    (s / 2, 0),
    xytext=(0.06, 10),
    color=rust,
    arrowprops=dict(arrowstyle="->", color=rust),
)
a.set(
    xlim=(-0.05, 1.07),
    xlabel="time",
    ylabel="axial coordinate",
    yticks=[-24, -12, 0, 12, 24],
    yticklabels=[r"$-2a$", r"$-a$", "0", r"$a$", r"$2a$"],
)
a.text(0.62, 21, "windows", color=navy)
a.text(0.17, -18, "outgoing centers", color=pine)
x = np.linspace(0.75, 1, 601)
for k in [0.85355, 0.87784]:
    b.plot(x, np.minimum(0, k - x), color=pine, lw=1.9)
b.fill_between(
    x, np.minimum(0, 0.85355 - x), np.minimum(0, 0.87784 - x), color="#cde9d9"
)
b.axvspan(0.85355, 0.87784, color=rust, alpha=0.09)
b.set(
    xlabel=r"$b_1$ in $a^2 = H-b_1\log H$",
    ylabel=r"limit of $(A_2-2A_1)/\log H$",
    xlim=(0.75, 1),
)
b.text(0.76, -0.04, "two peaks", color=navy)
b.text(0.79, -0.112, "one shared peak", color=pine)
for ax, title in [
    (a, "A   Trial geometry, a = 12"),
    (b, "B   Logarithmic crossover bounds"),
]:
    ax.set_title(title, loc="left", fontweight="bold", color=navy, fontsize=12, pad=12)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=0.13)
fig.savefig("windows.png", dpi=180)
