"""Capítulo 14. Minería de procesos con un registro de eventos: variantes
del proceso, frecuencia, tiempo de ciclo y retrabajo. Caso: reclamos de
seguros de automóviles. El registro se genera con datos simulados."""
import textwrap
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

rng = np.random.default_rng(13)
R, S, E = "Registrar", "Solicitar documentos", "Recibir documentos"
A, I, P = "Asignar perito", "Inspeccionar", "Aprobar presupuesto"
F, G, X = "Reparar", "Pagar", "Rechazar"
rutas = [([R, A, I, P, F, G], .55),
         ([R, S, E, A, I, P, F, G], .20),
         ([R, A, I, "Reinspeccionar", P, F, G], .10),
         ([R, S, E, S, E, A, I, P, F, G], .08),
         ([R, A, I, X], .07)]
dias_medios = {R: .2, S: .5, E: 4.0, A: 1.5, I: 3.0, "Reinspeccionar": 4.0,
               P: 2.0, F: 6.0, G: 2.0, X: 1.0}

# 1. Registro de eventos: un renglón por caso, actividad y fecha
eventos, inicio = [], pd.Timestamp("2026-03-02")
for caso in range(1, 421):
    ruta = rutas[rng.choice(len(rutas), p=[p for _, p in rutas])][0]
    t = inicio + pd.Timedelta(days=float(rng.uniform(0, 60)))
    for act in ruta:
        t += pd.Timedelta(days=float(rng.exponential(dias_medios[act])))
        eventos.append((f"R{caso:04d}", act, t))
log = pd.DataFrame(eventos, columns=["caso", "actividad", "fecha"])

# 2. Minería: variante, duración y retrabajo de cada caso
casos = log.sort_values("fecha").groupby("caso").agg(
    variante=("actividad", " → ".join),
    inicio=("fecha", "min"), fin=("fecha", "max"),
    n_act=("actividad", "size"),
    n_unicas=("actividad", "nunique"))
casos["dias"] = (casos.fin - casos.inicio).dt.total_seconds() / 86400
casos["retrabajo"] = (casos.n_act > casos.n_unicas) | \
    casos.variante.str.contains("Reinspeccionar")
variantes = (casos.groupby("variante")
             .agg(casos=("dias", "size"), mediana_dias=("dias", "median"))
             .sort_values("casos", ascending=False))
variantes["porcentaje"] = variantes.casos / len(casos)
variantes.insert(0, "id", [f"V{i}" for i in range(1, len(variantes) + 1)])
print(f"Eventos: {len(log)}  Casos: {len(casos)}  "
      f"Variantes: {len(variantes)}")
print(variantes[["id", "casos", "porcentaje", "mediana_dias"]]
      .round(2).to_string(index=False))
print(f"\nCasos con retrabajo: {casos.retrabajo.mean():.0%}")
print(f"Mediana del ciclo: {casos.dias.median():.1f} días")
for vid, var in zip(variantes.id, variantes.index):
    print(textwrap.fill(f"{vid}: {var}", 78, subsequent_indent="    "))

# Gráfico: casos y mediana de días por variante
fig, ax = plt.subplots(figsize=(7, 3.2))
v = variantes.iloc[::-1]
con_retrabajo = set(casos.loc[casos.retrabajo, "variante"])
colores = ["dimgray" if idx in con_retrabajo else "lightgray"
           for idx in v.index]
ax.barh(v.id, v.casos, color=colores, edgecolor="black", lw=0.6,
        height=0.6)
for y, (n, p, d) in enumerate(zip(v.casos, v.porcentaje, v.mediana_dias)):
    ax.text(n + 3, y, f"{n} casos ({p:.0%}) · mediana {d:.1f} días",
            va="center", fontsize=8)
ax.set_xlabel("Número de casos")
ax.set_xlim(0, variantes.casos.max() * 1.75)
ax.set_title("Gris oscuro: variantes con retrabajo", fontsize=8,
             loc="right")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap14_variantes.png", dpi=300)
