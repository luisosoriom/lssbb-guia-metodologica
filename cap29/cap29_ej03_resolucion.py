"""Capítulo 29. Calculadora de fraccionales: a partir de los
generadores obtiene la relación de definición completa, la resolución y
cuántas interacciones de dos factores quedan libres de alias con otros
efectos principales o de dos factores. Genera un mapa de resolución."""
import itertools
import matplotlib.pyplot as plt


def mult(*pal):
    r = set()
    for p in pal:
        r ^= set(p)
    return "".join(sorted(r))


def analizar(k, gens):
    pal = list(gens)
    rel = set()
    for n in range(1, len(pal) + 1):
        for comb in itertools.combinations(pal, n):
            rel.add(mult(*comb))
    res = min(len(w) for w in rel)
    fac = "ABCDEFGH"[:k]
    dos = ["".join(p) for p in itertools.combinations(fac, 2)]
    libres = 0
    for t in dos:
        alias = {mult(t, w) for w in rel}
        if all(len(a) >= 3 for a in alias):
            libres += 1
    return sorted(rel, key=lambda w: (len(w), w)), res, libres, len(dos)


# Generadores de uso común (Box, Hunter y Hunter, 2005)
catalogo = [(4, "ABCD"), (5, "ABCDE"), (5, "ABD ACE"), (6, "ABCDEF"),
            (6, "ABCE BCDF"), (6, "ABD ACE BCF"), (7, "ABCDEFG"),
            (7, "ABCDF ABDEG"), (7, "ABCE BCDF ACDG"),
            (7, "ABD ACE BCF ABCG"), (8, "ABCDG ABEFH"),
            (8, "ABCF ABDG BCDEH"), (8, "BCDE ACDF ABCG ABDH")]
romano = {3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII"}
mapa = {}
print(f"k  corridas  {'generadores':<36}res.  2FI libres")
for k, g in catalogo:
    gens = g.split()
    rel, res, lib, tot = analizar(k, gens)
    n = 2 ** (k - len(gens))
    gtxt = ", ".join(f"{w[-1]} = {w[:-1]}" for w in gens)
    print(f"{k}  {n:>8}  {gtxt:<36}{romano[res]:>4}  {lib:>3} de {tot}")
    mapa[(k, n)] = romano[res]
print("Relación de definición del 2^(6-2):",
      " = ".join(["I"] + analizar(6, ["ABCE", "BCDF"])[0]))

fig, ax = plt.subplots(figsize=(7, 2.6))
for (k, n), r in mapa.items():
    y = {8: 0, 16: 1, 32: 2, 64: 3}[n]
    tono = {"III": "0.85", "IV": "0.6", "V": "0.35", "VI": "0.2",
            "VII": "0.2"}[r]
    ax.add_patch(plt.Rectangle((k - 0.45, y - 0.4), 0.9, 0.8,
                               color=tono))
    ax.text(k, y, r, ha="center", va="center", fontsize=8,
            color="black" if r in ("III", "IV") else "white")
for k in range(3, 9):
    for y, n in enumerate([8, 16, 32, 64]):
        if n == 2 ** k:
            ax.text(k, y, "completo", ha="center", va="center",
                    fontsize=6.5)
ax.set_xlim(2.5, 8.5)
ax.set_ylim(-0.6, 3.6)
ax.set_xticks(range(3, 9))
ax.set_yticks(range(4), ["8", "16", "32", "64"])
ax.set_xlabel("número de factores (k)", fontsize=7)
ax.set_ylabel("corridas", fontsize=7)
ax.tick_params(labelsize=6.5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap29_resolucion.png", dpi=300)
