"""Genera el libro de cálculo de superficie de respuesta (anexo G, cap.
30): ruta de ascenso, diseño central compuesto rotable con 2 factores,
modelo de segundo orden, ANOVA con falta de ajuste, punto estacionario,
análisis canónico, mapa de la superficie y deseabilidad. Todo fórmulas."""
import csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.utils import get_column_letter as L

R = "../cap30/"
dcc = list(csv.DictReader(open(R + "cap30_dcc.csv")))

F = "Arial"
f_tit = Font(name=F, size=14, bold=True)
f_sub = Font(name=F, size=11, bold=True)
f_n = Font(name=F, size=10)
f_b = Font(name=F, size=10, bold=True)
f_in = Font(name=F, size=10, color="0000FF")
f_note = Font(name=F, size=9, italic=True, color="555555")
fill_in = PatternFill("solid", fgColor="FFF2CC")
fill_h = PatternFill("solid", fgColor="D9D9D9")
fill_k = PatternFill("solid", fgColor="E2EFDA")
thin = Side(style="thin", color="999999")
box = Border(left=thin, right=thin, top=thin, bottom=thin)
center = Alignment(horizontal="center", vertical="center", wrap_text=True)
wrap = Alignment(wrap_text=True, vertical="top")
wb = Workbook()


def hdr(ws, cell, text):
    c = ws[cell]
    c.value = text
    c.font = f_b
    c.fill = fill_h
    c.alignment = center
    c.border = box


def val(ws, cell, v, font=f_n, fmt=None, fill=None):
    c = ws[cell]
    c.value = v
    c.font = font
    c.border = box
    c.alignment = Alignment(horizontal="center", vertical="center")
    if fmt:
        c.number_format = fmt
    if fill:
        c.fill = fill
    return c


def nota(ws, cell, text):
    ws[cell].value = text
    ws[cell].font = f_note


def titulo(ws, texto, sub=None):
    ws["A1"].value = texto
    ws["A1"].font = f_tit
    if sub:
        nota(ws, "A2", sub)


def filas(ws, col_lab, col_val, r0, items, ancho=None):
    for i, it in enumerate(items):
        lab, f, fmt = it[:3]
        r = r0 + i
        val(ws, f"{col_lab}{r}", lab, f_b).alignment = Alignment(
            horizontal="left", vertical="center", wrap_text=True)
        fill = it[3] if len(it) > 3 else None
        val(ws, f"{col_val}{r}", f, fmt=fmt, fill=fill)


# ---------------- Léame ----------------
ws = wb.active
ws.title = "Léame"
ws.column_dimensions["A"].width = 110
txt = [
    ("Superficie de respuesta con dos factores, en hoja de cálculo", f_tit),
    ("Lean Six Sigma Black Belt: Guía Metodológica Completa · "
     "Capítulo 30 y anexo G", f_note),
    ("", f_n),
    ("Para qué sirve", f_sub),
    ("Lleva un proceso al óptimo en dos etapas: la ruta de ascenso más "
     "pronunciado y un diseño central compuesto rotable (13 corridas con 5 "
     "puntos centrales). Ajusta el modelo de segundo orden con las mismas "
     "fórmulas del cálculo a mano del capítulo, prueba la falta de ajuste, "
     "encuentra el punto estacionario y su naturaleza (máximo, mínimo o "
     "silla), dibuja la superficie como un mapa de grises y busca la mejor "
     "combinación de dos respuestas con la función de deseabilidad. Todo "
     "son fórmulas.", f_n),
    ("", f_n),
    ("El ejemplo", f_sub),
    ("Línea de pintura en polvo de una fábrica de muebles metálicos (caso "
     "de los capítulos 29 y 30). Respuestas: adherencia (MPa), que se "
     "quiere alta, y costo de gas por lote (USD), que se quiere bajo. "
     "Factores: temperatura del horno y tiempo de curado. Los datos son "
     "los mismos de los ejemplos de Python del capítulo 30.", f_n),
    ("", f_n),
    ("Hojas", f_sub),
    ("Ascenso: dirección y pasos de la ruta de ascenso a partir de los "
     "coeficientes del modelo de primer orden.", f_n),
    ("Datos: niveles, alfa rotable y las 13 corridas del diseño central "
     "compuesto en unidades codificadas y reales.", f_n),
    ("Modelo: sumas de productos, coeficientes del modelo de segundo orden, "
     "predicciones y residuos.", f_n),
    ("ANOVA: regresión, residuo, falta de ajuste y error puro.", f_n),
    ("Óptimo: punto estacionario, respuesta predicha, valores propios y "
     "tipo de superficie.", f_n),
    ("Superficie: mapa de la adherencia predicha en la región explorada.",
     f_n),
    ("Deseabilidad: funciones individuales y global, búsqueda del mejor "
     "punto en una rejilla y evaluación de cualquier punto.", f_n),
    ("", f_n),
    ("Convenciones", f_sub),
    ("Celdas amarillas con texto azul: datos que el usuario escribe. "
     "Celdas verdes: resultados clave. Todo lo demás son fórmulas. La hoja "
     "supone un diseño central compuesto rotable de dos factores con la "
     "misma estructura de 13 corridas.", f_n),
]
for i, (t, f) in enumerate(txt, start=1):
    c = ws[f"A{i}"]
    c.value = t
    c.font = f
    c.alignment = wrap

# ---------------- Ascenso ----------------
wa = wb.create_sheet("Ascenso")
titulo(wa, "Ruta de ascenso más pronunciado",
       "Se avanza en la dirección del gradiente del modelo de primer "
       "orden: el tiempo se mueve en proporción b2 / b1.")
filas(wa, "A", "B", 4, [
    ("Coeficiente de la temperatura (b1, codificado)", 0.7475, "0.0000",
     fill_in),
    ("Coeficiente del tiempo (b2, codificado)", 0.639, "0.0000", fill_in),
    ("Centro de partida: temperatura (°C)", 190, "0.0", fill_in),
    ("Centro de partida: tiempo (min)", 15, "0.00", fill_in),
    ("Semirrango de la temperatura (°C)", 10, "0.0", fill_in),
    ("Semirrango del tiempo (min)", 5, "0.0", fill_in),
    ("Paso codificado en temperatura", 0.5, "0.00", fill_in),
    ("Paso codificado en tiempo = paso · b2 / b1", "=B10*B5/B4", "0.000"),
    ("Paso real en temperatura (°C)", "=B10*B8", "0.0"),
    ("Paso real en tiempo (min)", "=B11*B9", "0.00")])
for j, h in enumerate(["Paso", "Temperatura (°C)", "Tiempo (min)",
                       "Adherencia medida (MPa)"]):
    hdr(wa, f"{'DEFG'[j]}3", h)
medidas = [13.61, 14.40, 14.63, 14.65, 14.12, 13.41]
for k in range(6):
    r = 4 + k
    val(wa, f"D{r}", k)
    val(wa, f"E{r}", f"=$B$6+D{r}*$B$12", fmt="0.0")
    val(wa, f"F{r}", f"=$B$7+D{r}*$B$13", fmt="0.00")
    val(wa, f"G{r}", medidas[k], f_in, "0.00", fill_in)
val(wa, "D11", "Mejor paso", f_b)
val(wa, "E11", "=INDEX(D4:D9,MATCH(MAX(G4:G9),G4:G9,0))", fill=fill_k)
nota(wa, "D13", "Se avanza hasta que la respuesta deja de subir; el "
     "mejor punto (o uno cercano y operable) es el centro del siguiente "
     "diseño.")
wa.column_dimensions["A"].width = 46
wa.column_dimensions["B"].width = 12
wa.column_dimensions["C"].width = 3
for c in "DEFG":
    wa.column_dimensions[c].width = 16
wa.row_dimensions[3].height = 30

# ---------------- Datos ----------------
wd = wb.create_sheet("Datos")
titulo(wd, "Diseño central compuesto rotable con 2 factores",
       "4 puntos factoriales, 4 axiales a ±alfa y 5 centrales.")
filas(wd, "A", "B", 4, [
    ("Centro de la temperatura (°C)", 200, "0.0", fill_in),
    ("Semirrango de la temperatura (°C)", 10, "0.0", fill_in),
    ("Centro del tiempo (min)", 20, "0.0", fill_in),
    ("Semirrango del tiempo (min)", 5, "0.0", fill_in),
    ("Alfa rotable = (2^k)^(1/4)", "=(2^2)^(1/4)", "0.0000")])
cods = [(-1, -1), (1, -1), (-1, 1), (1, 1), ("-a", 0), ("a", 0),
        (0, "-a"), (0, "a")] + [(0, 0)] * 5
tipo = ["factorial"] * 4 + ["axial"] * 4 + ["central"] * 5
for j, h in enumerate(["Corrida", "Tipo", "x1", "x2",
                       "Temperatura (°C)", "Tiempo (min)",
                       "Adherencia (MPa)"]):
    hdr(wd, f"{'ABCDEFG'[j]}11", h)


def cod(v):
    return {"-a": "=-$B$8", "a": "=$B$8"}.get(v, v)


for i in range(13):
    r = 12 + i
    val(wd, f"A{r}", i + 1)
    val(wd, f"B{r}", tipo[i])
    val(wd, f"C{r}", cod(cods[i][0]), fmt="0.000")
    val(wd, f"D{r}", cod(cods[i][1]), fmt="0.000")
    val(wd, f"E{r}", f"=$B$4+$B$5*C{r}", fmt="0.0")
    val(wd, f"F{r}", f"=$B$6+$B$7*D{r}", fmt="0.0")
    val(wd, f"G{r}", float(dcc[i]["y"]), f_in, "0.00", fill_in)
wd.column_dimensions["A"].width = 34
wd.column_dimensions["B"].width = 12
for c in "CDEFG":
    wd.column_dimensions[c].width = 14
wd.row_dimensions[11].height = 30

# ---------------- Modelo ----------------
wm = wb.create_sheet("Modelo")
titulo(wm, "Modelo de segundo orden ajustado con las fórmulas del "
       "cálculo a mano",
       "ŷ = b0 + b1·x1 + b2·x2 + b11·x1² + b22·x2² + b12·x1·x2")
X1, X2, Y = "Datos!$C$12:$C$24", "Datos!$D$12:$D$24", "Datos!$G$12:$G$24"
filas(wm, "A", "B", 4, [
    ("N (corridas)", f"=COUNT({Y})", "0"),
    ("Σy", f"=SUM({Y})", "0.0000"),
    ("Σx1·y", f"=SUMPRODUCT({X1},{Y})", "0.0000"),
    ("Σx2·y", f"=SUMPRODUCT({X2},{Y})", "0.0000"),
    ("Σx1·x2·y", f"=SUMPRODUCT({X1},{X2},{Y})", "0.0000"),
    ("P = Σx1²·y", f"=SUMPRODUCT({X1},{X1},{Y})", "0.0000"),
    ("Q = Σx2²·y", f"=SUMPRODUCT({X2},{X2},{Y})", "0.0000"),
    ("Σx1² (= Σx2²)", f"=SUMPRODUCT({X1},{X1})", "0.0000"),
    ("Σx1·x2 al cuadrado", f"=SUMPRODUCT({X1},{X1},{X2},{X2})", "0.0000"),
    ("Σx1⁴ (= Σx2⁴)", f"=SUMPRODUCT({X1},{X1},{X1},{X1})", "0.0000")])
hdr(wm, "D3", "Coeficiente")
hdr(wm, "E3", "Fórmula")
hdr(wm, "F3", "Valor")
coef = [
    ("b1", "Σx1·y / Σx1²", "=B6/B11"),
    ("b2", "Σx2·y / Σx2²", "=B7/B11"),
    ("b12", "Σx1·x2·y / Σ(x1·x2)²", "=B8/B12"),
    ("b11 − b22", "(P − Q) / (Σx1⁴ − Σx1²x2²)", "=(B9-B10)/(B13-B12)"),
    ("b0", "de N·b0 + Σx1²·(b11 + b22) = Σy y "
     "2·Σx1²·b0 + (Σx1⁴ + Σx1²x2²)·(b11 + b22) = P + Q",
     "=(B5*(B13+B12)-B11*(B9+B10))/(B4*(B13+B12)-2*B11^2)"),
    ("b11 + b22", "(Σy − N·b0) / Σx1²", "=(B5-B4*F8)/B11"),
    ("b11", "[(b11 + b22) + (b11 − b22)] / 2", "=(F9+F7)/2"),
    ("b22", "[(b11 + b22) − (b11 − b22)] / 2", "=(F9-F7)/2")]
for i, (n, fx, f) in enumerate(coef):
    r = 4 + i
    val(wm, f"D{r}", n, f_b)
    c = val(wm, f"E{r}", fx)
    c.alignment = Alignment(horizontal="left", vertical="center",
                            wrap_text=True)
    val(wm, f"F{r}", f, fmt="0.0000",
        fill=fill_k if n in ("b0", "b1", "b2", "b12", "b11", "b22")
        else None)
for j, h in enumerate(["Corrida", "x1", "x2", "y", "ŷ", "Residuo"]):
    hdr(wm, f"{'HIJKLM'[j]}3", h)
for i in range(13):
    r = 4 + i
    dr = 12 + i
    val(wm, f"H{r}", i + 1)
    val(wm, f"I{r}", f"=Datos!C{dr}", fmt="0.000")
    val(wm, f"J{r}", f"=Datos!D{dr}", fmt="0.000")
    val(wm, f"K{r}", f"=Datos!G{dr}", fmt="0.00")
    val(wm, f"L{r}", f"=$F$8+$F$4*I{r}+$F$5*J{r}+$F$10*I{r}^2"
        f"+$F$11*J{r}^2+$F$6*I{r}*J{r}", fmt="0.000")
    val(wm, f"M{r}", f"=K{r}-L{r}", fmt="0.000")
nota(wm, "A16", "En un diseño central compuesto, x1, x2 y x1·x2 son "
     "ortogonales a todo lo demás; b0, b11 y b22 se obtienen de un "
     "sistema de tres ecuaciones que se resuelve con sumas y restas.")
wm.column_dimensions["A"].width = 22
wm.column_dimensions["B"].width = 12
wm.column_dimensions["C"].width = 3
wm.column_dimensions["D"].width = 12
wm.column_dimensions["E"].width = 44
wm.column_dimensions["F"].width = 11
wm.column_dimensions["G"].width = 3
for c in "HIJKLM":
    wm.column_dimensions[c].width = 10
wm.row_dimensions[8].height = 45

# ---------------- ANOVA ----------------
wn = wb.create_sheet("ANOVA")
titulo(wn, "ANOVA del modelo de segundo orden con falta de ajuste")
for j, h in enumerate(["Fuente", "Grados de libertad", "Suma de cuadrados",
                       "Cuadrado medio", "F", "Valor p", "F crítico (α = 0.05)"]):
    hdr(wn, f"{'ABCDEFG'[j]}3", h)
YC = "Datos!$G$20:$G$24"
lineas = [
    ("Regresión", 5, "=C8-C5"),
    ("Residuo", "=Modelo!B4-6", "=SUMSQ(Modelo!M4:M16)"),
    ("  Falta de ajuste", "=B5-B7", "=C5-C7"),
    ("  Error puro (centros)", f"=COUNT({YC})-1", f"=DEVSQ({YC})"),
    ("Total", "=Modelo!B4-1", f"=DEVSQ({Y})")]
for i, (n, gl, sc) in enumerate(lineas):
    r = 4 + i
    val(wn, f"A{r}", n, f_b)
    val(wn, f"B{r}", gl)
    val(wn, f"C{r}", sc, fmt="0.0000")
for r in (4, 5, 6, 7):
    val(wn, f"D{r}", f"=C{r}/B{r}", fmt="0.0000")
val(wn, "E4", "=D4/D5", fmt="0.00")
val(wn, "F4", "=FDIST(E4,B4,B5)", fmt="0.0000")
val(wn, "G4", "=FINV(0.05,B4,B5)", fmt="0.00")
val(wn, "E6", "=D6/D7", fmt="0.00")
val(wn, "F6", "=FDIST(E6,B6,B7)", fmt="0.0000")
val(wn, "G6", "=FINV(0.05,B6,B7)", fmt="0.00")
filas(wn, "A", "C", 10, [
    ("R²", "=C4/C8", "0.0000"),
    ("R² ajustado", "=1-D5/(C8/B8)", "0.0000"),
    ("¿Falta de ajuste significativa? (α = 0.05)",
     '=IF(F6<0.05,"Sí","No")', None, fill_k)])
wn.merge_cells("A10:B10")
wn.merge_cells("A11:B11")
wn.merge_cells("A12:B12")
nota(wn, "A14", "El residuo se divide en error puro (variación entre "
     "puntos centrales) y falta de ajuste (lo que el modelo de segundo "
     "orden no explica). Las filas con sangría suman el residuo.")
wn.column_dimensions["A"].width = 26
for c in "BCDEFG":
    wn.column_dimensions[c].width = 14
wn.row_dimensions[3].height = 30

# ---------------- Óptimo ----------------
wo = wb.create_sheet("Óptimo")
titulo(wo, "Punto estacionario y análisis canónico",
       "xs = −½ B⁻¹ b, con B = [[b11, b12/2], [b12/2, b22]] y "
       "b = [b1, b2].")
filas(wo, "A", "B", 4, [
    ("b1", "=Modelo!F4", "0.0000"),
    ("b2", "=Modelo!F5", "0.0000"),
    ("b11", "=Modelo!F10", "0.0000"),
    ("b22", "=Modelo!F11", "0.0000"),
    ("b12 / 2", "=Modelo!F6/2", "0.0000"),
    ("Determinante de B = b11·b22 − (b12/2)²", "=B6*B7-B8^2", "0.000000"),
    ("x1 estacionario = −½ (b22·b1 − (b12/2)·b2) / det",
     "=-0.5*(B7*B4-B8*B5)/B9", "0.0000", fill_k),
    ("x2 estacionario = −½ (b11·b2 − (b12/2)·b1) / det",
     "=-0.5*(B6*B5-B8*B4)/B9", "0.0000", fill_k),
    ("Temperatura estacionaria (°C)", "=Datos!B4+Datos!B5*B10", "0.0",
     fill_k),
    ("Tiempo estacionario (min)", "=Datos!B6+Datos!B7*B11", "0.0",
     fill_k),
    ("Respuesta predicha = b0 + ½ (b1·x1 + b2·x2)",
     "=Modelo!F8+0.5*(B4*B10+B5*B11)", "0.00", fill_k),
    ("Valor propio 1 = media − raíz", "=(B6+B7)/2-SQRT(((B6-B7)/2)^2+B8^2)",
     "0.0000"),
    ("Valor propio 2 = media + raíz", "=(B6+B7)/2+SQRT(((B6-B7)/2)^2+B8^2)",
     "0.0000"),
    ("Tipo de punto estacionario",
     '=IF(B16<0,"Máximo",IF(B15>0,"Mínimo","Punto de silla"))', None,
     fill_k),
    ("¿Dentro de la región explorada? (distancia ≤ alfa)",
     '=IF(SQRT(B10^2+B11^2)<=Datos!B8,"Sí","No")', None)])
nota(wo, "A20", "Si los dos valores propios son negativos, es un máximo; "
     "si son positivos, un mínimo; si tienen signos distintos, una silla. "
     "Un valor propio cercano a cero indica una cresta.")
wo.column_dimensions["A"].width = 54
wo.column_dimensions["B"].width = 14

# ---------------- Superficie ----------------
wg = wb.create_sheet("Superficie")
titulo(wg, "Adherencia predicha en la región explorada (MPa)",
       "Filas: tiempo; columnas: temperatura. Las celdas vacías quedan "
       "fuera del círculo de radio alfa.")
pasos = [round(-1.4 + 0.2 * i, 1) for i in range(15)]
val(wg, "A4", "x2 \\ x1", f_b, fill=fill_h)
val(wg, "B4", "Tiempo (min) \\ Temperatura (°C)", f_b, fill=fill_h)
wg["B4"].alignment = center
for j, v in enumerate(pasos):
    c = L(3 + j)
    val(wg, f"{c}3", v, f_b, "0.0", fill_h)
    val(wg, f"{c}4", f"=Datos!$B$4+Datos!$B$5*{c}3", f_b, "0", fill_h)
for i, v in enumerate(reversed(pasos)):
    r = 5 + i
    val(wg, f"A{r}", v, f_b, "0.0", fill_h)
    val(wg, f"B{r}", f"=Datos!$B$6+Datos!$B$7*A{r}", f_b, "0.0", fill_h)
    for j in range(15):
        c = L(3 + j)
        x1, x2 = f"{c}$3", f"$A{r}"
        val(wg, f"{c}{r}",
            f'=IF({x1}^2+{x2}^2<=2.0001,Modelo!$F$8+Modelo!$F$4*{x1}'
            f'+Modelo!$F$5*{x2}+Modelo!$F$10*{x1}^2+Modelo!$F$11*{x2}^2'
            f'+Modelo!$F$6*{x1}*{x2},"")', fmt="0.00")
wg.conditional_formatting.add(
    "C5:Q19", ColorScaleRule(start_type="num", start_value=13,
                             start_color="FFFFFF", end_type="num",
                             end_value=14.7, end_color="7F7F7F"))
nota(wg, "A21", "Más oscuro = mayor adherencia. El máximo queda cerca del "
     "centro (200 °C y 20 min).")
wg.column_dimensions["A"].width = 8
wg.column_dimensions["B"].width = 18
for j in range(15):
    wg.column_dimensions[L(3 + j)].width = 6.5
wg.row_dimensions[4].height = 30

# ---------------- Deseabilidad ----------------
wz = wb.create_sheet("Deseabilidad")
titulo(wz, "Optimización de dos respuestas con la deseabilidad de "
       "Derringer y Suich (1980)",
       "d1: adherencia, mayor es mejor; d2: costo de gas, menor es mejor; "
       "D = raíz(d1 · d2).")
filas(wz, "A", "B", 4, [
    ("Adherencia mínima aceptable, L (MPa)", 13.5, "0.00", fill_in),
    ("Adherencia objetivo, T (MPa)", 14.5, "0.00", fill_in),
    ("Costo objetivo, T (USD por lote)", 9, "0.00", fill_in),
    ("Costo máximo aceptable, U (USD por lote)", 16, "0.00", fill_in),
    ("Costo = k · (temperatura − 25) · tiempo; k", 0.004, "0.000",
     fill_in)])
hdr(wz, "A10", "Evaluar un punto")
hdr(wz, "B10", "Valor")
filas(wz, "A", "B", 11, [
    ("Temperatura (°C)", 201, "0.0", fill_in),
    ("Tiempo (min)", 15.6, "0.0", fill_in),
    ("x1 codificado", "=(B11-Datos!B4)/Datos!B5", "0.000"),
    ("x2 codificado", "=(B12-Datos!B6)/Datos!B7", "0.000"),
    ("Adherencia predicha (MPa)",
     "=Modelo!F8+Modelo!F4*B13+Modelo!F5*B14+Modelo!F10*B13^2"
     "+Modelo!F11*B14^2+Modelo!F6*B13*B14", "0.00"),
    ("Costo (USD por lote)", "=B8*(B11-25)*B12", "0.00"),
    ("d1", "=MAX(0,MIN(1,(B15-B4)/(B5-B4)))", "0.000"),
    ("d2", "=MAX(0,MIN(1,(B7-B16)/(B7-B6)))", "0.000"),
    ("D", "=SQRT(B17*B18)", "0.000", fill_k)])
hdr(wz, "A22", "Mejor punto de la rejilla")
hdr(wz, "B22", "Valor")
filas(wz, "A", "B", 23, [
    ("D máxima", "=MAX(L4:L228)", "0.000", fill_k),
    ("Fila de la rejilla", "=MATCH(B23,L4:L228,0)", "0"),
    ("Temperatura (°C)", "=INDEX(F4:F228,B24)", "0.0", fill_k),
    ("Tiempo (min)", "=INDEX(G4:G228,B24)", "0.0", fill_k),
    ("Adherencia predicha (MPa)", "=INDEX(H4:H228,B24)", "0.00"),
    ("Costo (USD por lote)", "=INDEX(I4:I228,B24)", "0.00")])
for j, h in enumerate(["x1", "x2", "Temperatura (°C)", "Tiempo (min)",
                       "Adherencia (MPa)", "Costo (USD)", "d1", "d2",
                       "D"]):
    hdr(wz, f"{'DEFGHIJKL'[j]}3", h)
rej = [(a, b) for b in pasos for a in pasos]
for i, (a, b) in enumerate(rej):
    r = 4 + i
    val(wz, f"D{r}", a, fmt="0.0")
    val(wz, f"E{r}", b, fmt="0.0")
    val(wz, f"F{r}", f"=Datos!$B$4+Datos!$B$5*D{r}", fmt="0.0")
    val(wz, f"G{r}", f"=Datos!$B$6+Datos!$B$7*E{r}", fmt="0.0")
    val(wz, f"H{r}", f"=Modelo!$F$8+Modelo!$F$4*D{r}+Modelo!$F$5*E{r}"
        f"+Modelo!$F$10*D{r}^2+Modelo!$F$11*E{r}^2+Modelo!$F$6*D{r}*E{r}",
        fmt="0.00")
    val(wz, f"I{r}", f"=$B$8*(F{r}-25)*G{r}", fmt="0.00")
    val(wz, f"J{r}", f"=MAX(0,MIN(1,(H{r}-$B$4)/($B$5-$B$4)))",
        fmt="0.000")
    val(wz, f"K{r}", f"=MAX(0,MIN(1,($B$7-I{r})/($B$7-$B$6)))",
        fmt="0.000")
    val(wz, f"L{r}", f"=IF(D{r}^2+E{r}^2<=2.0001,SQRT(J{r}*K{r}),0)",
        fmt="0.000")
nota(wz, "A30", "La rejilla recorre la región explorada en pasos de 0.2 "
     "codificados; fuera del círculo de radio alfa, D se fija en cero "
     "para no extrapolar.")
wz.column_dimensions["A"].width = 44
wz.column_dimensions["B"].width = 12
wz.column_dimensions["C"].width = 3
for c in "DEFGHIJKL":
    wz.column_dimensions[c].width = 12
wz.row_dimensions[3].height = 30

for _ws in wb.worksheets:
    _ws.page_setup.orientation = "landscape"
    _ws.sheet_properties.pageSetUpPr.fitToPage = True
    _ws.page_setup.fitToWidth = 1
    _ws.page_setup.fitToHeight = 0

wb.save("LSSBB_AnexoG_Superficie_Respuesta.xlsx")
