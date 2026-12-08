"""Capítulo 30. Figuras conceptuales 30.1 y 30.2: formas de una
superficie de segundo orden y geometría de los diseños central compuesto
y de Box-Behnken."""
import itertools
import numpy as np
import matplotlib.pyplot as plt

# Figura 30.1. Cuatro formas de la superficie de segundo orden
g1, g2 = np.meshgrid(np.linspace(-2, 2, 200), np.linspace(-2, 2, 200))
casos = [("(a) Máximo", -g1 ** 2 - 0.8 * g2 ** 2),
         ("(b) Mínimo", g1 ** 2 + 0.8 * g2 ** 2),
         ("(c) Punto de silla", g1 ** 2 - g2 ** 2),
         ("(d) Cresta", -(g1 - g2) ** 2 + 0.05 * (g1 + g2))]
fig, ax = plt.subplots(1, 4, figsize=(7, 2.0))
for a, (tit, z) in zip(ax, casos):
    a.contour(g1, g2, z, levels=10, colors="black", linewidths=0.5)
    a.set_title(tit, fontsize=7)
    a.set_xticks([])
    a.set_yticks([])
    a.set_aspect("equal")
    a.set_xlabel("x1", fontsize=6.5)
ax[0].set_ylabel("x2", fontsize=6.5)
fig.tight_layout()
fig.savefig("fig30_01_formas.png", dpi=300)

# Figura 30.2. Diseño central compuesto (k = 2 y k = 3) y Box-Behnken
al2, al3 = np.sqrt(2), 8 ** 0.25
fig = plt.figure(figsize=(7, 2.6))
a = fig.add_subplot(1, 3, 1)
a.plot([-1, 1, 1, -1, -1], [-1, -1, 1, 1, -1], color="0.6", lw=0.6)
a.plot([-1, 1, -1, 1], [-1, -1, 1, 1], "o", color="black", ms=5)
a.plot([-al2, al2, 0, 0], [0, 0, -al2, al2], "s", color="black", ms=5,
       mfc="white")
a.plot(0, 0, "*", color="black", ms=9)
a.add_patch(plt.Circle((0, 0), al2, fill=False, ls=":", color="0.5"))
a.set_aspect("equal")
a.set_xlim(-1.7, 1.7)
a.set_ylim(-1.7, 1.7)
a.set_title("(a) Central compuesto, k = 2", fontsize=7)
a.tick_params(labelsize=6)
for k, (tit, pts) in enumerate([
        ("(b) Central compuesto, k = 3",
         [(p, "o") for p in itertools.product([-1, 1], repeat=3)]
         + [(tuple(s * al3 * (np.arange(3) == i)), "s")
            for i in range(3) for s in (-1, 1)]),
        ("(c) Box-Behnken, k = 3",
         [(p, "o") for i, j in itertools.combinations(range(3), 2)
          for p in [tuple(v if n == i else w if n == j else 0
                          for n in range(3))
                    for v in (-1, 1) for w in (-1, 1)]])]):
    b = fig.add_subplot(1, 3, k + 2, projection="3d")
    cubo = list(itertools.product([-1, 1], repeat=3))
    for p in cubo:
        for q in cubo:
            if sum(abs(np.subtract(p, q))) == 2:
                b.plot(*zip(p, q), color="0.5", lw=0.6)
    for p, mk in pts:
        b.scatter(*p, marker=mk, s=16, color="black" if mk == "o"
                  else "white", edgecolor="black")
    b.scatter(0, 0, 0, marker="*", s=40, color="black")
    b.set_axis_off()
    b.set_title(tit, fontsize=7)
fig.tight_layout()
fig.savefig("fig30_02_disenos.png", dpi=300)
