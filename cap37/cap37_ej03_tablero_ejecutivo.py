"""Capítulo 37. Tablero ejecutivo de una página del programa de mejora:
ahorro real frente al plan a la fecha, estado de cada proyecto con una
regla explícita y ahorro acumulado del programa. Datos a septiembre."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

mes = 9                                     # meses transcurridos del año
p = pd.DataFrame({
    "proyecto": ["Rendimiento del deshuese", "Merma de congelación",
                 "Consumo de agua", "Decomisos en recepción",
                 "Cambio de formato en empaque", "Reclamos de clientes"],
    "plan_anual": [300_000, 120_000, 60_000, 180_000, 75_000, 90_000],
    "real": [251_000, 81_000, 46_000, 92_000, 55_000, 60_000]})
p["plan_fecha"] = p.plan_anual * mes / 12
p["cumple"] = p.real / p.plan_fecha
p["estado"] = np.select([p.cumple >= 0.95, p.cumple >= 0.80],
                        ["en plan", "vigilar"], "en riesgo")
for _, r in p.iterrows():
    print(f"{r.proyecto:<29} {r.real / 1000:6.0f} mil de "
          f"{r.plan_fecha / 1000:5.0f}  {100 * r.cumple:4.0f} %  {r.estado}")
tot_r, tot_p = p.real.sum(), p.plan_fecha.sum()
print(f"Programa: {tot_r / 1000:.0f} mil de {tot_p / 1000:.0f} mil "
      f"({100 * tot_r / tot_p:.0f} %)")
falta = (p.plan_fecha - p.real).clip(lower=0)
print(f"Brecha concentrada en: {p.proyecto[falta.idxmax()]} "
      f"({100 * falta.max() / falta.sum():.0f} % de lo que falta)")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 3.0),
                             gridspec_kw={"width_ratios": [1.5, 1]})
y = np.arange(len(p))[::-1]
a1.barh(y, p.plan_fecha / 1000, color="0.85", height=0.7,
        label="plan a la fecha")
a1.barh(y, p.real / 1000, color="0.3", height=0.3, label="real")
for yi, (_, r) in zip(y, p.iterrows()):
    x = max(r.plan_fecha, r.real) / 1000 + 5
    a1.text(x, yi, f"{100 * r.cumple:.0f} % {r.estado}", va="center",
            fontsize=6,
            fontweight="bold" if r.estado == "en riesgo" else None)
a1.set_yticks(y)
a1.set_yticklabels(p.proyecto, fontsize=6.3)
a1.set_xlim(0, 320)
a1.set_xlabel("miles de USD", fontsize=7)
a1.legend(fontsize=6, frameon=False, loc="lower right")
a1.set_title("Ahorro por proyecto, enero a septiembre", fontsize=7.5,
             loc="left")
meses = np.arange(1, mes + 1)
plan_acum = p.plan_anual.sum() / 12 * meses / 1000
real_acum = tot_r / 1000 * (meses / mes) ** 1.15
a2.plot(meses, plan_acum, color="0.6", ls="--", lw=1)
a2.plot(meses, real_acum, color="black", lw=1.4)
a2.text(mes + 0.2, plan_acum[-1], "plan", fontsize=6.5, va="center",
        color="0.4")
a2.text(mes + 0.2, real_acum[-1], "real", fontsize=6.5, va="center")
a2.set_xlim(1, 10.5)
a2.set_xlabel("mes", fontsize=7)
a2.set_title("Ahorro acumulado (miles de USD)", fontsize=7.5,
             loc="left")
for a in (a1, a2):
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap37_tablero_ejecutivo.png", dpi=300)
