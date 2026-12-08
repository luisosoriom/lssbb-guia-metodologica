"""Capítulo 15. Ruta crítica (CPM), estimación PERT y diagrama de Gantt del
cronograma de un proyecto DMAIC. Caso: laboratorio farmacéutico.
Duraciones en semanas: optimista (a), más probable (m) y pesimista (b)."""
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import norm

act = pd.DataFrame([
    ("A", "Charter y SIPOC", "", 1, 2, 3),
    ("B", "Plan de recolección de datos", "A", 1, 1, 2),
    ("C", "Estudio del sistema de medición", "B", 1, 2, 4),
    ("D", "Recolección de datos de línea base", "B", 2, 4, 6),
    ("E", "Análisis de capacidad", "C,D", 1, 1, 2),
    ("F", "Análisis de causas raíz", "E", 2, 3, 6),
    ("G", "Diseño de soluciones", "F", 1, 2, 3),
    ("H", "Validación regulatoria del cambio", "G", 2, 4, 8),
    ("I", "Capacitación del personal", "G", 1, 1, 2),
    ("J", "Piloto", "H,I", 2, 3, 4),
    ("K", "Plan de control y cierre", "J", 1, 2, 3)],
    columns=["id", "actividad", "pred", "a", "m", "b"]).set_index("id")
act["te"] = (act.a + 4 * act.m + act.b) / 6        # duración esperada PERT
act["var"] = ((act.b - act.a) / 6) ** 2            # varianza PERT
pred = {i: [p for p in s.split(",") if p] for i, s in act.pred.items()}

# Pasada hacia adelante: inicio (ES) y fin (EF) más tempranos
for i in act.index:
    act.loc[i, "ES"] = max([act.loc[p, "EF"] for p in pred[i]], default=0)
    act.loc[i, "EF"] = act.loc[i, "ES"] + act.loc[i, "te"]
T = act.EF.max()
# Pasada hacia atrás: fin (LF) e inicio (LS) más tardíos
for i in act.index[::-1]:
    suc = [j for j in act.index if i in pred[j]]
    act.loc[i, "LF"] = min([act.loc[j, "LS"] for j in suc], default=T)
    act.loc[i, "LS"] = act.loc[i, "LF"] - act.loc[i, "te"]
act["holgura"] = (act.LS - act.ES).round(2)
critica = act[act.holgura == 0]

sigma = critica["var"].sum() ** 0.5
meta = 24
z = (meta - T) / sigma
print(act[["te", "ES", "EF", "LS", "LF", "holgura"]].round(2)
      .to_string())
print(f"\nRuta crítica: {' → '.join(critica.index)}")
print(f"Duración esperada: {T:.2f} semanas   Desviación: {sigma:.2f}")
print(f"P(terminar en {meta} semanas o menos) = P(Z ≤ {z:.2f}) "
      f"= {norm.cdf(z):.1%}")
print(f"Semanas para 90 % de confianza: {T + norm.ppf(0.9) * sigma:.1f}")

# Gráfico: Gantt con la ruta crítica y la holgura de cada actividad
fig, ax = plt.subplots(figsize=(7, 4))
for y, (i, r) in enumerate(act.iloc[::-1].iterrows()):
    es_critica = r.holgura == 0
    ax.barh(y, r.te, left=r.ES, height=0.6, edgecolor="black", lw=0.6,
            color="dimgray" if es_critica else "white",
            hatch="" if es_critica else "///")
    if r.holgura > 0:
        ax.barh(y, r.holgura, left=r.EF, height=0.2, color="lightgray",
                edgecolor="gray", lw=0.4)
ax.set_yticks(range(len(act)))
ax.set_yticklabels([f"{i}. {a}" for i, a in
                    zip(act.index[::-1], act.actividad[::-1])], fontsize=7)
ax.axvline(T, color="black", ls="--", lw=0.8)
ax.axvline(meta, color="black", ls=":", lw=0.8)
ax.text(T, len(act) - 0.3, f" fin esperado\n {T:.1f} sem", fontsize=7,
        ha="right", va="bottom")
ax.text(meta, len(act) - 0.3, f" meta\n {meta} sem", fontsize=7,
        va="bottom")
ax.set_xlabel("Semanas desde el inicio del proyecto")
ax.set_ylim(-0.6, len(act) + 0.9)
ax.set_title("Gris oscuro: ruta crítica · barra delgada: holgura",
             fontsize=8, loc="left")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap15_gantt.png", dpi=300)
