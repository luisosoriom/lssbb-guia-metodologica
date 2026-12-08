"""Capítulo 31. Costo-beneficio del despliegue en tres plantas: flujos,
VPN, TIR, recuperación y análisis de sensibilidad (gráfico de tornado).
Caso: cartón corrugado."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq

base = dict(efecto=3.35,      # reducción del rechazo (pp), del piloto
            transf=0.80,      # fracción del efecto en las plantas 2 y 3
            costo_m2=0.09,    # USD netos por m² rechazado
            volumen=2.4,      # millones de m² por planta y mes
            recurrente=12e3,  # USD por planta y año
            inversion=270e3)  # USD en el año 0
TASA = 0.12


def flujos(p):
    ahorro = p["efecto"] / 100 * p["volumen"] * 1e6 * 12 * p["costo_m2"]
    p1 = ahorro - p["recurrente"]                   # planta piloto
    p23 = ahorro * p["transf"] - p["recurrente"]    # plantas 2 y 3
    año1 = p1 + 2 * 0.5 * p23                       # entran a mitad de año
    return np.array([-p["inversion"], año1, p1 + 2 * p23, p1 + 2 * p23])


def usd(x):                                         # miles con espacio
    return f"{x:,.0f}".replace(",", " ")


def vpn(f, i=TASA):
    return sum(x / (1 + i) ** t for t, x in enumerate(f))


f = flujos(base)
tir = brentq(lambda i: vpn(f, i), 0.0, 5.0)
acum = np.cumsum(f)
k = np.argmax(acum >= 0)                            # año en que se recupera
recup = k - 1 + -acum[k - 1] / f[k]
print("Flujos (USD):", "  ".join(usd(x) for x in f))
print(f"VPN al 12 % = {usd(vpn(f))} USD   TIR = {tir:.1%}")
print(f"Recuperación simple = {recup:.2f} años   "
      f"ROI a 3 años = {(f[1:].sum() + f[0]) / -f[0]:.0%}")

# Sensibilidad de un factor a la vez: valor bajo y alto de cada supuesto
rangos = {"efecto": (2.67, 4.03), "transf": (0.60, 1.00),
          "costo_m2": (0.07, 0.10), "volumen": (2.1, 2.6),
          "recurrente": (18e3, 9e3), "inversion": (330e3, 250e3)}
filas = []
for k_, (bajo, alto) in rangos.items():
    v = [vpn(flujos({**base, k_: x})) for x in (bajo, alto)]
    filas.append((k_, v[0], v[1]))
filas.sort(key=lambda r: abs(r[2] - r[1]))
for k_, v0, v1 in filas[::-1]:
    print(f"  {k_:<11} VPN de {usd(v0):>9} a {usd(v1):>9}")

nombres = {"efecto": "efecto del piloto (pp)", "transf": "transferencia",
           "costo_m2": "costo por m²", "volumen": "volumen",
           "recurrente": "costo recurrente", "inversion": "inversión"}
fig, ax = plt.subplots(figsize=(6, 2.6))
v0 = vpn(f) / 1e3
for j, (k_, a, b) in enumerate(filas):
    ax.barh(j, a / 1e3 - v0, left=v0, color="0.45", height=0.6)
    ax.barh(j, b / 1e3 - v0, left=v0, color="white", ec="black",
            height=0.6)
ax.axvline(v0, color="black", lw=0.8)
ax.axvline(0, color="black", lw=0.8, ls=":")
ax.set_yticks(range(len(filas)), [nombres[r[0]] for r in filas])
ax.set_xlabel("VPN al 12 % (miles de USD); gris: valor bajo, "
              "blanco: valor alto", fontsize=7)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap31_tornado.png", dpi=300)
