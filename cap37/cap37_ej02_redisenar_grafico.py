"""Capítulo 37. Del gráfico del analista al gráfico de la dirección:
mismos datos, menos desorden, un solo elemento destacado y un título
que dice la conclusión. Rendimiento semanal de cinco mesas de deshuese."""
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(3702)
semanas = np.arange(1, 13)
nivel = {"Mesa 1": 70.3, "Mesa 2": 70.1, "Mesa 3": 70.4,
         "Mesa 4": 69.0, "Mesa 5": 70.2}
datos = {m: (v + rng.normal(0, 0.25, 12)).round(2)
         for m, v in nivel.items()}
prom = {m: y.mean() for m, y in datos.items()}
resto = np.mean([v for m, v in prom.items() if m != "Mesa 4"])
for m, v in prom.items():
    print(f"{m}: {v:.2f} %")
brecha = resto - prom["Mesa 4"]
print(f"Brecha de la mesa 4 frente al resto: {brecha:.2f} puntos")
kg_mesa = 18_000 * 300 / 5                    # pechuga por mesa al año
valor = kg_mesa * brecha / 100 * 3.60
print(f"Valor de cerrar la brecha: {f'{valor:,.0f}'.replace(',', ' ')}"
      " USD al año")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.9))
marcas = ["o", "s", "^", "D", "v"]
grises = ["0.0", "0.25", "0.4", "0.55", "0.7"]
for (m, y), mk, g in zip(datos.items(), marcas, grises):
    a1.plot(semanas, y, marker=mk, ms=3, lw=0.8, color=g, label=m)
a1.grid(True, lw=0.5)
a1.legend(fontsize=5.5, ncol=2, loc="lower right")
a1.set_title("Rendimiento por mesa (%)", fontsize=7.5)
a1.set_xlabel("semana", fontsize=7)
for m, y in datos.items():
    destacada = m == "Mesa 4"
    a2.plot(semanas, y, color="black" if destacada else "0.75",
            lw=1.6 if destacada else 0.8)
    if destacada:
        a2.text(12.3, y[-1], m, fontsize=7, va="center",
                fontweight="bold")
a2.text(12.3, resto, "otras\nmesas", fontsize=6.5, va="center",
        color="0.45")
a2.set_title(f"La mesa 4 sigue {brecha:.1f} puntos abajo: vale "
             f"{valor / 1000:.0f} mil USD al año", fontsize=7.5,
             loc="left")
a2.set_xlabel("semana", fontsize=7)
a2.set_xlim(0.5, 13.8)
for a in (a1, a2):
    a.tick_params(labelsize=6.5)
a2.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap37_redisenar_grafico.png", dpi=300)
