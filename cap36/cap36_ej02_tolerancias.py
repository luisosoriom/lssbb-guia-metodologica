"""Capítulo 36. Acumulación de tolerancias del juego de la membrana del
gotero: peor caso, RSS, factor de Bender, Monte Carlo y contribución de
cada pieza a la varianza. G = A - B - C, especificación 0.30 ± 0.10 mm."""
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(3636)
nom = {"A": 4.00, "B": 2.50, "C": 1.20}       # mm
signo = {"A": 1, "B": -1, "C": -1}
lie, lse = 0.20, 0.40
dis = {"original": {"A": 0.06, "B": 0.04, "C": 0.03},
       "nuevo": {"A": 0.04, "B": 0.04, "C": 0.03}}
n = 1_000_000
sim, contrib = {}, {}
for d, tol in dis.items():
    peor = sum(tol.values())
    rss = np.sqrt(sum(t**2 for t in tol.values()))
    sig = {k: t / 3 for k, t in tol.items()}   # tolerancia = ±3 sigma
    s_g = np.sqrt(sum(s**2 for s in sig.values()))
    g = sum(signo[k] * rng.normal(nom[k], sig[k], n) for k in nom)
    sim[d] = g
    contrib[d] = {k: 100 * sig[k]**2 / s_g**2 for k in nom}
    fuera = np.mean((g < lie) | (g > lse)) * 1e6
    print(f"Diseño {d}:")
    print(f"  peor caso  ±{peor:.3f} mm -> {0.30 - peor:.3f} a "
          f"{0.30 + peor:.3f}")
    print(f"  RSS        ±{rss:.4f} mm   Bender (×1.5) ±{1.5 * rss:.4f}")
    print(f"  sigma G {s_g:.5f}  Cp {(lse - lie) / (6 * s_g):.2f}")
    print(f"  Monte Carlo: sigma {g.std():.5f}  fuera {fuera:.0f} ppm")
    print("  contribución a la varianza: " + "  ".join(
        f"{k} {v:.1f} %" for k, v in contrib[d].items()))

# Escenario: el molde de la carcasa se desgasta y A sube 0.02 mm
g2 = sim["nuevo"] + 0.02
print(f"Nuevo con A desplazada +0.02 mm: media {g2.mean():.3f}, "
      f"Cpk {(lse - g2.mean()) / (3 * g2.std()):.2f}, fuera "
      f"{np.mean(g2 > lse) * 1e6:.0f} ppm")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7, 2.8),
                             gridspec_kw={"width_ratios": [1.6, 1]})
bins = np.linspace(0.13, 0.47, 70)
a1.hist(sim["original"], bins, color="0.75", density=True,
        label="original")
a1.hist(sim["nuevo"], bins, histtype="step", color="black", lw=1.1,
        density=True, label="nuevo (A ± 0.04)")
for v in (lie, lse):
    a1.axvline(v, color="black", ls="--", lw=0.8)
for v in (0.17, 0.43):
    a1.axvline(v, color="0.45", ls=":", lw=0.8)
a1.text(0.132, a1.get_ylim()[1] * 0.9, "peor\ncaso\noriginal",
        fontsize=5.8, color="0.3")
a1.text(0.205, a1.get_ylim()[1] * 0.6, "LIE", fontsize=6)
a1.text(0.37, a1.get_ylim()[1] * 0.6, "LSE", fontsize=6)
a1.set_xlabel("juego G (mm)", fontsize=7)
a1.set_yticks([])
a1.legend(fontsize=6, frameon=False, loc="upper right")
x = np.arange(3)
a2.bar(x - 0.18, list(contrib["original"].values()), 0.36,
       color="0.75", edgecolor="black", lw=0.5, label="original")
a2.bar(x + 0.18, list(contrib["nuevo"].values()), 0.36,
       color="white", edgecolor="black", hatch="///", lw=0.5,
       label="nuevo")
a2.set_xticks(x)
a2.set_xticklabels(["A carcasa", "B asiento", "C membrana"],
                   fontsize=6.5)
a2.set_ylabel("contribución a la varianza (%)", fontsize=7)
a2.legend(fontsize=6, frameon=False)
for a in (a1, a2):
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap36_tolerancias.png", dpi=300)
