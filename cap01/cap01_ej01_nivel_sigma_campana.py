"""Capítulo 1. Nivel sigma, DPMO y ubicación del caso en la campana.
Convención: nivel sigma de corto plazo con desplazamiento de 1.5."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

DESPLAZAMIENTO = 1.5

def dpmo_desde_sigma(nivel_sigma, desplazamiento=DESPLAZAMIENTO):
    """DPMO esperado (una cola) para un nivel sigma de corto plazo."""
    return norm.sf(nivel_sigma - desplazamiento) * 1_000_000

def sigma_desde_dpmo(dpmo, desplazamiento=DESPLAZAMIENTO):
    """Nivel sigma de corto plazo a partir del DPMO observado."""
    return norm.isf(dpmo / 1_000_000) + desplazamiento

print("Nivel sigma | DPMO con 1.5σ | DPMO sin desplazamiento")
for s in range(1, 7):
    con = dpmo_desde_sigma(s)
    sin = norm.sf(s) * 1_000_000
    print(f"{s:>11} | {con:>13,.1f} | {sin:>23,.4f}")

# Caso del capítulo: unidad de crédito de un banco mediano
oportunidades_mes = 2_400 * 6
casos = {"Antes": 1_152, "Piloto": 288}          # defectos en el mes
for etapa, defectos in casos.items():
    dpmo = defectos / oportunidades_mes * 1_000_000
    print(f"\n{etapa}: DPMO = {dpmo:,.0f} | z = {norm.isf(dpmo / 1e6):.2f}"
          f" | nivel sigma = {sigma_desde_dpmo(dpmo):.2f}")

# Ubicación del resultado en la campana de Gauss (una cola, la derecha)
z_antes = norm.isf(casos["Antes"] / oportunidades_mes)
z_piloto = norm.isf(casos["Piloto"] / oportunidades_mes)
x = np.linspace(-4, 4, 800)
y = norm.pdf(x)
fig, ax = plt.subplots(figsize=(7, 3.2))
ax.plot(x, y, color="black", lw=1.6)
ax.fill_between(x, y, where=(x >= z_antes) & (x < z_piloto),
                color="lightgray")
ax.fill_between(x, y, where=x >= z_piloto, color="dimgray")
for z, etapa, alto in [(z_antes, "Antes", 0.36), (z_piloto, "Piloto", 0.22)]:
    ax.axvline(z, color="black", ls="--", lw=1)
    texto = f"{etapa}: z = {z:.2f}\nnivel sigma = {z + DESPLAZAMIENTO:.2f}"
    ax.annotate(texto, xy=(z, alto), xytext=(z_piloto + 0.3, alto),
                fontsize=8, va="center",
                arrowprops=dict(arrowstyle="->", lw=0.8))
nota = ("Gris claro + oscuro:\n8 % con defecto (antes)\n\n"
        "Gris oscuro:\n2 % con defecto (piloto)")
ax.text(-4, 0.22, nota, fontsize=8, va="center")
ax.set_xlabel("z de la normal estándar")
ax.set_ylabel("Densidad")
ax.set_ylim(0, 0.45)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap01_campana_banco.png", dpi=300)

