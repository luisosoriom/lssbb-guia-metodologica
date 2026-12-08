"""Capítulo 21. Figuras 21.1 a 21.6: patrones de correlación, mínimos
cuadrados, patrones de residuos, observaciones influyentes, modelos no
lineales y regresión logística."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats, optimize

rng = np.random.default_rng(5)


def estilo(a, ticks=False):
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
    if not ticks:
        a.set_xticks([])
        a.set_yticks([])


# Figura 21.1: seis diagramas de dispersión
x = rng.normal(0, 1, 60)
casos = [("(a) fuerte positiva", x, 0.95 * x + 0.3 * rng.normal(0, 1, 60)),
         ("(b) moderada positiva", x, 0.5 * x + 0.85 * rng.normal(0, 1, 60)),
         ("(c) sin relación", x, rng.normal(0, 1, 60)),
         ("(d) fuerte negativa", x, -0.8 * x + 0.5 * rng.normal(0, 1, 60)),
         ("(e) curva: r engaña", x, x ** 2 + 0.3 * rng.normal(0, 1, 60))]
xa = np.append(rng.normal(0, 0.3, 29), 4.0)
casos.append(("(f) un punto crea la r", xa,
              np.append(rng.normal(0, 0.3, 29), 4.0)))
fig, ax = plt.subplots(2, 3, figsize=(7, 4.0))
for a, (t, u, v) in zip(ax.ravel(), casos):
    a.scatter(u, v, s=6, color="black")
    a.set_title(f"{t}\nr = {stats.pearsonr(u, v)[0]:.2f}", fontsize=7)
    estilo(a)
fig.tight_layout()
fig.savefig("fig21_01_correlaciones.png", dpi=300)
plt.close(fig)

# Figura 21.2: mínimos cuadrados con el ejemplo de la tabla 21.2
xd = np.array([40, 60, 80, 100, 120, 140, 160, 180.])
yd = np.array([0.42, 0.58, 0.61, 0.80, 0.74, 0.98, 0.95, 1.12])
b1, b0 = np.polyfit(xd, yd, 1)
fig, ax = plt.subplots(figsize=(7, 2.8))
ax.plot(xd, b0 + b1 * xd, color="black", lw=1.2,
        label=f"ŷ = {b0:.3f} + {b1:.5f} x")
ax.vlines(xd, yd, b0 + b1 * xd, color="black", ls=":", lw=0.9,
          label="residuo e = y − ŷ")
ax.scatter(xd, yd, s=14, color="black", zorder=3)
ax.annotate("e = +0.071", (100, 0.80), (70, 0.92), fontsize=6.5,
            arrowprops=dict(arrowstyle="->", lw=0.6))
ax.annotate("e = −0.081", (120, 0.74), (130, 0.60), fontsize=6.5,
            arrowprops=dict(arrowstyle="->", lw=0.6))
ax.set_xlabel("dureza del agua (ppm)", fontsize=7)
ax.set_ylabel("ΔE", fontsize=7)
ax.legend(fontsize=6.5, frameon=False, loc="upper left")
estilo(ax, ticks=True)
fig.tight_layout()
fig.savefig("fig21_02_minimos_cuadrados.png", dpi=300)
plt.close(fig)

# Figura 21.3: cuatro patrones de residuos
f = np.linspace(0, 10, 70)
pat = [("(a) aleatorio: bien", f, rng.normal(0, 1, 70)),
       ("(b) curva: falta un término", f, 0.12 * (f - 5) ** 2 - 1
        + rng.normal(0, 0.4, 70)),
       ("(c) embudo: varianza\nno constante", f,
        rng.normal(0, 0.15 + 0.2 * f, 70)),
       ("(d) tendencia en el\norden: no independientes", np.arange(70),
        np.cumsum(rng.normal(0, 0.4, 70)) - 1)]
fig, ax = plt.subplots(1, 4, figsize=(7, 2.0))
for a, (t, u, v) in zip(ax, pat):
    a.scatter(u, v, s=4, color="black")
    a.axhline(0, color="black", lw=0.7)
    a.set_title(t, fontsize=6.5)
    a.set_xlabel("orden" if "orden" in t else "ajustado", fontsize=6.5)
    estilo(a)
ax[0].set_ylabel("residuo", fontsize=6.5)
fig.tight_layout()
fig.savefig("fig21_03_residuos.png", dpi=300)
plt.close(fig)

# Figura 21.4: atípico frente a punto de alto apalancamiento
xb = np.linspace(1, 10, 15)
yb = 2 + 0.5 * xb + rng.normal(0, 0.4, 15)
fig, ax = plt.subplots(1, 2, figsize=(7, 2.6), sharey=True)
for a, (px, py, t) in zip(ax, [(5.5, 9.0, "(a) atípico en Y, x central"),
                               (20, 3.0, "(b) x extrema: alto "
                                "apalancamiento")]):
    xx, yy = np.append(xb, px), np.append(yb, py)
    s0, i0 = np.polyfit(xb, yb, 1)
    s1, i1 = np.polyfit(xx, yy, 1)
    g = np.linspace(0, 21, 50)
    a.plot(g, i0 + s0 * g, color="0.6", lw=1.2, label="sin el punto")
    a.plot(g, i1 + s1 * g, color="black", ls="--", lw=1.2,
           label="con el punto")
    a.scatter(xb, yb, s=10, color="black")
    a.scatter(px, py, s=40, facecolor="white", edgecolor="black", zorder=3)
    a.set_title(t, fontsize=7.5)
    a.legend(fontsize=6.5, frameon=False, loc="upper left")
    estilo(a, ticks=True)
fig.tight_layout()
fig.savefig("fig21_04_influencia.png", dpi=300)
plt.close(fig)

# Figura 21.5: modelos no lineales
fig, ax = plt.subplots(1, 3, figsize=(7, 2.4))
tt = np.linspace(80, 100, 15)
rend = 70 + 2.4 * (tt - 80) - 0.09 * (tt - 80) ** 2 + rng.normal(0, 1, 15)
c = np.polyfit(tt, rend, 2)
g = np.linspace(80, 100, 100)
ax[0].scatter(tt, rend, s=8, color="black")
ax[0].plot(g, np.polyval(c, g), color="black", lw=1)
t_opt = -c[1] / (2 * c[0])
ax[0].axvline(t_opt, color="black", ls=":", lw=0.8)
ax[0].set_title("(a) Cuadrática: un óptimo", fontsize=7.5)
ax[0].set_xlabel("temperatura (°C)", fontsize=7)
ax[0].set_ylabel("rendimiento de color (%)", fontsize=7)
mins = np.array([5, 10, 15, 20, 30, 40, 50, 60, 75, 90.])
ago = 92 * (1 - np.exp(-0.06 * mins)) + rng.normal(0, 1.5, 10)
(a_, k_), _ = optimize.curve_fit(lambda t, a, k: a * (1 - np.exp(-k * t)),
                                 mins, ago, p0=[90, 0.05])
g2 = np.linspace(0, 90, 100)
ax[1].scatter(mins, ago, s=8, color="black")
ax[1].plot(g2, a_ * (1 - np.exp(-k_ * g2)), color="black", lw=1)
ax[1].set_title("(b) Exponencial: se satura", fontsize=7.5)
ax[1].set_xlabel("tiempo (min)", fontsize=7)
ax[1].set_ylabel("agotamiento del baño (%)", fontsize=7)
xl = np.linspace(1, 10, 25)
yl = np.exp(0.3 * xl + rng.normal(0, 0.15, 25))
ax[2].scatter(xl, np.log(yl), s=8, color="black")
s2, i2 = np.polyfit(xl, np.log(yl), 1)
ax[2].plot(xl, i2 + s2 * xl, color="black", lw=1)
ax[2].set_title("(c) log(Y): la curva se vuelve recta", fontsize=7.5)
ax[2].set_xlabel("X", fontsize=7)
ax[2].set_ylabel("log(Y)", fontsize=7)
for a in ax:
    estilo(a, ticks=True)
fig.tight_layout()
fig.savefig("fig21_05_no_lineal.png", dpi=300)
plt.close(fig)
print(f"Cuadrática: óptimo en {t_opt:.1f} °C; exponencial: a = {a_:.1f} %,"
      f" k = {k_:.3f} por min")

# Figura 21.6: por qué la logística y no la recta para una Y de 0 y 1
xr = rng.uniform(0, 10, 80)
yr = rng.binomial(1, 1 / (1 + np.exp(-(xr - 5) * 1.2)))
g = np.linspace(-1, 11, 200)
bl, al = np.polyfit(xr, yr, 1)
fig, ax = plt.subplots(1, 2, figsize=(7, 2.6))
ax[0].scatter(xr, yr, s=8, color="black")
ax[0].plot(g, al + bl * g, color="0.5", lw=1.2, label="recta: sale de [0, 1]")
ax[0].plot(g, 1 / (1 + np.exp(-(g - 5) * 1.2)), color="black", lw=1.2,
           label="logística: curva en S")
ax[0].axhline(0, color="black", ls=":", lw=0.6)
ax[0].axhline(1, color="black", ls=":", lw=0.6)
ax[0].set_ylim(-0.75, 1.35)
ax[0].legend(fontsize=6.5, frameon=False, loc="lower right")
ax[0].set_title("(a) Y binaria (0 o 1)", fontsize=7.5)
ax[0].set_xlabel("X", fontsize=7)
p = np.linspace(0.02, 0.98, 100)
ax[1].plot(p, np.log(p / (1 - p)), color="black", lw=1.2)
for pp in (0.1, 0.5, 0.8):
    ax[1].plot(pp, np.log(pp / (1 - pp)), "o", color="black", ms=3)
    ax[1].text(pp + 0.03, np.log(pp / (1 - pp)) - 0.4,
               f"p = {pp}: momios = {pp / (1 - pp):.2f}", fontsize=6)
ax[1].axhline(0, color="black", ls=":", lw=0.6)
ax[1].set_title("(b) De la probabilidad al logit", fontsize=7.5)
ax[1].set_xlabel("probabilidad p", fontsize=7)
ax[1].set_ylabel("logit = ln[p / (1 − p)]", fontsize=7)
for a in ax:
    estilo(a, ticks=True)
fig.tight_layout()
fig.savefig("fig21_06_logistica.png", dpi=300)
