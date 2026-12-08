"""Capítulo 33. Figuras conceptuales 33.1 y 33.2: la memoria de cada
carta (peso de las observaciones pasadas) y la longitud promedio de
corrida (ARL) de Shewhart, CUSUM y EWMA, estimada por simulación."""
import numpy as np
import matplotlib.pyplot as plt

# Figura 33.1. Peso de cada observación en el estadístico actual
fig, ax = plt.subplots(figsize=(6, 2.6))
j = np.arange(0, 15)
ax.bar(-j - 0.3, np.where(j == 0, 1, 0), width=0.2, color="black",
       label="Shewhart: solo el último dato")
for lam, c, dx in ((0.4, "0.35", -0.1), (0.2, "0.6", 0.1),
                   (0.1, "0.85", 0.3)):
    ax.bar(-j + dx, lam * (1 - lam) ** j, width=0.2, color=c, ec="black",
           lw=0.3, label=f"EWMA con λ = {lam}")
ax.set_xticks(-j[::2], [f"t−{k}" if k else "t" for k in j[::2]])
ax.set_xlabel("observación", fontsize=7)
ax.set_ylabel("peso en el estadístico", fontsize=7)
ax.legend(fontsize=6.5, frameon=False)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("fig33_01_memoria.png", dpi=300)

# Figura 33.2. ARL por simulación (σ = 1, datos individuales)
rng = np.random.default_rng(1)


def arl(delta, reps=4000, tmax=3000):
    res = {}
    vivos = {k: np.ones(reps, bool) for k in ("I", "CUSUM", "EWMA")}
    largo = {k: np.full(reps, tmax) for k in vivos}
    ca = cb = z = np.zeros(reps)
    for t in range(1, tmax + 1):
        x = rng.normal(delta, 1, reps)
        ca = np.maximum(0, x - 0.5 + ca)
        cb = np.maximum(0, -0.5 - x + cb)
        z = 0.2 * x + 0.8 * z
        lim = 3 * np.sqrt(0.2 / 1.8 * (1 - 0.8 ** (2 * t)))
        for k, s in (("I", np.abs(x) > 3), ("CUSUM", (ca > 5) | (cb > 5)),
                     ("EWMA", np.abs(z) > lim)):
            nuevo = vivos[k] & s
            largo[k][nuevo] = t
            vivos[k] &= ~s
        if not any(v.any() for v in vivos.values()):
            break
    for k in largo:
        res[k] = largo[k].mean()
    return res


deltas = [0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0]
tabla = {d: arl(d) for d in deltas}
for d in deltas:
    print(d, {k: round(float(v), 1) for k, v in tabla[d].items()})
fig, ax = plt.subplots(figsize=(5.5, 2.8))
for k, e in (("I", "-"), ("CUSUM", "--"), ("EWMA", ":")):
    ax.plot(deltas, [tabla[d][k] for d in deltas], e, color="black",
            marker="o", ms=3, lw=1.1,
            label={"I": "Shewhart (individuales)",
                   "CUSUM": "CUSUM (k = 0.5, h = 5)",
                   "EWMA": "EWMA (λ = 0.2, L = 3)"}[k])
ax.set_yscale("log")
ax.set_xlabel("desplazamiento de la media (en σ)", fontsize=7)
ax.set_ylabel("ARL (datos hasta la señal)", fontsize=7)
ax.legend(fontsize=6.5, frameon=False)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("fig33_02_arl.png", dpi=300)
