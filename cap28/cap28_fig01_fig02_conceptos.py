"""Capítulo 28. Figuras conceptuales 28.1 y 28.2: un factor a la vez
frente a un factorial sobre una respuesta con interacción, y la
geometría de los diseños 2^2 y 2^3 con la notación de Yates."""
import numpy as np
import matplotlib.pyplot as plt

# Figura 28.1. Un factor a la vez (OFAT) frente a factorial
x1, x2 = np.meshgrid(np.linspace(-1.3, 1.3, 200),
                     np.linspace(-1.3, 1.3, 200))
y = 84 + 3 * x1 + 1.5 * x2 + 2.2 * x1 * x2 - 1.2 * x1 ** 2
fig, ax = plt.subplots(1, 2, figsize=(7, 3.0), sharey=True)
for a in ax:
    cs = a.contour(x1, x2, y, levels=np.arange(76, 92, 2), colors="0.55",
                   linewidths=0.6)
    a.clabel(cs, fontsize=5.5, fmt="%d")
    a.set_xlabel("temperatura (codificada)", fontsize=7)
    a.set_aspect("equal")
    a.tick_params(labelsize=6.5)
ax[0].set_ylabel("tiempo (codificado)", fontsize=7)
# OFAT: se fija el tiempo en −1 y se mueve la temperatura; luego al revés
f = (lambda a, b: 84 + 3 * a + 1.5 * b + 2.2 * a * b - 1.2 * a ** 2)
mejor_t = max([-1, 0, 1], key=lambda a: f(a, -1))
ax[0].plot([-1, 0, 1], [-1, -1, -1], "o-", color="black", ms=4)
ax[0].plot([mejor_t] * 3, [-1, 0, 1], "s--", color="black", ms=4,
           mfc="white")
ax[0].plot(1, 1, "*", color="black", ms=9)
ax[0].text(0.9, 0.72, "mejor zona,\nno visitada", fontsize=6, ha="right",
           bbox=dict(fc="white", ec="none", pad=0.5))
ax[0].set_title("(a) Un factor a la vez: 5 corridas distintas,\n"
                "sin información de la interacción", fontsize=7)
ax[1].plot([-1, 1, -1, 1], [-1, -1, 1, 1], "o", color="black", ms=5)
ax[1].plot([-1, 1, 1, -1, -1], [-1, -1, 1, 1, -1], color="black", lw=0.7)
ax[1].set_title("(b) Factorial 2²: 4 corridas, cada una usada\n"
                "para estimar todos los efectos", fontsize=7)
fig.tight_layout()
fig.savefig("fig28_01_ofat_factorial.png", dpi=300)

# Figura 28.2. Geometría del 2^2 y del 2^3 con la notación de Yates
fig = plt.figure(figsize=(7, 3.0))
a = fig.add_subplot(1, 2, 1)
for (x, yy), t in zip([(0, 0), (1, 0), (0, 1), (1, 1)],
                      ["(1)", "a", "b", "ab"]):
    a.plot(x, yy, "o", color="black", ms=6)
    a.text(x + (0.06 if x else -0.06), yy + 0.07, t, fontsize=7.5,
           ha="left" if x else "right")
a.plot([0, 1, 1, 0, 0], [0, 0, 1, 1, 0], color="black", lw=0.8)
a.set_xticks([0, 1], ["A −", "A +"])
a.set_yticks([0, 1], ["B −", "B +"])
a.set_xlim(-0.4, 1.4)
a.set_ylim(-0.3, 1.3)
a.set_title("(a) 2²: 4 corridas", fontsize=7.5)
a.tick_params(labelsize=6.5)
a.spines[["top", "right"]].set_visible(False)
b = fig.add_subplot(1, 2, 2, projection="3d")
pts = [(x, yy, z) for z in (0, 1) for yy in (0, 1) for x in (0, 1)]
nom = ["(1)", "a", "b", "ab", "c", "ac", "bc", "abc"]
for (x, yy, z), t in zip(pts, nom):
    b.scatter(x, yy, z, color="black", s=18)
    b.text(x + 0.05, yy, z + 0.06, t, fontsize=7)
for p in pts:
    for q in pts:
        if sum(abs(np.subtract(p, q))) == 1:
            b.plot(*zip(p, q), color="black", lw=0.6)
b.set_xticks([0, 1], ["−", "+"])
b.set_yticks([0, 1], ["−", "+"])
b.set_zticks([0, 1], ["−", "+"])
b.set_xlabel("A", fontsize=7)
b.set_ylabel("B", fontsize=7)
b.set_zlabel("C", fontsize=7)
b.tick_params(labelsize=6)
for eje in (b.xaxis, b.yaxis, b.zaxis):
    eje.set_pane_color((1, 1, 1, 0))
b.set_title("(b) 2³: 8 corridas", fontsize=7.5)
fig.tight_layout()
fig.savefig("fig28_02_geometria.png", dpi=300)
