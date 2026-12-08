"""Capítulo 31. Simulación de Monte Carlo del VPN del despliegue: cada
supuesto incierto se reemplaza por una distribución (Hertz, 1964).
Caso: cartón corrugado."""
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(3131)
N = 20_000
tri = rng.triangular
efecto = tri(2.67, 3.35, 4.03, N)             # pp, del IC 95 % del piloto
transf = rng.uniform(0.60, 1.00, (N, 2))      # plantas 2 y 3, por separado
costo = tri(0.07, 0.09, 0.10, N)              # USD por m²
volumen = tri(2.1, 2.4, 2.6, N)               # millones de m² por mes
recur = tri(9e3, 12e3, 18e3, N)               # USD por planta y año
inver = tri(250e3, 270e3, 330e3, N)           # USD

ahorro = efecto / 100 * volumen * 1e6 * 12 * costo
p1 = ahorro - recur
p23 = (ahorro[:, None] * transf - recur[:, None]).sum(axis=1)
año1, año23 = p1 + 0.5 * p23, p1 + p23
vpn = -inver + año1 / 1.12 + año23 / 1.12 ** 2 + año23 / 1.12 ** 3

q = np.percentile(vpn, [5, 50, 95]) / 1e3
print(f"VPN medio = {vpn.mean() / 1e3:.0f} mil USD")
print(f"Percentiles 5, 50 y 95 = {q[0]:.0f}, {q[1]:.0f} y "
      f"{q[2]:.0f} mil USD")
print(f"Probabilidad de VPN negativo = {(vpn < 0).mean():.1%}")
print(f"Probabilidad de VPN mayor que 100 mil = "
      f"{(vpn > 100e3).mean():.1%}")

fig, ax = plt.subplots(figsize=(6, 2.6))
ax.hist(vpn / 1e3, bins=60, color="0.6", ec="white", lw=0.3)
ax.axvline(0, color="black", lw=1)
for v, t in zip(q, ("P5", "P50", "P95")):
    ax.axvline(v, color="black", ls="--", lw=0.7)
    ax.text(v, ax.get_ylim()[1] * 0.95, t, fontsize=6.5, ha="center",
            bbox=dict(fc="white", ec="none", pad=0.5))
ax.set_xlabel("VPN al 12 % (miles de USD)", fontsize=7)
ax.set_ylabel("simulaciones", fontsize=7)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap31_montecarlo.png", dpi=300)
