"""Capítulo 34. Cuántos defectos llegan al cliente según el tipo de
control: inspección visual repetida frente a poka-yoke. Caso: arneses
eléctricos automotrices, cables en la cavidad equivocada del conector."""
import numpy as np
import matplotlib.pyplot as plt

ocurre = 3000e-6              # errores de cruce por arnés antes de la mejora
e_visual = 0.65               # eficacia supuesta de una inspección visual
print("Antes: ocurrencia 3 000 ppm y dos inspecciones visuales")
for k in (1, 2, 3):
    escape = ocurre * (1 - e_visual) ** k
    print(f"  {k} inspección(es) independientes: {escape * 1e6:7.1f} ppm"
          " al cliente")

# Después: guía luminosa de cavidades (baja la ocurrencia) y prueba
# eléctrica del 100 % con bloqueo (detecta y retiene el arnés)
ocurre2, e_prueba = 400e-6, 0.9999
escape2 = ocurre2 * (1 - e_prueba)
print(f"Después: ocurrencia 400 ppm y prueba eléctrica: "
      f"{escape2 * 1e6:.2f} ppm al cliente")
red = ocurre * (1 - e_visual) ** 2 / escape2
print(f"Reducción: {red:,.0f} veces".replace(",", " "))

k = np.arange(0, 6)
fig, ax = plt.subplots(figsize=(6, 2.8))
for e, est in ((0.6, ":"), (0.65, "-"), (0.8, "--"), (0.9, "-.")):
    ax.plot(k, ocurre * (1 - e) ** k * 1e6, est, color="black",
            marker="o", ms=3, lw=1, label=f"inspección visual, eficacia {e}")
ax.axhline(escape2 * 1e6, color="0.4", lw=1.6,
           label="guía luminosa + prueba eléctrica")
ax.set_yscale("log")
ax.set_xlabel("número de inspecciones visuales seguidas", fontsize=7)
ax.set_ylabel("ppm que llegan al cliente", fontsize=7)
ax.set_ylim(0.004, 1e4)
ax.legend(fontsize=6.3, frameon=False, loc="lower left",
          bbox_to_anchor=(0, 0.22))
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap34_escapes.png", dpi=300)
