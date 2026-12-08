"""Capítulo 18. Figuras 18.1 a 18.11: una figura por distribución, con su
forma según los parámetros (panel a) y el ejemplo del texto (panel b)."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

LS = ["-", "--", ":"]
GR = ["0.25", "0.45", "0.65"]


def lienzo():
    fig, ax = plt.subplots(1, 2, figsize=(7, 2.5))
    for a in ax:
        a.tick_params(labelsize=7)
        a.spines[["top", "right"]].set_visible(False)
    return fig, ax


def cerrar(fig, nombre):
    fig.tight_layout()
    fig.savefig(nombre, dpi=300)
    plt.close(fig)


def titulo(a, t):
    a.set_title(t, fontsize=8)


# 18.1 Binomial
fig, ax = lienzo()
k = np.arange(0, 16)
for i, p in enumerate([0.03, 0.10, 0.30]):
    ax[0].plot(k, stats.binom.pmf(k, 20, p), marker="o", ms=3,
               color="black", ls=LS[i], lw=0.8, label=f"p = {p:.2f}")
ax[0].legend(fontsize=6.5, frameon=False)
titulo(ax[0], "(a) n = 20 con distintos p")
ax[0].set_xlabel("unidades defectuosas", fontsize=7)
k = np.arange(0, 6)
pm = stats.binom.pmf(k, 20, 0.03)
ax[1].bar(k, pm, color=["0.35"] + ["0.85"] * 5, edgecolor="black", lw=0.5)
ax[1].text(1.5, 0.42, f"P(X = 0) = 0.97²⁰\n= {pm[0]:.3f}", fontsize=7)
titulo(ax[1], "(b) Ejemplo: 20 medidores, p = 0.03")
ax[1].set_xlabel("defectuosos en la muestra", fontsize=7)
cerrar(fig, "fig18_01_binomial.png")

# 18.2 Hipergeométrica frente a binomial
fig, ax = lienzo()
k = np.arange(0, 6)
w = 0.27
for i, (N, K) in enumerate([(100, 3), (1000, 30)]):
    ax[0].bar(k + (i - 1) * w, stats.hypergeom.pmf(k, N, K, 20), w,
              color=GR[i], edgecolor="black", lw=0.5,
              label="Hipergeom., lote de " + f"{N:,}".replace(",", " "))
ax[0].bar(k + w, stats.binom.pmf(k, 20, 0.03), w, color="white",
          edgecolor="black", lw=0.5, hatch="///", label="Binomial")
ax[0].legend(fontsize=6, frameon=False)
titulo(ax[0], "(a) Muestra de 20, 3 % defectuosos")
ax[0].set_xlabel("defectuosos en la muestra", fontsize=7)
pm = stats.hypergeom.pmf(k, 200, 6, 20)
ax[1].bar(k, pm, color=["0.35"] + ["0.85"] * 5, edgecolor="black", lw=0.5)
ax[1].text(1.5, 0.42, f"P(X = 0) = {pm[0]:.3f}\n(binomial: 0.544)",
           fontsize=7)
titulo(ax[1], "(b) Ejemplo: lote de 200 con 6 defectuosos")
ax[1].set_xlabel("defectuosos en la muestra", fontsize=7)
cerrar(fig, "fig18_02_hipergeometrica.png")

# 18.3 Poisson
fig, ax = lienzo()
k = np.arange(0, 21)
for i, lam in enumerate([1, 4, 10]):
    ax[0].plot(k, stats.poisson.pmf(k, lam), marker="o", ms=3,
               color="black", ls=LS[i], lw=0.8, label=f"λ = {lam}")
ax[0].legend(fontsize=6.5, frameon=False)
titulo(ax[0], "(a) Al crecer λ, se vuelve más simétrica")
ax[0].set_xlabel("eventos por intervalo", fontsize=7)
k = np.arange(0, 14)
pm = stats.poisson.pmf(k, 4)
col = ["0.35" if (x == 0 or x >= 8) else "0.85" for x in k]
ax[1].bar(k, pm, color=col, edgecolor="black", lw=0.5)
ax[1].annotate(f"P(X = 0)\n= {pm[0]:.3f}", (0, pm[0]), (1.2, 0.16),
               fontsize=7, arrowprops=dict(arrowstyle="-", lw=0.5))
ax[1].text(9.5, 0.07, f"P(X ≥ 8)\n= {stats.poisson.sf(7, 4):.3f}",
           fontsize=7, ha="center")
titulo(ax[1], "(b) Ejemplo: fugas en 5 km al año, λ = 4")
ax[1].set_xlabel("fugas por año", fontsize=7)
cerrar(fig, "fig18_03_poisson.png")

# 18.4 Normal
fig, ax = lienzo()
z = np.linspace(-4, 4, 500)
y = stats.norm.pdf(z)
ax[0].plot(z, y, color="black", lw=1)
for s, g in [(3, "0.85"), (2, "0.65"), (1, "0.45")]:
    ax[0].fill_between(z, y, where=abs(z) <= s, color=g)
for s, t, h in [(1, "68.3 %", 0.25), (2, "95.4 %", 0.11),
                (3, "99.7 %", 0.035)]:
    ax[0].annotate("", (-s, h), (s, h),
                   arrowprops=dict(arrowstyle="<->", lw=0.6))
    ax[0].text(0, h + 0.012, t, fontsize=6.5, ha="center")
ax[0].set_xticks(range(-3, 4))
ax[0].set_xticklabels([f"{i}σ" if i else "μ" for i in range(-3, 4)])
titulo(ax[0], "(a) Regla empírica: 68-95-99.7")
ax[1].plot(z, y, color="black", lw=1)
ax[1].fill_between(z, y, where=z >= 1.645, color="0.35")
ax[1].fill_between(z, y, where=z <= -1.645, color="0.65")
ax[1].vlines([-1.645, 1.645], 0, 0.3, color="black", ls="--", lw=0.7)
ax[1].text(1.9, 0.14, "cola derecha\n5 %", fontsize=6.5)
ax[1].text(-1.9, 0.14, "cola izquierda\n5 %", fontsize=6.5, ha="right")
ax[1].text(0, 0.43, "Una cola: 5 %.  Dos colas: 5 % + 5 % = 10 %",
           fontsize=6.5, ha="center")
ax[1].set_ylim(0, 0.47)
titulo(ax[1], "(b) El mismo Z, una cola o dos colas")
ax[1].set_xlabel("Z", fontsize=7)
for a in ax:
    a.set_yticks([])
cerrar(fig, "fig18_04_normal.png")

# 18.5 Exponencial
fig, ax = lienzo()
t = np.linspace(0, 1000, 400)
for i, th in enumerate([100, 200, 400]):
    ax[0].plot(t, stats.expon.pdf(t, scale=th), color="black", ls=LS[i],
               lw=1, label=f"θ = {th} días")
ax[0].legend(fontsize=6.5, frameon=False)
titulo(ax[0], "(a) Tiempo medio entre fallas θ")
ax[0].set_xlabel("días", fontsize=7)
ax[0].set_yticks([])
y = stats.expon.pdf(t, scale=200)
ax[1].plot(t, y, color="black", lw=1)
ax[1].fill_between(t, y, where=t >= 100, color="0.7")
ax[1].fill_between(t, y, where=t >= 400, color="0.35")
ax[1].text(150, y.max() * .55, "P(T > 100) = e⁻⁰·⁵ = 0.61", fontsize=7)
ax[1].text(430, y.max() * .22, "P(T > 400 | T > 300)\n= 0.61 también",
           fontsize=7)
titulo(ax[1], "(b) Ejemplo: bomba con θ = 200 días")
ax[1].set_xlabel("días de operación", fontsize=7)
ax[1].set_yticks([])
cerrar(fig, "fig18_05_exponencial.png")

# 18.6 Lognormal
fig, ax = lienzo()
x = np.linspace(0.01, 12, 500)
for i, s in enumerate([0.25, 0.5, 1.0]):
    ax[0].plot(x, stats.lognorm.pdf(x, s, scale=3), color="black",
               ls=LS[i], lw=1, label=f"σ de ln(X) = {s}")
ax[0].legend(fontsize=6.5, frameon=False)
titulo(ax[0], "(a) Misma mediana (3 h), distinta dispersión")
ax[0].set_xlabel("horas", fontsize=7)
ax[0].set_yticks([])
s = 0.6
y = stats.lognorm.pdf(x, s, scale=3)
ax[1].plot(x, y, color="black", lw=1)
for v, t, l in [(3 * np.exp(-s ** 2), "moda", ":"),
                (3, "mediana", "--"),
                (3 * np.exp(s ** 2 / 2), "media", "-.")]:
    ax[1].axvline(v, color="black", ls=l, lw=0.8, label=f"{t} = {v:.2f} h")
ax[1].legend(fontsize=6.5, frameon=False)
titulo(ax[1], "(b) Ejemplo: reparaciones, mediana 3 h")
ax[1].set_xlabel("horas de reparación", fontsize=7)
ax[1].set_yticks([])
cerrar(fig, "fig18_06_lognormal.png")

# 18.7 Weibull
fig, ax = lienzo()
t = np.linspace(0.01, 2.5, 400)
for i, b in enumerate([0.6, 1.0, 3.0]):
    ax[0].plot(t, stats.weibull_min.pdf(t, b), color="black", ls=LS[i],
               lw=1, label=f"β = {b:g}")
    h = stats.weibull_min.pdf(t, b) / stats.weibull_min.sf(t, b)
    ax[1].plot(t, h, color="black", ls=LS[i], lw=1)
ax[0].set_ylim(0, 1.6)
ax[0].legend(fontsize=6.5, frameon=False)
titulo(ax[0], "(a) Densidad del tiempo hasta la falla")
ax[1].set_ylim(0, 4)
ax[1].text(1.0, 0.2, "β < 1: mortalidad infantil", fontsize=6.5)
ax[1].text(1.6, 1.15, "β = 1: aleatoria", fontsize=6.5)
ax[1].text(1.3, 2.8, "β > 1: desgaste", fontsize=6.5)
titulo(ax[1], "(b) Tasa de fallas h(t): la historia que cuenta β")
for a in ax:
    a.set_xlabel("tiempo (escala relativa)", fontsize=7)
cerrar(fig, "fig18_07_weibull.png")

# 18.8 Uniforme y normal bivariada
fig, ax = lienzo()
x = np.linspace(8, 22, 400)
ax[0].plot(x, stats.uniform.pdf(x, 10, 10), color="black", lw=1)
ax[0].fill_between(x, stats.uniform.pdf(x, 10, 10),
                   where=(x >= 12) & (x <= 15), color="0.5")
ax[0].text(13.5, 0.105, "P(12 < X < 15)\n= 3 / 10 = 0.30", fontsize=6.5,
           ha="center")
ax[0].set_ylim(0, 0.14)
titulo(ax[0], "(a) Uniforme entre 10 y 20")
rng = np.random.default_rng(18)
d = rng.multivariate_normal([50, 20], [[4, 1.6 * 0.8 * 2],
                                       [1.6 * 0.8 * 2, 2.56]], 300)
ax[1].scatter(d[:, 0], d[:, 1], s=4, color="0.4")
gx, gy = np.mgrid[43:57:200j, 15:25:200j]
pdf = stats.multivariate_normal([50, 20], [[4, 2.56], [2.56, 2.56]]).pdf(
    np.dstack([gx, gy]))
ax[1].contour(gx, gy, pdf, 4, colors="black", linewidths=0.7)
titulo(ax[1], "(b) Normal bivariada, ρ = 0.8")
ax[1].set_xlabel("largo (mm)", fontsize=7)
ax[1].set_ylabel("ancho (mm)", fontsize=7)
cerrar(fig, "fig18_08_uniforme_bivariada.png")

# 18.9 t de Student
fig, ax = lienzo()
x = np.linspace(-4, 4, 400)
ax[0].plot(x, stats.norm.pdf(x), color="0.6", lw=2.2, label="Normal")
for i, gl in enumerate([2, 5, 30]):
    ax[0].plot(x, stats.t.pdf(x, gl), color="black", ls=LS[i], lw=1,
               label=f"t, gl = {gl}")
ax[0].legend(fontsize=6.5, frameon=False)
ax[0].set_yticks([])
titulo(ax[0], "(a) Colas más pesadas con pocos grados de libertad")
gl = np.arange(2, 31)
ax[1].plot(gl, stats.t.ppf(0.975, gl), color="black", marker="o", ms=2.5,
           lw=0.8)
ax[1].axhline(1.96, color="black", ls="--", lw=0.7)
ax[1].text(15, 1.78, "Normal: 1.96", fontsize=6.5)
ax[1].set_ylim(1.7, 4.5)
ax[1].text(4.5, 4.0, f"gl = 4: {stats.t.ppf(0.975, 4):.2f}", fontsize=6.5)
titulo(ax[1], "(b) Valor crítico de dos colas al 95 %")
ax[1].set_xlabel("grados de libertad", fontsize=7)
cerrar(fig, "fig18_09_t.png")

# 18.10 Chi-cuadrado
fig, ax = lienzo()
x = np.linspace(0.01, 30, 400)
for i, gl in enumerate([2, 5, 10]):
    ax[0].plot(x, stats.chi2.pdf(x, gl), color="black", ls=LS[i], lw=1,
               label=f"gl = {gl}")
ax[0].legend(fontsize=6.5, frameon=False)
ax[0].set_yticks([])
titulo(ax[0], "(a) Asimétrica y solo positiva")
y = stats.chi2.pdf(x, 10)
c = stats.chi2.ppf(0.95, 10)
ax[1].plot(x, y, color="black", lw=1)
ax[1].fill_between(x, y, where=x >= c, color="0.35")
ax[1].axvline(c, color="black", ls="--", lw=0.7)
ax[1].text(c + 0.5, y.max() * .5, f"χ² crítico = {c:.2f}\ncola de 5 %",
           fontsize=6.5)
ax[1].set_yticks([])
titulo(ax[1], "(b) Ejemplo: gl = 10, cola derecha de 5 %")
cerrar(fig, "fig18_10_chi2.png")

# 18.11 F
fig, ax = lienzo()
x = np.linspace(0.01, 5, 400)
for i, (a1, a2) in enumerate([(5, 10), (10, 30), (30, 60)]):
    ax[0].plot(x, stats.f.pdf(x, a1, a2), color="black", ls=LS[i], lw=1,
               label=f"F({a1}, {a2})")
ax[0].legend(fontsize=6.5, frameon=False)
ax[0].set_yticks([])
titulo(ax[0], "(a) Dos grados de libertad: numerador y denominador")
y = stats.f.pdf(x, 4, 20)
c = stats.f.ppf(0.95, 4, 20)
ax[1].plot(x, y, color="black", lw=1)
ax[1].fill_between(x, y, where=x >= c, color="0.35")
ax[1].axvline(c, color="black", ls="--", lw=0.7)
ax[1].text(c + 0.1, y.max() * .5, f"F crítico = {c:.2f}\ncola de 5 %",
           fontsize=6.5)
ax[1].set_yticks([])
titulo(ax[1], "(b) Ejemplo: F(4, 20), cola derecha de 5 %")
cerrar(fig, "fig18_11_f.png")
