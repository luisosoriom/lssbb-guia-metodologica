"""Capítulo 6. Diagnóstico de la etapa de desarrollo de un equipo
(Tuckman) con una encuesta de 12 ítems y estilo de liderazgo sugerido.
Caso: equipo de proyecto en un centro de contacto de telecomunicaciones."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 7 integrantes x 12 ítems (escala 1 a 5); 3 ítems por etapa, en orden:
# formación, conflicto, normalización, desempeño
respuestas = np.array([
    [3, 4, 3, 4, 5, 4, 3, 2, 3, 2, 2, 3],
    [3, 3, 2, 4, 4, 5, 2, 3, 2, 2, 1, 2],
    [4, 3, 3, 5, 4, 4, 3, 3, 2, 3, 2, 2],
    [2, 3, 3, 3, 4, 3, 3, 2, 3, 2, 3, 2],
    [3, 4, 4, 4, 5, 4, 2, 2, 3, 2, 2, 2],
    [3, 2, 3, 4, 3, 4, 3, 3, 2, 3, 2, 3],
    [4, 3, 3, 3, 4, 4, 2, 3, 3, 2, 2, 2],
])
etapas = ["Formación", "Conflicto", "Normalización", "Desempeño"]
estilo = {"Formación": "Dirigir", "Conflicto": "Persuadir",
          "Normalización": "Participar", "Desempeño": "Delegar"}

puntaje = pd.DataFrame(respuestas.reshape(7, 4, 3).mean(axis=2),
                       columns=etapas)
equipo = puntaje.mean()
etapa = equipo.idxmax()
acuerdo = (puntaje.idxmax(axis=1) == etapa).mean()

print(equipo.round(2).to_string())
print(f"\nEtapa dominante: {etapa}")
print(f"Integrantes que la ubican como su etapa más alta: {acuerdo:.0%}")
print(f"Estilo de liderazgo sugerido: {estilo[etapa]}")

# Gráfico: puntaje del equipo por etapa y respuesta de cada integrante
fig, ax = plt.subplots(figsize=(7, 3.4))
x = np.arange(len(etapas))
ax.bar(x, equipo, color=["dimgray" if e == etapa else "lightgray"
                         for e in etapas], edgecolor="black", lw=0.6,
       width=0.6, label="Promedio del equipo")
for i, e in enumerate(etapas):
    ax.scatter(np.full(7, i) + np.linspace(-0.18, 0.18, 7), puntaje[e],
               s=14, color="black", zorder=3,
               label="Integrante" if i == 0 else None)
    ax.text(i, 1.15, f"{equipo[e]:.2f}", ha="center", fontsize=8,
            color="white" if e == etapa else "black")
ax.set_xticks(x, etapas)
ax.set_ylim(1, 5.4)
ax.set_ylabel("Puntaje (1 a 5)")
ax.annotate(f"Etapa dominante\nEstilo: {estilo[etapa].lower()}",
            xy=(1, equipo[etapa]), xytext=(2.0, 4.5), fontsize=8,
            arrowprops=dict(arrowstyle="->", lw=0.8))
ax.legend(frameon=False, fontsize=8, loc="upper left")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap06_etapa_tuckman.png", dpi=300)
