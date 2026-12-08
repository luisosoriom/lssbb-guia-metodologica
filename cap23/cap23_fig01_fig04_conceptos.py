"""Capítulo 23. Figuras conceptuales 23.1 a 23.4: estudios enumerativos y
analíticos, cobertura del intervalo de confianza, errores tipo I y II y
margen de error según el tamaño de muestra."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from scipy import stats

plt.rcParams.update({"font.size": 7})


def limpio(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=6.5)


# Figura 23.1. Enumerativo frente a analítico
fig, ax = plt.subplots(1, 2, figsize=(7, 2.6))
rng = np.random.default_rng(1)
a = ax[0]
a.add_patch(FancyBboxPatch((0.05, 0.12), 0.9, 0.7, boxstyle="round,pad=0.02",
                           fc="0.93", ec="black", lw=0.8))
px, py = rng.uniform(0.1, 0.9, 120), rng.uniform(0.17, 0.77, 120)
sel = rng.choice(120, 18, replace=False)
a.plot(px, py, "o", ms=2.5, mfc="white", mec="0.4", mew=0.5)
a.plot(px[sel], py[sel], "o", ms=3.5, color="black")
a.text(0.5, 0.9, "marco fijo: el lote, el inventario, las cuentas",
       ha="center", fontsize=6.5)
a.text(0.5, 0.02, "la acción recae sobre lo que se muestreó",
       ha="center", fontsize=6.5, style="italic")
a.set_title("(a) Estudio enumerativo", fontsize=7.5)
a.set_xlim(0, 1)
a.set_ylim(0, 1)
a.axis("off")
a = ax[1]
t = np.arange(60)
y = 10 + np.cumsum(rng.normal(0, 0.25, 60)) * 0.6 + rng.normal(0, 0.5, 60)
a.plot(t[:40], y[:40], "-o", ms=2, color="black", lw=0.7)
a.plot(t[40:], y[40:], color="0.6", lw=0.7, ls="--")
a.axvline(39.5, color="black", lw=0.6)
a.text(20, y.max() + 0.6, "pasado: datos", ha="center", fontsize=6.5)
a.text(50, y.max() + 0.6, "futuro: ¿igual?", ha="center", fontsize=6.5)
a.set_title("(b) Estudio analítico", fontsize=7.5)
a.set_xlabel("tiempo\nla acción recae sobre el proceso que seguirá "
             "produciendo", fontsize=6.5)
a.set_yticks([])
a.set_xticks([])
a.set_ylim(y.min() - 1, y.max() + 1.4)
limpio(a)
fig.tight_layout()
fig.savefig("fig23_01_enumerativo_analitico.png", dpi=300)

# Figura 23.2. Cobertura de 25 intervalos de confianza de 95 %
rng = np.random.default_rng(12)
mu, sg, n = 50, 8, 16
fig, ax = plt.subplots(figsize=(7, 2.7))
for i in range(25):
    x = rng.normal(mu, sg, n)
    h = stats.t.ppf(0.975, n - 1) * x.std(ddof=1) / np.sqrt(n)
    falla = abs(x.mean() - mu) > h
    i = i + 1
    ax.plot([i, i], [x.mean() - h, x.mean() + h],
            color="black" if not falla else "0.55",
            lw=2.2 if falla else 1)
    ax.plot(i, x.mean(), "o", ms=2.5, color="black")
    if falla:
        ax.text(i + 0.4, x.mean() + h, "no cubre", fontsize=6)
ax.axhline(mu, color="black", ls="--", lw=0.8)
ax.text(-0.3, mu + 0.4, "μ real", fontsize=6.5)
ax.set_xlim(-1, 26)
ax.set_xlabel("muestra (n = 16 cada una)", fontsize=7)
ax.set_ylabel("media e IC 95 %", fontsize=7)
limpio(ax)
fig.tight_layout()
fig.savefig("fig23_02_cobertura_ic.png", dpi=300)

# Figura 23.3. Errores tipo I y II y potencia
fig, ax = plt.subplots(figsize=(7, 2.7))
g = np.linspace(-4, 7, 500)
d = 2.5
c = stats.norm.ppf(0.95)
ax.plot(g, stats.norm.pdf(g), color="black", lw=1)
ax.plot(g, stats.norm.pdf(g, d), color="black", lw=1, ls="--")
ax.fill_between(g[g <= c], stats.norm.pdf(g[g <= c], d), color="0.8")
ax.fill_between(g[g >= c], stats.norm.pdf(g[g >= c], d), color="0.93")
ax.fill_between(g[g >= c], stats.norm.pdf(g[g >= c]), color="0.3")
ax.axvline(c, color="black", lw=0.8)
ax.text(c - 0.05, 0.44, "valor crítico", fontsize=6.5, ha="right")
ax.text(0, 0.405, r"$H_0$ verdadera", ha="center", fontsize=6.5)
ax.text(d + 0.6, 0.405, r"$H_1$ verdadera", ha="center", fontsize=6.5)
ax.annotate("α: error tipo I", (2.0, 0.02), (2.8, 0.12), fontsize=6.5,
            arrowprops=dict(arrowstyle="-", lw=0.5))
ax.annotate("β: error tipo II", (1.2, 0.08), (-2.9, 0.2), fontsize=6.5,
            arrowprops=dict(arrowstyle="-", lw=0.5))
ax.annotate("potencia: 1 − β", (3.2, 0.2), (4.6, 0.3), fontsize=6.5,
            arrowprops=dict(arrowstyle="-", lw=0.5))
ax.set_ylim(0, 0.46)
ax.set_yticks([])
ax.set_xlabel("estadístico de prueba", fontsize=7)
limpio(ax)
ax.spines["left"].set_visible(False)
fig.tight_layout()
fig.savefig("fig23_03_errores_potencia.png", dpi=300)

# Figura 23.4. Margen de error según n
fig, ax = plt.subplots(1, 2, figsize=(7, 2.5))
ns = np.arange(5, 401)
ax[0].plot(ns, 1.96 / np.sqrt(ns), color="black", lw=1.2)
for k in (25, 100, 400):
    ax[0].plot(k, 1.96 / np.sqrt(k), "o", ms=3, color="black")
    ax[0].text(k + 8, 1.96 / np.sqrt(k) + 0.03, f"n = {k}", fontsize=6.5)
ax[0].set_xlabel("tamaño de muestra n", fontsize=7)
ax[0].set_ylabel("margen de error (en σ)", fontsize=7)
ax[0].set_title("(a) Media: E = 1.96 σ / √n", fontsize=7.5)
pp = np.linspace(0.01, 0.99, 200)
for k, ls in ((100, "--"), (400, "-")):
    ax[1].plot(pp, 1.96 * np.sqrt(pp * (1 - pp) / k) * 100, color="black",
               ls=ls, lw=1.2, label=f"n = {k}")
ax[1].set_xlabel("proporción p", fontsize=7)
ax[1].set_ylabel("margen de error (puntos %)", fontsize=7)
ax[1].set_title("(b) Proporción: máximo en p = 0.5", fontsize=7.5)
ax[1].legend(fontsize=6.5, frameon=False)
for a in ax:
    limpio(a)
fig.tight_layout()
fig.savefig("fig23_04_margen_error.png", dpi=300)
