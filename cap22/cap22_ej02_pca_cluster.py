"""Capítulo 22. Componentes principales y análisis de clúster: seis
medidas de 120 botellas (30 por cavidad). Estandariza, calcula los
componentes, sus cargas y la varianza explicada; agrupa las botellas con
k-medias y elige k con la silueta. Guarda los datos en cap22_botellas.csv.
Caso: planta de envases de vidrio."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

rng = np.random.default_rng(8)
n = 30
vidrio = {1: 0.2, 2: 0.0, 3: -1.6, 4: 0.1}    # cantidad de vidrio
forma = {1: 0.0, 2: 1.8, 3: 0.2, 4: -0.1}     # deformación del cuerpo
filas = []
for c in range(1, 5):
    g = vidrio[c] + rng.normal(0, 0.6, n)
    f = forma[c] + rng.normal(0, 0.6, n)
    filas.append(pd.DataFrame({
        "cavidad": c,
        "peso": 380 + 4.0 * g + rng.normal(0, 1.2, n),
        "pared": 1.95 + 0.07 * g + rng.normal(0, 0.025, n),
        "fondo": 3.20 + 0.12 * g + rng.normal(0, 0.05, n),
        "altura": 225.0 + 0.10 * f + rng.normal(0, 0.15, n),
        "diametro": 68.0 + 0.25 * f + rng.normal(0, 0.10, n),
        "ovalidad": 0.40 + 0.18 * f + rng.normal(0, 0.06, n)}))
df = pd.concat(filas, ignore_index=True).round(3)
df.to_csv("cap22_botellas.csv", index=False)
X = df.drop(columns="cavidad")

# 1. Correlaciones y componentes principales sobre datos estandarizados
print("Correlaciones:")
print(X.corr().round(2).to_string())
Z = StandardScaler().fit_transform(X)
pca = PCA().fit(Z)
print("\nValores propios:", np.round(pca.explained_variance_, 2))
print("% de varianza:   ",
      np.round(100 * pca.explained_variance_ratio_, 1))
cargas = pd.DataFrame(pca.components_[:2].T, index=X.columns,
                      columns=["CP1", "CP2"])
print("\nCargas de los dos primeros componentes:")
print(cargas.round(2).to_string())
pts = pca.transform(Z)[:, :2]

# 2. Clúster con k-medias: silueta para k = 2 a 6
sil = {}
for k in range(2, 7):
    et = KMeans(k, n_init=10, random_state=1).fit_predict(Z)
    sil[k] = silhouette_score(Z, et)
k_opt = max(sil, key=sil.get)
print("\nSilueta:", {k: round(v, 3) for k, v in sil.items()},
      f"-> k = {k_opt}")
df["grupo"] = KMeans(k_opt, n_init=10, random_state=1).fit_predict(Z) + 1
print(pd.crosstab(df.grupo, df.cavidad, rownames=["grupo"],
                  colnames=["cavidad"]).to_string())

# 3. Gráficos: sedimentación, cargas y mapa de las botellas
fig, ax = plt.subplots(1, 3, figsize=(7, 2.8),
                       gridspec_kw={"width_ratios": [1, 1, 1.5]})
ax[0].plot(range(1, 7), pca.explained_variance_, "o-", color="black",
           ms=4)
ax[0].axhline(1, color="black", ls=":", lw=0.8)
ax[0].set_xlabel("componente", fontsize=7)
ax[0].set_ylabel("valor propio", fontsize=7)
ax[0].set_title("(a) Sedimentación", fontsize=7.5)
dy = {"peso": -0.07, "pared": 0.0, "fondo": 0.06, "altura": -0.05,
      "diametro": 0.06, "ovalidad": -0.04}
for v in X.columns:
    x, y = cargas.loc[v]
    ax[1].annotate("", (x, y), (0, 0),
                   arrowprops=dict(arrowstyle="->", lw=0.7))
    ax[1].text(x + 0.03, y + dy[v], v, fontsize=6)
ax[1].axhline(0, color="0.7", lw=0.5)
ax[1].axvline(0, color="0.7", lw=0.5)
ax[1].set_xlim(-0.1, 0.9)
ax[1].set_ylim(-0.45, 0.8)
ax[1].set_xlabel("carga en CP1", fontsize=7)
ax[1].set_ylabel("carga en CP2", fontsize=7)
ax[1].set_title("(b) Cargas", fontsize=7.5)
marc = {1: "o", 2: "s", 3: "^", 4: "D"}
for c, m in marc.items():
    s = df.cavidad == c
    ax[2].scatter(pts[s, 0], pts[s, 1], marker=m, s=10,
                  facecolor="white" if c in (1, 4) else "black",
                  edgecolor="black", lw=0.6, label=f"cav. {c}")
ax[2].set_xlabel("CP1: cantidad de vidrio", fontsize=7)
ax[2].set_ylabel("CP2: forma del cuerpo", fontsize=7)
ax[2].set_title("(c) Botellas en CP1-CP2", fontsize=7.5)
ax[2].legend(fontsize=6, frameon=False, loc="lower left", ncol=2)
ax[2].set_ylim(-6.5, 4.5)
for a in ax:
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap22_pca_cluster.png", dpi=300)
