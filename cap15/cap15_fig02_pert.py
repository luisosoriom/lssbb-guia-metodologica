"""Capítulo 15. Figura: estimación PERT. (a) Distribución de la duración
de una actividad con sus tres estimaciones (a, m, b) y su duración esperada.
(b) Distribución normal de la duración de la ruta crítica y probabilidad
de terminar antes de la meta. Mismo ejemplo de seis actividades."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import beta, norm

# Estimaciones (a, m, b) en semanas; ruta crítica A → B → D → F
est = {"A": (1, 2, 3), "B": (2, 3, 10), "C": (1, 2, 3), "D": (2, 4, 6),
       "E": (1, 3, 5), "F": (1, 2, 9)}
critica, meta = ["A", "B", "D", "F"], 15
te = {i: (a + 4 * m + b) / 6 for i, (a, m, b) in est.items()}
var = {i: ((b - a) / 6) ** 2 for i, (a, m, b) in est.items()}
mu = sum(te[i] for i in critica)
sigma = sum(var[i] for i in critica) ** 0.5
z = (meta - mu) / sigma
print(f"Duración esperada = {mu:.2f}  σ = {sigma:.3f}  Z = {z:.2f}  "
      f"P = {norm.cdf(z):.1%}")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7, 3.1))
# (a) Actividad B con una distribución beta-PERT
a, m, b = est["B"]
al, be = 1 + 4 * (m - a) / (b - a), 1 + 4 * (b - m) / (b - a)
x = np.linspace(a, b, 300)
y = beta.pdf((x - a) / (b - a), al, be) / (b - a)
ax1.plot(x, y, color="black", lw=1.2)
ax1.fill_between(x, y, color="0.88")
for v, txt, ls in [(m, f"m = {m}\nmás probable", "--"),
                   (te["B"], f"tₑ = {te['B']:.0f}\nesperada", "-")]:
    yv = beta.pdf((v - a) / (b - a), al, be) / (b - a)
    ax1.plot([v, v], [0, yv], color="black", ls=ls, lw=1)
    ax1.text(v + 0.12, yv + 0.008, txt, fontsize=7, va="bottom")
ax1.annotate("la cola larga hacia b\njala tₑ por encima de m",
             xy=(6.5, 0.04), xytext=(6.3, 0.15), fontsize=7,
             arrowprops=dict(arrowstyle="->", lw=0.7))
ax1.set_title("(a) Actividad B: tₑ = (a + 4m + b) / 6", fontsize=8)
ax1.set_xlabel("Semanas", fontsize=8)
ax1.set_yticks([])
ax1.set_xticks([a, 4, 6, 8, b],
               [f"a = {a}", "4", "6", "8", f"b = {b}"], fontsize=7)
ax1.set_ylim(0, 0.40)
# (b) Duración de la ruta crítica ~ Normal(mu, sigma)
x = np.linspace(mu - 4 * sigma, mu + 4 * sigma, 400)
y = norm.pdf(x, mu, sigma)
ax2.plot(x, y, color="black", lw=1.2)
ax2.fill_between(x, y, where=x <= meta, color="0.75", hatch="///",
                 edgecolor="0.4", lw=0)
ax2.axvline(mu, color="black", ls="--", lw=0.9)
ax2.axvline(meta, color="black", lw=1)
ax2.text(mu - 0.2, norm.pdf(mu, mu, sigma) * 1.02,
         f"duración esperada\n{mu:.0f} semanas", ha="right", fontsize=7)
ax2.text(meta + 0.2, norm.pdf(mu, mu, sigma) * 0.75,
         f"meta {meta} semanas\nZ = ({meta} − {mu:.0f}) / {sigma:.2f}"
         f" = {z:.2f}", fontsize=7)
ax2.text(mu - 1.6, norm.pdf(mu, mu, sigma) * 0.3,
         f"P(terminar a tiempo)\n= {norm.cdf(z):.1%}", ha="center",
         fontsize=7.5, fontweight="bold",
         bbox=dict(fc="white", ec="black", lw=0.5))
ax2.set_title("(b) Ruta crítica A-B-D-F: probabilidad de cumplir",
              fontsize=8)
ax2.set_xlabel("Semanas", fontsize=8)
ax2.set_yticks([])
ax2.tick_params(labelsize=7)
ax2.set_ylim(0, norm.pdf(mu, mu, sigma) * 1.3)
for ax in (ax1, ax2):
    ax.spines[["top", "right", "left"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap15_pert.png", dpi=300)
