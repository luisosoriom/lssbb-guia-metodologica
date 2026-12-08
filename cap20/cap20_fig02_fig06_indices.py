"""Capítulo 20. Figuras 20.2 a 20.6: diferencias entre los índices de
capacidad. Cp frente a Cpk y Cpm, Cpk frente a Ppk, Cpk frente a Cpm,
Cpu y Cpl, y del índice a las partes por millón."""
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

lie, lse, meta = -3.0, 3.0, 0.0
x = np.linspace(-5, 9.5, 1200)


def limites(a, y_txt=1.02):
    for v, t, ls in [(lie, "LIE", "-"), (meta, "meta", ":"),
                     (lse, "LSE", "-")]:
        a.axvline(v, color="black", ls=ls, lw=0.8)
        a.text(v, y_txt, t, ha="center", fontsize=6.5,
               transform=a.get_xaxis_transform())


def estilo(a):
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)


# Figura 20.2: mismo Cp, distinto Cpk y Cpm al mover la media
s = 0.5
fig, ax = plt.subplots(1, 2, figsize=(7, 2.7))
for d, ls in [(0, "-"), (0.75, "--"), (1.5, ":")]:
    ax[0].plot(x, stats.norm.pdf(x, d, s), color="black", ls=ls, lw=1,
               label=f"media = {d:+.2f}")
limites(ax[0])
ax[0].set_xlim(-5, 8)
ax[0].legend(fontsize=6, frameon=False, loc="upper right")
ax[0].set_yticks([])
ax[0].set_title("(a) El mismo proceso en tres posiciones", fontsize=7.5,
                pad=12)
d = np.linspace(0, 2.5, 100)
ax[1].plot(d, np.full_like(d, 6 / (6 * s)), color="black", lw=1.2,
           label="Cp (no mira la media)")
ax[1].plot(d, (3 - d) / (3 * s), color="black", ls="--", lw=1.2,
           label="Cpk (distancia al límite)")
ax[1].plot(d, 6 / (6 * np.sqrt(s ** 2 + d ** 2)), color="black", ls=":",
           lw=1.4, label="Cpm (distancia a la meta)")
ax[1].axhline(1.33, color="0.6", lw=0.8)
ax[1].text(2.5, 1.36, "1.33", fontsize=6.5, ha="right", color="0.3")
ax[1].set_xlabel("distancia de la media a la meta (unidades)", fontsize=7)
ax[1].set_ylim(0, 2.3)
ax[1].legend(fontsize=6, frameon=False, loc="lower left")
ax[1].set_title("(b) Los índices al alejar la media", fontsize=7.5)
for a in ax:
    estilo(a)
fig.tight_layout()
fig.savefig("fig20_02_cp_cpk_cpm.png", dpi=300)
plt.close(fig)

# Figura 20.3: Cpk frente a Ppk (σ dentro frente a σ total)
mu, s_d, s_t = 0.5, 0.5, 0.75
cpk = min(lse - mu, mu - lie) / (3 * s_d)
ppk = min(lse - mu, mu - lie) / (3 * s_t)
fig, ax = plt.subplots(figsize=(7, 2.5))
ax.plot(x, stats.norm.pdf(x, mu, s_d), color="black", lw=1.2,
        label=f"corto plazo, σ dentro = {s_d}:  Cpk = {cpk:.2f}")
y_t = stats.norm.pdf(x, mu, s_t)
ax.plot(x, y_t, color="black", ls="--", lw=1.2,
        label=f"largo plazo, σ total = {s_t}:  Ppk = {ppk:.2f}")
ax.fill_between(x, y_t, where=x > lse, color="0.4")
limites(ax)
ax.set_xlim(-5, 9.5)
ax.legend(fontsize=6.5, frameon=False, loc="upper right")
ax.set_yticks([])
estilo(ax)
fig.tight_layout()
fig.savefig("fig20_03_cpk_ppk.png", dpi=300)
plt.close(fig)

# Figura 20.4: dos procesos con el mismo Cpk y distinto Cpm
casos = [("(a) Proceso A: en la meta, más variación", 0.0, 0.75),
         ("(b) Proceso B: fuera de la meta, menos variación", 1.0, 0.5)]
fig, ax = plt.subplots(1, 2, figsize=(7, 2.6), sharey=True)
for a, (t, m, sg) in zip(ax, casos):
    a.plot(x, stats.norm.pdf(x, m, sg), color="black", lw=1.2)
    a.fill_between(x, stats.norm.pdf(x, m, sg), color="0.85")
    limites(a)
    k = min(lse - m, m - lie) / (3 * sg)
    cm = (lse - lie) / (6 * np.sqrt(sg ** 2 + (m - meta) ** 2))
    a.set_xlabel(f"Cp = {6 / (6 * sg):.2f}   Cpk = {k:.2f}   "
                 f"Cpm = {cm:.2f}", fontsize=7)
    a.set_title(t, fontsize=7.5, pad=12)
    a.set_xlim(-5, 5)
    a.set_yticks([])
    estilo(a)
fig.tight_layout()
fig.savefig("fig20_04_cpk_cpm.png", dpi=300)
plt.close(fig)

# Figura 20.5: Cpl y Cpu, un índice por cada lado
mu, sg = 1.0, 0.5
fig, ax = plt.subplots(1, 2, figsize=(7, 2.6))
a = ax[0]
y = stats.norm.pdf(x, mu, sg)
a.plot(x, y, color="black", lw=1.2)
limites(a)
for v, h, t, xt_ in [(lie, 0.25, "Cpl", -1.6), (lse, 0.55, "Cpu", 2.4)]:
    a.annotate("", (v, h), (mu, h), arrowprops=dict(arrowstyle="<->",
               lw=0.7))
    a.text(xt_, h + 0.04, t, fontsize=7, ha="center")
a.set_xlim(-5, 5)
a.set_xlabel("Cpl = (μ − LIE) / 3σ = 2.67   Cpu = (LSE − μ) / 3σ = 1.33"
             "\nCpk = el menor = 1.33", fontsize=6.5)
a.set_title("(a) Especificación de dos lados", fontsize=7.5, pad=12)
a.set_yticks([])
a = ax[1]
xt = np.linspace(0, 60, 400)
yt = stats.lognorm.pdf(xt, 0.35, scale=20)
a.plot(xt, yt, color="black", lw=1.2)
a.axvline(48, color="black", lw=0.8)
a.text(48, 1.02, "LSE", ha="center", fontsize=6.5,
       transform=a.get_xaxis_transform())
a.annotate("", (48, yt.max() * 0.5), (20, yt.max() * 0.5),
           arrowprops=dict(arrowstyle="<->", lw=0.7))
a.text(33, yt.max() * 0.62, "solo existe Cpu (o Ppu)", fontsize=6.5,
       ha="center")
a.set_title("(b) Un solo límite: tiempo máximo", fontsize=7.5, pad=12)
a.set_xlabel("horas", fontsize=7)
a.set_yticks([])
for a in ax:
    estilo(a)
fig.tight_layout()
fig.savefig("fig20_05_cpu_cpl.png", dpi=300)
plt.close(fig)

# Figura 20.6: del índice a las partes por millón (cola del lado cercano)
k = np.linspace(0.33, 2.1, 300)
fig, ax = plt.subplots(figsize=(7, 2.9))
ax.semilogy(k, 1e6 * stats.norm.sf(3 * k), color="black", lw=1.2)
for c in (0.67, 1.0, 1.33, 1.67, 2.0):
    ppm = 1e6 * stats.norm.sf(3 * c)
    ax.plot(c, ppm, "o", color="black", ms=4)
    etq = f"{ppm:,.0f}".replace(",", " ") if ppm >= 1 else f"{ppm:.3f}"
    ax.text(c + 0.03, ppm * 1.8,
            f"Cpk {c:.2f}\nZ = {3 * c:.1f}\n{etq} ppm", fontsize=6)
ax.set_xlabel("Cpk (o Ppk)", fontsize=7)
ax.set_ylabel("ppm fuera del límite cercano (escala log)", fontsize=7)
ax.set_ylim(5e-4, 4e5)
estilo(ax)
fig.tight_layout()
fig.savefig("fig20_06_indice_ppm.png", dpi=300)
