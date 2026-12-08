"""Capítulo 16. Mapa de procesos basado en métricas (MBPM): actividades por
área y paso, ruta crítica con un paso en paralelo, métricas resumen y mapa
por carriles. Caso: pago a subcontratistas en una constructora.
PT en minutos; LT en horas de trabajo (jornada de 8 horas)."""
import textwrap
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

areas = ["Subcontratista", "Residente de obra", "Interventoría", "Compras",
         "Contabilidad", "Gerencia", "Tesorería"]
pasos = pd.DataFrame([
    (1, "Subcontratista", "Enviar cuenta de cobro y soportes", 30, 8, .55),
    (2, "Residente de obra", "Revisar que los soportes estén completos",
     10, 8, .90),
    (3, "Residente de obra", "Medir cantidades de obra en sitio", 45, 16,
     .85),
    (4, "Interventoría", "Aprobar el avance de obra", 20, 40, .90),
    (4, "Compras", "Cruzar con la orden de compra", 15, 16, .80),
    (5, "Residente de obra", "Consolidar el acta de avance", 15, 8, .92),
    (6, "Contabilidad", "Causar la factura", 15, 16, .90),
    (7, "Contabilidad", "Calcular retenciones", 10, 8, .95),
    (8, "Gerencia", "Autorizar el pago (firma semanal)", 5, 32, .97),
    (9, "Tesorería", "Programar el pago", 10, 16, .98),
    (10, "Tesorería", "Transferir y notificar", 5, 8, .99)],
    columns=["paso", "area", "actividad", "PT", "LT", "CA"])

rc = pasos.loc[pasos.groupby("paso").LT.idxmax()]     # ruta crítica
pt, lt = rc.PT.sum(), rc.LT.sum()
resumen = pd.Series({
    "PT total, ruta crítica (min)": pt,
    "LT total, ruta crítica (h)": lt,
    "LT total (días de 8 h)": lt / 8,
    "Razón de actividad (%)": 100 * pt / (lt * 60),
    "%C&A acumulado (%)": 100 * pasos.CA.prod(),
    "PT total de trabajo (min)": pasos.PT.sum()})
print(pasos.to_string(index=False))
print()
print(resumen.round(1).to_string())

# Gráfico: mapa por carriles con las métricas de cada actividad
fig, ax = plt.subplots(figsize=(7.2, 5))
n_pasos, alto = pasos.paso.max(), 1.0
for i, area in enumerate(areas):                       # carriles
    y = len(areas) - 1 - i
    ax.add_patch(Rectangle((0, y), 1.6, alto, fc="0.85", ec="black",
                           lw=0.6))
    ax.text(0.8, y + 0.5, textwrap.fill(area, 12), ha="center",
            va="center", fontsize=6.3, fontweight="bold")
    ax.plot([1.6, 1.6 + 1.5 * n_pasos], [y, y], color="black", lw=0.4)
ax.plot([1.6, 1.6 + 1.5 * n_pasos], [len(areas)] * 2, color="black", lw=0.4)
pos = {}
for _, r in pasos.iterrows():
    y = len(areas) - 1 - areas.index(r.area)
    x = 1.6 + 1.5 * (r.paso - 1) + 0.12
    critica = r.name in rc.index
    ax.add_patch(Rectangle((x, y + 0.06), 1.26, 0.88, lw=1.3 if critica
                           else 0.6, ec="black",
                           fc="white" if critica else "0.92",
                           ls="-" if critica else "--"))
    ax.text(x + 0.63, y + 0.6, textwrap.fill(r.actividad, 16),
            ha="center", va="center", fontsize=4.3)
    ax.text(x + 0.63, y + 0.17, f"{r.PT}' · {r.LT} h · {r.CA:.0%}",
            ha="center", va="center", fontsize=4.3)
    pos[r.name] = (x, y)
for k in range(1, n_pasos):                     # flechas entre pasos
    for ia in pasos.index[pasos.paso == k]:
        for ib in pasos.index[pasos.paso == k + 1]:
            (xa, ya), (xb, yb) = pos[ia], pos[ib]
            ax.annotate("", xy=(xb, yb + 0.5), xytext=(xa + 1.26, ya + 0.5),
                        arrowprops=dict(arrowstyle="-|>", lw=0.6,
                                        color="black"))
for k in range(n_pasos):                                # pasos y tiempo
    x = 1.6 + 1.5 * k
    ax.text(x + 0.75, len(areas) + 0.15, f"Paso {k + 1}", ha="center",
            fontsize=6)
    r = rc[rc.paso == k + 1].iloc[0]
    ax.text(x + 0.75, -0.35, f"{r.LT} h", ha="center", fontsize=6)
    ax.text(x + 0.75, -0.75, f"{r.PT} min", ha="center", fontsize=6)
(xa, ya), (xb, yb) = pos[1], pos[0]                     # retrabajo
ax.annotate("", xy=(xb + 0.63, yb + 0.06), xytext=(xa + 0.3, ya + 0.94),
            arrowprops=dict(arrowstyle="-|>", lw=0.7, ls="--",
                            color="black", connectionstyle="arc3,rad=-0.4"))
ax.text(xb + 1.55, yb + 0.25, "45 % se devuelve", fontsize=4.8,
        style="italic")
ax.text(1.5, -0.35, "LT", ha="right", fontsize=6, fontweight="bold")
ax.text(1.5, -0.75, "PT", ha="right", fontsize=6, fontweight="bold")
ax.text(1.6, -1.35, f"LT total = {lt} h ({lt / 8:.0f} días) · PT total = "
        f"{pt} min · Razón de actividad = {resumen.iloc[3]:.1f} % · "
        f"%C&A acumulado = {resumen.iloc[4]:.1f} %", fontsize=6.3,
        bbox=dict(fc="0.92", ec="black", lw=0.5))
ax.set_xlim(0, 1.6 + 1.5 * n_pasos + 0.1)
ax.set_ylim(-1.7, len(areas) + 0.45)
ax.axis("off")
fig.tight_layout()
fig.savefig("cap16_mbpm.png", dpi=300)
