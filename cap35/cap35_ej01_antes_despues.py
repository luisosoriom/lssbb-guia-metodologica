"""Capítulo 35. Resultado final del proyecto: antes y después en la Y,
con porcentaje fuera de especificación, DPMO y nivel sigma. Caso:
laboratorio clínico, tiempo de entrega de resultados urgentes (min);
el cliente exige 60 minutos o menos."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(35)
antes = rng.lognormal(np.log(48), 0.30, 1200).round(0)
despues = rng.lognormal(np.log(38), 0.26, 1200).round(0)
pd.DataFrame({"antes": antes, "despues": despues}).to_csv(
    "cap35_tiempos.csv", index=False)
LSE = 60
for nom, t in (("Antes", antes), ("Después", despues)):
    tarde = (t > LSE).mean()
    dpmo = tarde * 1e6
    nivel = stats.norm.ppf(1 - tarde) + 1.5      # corto plazo, una cola
    print(f"{nom}: mediana {np.median(t):.0f} min, percentil 90 "
          f"{np.percentile(t, 90):.0f} min")
    d_txt = f"{dpmo:,.0f}".replace(",", " ")       # miles con espacio
    print(f"   fuera de 60 min: {tarde:.1%}, DPMO {d_txt}, "
          f"nivel sigma {nivel:.2f}")
u, p = stats.mannwhitneyu(antes, despues, alternative="greater")
print(f"Mann-Whitney (antes > después): valor p = {p:.1e}")

fig, ax = plt.subplots(figsize=(6.5, 2.8))
b = np.arange(10, 121, 4)
ax.hist(antes, bins=b, color="0.75", ec="white", label="antes")
ax.hist(despues, bins=b, histtype="step", color="black", lw=1.2,
        label="después")
ax.axvline(LSE, color="black", ls="--", lw=1)
ax.text(LSE + 1, ax.get_ylim()[1] * 0.9, "límite: 60 min", fontsize=6.5)
ax.set_xlabel("tiempo de entrega del resultado urgente (min)", fontsize=7)
ax.set_ylabel("pruebas", fontsize=7)
ax.legend(fontsize=6.5, frameon=False)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap35_antes_despues.png", dpi=300)
