"""Capítulo 29. Plegado (fold-over) sobre el factor A: una segunda
fracción de 16 corridas con el signo de A invertido separa las
interacciones de A de sus alias. Caso: línea de pintura en polvo."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

d1 = pd.read_csv("cap29_cribado.csv")          # primera fracción (ej. 1)
rng = np.random.default_rng(291)
d2 = d1[list("ABCDEF")].copy()
d2["A"] = -d2["A"]                             # plegado: se invierte A
mu = (13.0 + 0.80 * d2.A + 0.60 * d2.B + 0.45 * d2.D
      + 0.40 * d2.A * d2.B - 0.70 + 0.10)      # +0.10: otro día (bloque)
d2["y"] = (mu + rng.normal(0, 0.25, 16)).round(2)


def efecto(df, cols):
    s = np.prod([df[c] for c in cols], axis=0)
    return df.y[s == 1].mean() - df.y[s == -1].mean()


# l1: la columna en la fracción 1 estima (término con A) + (alias).
# En la fracción 2, E y F conservan sus columnas pero A cambió de
# signo, así que la misma columna estima (término con A) - (alias):
# término con A = (l1 + l2) / 2; su alias sin A = (l1 - l2) / 2
pares = [("A", "BCE"), ("AB", "CE"), ("AC", "BE"), ("AD", "EF"),
         ("AE", "BC"), ("AF", "DE")]
filas = []
for con_a, sin_a in pares:
    l1, l2 = efecto(d1, con_a), efecto(d2, con_a)
    filas.append((f"{con_a} = {sin_a}", l1, l2, (l1 + l2) / 2,
                  (l1 - l2) / 2))
t = pd.DataFrame(filas, columns=["cadena", "l1", "l2",
                                 "con A", "alias"])
print(t.round(3).to_string(index=False))
print(f"Diferencia entre fracciones (bloque): "
      f"{d2.y.mean() - d1.y.mean():.3f} MPa")

fig, ax = plt.subplots(figsize=(7, 2.6))
x = np.arange(len(t))
ax.bar(x - 0.2, t["con A"], 0.4, color="0.35", label="término con A")
ax.bar(x + 0.2, t["alias"], 0.4, color="white", edgecolor="black",
       hatch="///", label="su alias sin A")
ax.axhline(0, color="black", lw=0.6)
ax.set_xticks(x, [f"{a}  |  {b}" for a, b in pares])
ax.set_ylabel("efecto separado (MPa)", fontsize=7)
ax.legend(fontsize=6.5, frameon=False)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap29_plegado.png", dpi=300)
d2.to_csv("cap29_plegado.csv", index=False)
