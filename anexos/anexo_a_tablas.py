"""Anexo A. Genera las tablas estadísticas del libro en formato Markdown:
normal estándar, conversión de nivel sigma a DPMO, t, chi-cuadrado, F y
constantes de las cartas de control. Todo se calcula con SciPy."""
import math
import numpy as np
from scipy import stats, integrate

out = []


def tabla(enc, filas):
    anchos = [max(8, len(e)) for e in enc]
    out.append("| " + " | ".join(enc) + " |")
    out.append("|" + "|".join("-" * (a + 2) for a in anchos) + "|")
    for f in filas:
        out.append("| " + " | ".join(f) + " |")
    out.append("")


# A.1 Normal estándar acumulada
for parte, cols in (("TABLA_A1a", range(5)), ("TABLA_A1b", range(5, 10))):
    out.append(parte)
    enc = ["z"] + [f"0.0{j}" for j in cols]
    filas = [[f"{i / 10:.1f}"] + [f"{stats.norm.cdf(i / 10 + j / 100):.4f}"
                                  for j in cols] for i in range(35)]
    tabla(enc, filas)

# A.2 Nivel sigma (corto plazo, desplazamiento de 1.5) frente a DPMO
out.append("TABLA_A2")
enc = ["Nivel sigma", "DPMO", "Rendimiento (%)", "Nivel sigma ",
       "DPMO ", "Rendimiento (%) "]
niv = np.round(np.arange(1.0, 6.01, 0.1), 1)
mitad = (len(niv) + 1) // 2
filas = []
for k in range(mitad):
    fila = []
    for s in (niv[k], niv[k + mitad] if k + mitad < len(niv) else None):
        if s is None:
            fila += ["", "", ""]
            continue
        dpmo = stats.norm.sf(s - 1.5) * 1e6
        d = f"{dpmo:,.1f}" if dpmo < 100 else f"{dpmo:,.0f}"
        fila += [f"{s:.1f}", d.replace(",", " "),
                 f"{100 - dpmo / 1e4:.5f}"]
    filas.append(fila)
tabla(enc, filas)

# A.3 Valores críticos de t (cola derecha)
out.append("TABLA_A3")
al = [0.10, 0.05, 0.025, 0.01, 0.005]
enc = ["gl"] + [f"α = {a}" for a in al]
gls = list(range(1, 31)) + [40, 60, 120, None]
filas = [[("∞" if g is None else str(g))] +
         [f"{(stats.norm.isf(a) if g is None else stats.t.isf(a, g)):.3f}"
          for a in al] for g in gls]
tabla(enc, filas)

# A.4 Valores críticos de chi-cuadrado (probabilidad en la cola derecha)
out.append("TABLA_A4")
al = [0.995, 0.99, 0.975, 0.95, 0.05, 0.025, 0.01, 0.005]
enc = ["gl"] + [f"{a}" for a in al]
filas = [[str(g)] + [f"{stats.chi2.isf(a, g):.2f}" for a in al]
         for g in list(range(1, 31)) + [40, 50, 60, 80, 100]]
tabla(enc, filas)

# A.5 Valores críticos de F con α = 0.05
for parte, v1s in (("TABLA_A5a", [1, 2, 3, 4, 5, 6]),
                   ("TABLA_A5b", [7, 8, 10, 12, 15, 20])):
    out.append(parte)
    enc = ["ν2 \\ ν1"] + [str(v) for v in v1s]
    filas = [[str(v2)] + [f"{stats.f.isf(0.05, v1, v2):.2f}"
                          for v1 in v1s]
             for v2 in list(range(1, 21)) + [24, 30, 40, 60, 120]]
    tabla(enc, filas)


# A.6 Constantes de las cartas de control
def d2(n):
    f = lambda x: 1 - (1 - stats.norm.cdf(x))**n - stats.norm.cdf(x)**n
    return integrate.quad(f, -np.inf, np.inf)[0]


def d3(n):
    F = stats.norm.cdf
    g = lambda y, x: 1 - F(y)**n - (1 - F(x))**n + (F(y) - F(x))**n
    er2 = 2 * integrate.dblquad(g, -8, 8, lambda x: x, lambda x: 8)[0]
    return np.sqrt(er2 - d2(n)**2)


filas_r, filas_s = [], []
for n in range(2, 11):
    a, b = d2(n), d3(n)
    c4 = np.sqrt(2 / (n - 1)) * np.exp(math.lgamma(n / 2)
                                       - math.lgamma((n - 1) / 2))
    s = np.sqrt(1 - c4**2) / c4
    filas_r.append([str(n), f"{3 / (a * np.sqrt(n)):.3f}", f"{a:.3f}",
                    f"{b:.3f}", f"{max(0, 1 - 3 * b / a):.3f}",
                    f"{1 + 3 * b / a:.3f}", f"{3 / a:.3f}"])
    filas_s.append([str(n), f"{3 / (c4 * np.sqrt(n)):.3f}", f"{c4:.4f}",
                    f"{max(0, 1 - 3 * s):.3f}", f"{1 + 3 * s:.3f}"])
out.append("TABLA_A6a")
tabla(["n", "A2", "d2", "d3", "D3", "D4", "E2"], filas_r)
out.append("TABLA_A6b")
tabla(["n", "A3", "c4", "B3", "B4"], filas_s)
open("anexo_a_tablas.md", "w").write("\n".join(out))
print("\n".join(out[-12:]))
