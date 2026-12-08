"""Capítulo 5. Evaluación financiera de un proyecto: VPN, TIR, ROI y
periodo de recuperación descontado. Caso: planta de envases plásticos."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq

inversion = 70_000            # dólares, al inicio (año 0)
ahorro_anual = 52_000         # dólares por año, validados con finanzas
anios = 3
tasa = 0.12                   # tasa de descuento anual

flujos = np.array([-inversion] + [ahorro_anual] * anios, dtype=float)
t = np.arange(len(flujos))
descontados = flujos / (1 + tasa) ** t

def vpn(r):
    return (flujos / (1 + r) ** t).sum()

tir = brentq(vpn, -0.99, 5)                   # tasa con VPN = 0
roi = (flujos[1:].sum() - inversion) / inversion
acumulado = descontados.cumsum()
k = np.argmax(acumulado >= 0)                 # primer año con saldo positivo
recuperacion = (k - 1) + (-acumulado[k - 1]) / descontados[k]

print(f"VPN al {tasa:.0%} = {vpn(tasa):,.0f} dólares")
print(f"TIR = {tir:.1%}")
print(f"ROI simple a {anios} años = {roi:.0%}")
print(f"Recuperación descontada = {recuperacion:.2f} años")

# Gráfico: flujo descontado acumulado y punto de recuperación
fig, ax = plt.subplots(figsize=(7, 3.2))
ax.bar(t, descontados, color="lightgray", edgecolor="black", lw=0.6,
       label="Flujo descontado del año")
ax.plot(t, acumulado, marker="o", color="black", lw=1.6,
        label="Flujo descontado acumulado")
ax.axhline(0, color="black", lw=0.8)
ax.plot(recuperacion, 0, marker="D", color="black", ms=8)
ax.annotate(f"Recuperación: {recuperacion:.2f} años",
            xy=(recuperacion, 0), xytext=(recuperacion + 0.15, -45_000),
            fontsize=8, arrowprops=dict(arrowstyle="->", lw=0.8))
ax.annotate(f"VPN = {vpn(tasa):,.0f}", xy=(t[-1], acumulado[-1]),
            xytext=(t[-1] - 0.75, acumulado[-1] - 2_000), fontsize=8,
            ha="right", arrowprops=dict(arrowstyle="->", lw=0.8))
ax.set_xticks(t, [f"Año {i}" for i in t])
ax.set_ylabel("Dólares")
ax.yaxis.set_major_formatter(lambda v, _: f"{v:,.0f}")
ax.legend(frameon=False, fontsize=8, loc="upper left")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap05_flujo_vpn.png", dpi=300)
