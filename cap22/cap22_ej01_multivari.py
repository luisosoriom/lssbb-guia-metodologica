"""Capítulo 22. Estudio multi-vari del espesor de pared de botellas de
vidrio: 6 horas × 4 cavidades del molde × 3 botellas seguidas × 4 puntos
alrededor de cada botella. Dibuja la carta multi-vari y estima cuánto
aporta cada familia de variación (componentes de varianza).
Caso: planta de envases de vidrio."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

rng = np.random.default_rng(22)
H, C, B, P = 6, 4, 3, 4      # horas, cavidades, botellas, puntos
ef_hora = rng.normal(0, 0.015, H)
ef_cav = np.array([0.03, 0.01, -0.12, 0.02])   # la cavidad 3 sale delgada
filas = []
for h in range(H):
    for c in range(C):
        for b in range(B):
            base = 1.95 + ef_hora[h] + ef_cav[c] + rng.normal(0, 0.02)
            for p in range(P):
                filas.append((h + 1, c + 1, b + 1, p + 1,
                              round(base + rng.normal(0, 0.03), 3)))
df = pd.DataFrame(filas, columns=["hora", "cavidad", "botella", "punto",
                                  "espesor"])

# 1. Componentes de varianza (diseño anidado balanceado, método ANOVA)
g = df.espesor.mean()
m_h = df.groupby("hora").espesor.mean()
m_hc = df.groupby(["hora", "cavidad"]).espesor.mean()
m_hcb = df.groupby(["hora", "cavidad", "botella"]).espesor.mean()
sc_h = C * B * P * ((m_h - g) ** 2).sum()
sc_c = B * P * ((m_hc - m_h.reindex(m_hc.index, level=0)) ** 2).sum()
sc_b = P * ((m_hcb - m_hc.reindex(m_hcb.index.droplevel(2))
             .values) ** 2).sum()
sc_p = ((df.espesor - m_hcb.reindex(
    pd.MultiIndex.from_frame(df[["hora", "cavidad", "botella"]]))
    .values) ** 2).sum()
gl = [H - 1, H * (C - 1), H * C * (B - 1), H * C * B * (P - 1)]
cm = np.array([sc_h, sc_c, sc_b, sc_p]) / gl
var = {"dentro de la botella (posicional)": cm[3],
       "botella a botella (cíclica)": max((cm[2] - cm[3]) / P, 0),
       "cavidad a cavidad (posicional)": max((cm[1] - cm[2]) / (B * P), 0),
       "hora a hora (temporal)": max((cm[0] - cm[1]) / (C * B * P), 0)}
tot = sum(var.values())
print(f"{'Familia de variación':<36}{'Varianza':>10}{'% del total':>13}")
for k, v in var.items():
    print(f"{k:<36}{v:>10.5f}{100 * v / tot:>12.1f} %")
print(f"Medias por cavidad (mm): "
      + "  ".join(f"C{c}: {v:.3f}"
                  for c, v in df.groupby("cavidad").espesor.mean().items()))

# 2. Carta multi-vari: un panel por hora, cavidades en el eje X
fig, ax = plt.subplots(1, H, figsize=(7, 2.9), sharey=True)
for h in range(H):
    a = ax[h]
    d = df[df.hora == h + 1]
    for c in range(C):
        for b in range(B):
            v = d[(d.cavidad == c + 1) & (d.botella == b + 1)].espesor
            x = c + (b - 1) * 0.22
            a.vlines(x, v.min(), v.max(), color="0.55", lw=0.8)
            a.plot(x, v.mean(), "o", color="black", ms=2.5)
    a.plot(range(C), d.groupby("cavidad").espesor.mean(), "s-",
           color="black", ms=3, lw=0.9)
    a.axhline(1.80, color="black", ls=":", lw=0.8)
    a.set_xticks(range(C), [f"C{c + 1}" for c in range(C)])
    a.set_title(f"Hora {h + 1}", fontsize=7)
    a.tick_params(labelsize=6)
    a.spines[["top", "right"]].set_visible(False)
ax[0].set_ylabel("espesor de pared (mm)", fontsize=7)
ax[0].text(-0.4, 1.805, "mínimo 1.80", fontsize=5.5)
fig.tight_layout()
fig.savefig("cap22_multivari.png", dpi=300)
