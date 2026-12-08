"""Capítulo 7. Técnica de grupo nominal (TGN): cada participante asigna
5, 4, 3, 2 y 1 puntos a sus cinco causas más importantes. Caso: rechazos
de cajas de flores de exportación en el destino."""
import pandas as pd
import matplotlib.pyplot as plt

causas = {
    "C1": "Ruptura de la cadena de frío en el aeropuerto",
    "C2": "Hidratación insuficiente en poscosecha",
    "C3": "Humedad excesiva en el empaque",
    "C4": "Tallos fuera de la longitud especificada",
    "C5": "Botrytis no detectada en la clasificación",
    "C6": "Etiquetado incorrecto de la caja",
    "C7": "Demora entre el corte y el cuarto frío",
    "C8": "Capuchón mal colocado",
    "C9": "Cajas aplastadas en el transporte",
    "C10": "Rotación alta de clasificadores",
}
# Orden de cada participante: de la más importante (5) a la quinta (1)
rankings = {
    "P1": ["C1", "C7", "C5", "C2", "C9"],
    "P2": ["C7", "C1", "C2", "C5", "C3"],
    "P3": ["C1", "C5", "C7", "C10", "C2"],
    "P4": ["C5", "C1", "C7", "C3", "C9"],
    "P5": ["C7", "C2", "C1", "C5", "C4"],
    "P6": ["C1", "C7", "C2", "C9", "C10"],
}
filas = [(c, 5 - i) for orden in rankings.values()
         for i, c in enumerate(orden)]
votos = pd.DataFrame(filas, columns=["causa", "puntos"])
tabla = (votos.groupby("causa").puntos.agg(["sum", "count"])
         .rename(columns={"sum": "puntos", "count": "votos"})
         .reindex(causas, fill_value=0)
         .sort_values(["puntos", "votos"], ascending=False))
tabla["descripcion"] = tabla.index.map(causas)
tabla["acumulado"] = tabla.puntos.cumsum() / tabla.puntos.sum()
print(tabla[["puntos", "votos", "acumulado"]].round(2).to_string())
top = list(tabla.index[:3])
print(f"\nCausas priorizadas: {', '.join(top)} "
      f"({tabla.acumulado.iloc[2]:.0%} de los puntos)")

# Gráfico: puntos por causa, de mayor a menor; las tres primeras en gris
fig, ax = plt.subplots(figsize=(7, 3.6))
t = tabla.iloc[::-1]
ax.barh([f"{c}  {d}" for c, d in zip(t.index, t.descripcion)], t.puntos,
        color=["dimgray" if c in top else "lightgray" for c in t.index],
        edgecolor="black", lw=0.6, height=0.65)
for y, (p, v) in enumerate(zip(t.puntos, t.votos)):
    etiqueta = f"{p} pts ({v} voto{'s' if v != 1 else ''})"
    ax.text(p + 0.4, y, etiqueta, va="center", fontsize=7.5)
ax.set_xlabel("Puntos totales de la TGN")
ax.set_xlim(0, tabla.puntos.max() + 7)
ax.tick_params(axis="y", labelsize=7.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap07_tgn.png", dpi=300)
