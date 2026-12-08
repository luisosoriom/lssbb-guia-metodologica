"""Capítulo 26. Árbol de fallas del evento "tarjeta rechazada por
soldadura abierta en J4": probabilidad del evento superior con
compuertas Y / O, y aporte de cada conjunto mínimo de corte.
Caso: ensamble de tarjetas electrónicas."""
import matplotlib.pyplot as plt

# Probabilidad por tarjeta de cada evento básico (datos de un mes)
p = {"A": 0.60,   # tarjeta delgada (1.0 mm) en el lote
     "B": 0.50,   # se carga sin soporte central
     "C": 0.10,   # zona 5 del horno fuera de perfil
     "D": 0.002,  # pasta de soldadura vencida
     "E": 0.004}  # esténcil tapado en el conector


def o(*q):        # compuerta O: falla si ocurre al menos un evento
    r = 1.0
    for x in q:
        r *= 1 - x
    return 1 - r


def y(*q):        # compuerta Y: falla solo si ocurren todos
    r = 1.0
    for x in q:
        r *= x
    return r


# Conjuntos mínimos de corte: {A, B, C}, {D}, {E}
cortes = {"A·B·C (deformación)": y(p["A"], p["B"], p["C"]),
          "D (pasta vencida)": p["D"], "E (esténcil tapado)": p["E"]}
tope = o(*cortes.values())
print(f"P(soldadura abierta J4) = {tope:.4f}  ({tope * 1e6:.0f} ppm)")
for k, v in cortes.items():
    print(f"  {k:<22} {v:.4f}  aporte = {v / sum(cortes.values()):.0%}")

# ¿Qué pasa si se pone soporte central (B baja de 0.50 a 0.02)?
p2 = dict(p, B=0.02)
tope2 = o(y(p2["A"], p2["B"], p2["C"]), p2["D"], p2["E"])
print(f"Con soporte central: {tope2:.4f}  ({tope2 * 1e6:.0f} ppm)")

# Gráfico: el árbol con sus compuertas y probabilidades
fig, ax = plt.subplots(figsize=(7, 3.2))
caja = dict(boxstyle="round,pad=0.3", fc="white", ec="black", lw=0.7)


def nodo(x, yy, t):
    ax.text(x, yy, t, ha="center", va="center", fontsize=6.3, bbox=caja)


def linea(x1, y1, x2, y2):
    ax.plot([x1, x2], [y1, y2], color="black", lw=0.7)


nodo(5, 9, f"Soldadura abierta en J4\nP = {tope:.4f}")
nodo(5, 7.3, "O")
linea(5, 8.5, 5, 7.6)
pdef = y(p["A"], p["B"], p["C"])
hijos = [(1.8, f"Deformación en el reflujo\nP = {pdef:.3f}"),
         (5.6, f"D: pasta vencida\nP = {p['D']}"),
         (8.6, f"E: esténcil tapado\nP = {p['E']}")]
for x, t in hijos:
    linea(5, 7.0, x, 5.6)
    nodo(x, 5.2, t)
nodo(1.8, 3.6, "Y")
linea(1.8, 4.75, 1.8, 3.9)
for x, k, t in [(0.3, "A", "tarjeta\ndelgada"), (1.8, "B", "sin\nsoporte"),
                (3.3, "C", "zona 5 fuera\nde perfil")]:
    linea(1.8, 3.3, x, 2.2)
    nodo(x, 1.6, f"{k}: {t}\nP = {p[k]}")
ax.set_xlim(-0.8, 10)
ax.set_ylim(0.6, 9.8)
ax.axis("off")
fig.tight_layout()
fig.savefig("cap26_arbol_fallas.png", dpi=300)
