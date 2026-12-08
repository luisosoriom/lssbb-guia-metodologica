"""Capítulo 5, figura 5.1. Perfil del VPN de dos proyectos excluyentes:
cómo cambia el VPN con la tasa de descuento, dónde está la TIR de cada
uno y en qué tasa se cruzan sus curvas."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq

proyectos = {"A": (20, 12), "B": (100, 50)}   # inversión, ahorro anual
AÑOS = 3


def vpn(tasa, inversion, ahorro):
    return -inversion + sum(ahorro / (1 + tasa) ** t
                            for t in range(1, AÑOS + 1))


tasas = np.linspace(0, 0.45, 200)
fig, ax = plt.subplots(figsize=(7, 3.8))
estilos = {"A": dict(color="black", ls="--"), "B": dict(color="black")}
texto_tir = {"A": (38, 9), "B": (16, -14)}      # posición de cada etiqueta
for nombre, (inv, ahorro) in proyectos.items():
    ax.plot(tasas * 100, [vpn(r, inv, ahorro) for r in tasas], lw=1.8,
            label=f"Proyecto {nombre}", **estilos[nombre])
    tir = brentq(vpn, 0, 2, args=(inv, ahorro))
    ax.plot(tir * 100, 0, "o", color="white", mec="black", ms=7)
    ax.annotate(f"TIR {nombre} = {tir:.1%}", xy=(tir * 100, 0),
                xytext=texto_tir[nombre], ha="center", fontsize=8,
                arrowprops=dict(arrowstyle="->", lw=0.7))
cruce = brentq(lambda r: vpn(r, *proyectos["B"]) - vpn(r, *proyectos["A"]),
               0.01, 0.4)
ax.axvline(cruce * 100, color="gray", lw=0.8, ls=":")
ax.text(cruce * 100 + 0.6, 38, f"Cruce: {cruce:.1%}", fontsize=8)
ax.axvline(10, color="gray", lw=0.8, ls="-.")
ax.text(10.6, 38, "Tasa de la\nempresa: 10 %", fontsize=8, va="top")
for nombre, (inv, ahorro) in proyectos.items():   # VPN a la tasa de 10 %
    v10 = vpn(0.10, inv, ahorro)
    ax.plot(10, v10, "s", color="black", ms=5)
    ax.text(9.4, v10 - 1.2, f"{v10:.1f}", ha="right", va="top", fontsize=8)
ax.axhline(0, color="black", lw=0.8)
ax.set_xlabel("Tasa de descuento (%)")
ax.set_ylabel("VPN (miles de dólares)")
ax.set_ylim(-25, 52)
ax.legend(frameon=False, fontsize=8, loc="upper right")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap05_perfil_vpn.png", dpi=300)
