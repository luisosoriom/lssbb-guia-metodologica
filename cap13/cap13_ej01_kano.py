"""Capítulo 13. Clasificación de Kano a partir de un cuestionario con una
pregunta funcional y otra disfuncional por atributo, y coeficientes de
satisfacción (Better) e insatisfacción (Worse) de Berger et al. (1993).
Caso: tienda en línea de artículos para el hogar."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Respuestas: 1 Me gusta, 2 Lo espero, 3 Me es indiferente,
# 4 Lo tolero, 5 Me disgusta. Tabla de evaluación (funcional x disfuncional)
TABLA = ["QAAAO", "RIIIM", "RIIIM", "RIIIM", "RRRRQ"]
rng = np.random.default_rng(12)
# Pares (funcional, disfuncional) típicos de cada atributo y su probabilidad
perfiles = {
    "Entrega en la fecha prometida": ([(2, 5), (1, 5), (3, 5), (3, 3)],
                                      [.60, .22, .10, .08]),
    "Producto sin daños al llegar": ([(2, 5), (1, 5), (3, 4), (3, 3)],
                                     [.65, .20, .08, .07]),
    "Rastreo del pedido en tiempo real": ([(1, 5), (1, 3), (2, 5), (3, 3)],
                                          [.50, .22, .20, .08]),
    "Devolución gratuita en 30 días": ([(1, 5), (2, 5), (1, 3), (3, 3)],
                                       [.45, .23, .22, .10]),
    "Aviso con ventana de 2 horas": ([(1, 3), (1, 4), (1, 5), (3, 3)],
                                     [.52, .18, .18, .12]),
    "Empaque con marca personalizada": ([(3, 3), (1, 3), (3, 4)],
                                        [.70, .15, .15]),
}
N = 80                                          # clientes encuestados
filas = []
for atributo, (pares, prob) in perfiles.items():
    elegidos = rng.choice(len(pares), size=N, p=prob)
    for k in elegidos:
        f, d = pares[k]
        filas.append((atributo, TABLA[f - 1][d - 1]))
r = pd.DataFrame(filas, columns=["atributo", "cat"])
conteo = (pd.crosstab(r.atributo, r.cat)
          .reindex(columns=list("AOMIRQ"), fill_value=0)
          .reindex(perfiles))
conteo["categoria"] = conteo[list("AOMI")].idxmax(axis=1)
base = conteo[list("AOMI")].sum(axis=1)
conteo["better"] = (conteo.A + conteo.O) / base
conteo["worse"] = -(conteo.O + conteo.M) / base
print(conteo.round(2).to_string())

# Gráfico: Better frente a |Worse|, con los cuadrantes de Kano
nombres = {"A": "Atractivo", "O": "Desempeño", "M": "Básico",
           "I": "Indiferente"}
fig, ax = plt.subplots(figsize=(7, 4.2))
ax.axhline(0.5, color="gray", lw=0.8, ls="--")
ax.axvline(0.5, color="gray", lw=0.8, ls="--")
for x, y, t in [(0.25, 0.97, "Atractivos"), (0.75, 0.97, "Desempeño"),
                (0.75, 0.03, "Básicos"), (0.25, 0.03, "Indiferentes")]:
    ax.text(x, y, t, ha="center", va="center", fontsize=9,
            style="italic", color="dimgray")
ajuste = {  # desplazamiento de cada etiqueta (puntos), alineación
    "Entrega en la fecha prometida": (-6, 10, "right", "bottom"),
    "Producto sin daños al llegar": (-6, -8, "right", "top"),
    "Rastreo del pedido en tiempo real": (-6, 10, "right", "bottom"),
    "Devolución gratuita en 30 días": (-6, -8, "right", "top"),
}
for atributo, fila in conteo.iterrows():
    x, y = -fila.worse, fila.better
    dx, dy, ha, va = ajuste.get(atributo, (6, -4, "left", "top"))
    ax.plot(x, y, "o", color="black", ms=6)
    ax.annotate(f"{atributo}\n({nombres[fila.categoria]})", (x, y),
                xytext=(dx, dy), textcoords="offset points",
                fontsize=7.2, ha=ha, va=va)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.set_xlabel("|Worse|: insatisfacción si el atributo falta")
ax.set_ylabel("Better: satisfacción si el atributo está")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap13_kano.png", dpi=300)
