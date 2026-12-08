"""Capítulo 33. Carta U con área variable, comparada con una carta C que
ignora el área. Caso: calzado, defectos (cicatrices, picaduras, venas)
por m² en los cueros que llegan del proveedor."""
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(3303)
m = 30                                            # cueros inspeccionados
area = rng.uniform(3.8, 5.6, m).round(2)          # m² de cada cuero
u_real = np.full(m, 1.2)
u_real[21] = 2.6                    # cuero 22: lote de otra curtiembre
c = rng.poisson(u_real * area)                    # defectos contados

ubar = c.sum() / area.sum()
lsc_u = ubar + 3 * np.sqrt(ubar / area)
lic_u = np.maximum(0, ubar - 3 * np.sqrt(ubar / area))
u = c / area
print(f"ū = {c.sum()} / {area.sum():.2f} m² = {ubar:.3f} defectos por m²")
print("Carta U, cueros fuera:",
      [int(i) + 1 for i in np.where((u > lsc_u) | (u < lic_u))[0]])

cbar = c.mean()                                   # carta C sin el área
lsc_c = cbar + 3 * np.sqrt(cbar)
print(f"c̄ = {cbar:.2f}, LSC de la carta C = {lsc_c:.2f}")
print("Carta C, cueros fuera:",
      [int(i) + 1 for i in np.where(c > lsc_c)[0]])
print(f"Cuero 22: {area[21]} m², {c[21]} defectos, u = {u[21]:.2f}, "
      f"LSC de la carta U = {lsc_u[21]:.2f}")

fig, ax = plt.subplots(1, 2, figsize=(7, 2.6))
k = np.arange(1, m + 1)
ax[0].plot(k, u, "o-", color="black", ms=3, lw=0.7, mfc="white")
ax[0].step(k, lsc_u, where="mid", color="0.3", ls="--", lw=0.8)
ax[0].step(k, lic_u, where="mid", color="0.3", ls="--", lw=0.8)
ax[0].axhline(ubar, color="0.3", lw=0.8)
ax[0].set_title("(a) carta U: defectos por m²", fontsize=7.5)
ax[1].plot(k, c, "o-", color="black", ms=3, lw=0.7, mfc="white")
ax[1].axhline(lsc_c, color="0.3", ls="--", lw=0.8)
ax[1].axhline(max(0, cbar - 3 * np.sqrt(cbar)), color="0.3", ls="--",
              lw=0.8)
ax[1].axhline(cbar, color="0.3", lw=0.8)
ax[1].set_title("(b) carta C: defectos por cuero", fontsize=7.5)
for a, y in zip(ax, (u, c)):
    a.plot(22, y[21], "s", color="black", ms=5)
    a.set_xlabel("cuero", fontsize=7)
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap33_carta_u.png", dpi=300)
