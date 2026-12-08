"""Capítulo 16. Matriz X-Y (matriz de causa y efecto): priorización de las
entradas del proceso (X) según su relación con las salidas (Y) ponderadas
por su importancia. Caso: pago a subcontratistas en una constructora."""
import textwrap
import pandas as pd
import matplotlib.pyplot as plt

salidas = {"Días hasta el pago": 10, "Pagos con error": 7,
           "Cuentas devueltas": 5}              # Y y su peso (1 a 10)
entradas = {                                    # relación 0, 1, 3 o 9
    "Soportes incompletos": [9, 3, 9],
    "Firma semanal de gerencia": [9, 0, 0],
    "Disponibilidad de interventoría": [9, 0, 1],
    "Formato de cuenta no estándar": [3, 3, 9],
    "Retenciones calculadas a mano": [1, 9, 1],
    "Diferencias con la orden de compra": [3, 3, 3],
    "Medición en sitio": [3, 1, 3],
    "Fecha de corte de pagos": [3, 0, 0]}
pesos = pd.Series(salidas)
m = pd.DataFrame(entradas, index=pesos.index).T
m["Puntaje"] = m[pesos.index] @ pesos
m = m.sort_values("Puntaje", ascending=False)
m["% acumulado"] = (100 * m.Puntaje.cumsum() / m.Puntaje.sum()).round(1)
print(m.set_axis(["Días", "Errores", "Devueltas", "Puntaje", "% acum."],
                axis=1).to_string())

# Gráfico: matriz con las relaciones dentro de las celdas y el puntaje
fig, ax = plt.subplots(figsize=(7, 3.9))
ny, nx = len(pesos), len(m)
for j, (x, fila) in enumerate(m.iterrows()):
    y0 = nx - 1 - j
    for i, s in enumerate(pesos.index):
        ax.add_patch(plt.Rectangle((i, y0), 1, 1, fill=False, lw=0.6))
        v = fila[s]
        ax.text(i + .5, y0 + .5, "" if v == 0 else f"{v:g}", ha="center",
                va="center", fontsize=8, fontweight="bold" if v == 9
                else None)
    ax.text(-0.1, y0 + .5, x, ha="right", va="center", fontsize=7)
    ancho = 3.2 * fila.Puntaje / m.Puntaje.max()
    vital = fila["% acumulado"] <= 80 or j == 0
    ax.add_patch(plt.Rectangle((ny + .2, y0 + .15), ancho, .7,
                               fc="0.45" if vital else "white",
                               ec="black", lw=0.6,
                               hatch="" if vital else "///"))
    ax.text(ny + .3 + ancho, y0 + .5, f"{fila.Puntaje:g} "
            f"({fila['% acumulado']:.0f} %)", va="center", fontsize=6.5)
for i, (s, w) in enumerate(pesos.items()):
    ax.text(i + .5, nx + .1, f"{textwrap.fill(s, 10)}\npeso {w}",
            ha="center", va="bottom", fontsize=6.3)
ax.text(ny + .2, nx + .1, "Puntaje (% acumulado)\ngris: X prioritarias "
        "(≈ 80 %)", va="bottom", fontsize=6.5)
ax.set_xlim(-4.8, ny + 5.0)
ax.set_ylim(-0.2, nx + 1.6)
ax.axis("off")
fig.tight_layout()
fig.savefig("cap16_matriz_xy.png", dpi=300)
