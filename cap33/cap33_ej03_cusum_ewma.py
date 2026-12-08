"""Capítulo 33. CUSUM tabular (Page, 1954) y EWMA (Roberts, 1959) frente
a la carta de individuales ante un desplazamiento pequeño. Caso:
calzado, fuerza de pegado de la suela (N/mm), una prueba por lote."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

rng = np.random.default_rng(3338)
mu0, sigma = 6.0, 0.4                 # objetivo y σ conocidos (fase I)
y = rng.normal(mu0, sigma, 50)
y[30:] -= 0.3                         # lote 31: adhesivo próximo a vencer
y = y.round(2)
pd.DataFrame({"lote": range(1, 51), "fuerza": y}).to_csv(
    "cap33_pegado.csv", index=False)

# Carta de individuales con límites de 3σ
fuera_i = np.where(np.abs(y - mu0) > 3 * sigma)[0] + 1

# CUSUM tabular: K = 0.5σ, H = 5σ
K, H = 0.5 * sigma, 5 * sigma
cs_alto, cs_bajo = np.zeros(50), np.zeros(50)
for i in range(50):
    prev_a = cs_alto[i - 1] if i else 0
    prev_b = cs_bajo[i - 1] if i else 0
    cs_alto[i] = max(0, y[i] - (mu0 + K) + prev_a)
    cs_bajo[i] = max(0, (mu0 - K) - y[i] + prev_b)
señal_cusum = np.where((cs_alto > H) | (cs_bajo > H))[0] + 1

# EWMA: λ = 0.2, límites de L = 3 sigmas que se abren hasta estabilizarse
lam, L = 0.2, 3
z = np.zeros(50)
for i in range(50):
    z[i] = lam * y[i] + (1 - lam) * (z[i - 1] if i else mu0)
t = np.arange(1, 51)
ancho = L * sigma * np.sqrt(lam / (2 - lam) * (1 - (1 - lam) ** (2 * t)))
señal_ewma = np.where(np.abs(z - mu0) > ancho)[0] + 1

for nom, s in (("Individuales", fuera_i), ("CUSUM", señal_cusum),
               ("EWMA", señal_ewma)):
    print(f"{nom:<12} primera señal: " +
          (f"lote {s[0]}" if len(s) else "ninguna"))
print("C− de los lotes 31 a 40:",
      " ".join(f"{v:.2f}" for v in cs_bajo[30:40]))

fig, ax = plt.subplots(3, 1, figsize=(7, 5.4), sharex=True)
ax[0].plot(t, y, "o-", color="black", ms=3, lw=0.6, mfc="white")
for v, e in ((mu0, "-"), (mu0 - 3 * sigma, "--"), (mu0 + 3 * sigma, "--")):
    ax[0].axhline(v, color="0.3", ls=e, lw=0.8)
ax[0].set_ylabel("fuerza (N/mm)", fontsize=7)
ax[0].set_title("(a) carta de individuales", fontsize=7.5)
ax[1].plot(t, cs_alto, "^-", color="0.5", ms=3, lw=0.6, label="C+")
ax[1].plot(t, cs_bajo, "v-", color="black", ms=3, lw=0.6, label="C−")
ax[1].axhline(H, color="0.3", ls="--", lw=0.8)
ax[1].legend(fontsize=6.5, frameon=False, loc="upper left")
ax[1].set_ylabel("suma acumulada", fontsize=7)
ax[1].set_title("(b) CUSUM tabular (K = 0.2, H = 2.0)", fontsize=7.5)
ax[2].plot(t, z, "o-", color="black", ms=3, lw=0.6, mfc="white")
ax[2].plot(t, mu0 + ancho, "--", color="0.3", lw=0.8)
ax[2].plot(t, mu0 - ancho, "--", color="0.3", lw=0.8)
ax[2].axhline(mu0, color="0.3", lw=0.8)
ax[2].set_ylabel("EWMA (N/mm)", fontsize=7)
ax[2].set_title("(c) EWMA (λ = 0.2, L = 3)", fontsize=7.5)
ax[2].set_xlabel("lote", fontsize=7)
for a, s in zip(ax, (fuera_i, señal_cusum, señal_ewma)):
    a.axvline(30.5, color="0.6", lw=0.6, ls=":")
    if len(s):
        a.axvline(s[0], color="black", lw=0.8)
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap33_cusum_ewma.png", dpi=300)
