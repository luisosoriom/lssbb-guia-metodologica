"""Capítulo 36. Diseño de parámetros de Taguchi con arreglo cruzado:
arreglo interno L8 (factores de control) por arreglo externo de 4
condiciones de ruido, razón S/N nominal es mejor, tabla de respuesta,
ANOVA con porcentaje de contribución, predicción aditiva, optimización
en dos pasos y confirmación. Caso: gotero autocompensado (2.00 L/h)."""
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt

rng = np.random.default_rng(144)
# Arreglo ortogonal L8(2^7), niveles 1 y 2. A (dureza de la membrana,
# 50/70 Shore A) en la columna 1, B (ancho del laberinto, 0.8/1.0 mm)
# en la 2 y C (profundidad de la cámara, 0.6/0.9 mm) en la 4. Las
# columnas 3, 5, 6 y 7 recogen A×B, A×C, B×C y A×B×C.
L8 = np.array([[1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 2, 2, 2, 2],
               [1, 2, 2, 1, 1, 2, 2], [1, 2, 2, 2, 2, 1, 1],
               [2, 1, 2, 1, 2, 1, 2], [2, 1, 2, 2, 1, 2, 1],
               [2, 2, 1, 1, 2, 2, 1], [2, 2, 1, 2, 1, 1, 2]])
cols = {"A": 0, "B": 1, "AxB": 2, "C": 3, "AxC": 4, "BxC": 5, "e": 6}
# Arreglo externo: N1 (1 bar, 15 °C), N2 (3 bar, 15 °C),
# N3 (1 bar, 40 °C), N4 (3 bar, 40 °C), codificados -1 y +1
ruido = [(-1, -1), (1, -1), (-1, 1), (1, 1)]


def caudal(a, b, c, p, t):
    """Modelo físico simulado del prototipo (desconocido por el equipo)."""
    media = 1.95 - 0.06 * a + 0.12 * b + 0.02 * c
    pend_p = 0.10 - 0.05 * a - 0.03 * c + 0.01 * a * c
    pend_t = 0.04 - 0.025 * a
    return media + pend_p * p + pend_t * t + rng.normal(0, 0.008)


cod = 2 * L8 - 3                               # nivel 1 -> -1, 2 -> +1
y = np.array([[caudal(r[0], r[1], r[3], p, t) for p, t in ruido]
              for r in cod]).round(3)
media = y.mean(axis=1)
s = y.std(axis=1, ddof=1)
sn = 10 * np.log10(media**2 / s**2)
d = pd.DataFrame(y, columns=["N1", "N2", "N3", "N4"])
d.insert(0, "C", L8[:, 3])
d.insert(0, "B", L8[:, 1])
d.insert(0, "A", L8[:, 0])
d["media"], d["s"], d["S/N"] = media, s, sn
print(d.round(3).to_string(index=False))
d.round(3).to_csv("cap36_l8.csv", index=False)  # para la hoja de cálculo

print("\nTabla de respuesta (promedio por nivel):")
print("Factor   S/N n1  S/N n2   delta   media n1  media n2")
for f in "ABC":
    j = cols[f]
    a1, a2 = sn[L8[:, j] == 1].mean(), sn[L8[:, j] == 2].mean()
    m1, m2 = media[L8[:, j] == 1].mean(), media[L8[:, j] == 2].mean()
    print(f"  {f}     {a1:7.2f} {a2:7.2f} {a2 - a1:7.2f}"
          f"    {m1:7.3f}   {m2:7.3f}")

print("\nANOVA de la S/N (columnas con menos de 1 % agrupadas como error):")
sc = {k: (sn[L8[:, j] == 2].sum() - sn[L8[:, j] == 1].sum())**2 / 8
      for k, j in cols.items()}
sct = ((sn - sn.mean())**2).sum()
err = [k for k, v in sc.items() if v / sct < 0.01]
ve = sum(sc[k] for k in err) / len(err)
for k, v in sc.items():
    f = "agrupada" if k in err else f"F {v / ve:6.1f}"
    print(f"  {k:<4} SC {v:7.2f}  {100 * v / sct:5.1f} %  {f}")
print(f"  Error ({len(err)} gl) CM {ve:.3f};  total SC {sct:.2f}")

# Predicción: A, C y A×C activos -> promedio de las corridas con A2 C2
g = sn.mean()
pred = sn[(L8[:, 0] == 2) & (L8[:, 3] == 2)].mean()
n_ef = 8 / (1 + 3)                     # 3 gl usados en la predicción
ic = np.sqrt(stats.f.ppf(0.95, 1, len(err)) * ve * (1 / n_ef + 1))
print(f"\nS/N global {g:.2f} dB; predicción A2 C2 {pred:.2f} dB")
print(f"Intervalo para una confirmación: ±{ic:.2f} dB")
# Paso 2: el factor de ajuste B lleva la media a 2.00 L/h
m_ac = media[(L8[:, 0] == 2) & (L8[:, 3] == 2)]   # B1 y B2 con A2 C2
b_cod = -1 + 2 * (2.00 - m_ac[0]) / (m_ac[1] - m_ac[0])
print(f"Ajuste: B codificado {b_cod:.2f} -> ancho "
      f"{0.9 + 0.1 * b_cod:.3f} mm")

conf = np.array([caudal(1, b_cod, 1, p, t) for p, t in ruido
                 for _ in range(5)])
inic = np.array([caudal(-1, 1, -1, p, t) for p, t in ruido
                 for _ in range(5)])
for nom, v in (("Inicial A1 B2 C1", inic), ("Confirmación", conf)):
    print(f"{nom:<17} media {v.mean():.3f}  s {v.std(ddof=1):.3f}  "
          f"S/N {10 * np.log10(v.mean()**2 / v.var(ddof=1)):.1f} dB")

fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.6),
                       gridspec_kw={"width_ratios": [1, 1, 0.9]})
mk = {"A": "o-", "B": "s--", "C": "^:"}
for i, f in enumerate("ABC"):
    x, j = [3 * i, 3 * i + 1], cols[f]
    ax[0].plot(x, [sn[L8[:, j] == n].mean() for n in (1, 2)], mk[f],
               color="black", ms=4, lw=1)
    ax[1].plot(x, [media[L8[:, j] == n].mean() for n in (1, 2)], mk[f],
               color="black", ms=4, lw=1)
for a, t in ((ax[0], "(a) S/N media (dB)"), (ax[1], "(b) caudal medio")):
    a.set_xticks([0, 1, 3, 4, 6, 7])
    a.set_xticklabels(["A1", "A2", "B1", "B2", "C1", "C2"])
    a.set_title(t, fontsize=7.5)
ax[1].axhline(2.0, color="0.5", lw=0.7, ls="--")
for n, est in ((1, "o-"), (2, "s--")):
    fil = L8[:, 0] == n
    ax[2].plot([1, 3], [y[fil][:, [0, 2]].mean(), y[fil][:, [1, 3]].mean()],
               est, color="black", ms=4, lw=1, label=f"A{n}")
ax[2].set_xticks([1, 3])
ax[2].set_xlabel("presión (bar)", fontsize=7)
ax[2].set_title("(c) interacción A × presión", fontsize=7.5)
ax[2].legend(fontsize=6, frameon=False)
for a in ax:
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap36_diseno_robusto.png", dpi=300)
