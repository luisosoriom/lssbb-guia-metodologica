"""Capítulo 19. Estudio Gage R&R cruzado por ANOVA: 10 vástagos medidos
3 veces por 3 operadores con un micrómetro. Tolerancia 12.00 ± 0.05 mm.
Se repite el estudio después de estandarizar el método de medición.
Caso: fabricante de válvulas (metalmecánica)."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm

rng = np.random.default_rng(19)
pieza = rng.normal(0, 0.012, 10)                    # variación real


def medir(sesgo_op, sd_rep):
    filas = [(p + 1, op, r + 1,
              round(12 + pieza[p] + s + rng.normal(0, sd_rep), 3))
             for p in range(10) for op, s in sesgo_op.items()
             for r in range(3)]                    # resolución 0.001 mm
    return pd.DataFrame(filas, columns=["pieza", "operador", "rep", "mm"])


def gage_rr(df, tol=0.10, p=10, o=3, r=3):
    tab = anova_lm(smf.ols("mm ~ C(pieza) * C(operador)", df).fit(), typ=2)
    cm = tab["sum_sq"] / tab["df"]
    cm_p, cm_o = cm["C(pieza)"], cm["C(operador)"]
    cm_po, cm_e = cm["C(pieza):C(operador)"], cm["Residual"]
    v_rep = cm_e                                     # componentes de
    v_int = max((cm_po - cm_e) / r, 0)               # varianza; los
    v_op = max((cm_o - cm_po) / (p * r), 0)          # negativos se
    v_pz = max((cm_p - cm_po) / (o * r), 0)          # llevan a cero
    comp = pd.Series({"Gage R&R": v_rep + v_op + v_int,
                      "  Repetibilidad": v_rep,
                      "  Reproducibilidad": v_op + v_int,
                      "Pieza a pieza": v_pz})
    comp["Total"] = comp["Gage R&R"] + v_pz
    sd = np.sqrt(comp)
    res = pd.DataFrame({"%Contrib": 100 * comp / comp["Total"],
                        "%VarEstudio": 100 * sd / sd["Total"],
                        "%Tolerancia": 100 * 6 * sd / tol})
    ndc = int(1.41 * sd["Pieza a pieza"] / sd["Gage R&R"])
    return res, ndc, tab.loc["C(operador)", "PR(>F)"]


antes = medir({"A": 0.0, "B": 0.001, "C": 0.006}, 0.0025)   # C lee alto
despues = medir({"A": 0.0, "B": 0.0005, "C": 0.0005}, 0.0015)
antes.to_csv("cap19_gage_antes.csv", index=False)           # para el ej. 2
for nombre, df in [("ANTES", antes), ("DESPUÉS", despues)]:
    res, ndc, p_op = gage_rr(df)
    print(f"--- {nombre}: ndc = {ndc}; p del operador = {p_op:.4f}")
    print(res.round(1).to_string())
print("Promedio por operador, antes (mm):",
      antes.groupby("operador")["mm"].mean().round(4).to_dict())

# Gráfico del estudio inicial: componentes, piezas, operadores, interacción
res, ndc, _ = gage_rr(antes)
fig, ax = plt.subplots(2, 2, figsize=(7, 5))
a = ax[0, 0]
idx = ["Gage R&R", "  Repetibilidad", "  Reproducibilidad",
       "Pieza a pieza"]
x = np.arange(4)
for j, (c, h) in enumerate(zip(res.columns, ["", "///", "..."])):
    a.bar(x + (j - 1) * 0.27, res.loc[idx, c], 0.27,
          color=["0.3", "0.6", "white"][j], edgecolor="black", lw=0.5,
          hatch=h, label=c)
a.axhline(10, color="black", ls=":", lw=0.7)
a.axhline(30, color="black", ls="--", lw=0.7)
a.text(3.45, 31, "30 %", fontsize=6)
a.text(3.45, 11, "10 %", fontsize=6)
a.set_xticks(x, ["R&R", "Repet.", "Reprod.", "Pieza"])
a.legend(fontsize=6, frameon=False)
a.set_title("(a) Componentes de variación (%)", fontsize=8)
marcas = {"A": "o", "B": "s", "C": "^"}
a = ax[0, 1]
for op, g in antes.groupby("operador"):
    a.scatter(g["pieza"] + {"A": -.2, "B": 0, "C": .2}[op], g["mm"], s=8,
              marker=marcas[op], facecolor="white", edgecolor="black",
              lw=0.5, label=f"Operador {op}")
a.set_xticks(range(1, 11))
a.legend(fontsize=6, frameon=False)
a.set_title("(b) Mediciones por pieza", fontsize=8)
a = ax[1, 0]
a.boxplot([g["mm"] for _, g in antes.groupby("operador")],
          tick_labels=["A", "B", "C"], medianprops=dict(color="black"))
a.set_title("(c) Mediciones por operador", fontsize=8)
a = ax[1, 1]
med = antes.groupby(["pieza", "operador"])["mm"].mean().unstack()
for op, ls in zip("ABC", ["-", "--", ":"]):
    a.plot(med.index, med[op], color="black", ls=ls, marker=marcas[op],
           ms=3, lw=0.8, label=op)
a.set_xticks(range(1, 11))
a.legend(fontsize=6, frameon=False, title="Operador", title_fontsize=6)
a.set_title("(d) Interacción pieza × operador", fontsize=8)
for a in ax.flat:
    a.tick_params(labelsize=7)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap19_gage_rr.png", dpi=300)
