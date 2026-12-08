"""Capítulo 22. Figuras 22.1 a 22.4: las tres familias del multi-vari,
la geometría de los componentes principales, el clúster jerárquico y
k-medias, y la idea del discriminante. Imprime además las cargas del
análisis factorial de la tabla 22.4."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage, dendrogram
from sklearn.cluster import KMeans
from sklearn.decomposition import FactorAnalysis
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(4)


def estilo(a):
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)


# Figura 22.1: carta multi-vari con una familia dominante en cada panel
casos = [("(a) Domina la posicional", 0.02, 0.02, 0.15),
         ("(b) Domina la cíclica", 0.02, 0.15, 0.02),
         ("(c) Domina la temporal", 0.15, 0.02, 0.02)]
fig, ax = plt.subplots(1, 3, figsize=(7, 2.4), sharey=True)
for a, (t, s_t, s_c, s_p) in zip(ax, casos):
    for h in range(3):
        mt = rng.normal(0, s_t * 3)
        for b in range(3):
            mb = mt + rng.normal(0, s_c * 2)
            v = mb + rng.normal(0, s_p, 4)
            x = h * 4 + b
            a.vlines(x, v.min(), v.max(), color="0.5", lw=1)
            a.plot(x, v.mean(), "o", color="black", ms=3)
        a.axvline(h * 4 + 3, color="0.85", lw=0.6)
    a.set_xticks([1, 5, 9], ["hora 1", "hora 2", "hora 3"])
    a.set_title(t, fontsize=7.5)
    estilo(a)
ax[0].set_ylabel("característica", fontsize=7)
fig.tight_layout()
fig.savefig("fig22_01_familias_multivari.png", dpi=300)
plt.close(fig)

# Figura 22.2: componentes principales como rotación de ejes
x1 = rng.normal(0, 1, 80)
x2 = 0.8 * x1 + rng.normal(0, 0.45, 80)
Z = StandardScaler().fit_transform(np.c_[x1, x2])
val, vec = np.linalg.eigh(np.cov(Z.T))
orden = val.argsort()[::-1]
val, vec = val[orden], vec[:, orden]
fig, ax = plt.subplots(1, 2, figsize=(7, 2.8))
ax[0].scatter(Z[:, 0], Z[:, 1], s=8, color="0.6")
for k, ls in [(0, "-"), (1, "--")]:
    d = vec[:, k] * (3.0 if k == 0 else 1.6)
    d = d if d[1] > 0 else -d
    ax[0].annotate("", d, -d, arrowprops=dict(arrowstyle="->", lw=1.2,
                                               ls=ls))
    ax[0].text(*(d * 1.12), f"CP{k + 1}", fontsize=7, ha="center")
ax[0].set_aspect("equal")
ax[0].set_xlabel("X1 estandarizada", fontsize=7)
ax[0].set_ylabel("X2 estandarizada", fontsize=7)
ax[0].set_title("(a) Los ejes nuevos siguen la nube", fontsize=7.5)
P = Z @ vec
ax[1].scatter(P[:, 0], P[:, 1], s=8, color="black")
lim = 1.1 * np.abs(P).max()
for a in ax:
    a.set_xlim(-lim, lim)
    a.set_ylim(-lim, lim)
    a.set_aspect("equal")
ax[1].set_xlabel(f"CP1 ({100 * val[0] / val.sum():.0f} % de la varianza)",
                 fontsize=7)
ax[1].set_ylabel(f"CP2 ({100 * val[1] / val.sum():.0f} %)", fontsize=7)
ax[1].set_title("(b) Los datos en los ejes nuevos", fontsize=7.5)
for a in ax:
    estilo(a)
fig.tight_layout()
fig.savefig("fig22_02_componentes.png", dpi=300)
plt.close(fig)

# Figura 22.3: clúster jerárquico (Ward) y k-medias
cent = np.array([[0, 0], [4, 1], [2, 4]])
D = np.vstack([c + rng.normal(0, 0.7, (8, 2)) for c in cent])
fig, ax = plt.subplots(1, 2, figsize=(7, 2.7))
dendrogram(linkage(D, "ward"), ax=ax[0], color_threshold=0,
           above_threshold_color="black", no_labels=True)
ax[0].axhline(6, color="black", ls=":", lw=0.8)
ax[0].text(150, 6.5, "corte: 3 grupos", fontsize=6.5)
ax[0].set_ylabel("distancia de unión (Ward)", fontsize=7)
ax[0].set_title("(a) Dendrograma", fontsize=7.5)
km = KMeans(3, n_init=10, random_state=0).fit(D)
for g, m in zip(range(3), ["o", "s", "^"]):
    s = km.labels_ == g
    ax[1].scatter(D[s, 0], D[s, 1], marker=m, s=14, facecolor="white",
                  edgecolor="black")
ax[1].scatter(*km.cluster_centers_.T, marker="X", s=70, color="black",
              label="centroide")
ax[1].legend(fontsize=6.5, frameon=False, loc="lower right")
ax[1].set_title("(b) k-medias con k = 3", fontsize=7.5)
for a in ax:
    estilo(a)
fig.tight_layout()
fig.savefig("fig22_03_cluster.png", dpi=300)
plt.close(fig)

# Figura 22.4: el discriminante busca la dirección que más separa
g1 = rng.multivariate_normal([0, 0], [[1, 0.8], [0.8, 1]], 60)
g2 = rng.multivariate_normal([1.2, -0.6], [[1, 0.8], [0.8, 1]], 60)
S = np.cov(np.vstack([g1 - g1.mean(0), g2 - g2.mean(0)]).T)
w = np.linalg.solve(S, g2.mean(0) - g1.mean(0))
w /= np.linalg.norm(w)
fig, ax = plt.subplots(1, 3, figsize=(7, 2.4),
                       gridspec_kw={"width_ratios": [1.2, 1, 1]})
ax[0].scatter(*g1.T, s=8, facecolor="white", edgecolor="black",
              label="grupo A")
ax[0].scatter(*g2.T, s=8, color="black", label="grupo B")
ax[0].annotate("", 2.5 * w, -2.5 * w,
               arrowprops=dict(arrowstyle="->", lw=1.2))
ax[0].text(*(2.6 * w), "dirección\ndiscriminante", fontsize=6)
ax[0].legend(fontsize=6, frameon=False, loc="upper left")
ax[0].set_title("(a) Dos grupos", fontsize=7.5)
for a, d, t in [(ax[1], np.array([1, 0]), "(b) Proyección en X1"),
                (ax[2], w, "(c) Proyección discriminante")]:
    bins = np.linspace(-4, 4, 25)
    a.hist(g1 @ d, bins, color="white", edgecolor="black", lw=0.6)
    a.hist(g2 @ d, bins, color="0.3", edgecolor="black", lw=0.6,
           alpha=0.8)
    a.set_title(t, fontsize=7.5)
    a.set_yticks([])
for a in ax:
    estilo(a)
fig.tight_layout()
fig.savefig("fig22_04_discriminante.png", dpi=300)
plt.close(fig)

# Tabla 22.4: análisis factorial de una encuesta de 8 preguntas
n = 200
serv, prod = rng.normal(0, 1, n), rng.normal(0, 1, n)
preg = {"P1 amabilidad": serv, "P2 rapidez de respuesta": serv,
        "P3 seguimiento del pedido": serv, "P4 solución de reclamos": serv,
        "P5 resistencia del envase": prod, "P6 acabado": prod,
        "P7 uniformidad del color": prod, "P8 cumplimiento de medidas": prod}
E = pd.DataFrame({k: 0.8 * v + rng.normal(0, 0.6, n)
                  for k, v in preg.items()})
fa = FactorAnalysis(2, rotation="varimax", random_state=0)
fa.fit(StandardScaler().fit_transform(E))
L = fa.components_.T
L = L * np.sign(L.sum(axis=0))             # signos positivos para leer
print(pd.DataFrame(L, index=E.columns,
                   columns=["Factor 1", "Factor 2"]).round(2).to_string())
