"""Genera el libro de cálculo de diseño robusto de Taguchi (anexo G, cap.
36): arreglo L8 con arreglo externo de ruido, razón S/N, tabla de
respuesta, ANOVA con agrupamiento, predicción y confirmación, ajuste de
la media, función de pérdida y diseño de tolerancias. Todo fórmulas."""
import csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.utils import get_column_letter as L

R = "../cap36/"
l8 = list(csv.DictReader(open(R + "cap36_l8.csv")))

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


L8 = [[1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 2, 2, 2, 2],
      [1, 2, 2, 1, 1, 2, 2], [1, 2, 2, 2, 2, 1, 1],
      [2, 1, 2, 1, 2, 1, 2], [2, 1, 2, 2, 1, 2, 1],
      [2, 2, 1, 1, 2, 2, 1], [2, 2, 1, 2, 1, 1, 2]]
NOMS = ["A", "B", "A×B", "C", "A×C", "B×C", "e"]

# ---------------- Léame ----------------
ws = wb.active
ws.title = "Léame"
ws.column_dimensions["A"].width = 110
txt = [
    ("Diseño robusto de Taguchi y diseño de tolerancias, en hoja de "
     "cálculo", f_tit),
    ("Lean Six Sigma Black Belt: Guía Metodológica Completa · "
     "Capítulo 36 y anexo G", f_note),
    ("", f_n),
    ("Para qué sirve", f_sub),
    ("Hace completo un experimento de diseño de parámetros de Taguchi: "
     "un arreglo ortogonal L8 para los factores de control cruzado con un "
     "arreglo externo de cuatro condiciones de ruido. Calcula la media, la "
     "desviación estándar y la razón señal-ruido (S/N) nominal es mejor de "
     "cada corrida, las tablas de respuesta, el ANOVA de la S/N con "
     "porcentaje de contribución y agrupamiento de columnas pequeñas, la "
     "predicción de la S/N óptima con su intervalo para la confirmación y "
     "el ajuste de la media con el factor de ajuste. Además calcula la "
     "pérdida de Taguchi, la tolerancia económica de fabricación, la "
     "acumulación de tolerancias por peor caso y RSS y la elección "
     "económica de una tolerancia. Todo son fórmulas.", f_n),
    ("", f_n),
    ("El ejemplo", f_sub),
    ("Gotero autocompensado para riego (caso del capítulo 36). Respuesta: "
     "caudal en L/h, meta 2.00. Factores de control: A dureza de la "
     "membrana (50 y 70 Shore A), B ancho del laberinto (0.8 y 1.0 mm) y C "
     "profundidad de la cámara (0.6 y 0.9 mm), en las columnas 1, 2 y 4 "
     "del L8. Ruido: presión (1 y 3 bar) y temperatura del agua (15 y "
     "40 °C). Los datos son los mismos del ejemplo 1 de Python.", f_n),
    ("", f_n),
    ("Hojas", f_sub),
    ("L8: arreglo interno, datos del arreglo externo, media, s y S/N.",
     f_n),
    ("Respuesta: promedios de la S/N y de la media por nivel, efecto, "
     "rango de importancia y clasificación de cada factor.", f_n),
    ("ANOVA: suma de cuadrados de cada columna, porcentaje de "
     "contribución, agrupamiento, F y F crítica.", f_n),
    ("Predicción: S/N predicha, intervalo para la confirmación, ajuste "
     "de la media con B y comparación con la confirmación.", f_n),
    ("Pérdida: función de pérdida cuadrática, pérdida esperada de dos "
     "diseños y tolerancia de fabricación.", f_n),
    ("Tolerancias: acumulación del juego de la membrana y elección "
     "económica de la tolerancia de la cavidad.", f_n),
    ("", f_n),
    ("Convenciones", f_sub),
    ("Celdas amarillas con texto azul: datos que el usuario escribe. "
     "Celdas verdes: resultados clave. Todo lo demás son fórmulas. Para "
     "otro experimento con el L8, cambie los datos de ruido y los nombres; "
     "para asignar otros factores, cambie los niveles de las columnas.",
     f_n),
]
for i, (t, f) in enumerate(txt, start=1):
    c = ws[f"A{i}"]
    c.value = t
    c.font = f
    c.alignment = wrap

# ---------------- L8 ----------------
wl = wb.create_sheet("L8")
titulo(wl, "Arreglo interno L8 cruzado con el arreglo externo de ruido",
       "N1: 1 bar y 15 °C · N2: 3 bar y 15 °C · N3: 1 bar y 40 °C · "
       "N4: 3 bar y 40 °C. Caudal en L/h.")
cab = ["Corrida"] + [f"Columna {i}: {n}" for i, n in enumerate(NOMS, 1)] + [
    "N1", "N2", "N3", "N4", "Media", "s", "S/N (dB)"]
for j, t in enumerate(cab, 1):
    hdr(wl, f"{L(j)}4", t)
for i in range(8):
    r = 5 + i
    val(wl, f"A{r}", i + 1)
    for j in range(7):
        val(wl, f"{L(2 + j)}{r}", L8[i][j], font=f_in, fill=fill_in)
    for j, k in enumerate(["N1", "N2", "N3", "N4"]):
        val(wl, f"{L(9 + j)}{r}", float(l8[i][k]), font=f_in,
            fmt="0.000", fill=fill_in)
    val(wl, f"M{r}", f"=AVERAGE(I{r}:L{r})", fmt="0.0000")
    val(wl, f"N{r}", f"=STDEV(I{r}:L{r})", fmt="0.0000")
    val(wl, f"O{r}", f"=10*LOG10(M{r}^2/N{r}^2)", fmt="0.00",
        fill=fill_k)
val(wl, "N13", "Promedio", f_b)
val(wl, "O13", "=AVERAGE(O5:O12)", fmt="0.00", fill=fill_k)
nota(wl, "A15", "S/N nominal es mejor (tipo I) = 10·log10(media² / s²). "
     "Cada 6 dB de aumento equivale a reducir s a la mitad con la misma "
     "media.")
nota(wl, "A16", "Columnas 3, 5, 6 y 7: interacciones A×B, A×C, B×C y la "
     "columna de error (A×B×C) del L8 con A, B y C en las columnas 1, 2 "
     "y 4.")
wl.column_dimensions["A"].width = 9
for j in range(2, 16):
    wl.column_dimensions[L(j)].width = 10.5
wl.row_dimensions[4].height = 30

# ---------------- Respuesta ----------------
wr = wb.create_sheet("Respuesta")
titulo(wr, "Tablas de respuesta de la S/N y de la media",
       "Promedio de la columna S/N (o Media) en las corridas con cada "
       "nivel. Efecto = nivel 2 − nivel 1.")
for j, t in enumerate(["Factor (columna)", "S/N nivel 1", "S/N nivel 2",
                       "Efecto en S/N (dB)", "Rango", "Media nivel 1",
                       "Media nivel 2", "Efecto en la media",
                       "Clasificación"], 1):
    hdr(wr, f"{L(j)}4", t)
for i, n in enumerate(NOMS):
    r = 5 + i
    c = L(2 + i)
    val(wr, f"A{r}", f"{n} ({i + 1})", f_b)
    val(wr, f"B{r}", f"=AVERAGEIF(L8!{c}5:{c}12,1,L8!O5:O12)",
        fmt="0.00")
    val(wr, f"C{r}", f"=AVERAGEIF(L8!{c}5:{c}12,2,L8!O5:O12)",
        fmt="0.00")
    val(wr, f"D{r}", f"=C{r}-B{r}", fmt="0.00", fill=fill_k)
    val(wr, f"E{r}", f"=RANK(ABS(D{r}),$K$5:$K$11)")
    val(wr, f"F{r}", f"=AVERAGEIF(L8!{c}5:{c}12,1,L8!M5:M12)",
        fmt="0.0000")
    val(wr, f"G{r}", f"=AVERAGEIF(L8!{c}5:{c}12,2,L8!M5:M12)",
        fmt="0.0000")
    val(wr, f"H{r}", f"=G{r}-F{r}", fmt="0.0000", fill=fill_k)
    fx = (f'=IF(ABS(D{r})>=$B$14,IF(ABS(H{r})>=$B$15,"S/N y media",'
        f'"Solo S/N: fijar en el mejor nivel"),IF(ABS(H{r})>=$B$15,'
        f'"Factor de ajuste","Sin efecto: elegir el más barato"))')
    val(wr, f"I{r}", fx if n in "ABC" else "Interacción o error: ver ANOVA")
    wr[f"K{r}"].value = f"=ABS(D{r})"
    wr[f"K{r}"].font = f_note
filas(wr, "A", "B", 14, [
    ("Umbral de efecto en S/N (dB)", 2, "0.0", fill_in),
    ("Umbral de efecto en la media (L/h)", 0.05, "0.000", fill_in),
])
for f in (wr["B14"], wr["B15"]):
    f.font = f_in
nota(wr, "A17", "En una columna de interacción, el nivel 1 agrupa las "
     "corridas donde los dos factores están en el mismo nivel. Columna K: "
     "valor absoluto auxiliar para el rango.")
wr.column_dimensions["A"].width = 30
for c in "BCDEFGH":
    wr.column_dimensions[c].width = 12
wr.column_dimensions["I"].width = 32
wr.column_dimensions["K"].hidden = True
wr.row_dimensions[4].height = 30

# ---------------- ANOVA ----------------
wn = wb.create_sheet("ANOVA")
titulo(wn, "ANOVA de la S/N con porcentaje de contribución y "
       "agrupamiento", "SC de una columna = (suma nivel 2 − suma nivel 1)² "
       "/ 8. Se agrupan como error las columnas por debajo del umbral.")
for j, t in enumerate(["Columna", "Suma nivel 1", "Suma nivel 2",
                       "SC", "Contribución", "¿Agrupada?", "gl", "F",
                       "F crítica (5 %)", "¿Significativa?"], 1):
    hdr(wn, f"{L(j)}4", t)
for i, n in enumerate(NOMS):
    r = 5 + i
    c = L(2 + i)
    val(wn, f"A{r}", f"{n} ({i + 1})", f_b)
    val(wn, f"B{r}", f"=SUMIF(L8!{c}5:{c}12,1,L8!$O$5:$O$12)",
        fmt="0.00")
    val(wn, f"C{r}", f"=SUMIF(L8!{c}5:{c}12,2,L8!$O$5:$O$12)",
        fmt="0.00")
    val(wn, f"D{r}", f"=(C{r}-B{r})^2/8", fmt="0.00")
    val(wn, f"E{r}", f"=D{r}/$D$12", fmt="0.0%", fill=fill_k)
    val(wn, f"F{r}", f'=IF(E{r}<$B$15,"Sí","No")')
    val(wn, f"G{r}", 1)
    val(wn, f"H{r}", f'=IF(F{r}="No",D{r}/$B$14,"")', fmt="0.0")
    val(wn, f"I{r}", f'=IF(F{r}="No",FINV(0.05,1,$B$13),"")',
        fmt="0.00")
    val(wn, f"J{r}", f'=IF(F{r}="No",IF(H{r}>I{r},"Sí","No"),"")')
val(wn, "A12", "Total", f_b)
val(wn, "D12", "=SUM(D5:D11)", fmt="0.00")
val(wn, "E12", "=SUM(E5:E11)", fmt="0.0%")
val(wn, "G12", 7)
filas(wn, "A", "B", 13, [
    ("Grados de libertad del error agrupado", '=COUNTIF(F5:F11,"Sí")',
     "0"),
    ("Cuadrado medio del error agrupado (Ve)",
     '=SUMIF(F5:F11,"Sí",D5:D11)/B13', "0.000", fill_k),
    ("Umbral para agrupar (contribución)", 0.01, "0.0%", fill_in),
])
wn["B15"].font = f_in
nota(wn, "A17", "Taguchi agrupa las columnas pequeñas para estimar el "
     "error cuando no hay réplicas de la S/N. Agrupar demasiado infla F; "
     "conviene decidir el umbral antes de ver los resultados.")
wn.column_dimensions["A"].width = 40
for c in "BCDEFGHI":
    wn.column_dimensions[c].width = 12
wn.column_dimensions["J"].width = 16
wn.row_dimensions[4].height = 30

# ---------------- Predicción ----------------
wp = wb.create_sheet("Predicción")
titulo(wp, "Predicción, confirmación y ajuste de la media",
       "Con A, C y A×C activos, la S/N óptima se predice con el promedio "
       "de las corridas A2 C2 (corridas 6 y 8).")
filas(wp, "A", "B", 4, [
    ("S/N promedio global (dB)", "=L8!O13", "0.00"),
    ("Promedio S/N con A2", "=Respuesta!C5", "0.00"),
    ("Promedio S/N con C2", "=Respuesta!C8", "0.00"),
    ("Predicción aditiva sin interacción (dB)", "=B5+B6-B4", "0.00"),
    ("Predicción con la celda A2 C2 (dB)",
     "=AVERAGEIFS(L8!O5:O12,L8!B5:B12,2,L8!E5:E12,2)", "0.00", fill_k),
    ("Grados de libertad usados en la predicción", 3, "0", fill_in),
    ("Número efectivo de repeticiones", "=8/(1+B9)", "0.00"),
    ("Corridas de confirmación (cada una da una S/N)", 1, "0", fill_in),
    ("Semiancho del intervalo (dB)",
     "=SQRT(FINV(0.05,1,ANOVA!B13)*ANOVA!B14*(1/B10+1/B11))", "0.00",
     fill_k),
    ("Límite inferior (dB)", "=B8-B12", "0.00"),
    ("Límite superior (dB)", "=B8+B12", "0.00"),
    ("S/N observada en la confirmación (dB)", 35.1, "0.0", fill_in),
    ("¿La confirmación valida el modelo?",
     '=IF(AND(B15>=B13,B15<=B14),"Sí","No: revisar interacciones")',
     None, fill_k),
    ("", None, None),
    ("Paso 2. Media con A2 C2 y B1 (corrida 6)", "=L8!M10", "0.0000"),
    ("Media con A2 C2 y B2 (corrida 8)", "=L8!M12", "0.0000"),
    ("Meta del caudal (L/h)", 2.00, "0.00", fill_in),
    ("B codificado que da la meta", "=-1+2*(B20-B18)/(B19-B18)", "0.00",
     fill_k),
    ("Ancho del laberinto (mm)", "=0.9+0.1*B21", "0.000", fill_k),
])
wp["B9"].font = f_in
wp["B11"].font = f_in
wp["B15"].font = f_in
wp["B20"].font = f_in
nota(wp, "A24", "La interpolación lineal entre B1 y B2 supone que el "
     "caudal cambia en línea recta con el ancho; la confirmación lo "
     "verifica.")
wp.column_dimensions["A"].width = 50
wp.column_dimensions["B"].width = 26

# ---------------- Pérdida ----------------
wq = wb.create_sheet("Pérdida")
titulo(wq, "Función de pérdida de Taguchi y tolerancia de fabricación",
       "L(y) = k (y − m)², k = A0 / Δ0². Pérdida esperada = k [σ² + "
       "(μ − m)²].")
filas(wq, "A", "B", 4, [
    ("Meta m (L/h)", 2.00, "0.00", fill_in),
    ("Límite funcional Δ0 (L/h)", 0.20, "0.00", fill_in),
    ("Pérdida en el límite A0 (USD)", 0.60, "0.00", fill_in),
    ("k (USD por (L/h)²)", "=B6/B5^2", "0.00", fill_k),
    ("Goteros por año", 8000000, "#,##0", fill_in),
])
for j, t in enumerate(["Diseño", "Media μ", "Desviación σ",
                       "Pérdida por gotero (USD)", "Pérdida anual (USD)"],
                      1):
    hdr(wq, f"{L(j)}10", t)
for r, (n, mu, s) in ((11, ("Gotero de referencia", 2.06, 0.09)),
                      (12, ("Gotero nuevo", 2.00, 0.035))):
    val(wq, f"A{r}", n, f_b)
    val(wq, f"B{r}", mu, f_in, "0.000", fill_in)
    val(wq, f"C{r}", s, f_in, "0.000", fill_in)
    val(wq, f"D{r}", f"=$B$7*(C{r}^2+(B{r}-$B$4)^2)", fmt="0.0000",
        fill=fill_k)
    val(wq, f"E{r}", f"=D{r}*$B$8", fmt="#,##0", fill=fill_k)
filas(wq, "A", "B", 14, [
    ("Costo de rechazar en la planta A (USD)", 0.04, "0.00", fill_in),
    ("Tolerancia de fabricación Δ = Δ0·√(A/A0) (L/h)",
     "=B5*SQRT(B14/B6)", "0.000", fill_k),
])
for c in ("B4", "B5", "B6", "B8", "B14"):
    wq[c].font = f_in
wq.column_dimensions["A"].width = 46
for c in "BCDE":
    wq.column_dimensions[c].width = 18
wq.row_dimensions[10].height = 30

# ---------------- Tolerancias ----------------
wt = wb.create_sheet("Tolerancias")
titulo(wt, "Acumulación de tolerancias y elección económica",
       "Juego G = A − B − C, especificación 0.30 ± 0.10 mm. Se supone "
       "tolerancia = ±3σ.")
for j, t in enumerate(["Pieza", "Signo", "Nominal (mm)",
                       "Tolerancia (mm)", "σ (mm)", "Varianza (mm²)",
                       "Aporte a la varianza"], 1):
    hdr(wt, f"{L(j)}4", t)
piezas = [("A: cavidad", 1, 4.00, 0.06), ("B: asiento", -1, 2.50, 0.04),
          ("C: membrana", -1, 1.20, 0.03)]
for i, (n, sg, nm, tl) in enumerate(piezas):
    r = 5 + i
    val(wt, f"A{r}", n, f_b)
    val(wt, f"B{r}", sg, f_in, fill=fill_in)
    val(wt, f"C{r}", nm, f_in, "0.00", fill_in)
    val(wt, f"D{r}", tl, f_in, "0.000", fill_in)
    val(wt, f"E{r}", f"=D{r}/3", fmt="0.0000")
    val(wt, f"F{r}", f"=E{r}^2", fmt="0.000000")
    val(wt, f"G{r}", f"=F{r}/$F$8", fmt="0.0%", fill=fill_k)
val(wt, "A8", "Juego G", f_b)
val(wt, "C8", "=SUMPRODUCT(B5:B7,C5:C7)", fmt="0.00")
val(wt, "E8", "=SQRT(F8)", fmt="0.0000")
val(wt, "F8", "=SUM(F5:F7)", fmt="0.000000")
filas(wt, "A", "B", 10, [
    ("Límite inferior de especificación (mm)", 0.20, "0.00", fill_in),
    ("Límite superior de especificación (mm)", 0.40, "0.00", fill_in),
    ("Peor caso: ± (mm)", "=SUM(D5:D7)", "0.000"),
    ("¿El peor caso cumple?",
     '=IF(AND(C8-B12>=B10,C8+B12<=B11),"Sí","No")', None),
    ("RSS: ± (mm)", "=SQRT(SUMSQ(D5:D7))", "0.0000"),
    ("RSS con factor de Bender (×1.5): ± (mm)", "=1.5*B14", "0.0000"),
    ("Cp previsto del juego", "=(B11-B10)/(6*E8)", "0.00", fill_k),
])
wt["B10"].font = f_in
wt["B11"].font = f_in
hdr(wt, "A19", "Tolerancia de la cavidad (mm)")
for j, t in enumerate(["Costo adicional por gotero (USD)",
                       "Varianza del juego (mm²)",
                       "Pérdida por gotero (USD)",
                       "Costo total por gotero (USD)", "¿Mejor?"], 2):
    hdr(wt, f"{L(j)}19", t)
filas(wt, "A", "B", 25, [
    ("Límite funcional del juego Δ0 (mm)", 0.10, "0.00", fill_in),
    ("Pérdida en el límite A0 (USD)", 0.60, "0.00", fill_in),
    ("k del juego (USD por mm²)", "=B26/B25^2", "0.0"),
])
wt["B25"].font = f_in
wt["B26"].font = f_in
for i, (tl, co) in enumerate(((0.06, 0), (0.04, 0.003), (0.02, 0.015))):
    r = 20 + i
    val(wt, f"A{r}", tl, f_in, "0.00", fill_in)
    val(wt, f"B{r}", co, f_in, "0.000", fill_in)
    val(wt, f"C{r}", f"=(A{r}/3)^2+$F$6+$F$7", fmt="0.000000")
    val(wt, f"D{r}", f"=$B$27*C{r}", fmt="0.0000")
    val(wt, f"E{r}", f"=B{r}+D{r}", fmt="0.0000", fill=fill_k)
    val(wt, f"F{r}", f'=IF(E{r}=MIN($E$20:$E$22),"Sí","")')
nota(wt, "A29", "Diseño de tolerancias de Taguchi: se estrecha una "
     "tolerancia solo mientras lo que baja la pérdida supera lo que sube "
     "el costo.")
wt.column_dimensions["A"].width = 44
for c in "BCDEFG":
    wt.column_dimensions[c].width = 16
wt.row_dimensions[4].height = 30
wt.row_dimensions[19].height = 45

for _ws in wb.worksheets:
    _ws.page_setup.orientation = "landscape"
    _ws.sheet_properties.pageSetUpPr.fitToPage = True
    _ws.page_setup.fitToWidth = 1
    _ws.page_setup.fitToHeight = 0

wb.save("LSSBB_AnexoG_Taguchi_Diseno_Robusto.xlsx")
