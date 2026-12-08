"""Capítulo 30. Ruta de ascenso más pronunciado a partir del modelo de
primer orden del cribado (cap. 29). Caso: pintura en polvo, adherencia
(MPa) según la temperatura del horno y el tiempo de curado, con el
pretratamiento fijo en 4 %."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Modelo de primer orden del cribado (unidades codificadas del cap. 29)
b_temp, b_tiempo = 1.495 / 2, 1.278 / 2     # coeficiente = efecto / 2
centro = np.array([190.0, 15.0])            # °C y min
semirrango = np.array([10.0, 5.0])          # un paso codificado

# Paso: 5 °C en temperatura; el tiempo se mueve en proporción
paso_x1 = 0.5
paso_x2 = paso_x1 * b_tiempo / b_temp
print(f"Dirección: por cada 1.000 codificado en temperatura, "
      f"{b_tiempo / b_temp:.3f} en tiempo")
print(f"Paso real: {paso_x1 * semirrango[0]:.1f} °C y "
      f"{paso_x2 * semirrango[1]:.2f} min")

rng = np.random.default_rng(30)


def proceso(t, m):          # respuesta real de la línea (desconocida)
    x1, x2 = (t - 200) / 10, (m - 20) / 5
    return (14.75 + 0.15 * x1 + 0.10 * x2 - 0.50 * x1 ** 2
            - 0.35 * x2 ** 2 - 0.20 * x1 * x2)


filas = []
for k in range(6):
    t, m = centro + k * np.array([paso_x1, paso_x2]) * semirrango
    y = proceso(t, m) + rng.normal(0, 0.10)
    filas.append((k, round(t, 1), round(m, 2), round(y, 2)))
ruta = pd.DataFrame(filas, columns=["paso", "temp_C", "tiempo_min",
                                    "adher_MPa"])
print(ruta.to_string(index=False))
mejor = ruta.loc[ruta.adher_MPa.idxmax()]
print(f"Mejor punto de la ruta: paso {int(mejor.paso)}, "
      f"{mejor.temp_C} °C y {mejor.tiempo_min} min")

fig, ax = plt.subplots(1, 2, figsize=(7, 2.8))
ax[0].plot(ruta.temp_C, ruta.tiempo_min, "o-", color="black", ms=4)
for _, r in ruta.iterrows():
    ax[0].annotate(f"{r.adher_MPa:.2f}", (r.temp_C, r.tiempo_min),
                   xytext=(4, -9), textcoords="offset points",
                   fontsize=6.5)
ax[0].add_patch(plt.Rectangle((180, 10), 20, 10, fill=False, ls="--",
                              color="0.5"))
ax[0].text(181, 10.4, "región del cribado", fontsize=6, color="0.4")
ax[0].set_xlabel("temperatura del horno (°C)", fontsize=7)
ax[0].set_ylabel("tiempo de curado (min)", fontsize=7)
ax[0].set_title("(a) Ruta de ascenso más pronunciado", fontsize=7.5)
ax[1].plot(ruta.paso, ruta.adher_MPa, "s-", color="black", ms=4,
           mfc="white")
ax[1].axhline(13.5, color="black", ls=":", lw=0.8)
ax[1].text(0.1, 13.55, "especificación 13.5 MPa", fontsize=6.5)
ax[1].set_xlabel("paso", fontsize=7)
ax[1].set_ylabel("adherencia (MPa)", fontsize=7)
ax[1].set_title("(b) La respuesta sube y luego baja", fontsize=7.5)
for x in ax:
    x.tick_params(labelsize=6.5)
    x.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap30_ascenso.png", dpi=300)
