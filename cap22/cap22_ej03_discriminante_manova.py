"""Capítulo 22. MANOVA y análisis discriminante: ¿difieren las cuatro
cavidades en el conjunto de las seis medidas?, ¿se puede identificar la
cavidad de una botella cuyo número de molde no se lee? Usa los datos de
cap22_botellas.csv (ejemplo 2). Caso: planta de envases de vidrio."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.multivariate.manova import MANOVA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.model_selection import cross_val_predict

df = pd.read_csv("cap22_botellas.csv")
X = df[["peso", "pared", "fondo", "altura", "diametro", "ovalidad"]]

# 1. MANOVA: lambda de Wilks para el efecto de la cavidad
mv = MANOVA.from_formula("peso + pared + fondo + altura + diametro"
                         " + ovalidad ~ C(cavidad)", data=df)
w = mv.mv_test().results["C(cavidad)"]["stat"].loc["Wilks' lambda"]
print(f"Lambda de Wilks = {w['Value']:.3f}  F = {w['F Value']:.2f}  "
      f"p = {w['Pr > F']:.1e}")

# 2. Discriminante lineal con validación cruzada de 10 partes
lda = LinearDiscriminantAnalysis().fit(X, df.cavidad)
print("% de separación por función:",
      np.round(100 * lda.explained_variance_ratio_, 1))
pred = cross_val_predict(LinearDiscriminantAnalysis(), X, df.cavidad,
                         cv=10)
print(pd.crosstab(df.cavidad, pred, rownames=["real"],
                  colnames=["predicha"]).to_string())
print(f"Bien clasificadas (validación cruzada): "
      f"{100 * (pred == df.cavidad).mean():.1f} %")

# 3. Una botella sin número de molde legible
nueva = pd.DataFrame([[374.2, 1.84, 3.02, 225.1, 68.1, 0.44]],
                     columns=X.columns)
prob = lda.predict_proba(nueva)[0]
print("Botella sin número: "
      + "  ".join(f"C{c}: {p:.3f}" for c, p in zip(lda.classes_, prob)))

# 4. Gráfico: botellas en las dos primeras funciones discriminantes
f = lda.transform(X)
fig, ax = plt.subplots(figsize=(7, 2.9))
marc = {1: "o", 2: "s", 3: "^", 4: "D"}
for c, m in marc.items():
    s = df.cavidad == c
    ax.scatter(f[s, 0], f[s, 1], marker=m, s=12,
               facecolor="white" if c in (1, 4) else "black",
               edgecolor="black", lw=0.6, label=f"cavidad {c}")
fn = lda.transform(nueva)[0]
ax.scatter(fn[0], fn[1], marker="*", s=120, color="0.5", edgecolor="black",
           label="botella sin número")
ax.set_xlabel("función discriminante 1", fontsize=7)
ax.set_ylabel("función discriminante 2", fontsize=7)
ax.legend(fontsize=6.5, frameon=False, loc="upper left",
          bbox_to_anchor=(1, 1))
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap22_discriminante.png", dpi=300)
