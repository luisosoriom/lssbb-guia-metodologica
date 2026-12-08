"""Capítulo 37. Del resultado estadístico al lenguaje de la dirección:
diferencia de rendimiento antes y después, intervalo de confianza,
ahorro anual con su rango por bootstrap y gráfico ejecutivo.
Caso: línea de deshuese de una procesadora avícola."""
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

rng = np.random.default_rng(37)
antes = rng.normal(68.4, 1.1, 40).round(2)     # rendimiento diario (%)
despues = rng.normal(70.1, 0.8, 40).round(2)
kg_anio = 18_000 * 300                          # pechuga procesada al año
valor_kg = 4.20 - 0.60          # filete menos subproducto (USD por kg)

dif = despues.mean() - antes.mean()
t, p = stats.ttest_ind(despues, antes, equal_var=False)
ee = np.sqrt(antes.var(ddof=1) / 40 + despues.var(ddof=1) / 40)
gl = ee**4 / ((antes.var(ddof=1) / 40)**2 / 39
              + (despues.var(ddof=1) / 40)**2 / 39)
q = stats.t.ppf(0.975, gl)
li, ls = dif - q * ee, dif + q * ee
print(f"Antes {antes.mean():.2f} %  después {despues.mean():.2f} %")
print(f"Diferencia {dif:.2f} pp  IC 95 % [{li:.2f}, {ls:.2f}]  "
      f"p = {p:.1e}")


def usd(pp):
    """Ahorro anual en USD de una ganancia de rendimiento en pp."""
    return kg_anio * pp / 100 * valor_kg


boot = np.array([rng.choice(despues, 40).mean()
                 - rng.choice(antes, 40).mean() for _ in range(10_000)])
ahorro = usd(boot)
p5, p50, p95 = np.percentile(ahorro, [2.5, 50, 97.5])
for nom, v in (("Ahorro central", usd(dif)), ("Percentil 2.5", p5),
               ("Percentil 97.5", p95)):
    print(f"{nom:<15} {f'{v:,.0f}'.replace(',', ' '):>9} USD/año")
print(f"P(ahorro > 250 000 USD) = {np.mean(ahorro > 250_000):.3f}")
print(f"Mensaje: +{dif:.1f} puntos de rendimiento, entre "
      f"{p5 / 1000:.0f} y {p95 / 1000:.0f} mil USD al año.")

fig, ax = plt.subplots(figsize=(6.5, 2.8))
x1, x2 = np.arange(1, 41), np.arange(41, 81)
ax.plot(x1, antes, color="0.6", lw=0.9)
ax.plot(x2, despues, color="black", lw=1.1)
ax.hlines(antes.mean(), 1, 40, color="0.4", ls="--", lw=0.9)
ax.hlines(despues.mean(), 41, 80, color="black", ls="--", lw=0.9)
ax.axvline(40.5, color="0.7", lw=0.6)
ax.text(2, 71.4, f"antes: promedio {antes.mean():.1f} %",
        fontsize=7, color="0.3")
ax.text(42, 72.6, f"después: promedio {despues.mean():.1f} %",
        fontsize=7)
ax.text(42, 66.4, f"+{dif:.1f} puntos = {usd(dif) / 1000:.0f} mil USD "
        f"al año\n(entre {p5 / 1000:.0f} y {p95 / 1000:.0f} mil)",
        fontsize=7.5, fontweight="bold")
ax.set_title("El rendimiento del deshuese subió 1.7 puntos y se "
             "mantiene", fontsize=8, loc="left")
ax.set_xlabel("día de producción", fontsize=7)
ax.set_ylabel("rendimiento (%)", fontsize=7)
ax.set_ylim(65.5, 73.2)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap37_resultado_a_dinero.png", dpi=300)
