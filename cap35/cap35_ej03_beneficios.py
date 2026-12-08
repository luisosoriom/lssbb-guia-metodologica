"""Capítulo 35. Realización de beneficios: ahorro mensual validado por
finanzas frente al plan del costo-beneficio, durante 12 meses después
del cierre. Caso: laboratorio clínico (penalidades por resultados
tardíos y pruebas repetidas)."""
import numpy as np
import matplotlib.pyplot as plt

meses = np.arange(1, 13)
plan = np.full(12, 9000.0)                    # USD por mes, del charter
rng = np.random.default_rng(3535)
real = 9000 * rng.normal(0.97, 0.06, 12)
real[8] = 9000 * 0.55                         # mes 9: más resultados tarde
real = real.round(-1)
acum_plan, acum_real = plan.cumsum(), real.cumsum()
print(f"Plan a 12 meses: {acum_plan[-1]:,.0f} USD".replace(",", " "))
print(f"Real validado:   {acum_real[-1]:,.0f} USD".replace(",", " "))
print(f"Cumplimiento del plan: {acum_real[-1] / acum_plan[-1]:.1%}")
print(f"Costo del mes 9 frente al plan: "
      f"{plan[8] - real[8]:,.0f} USD".replace(",", " "))

fig, ax = plt.subplots(1, 2, figsize=(7, 2.6))
ax[0].bar(meses, real / 1000, color="0.6", label="real validado")
ax[0].plot(meses, plan / 1000, "k--", lw=1, label="plan")
ax[0].set_ylabel("ahorro mensual (miles de USD)", fontsize=7)
ax[0].set_title("(a) por mes", fontsize=7.5)
ax[0].set_ylim(0, 12.5)
ax[1].plot(meses, acum_plan / 1000, "k--", lw=1, label="plan")
ax[1].plot(meses, acum_real / 1000, "o-", color="black", ms=3, lw=1,
           mfc="white", label="real validado")
ax[1].set_ylabel("ahorro acumulado (miles de USD)", fontsize=7)
ax[1].set_title("(b) acumulado", fontsize=7.5)
ax[1].set_ylim(0, 135)
for a in ax:
    a.set_xlabel("mes después del cierre", fontsize=7)
    a.legend(fontsize=6.5, frameon=False, loc="upper left", ncol=2)
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap35_beneficios.png", dpi=300)
