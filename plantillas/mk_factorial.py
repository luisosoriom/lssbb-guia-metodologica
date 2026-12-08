"""Genera el libro de cálculo del factorial 2^3 con dos réplicas
(anexo G, cap. 28). Todos los cálculos son fórmulas de la hoja."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import LineChart, BarChart, Reference, Series
from openpyxl.chart.series import SeriesLabel
from openpyxl.chart.data_source import StrRef
from openpyxl.comments import Comment

# Datos del caso (lavandería industrial), en orden estándar de Yates
nombres = ["(1)", "a", "b", "ab", "c", "ac", "bc", "abc"]
rep1 = [84.4, 83.7, 80.1, 89.8, 80.8, 82.8, 80.5, 91.0]
rep2 = [80.9, 84.5, 80.3, 90.1, 83.0, 84.4, 80.4, 90.3]
ord1 = [12, 16, 10, 2, 13, 3, 15, 11]
ord2 = [1, 5, 8, 7, 14, 6, 4, 9]
factores = [("A", "Temperatura", "°C", 60, 80),
            ("B", "Tiempo de lavado", "min", 30, 50),
            ("C", "Blanqueador", "g/kg", 2, 4)]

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


def titulo(ws, texto, sub=None):
    ws["A1"].value = texto
    ws["A1"].font = f_tit
    if sub:
        ws["A2"].value = sub
        ws["A2"].font = f_note


def chart_fmt(ch, ytit, xtit):
    ch.roundedCorners = False
    ch.legend.overlay = False
    ch.legend.position = "b"
    ch.title.overlay = False
    ch.y_axis.title = ytit
    ch.x_axis.title = xtit
    ch.x_axis.title.overlay = False
    ch.y_axis.title.overlay = False
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    ch.y_axis.majorGridlines = None


# ---------------- Léame ----------------
ws = wb.active
ws.title = "Léame"
ws.column_dimensions["A"].width = 110
txt = [
    ("Factorial 2³ con dos réplicas, hecho en hoja de cálculo", f_tit),
    ("Lean Six Sigma Black Belt: Guía Metodológica Completa · "
     "Capítulo 28 y anexo G", f_note),
    ("", f_n),
    ("Para qué sirve", f_sub),
    ("Este libro resuelve completo un experimento factorial 2³ con réplicas: "
     "tabla de signos, contrastes, efectos, sumas de cuadrados, algoritmo de "
     "Yates, tabla ANOVA con pruebas F y valores p, porcentaje de "
     "contribución, efectos estandarizados, gráficos de efectos principales, "
     "de interacción y de Pareto, modelo reducido en unidades codificadas y "
     "reales, predicción e intervalo de predicción para las corridas de "
     "confirmación. Todos los resultados son fórmulas: si se cambian los "
     "datos, todo se recalcula.", f_n),
    ("", f_n),
    ("El ejemplo", f_sub),
    ("Lavandería industrial (caso del capítulo 28). Respuesta: remoción de "
     "manchas (%) medida con colorímetro sobre telas testigo. Factores: A "
     "temperatura (60 y 80 °C), B tiempo de lavado (30 y 50 min) y C dosis "
     "de blanqueador (2 y 4 g/kg). Dos réplicas de las 8 combinaciones, 16 "
     "corridas en orden aleatorio. Los datos son los mismos del ejemplo 2 "
     "de Python del capítulo: los resultados coinciden.", f_n),
    ("", f_n),
    ("Hojas", f_sub),
    ("Datos: niveles reales de los factores, las 16 corridas con su orden "
     "aleatorio, totales, medias y aporte de cada combinación al error.",
     f_n),
    ("Signos: tabla de signos del 2³ en orden estándar, contrastes, efectos, "
     "coeficientes y sumas de cuadrados.", f_n),
    ("Yates: el mismo cálculo con el algoritmo de Yates (1937), como "
     "comprobación.", f_n),
    ("ANOVA: tabla de análisis de varianza del modelo completo, decisión "
     "con α, porcentaje de contribución y efecto estandarizado (t).", f_n),
    ("Gráficos: efectos principales, interacción AB y Pareto de efectos "
     "estandarizados.", f_n),
    ("Modelo: modelo reducido (A, B y AB), R² y R² ajustado, predicción en "
     "cualquier punto, conversión de unidades reales a codificadas e "
     "intervalo de predicción para la media de las corridas de "
     "confirmación.", f_n),
    ("", f_n),
    ("Cómo usarlo con sus propios datos", f_sub),
    ("1. En Datos, escriba los niveles bajo y alto de sus tres factores "
     "(celdas amarillas de la tabla de niveles).", f_n),
    ("2. Escriba las respuestas de la réplica 1 y de la réplica 2 en las "
     "celdas amarillas, respetando el orden estándar de las filas.", f_n),
    ("3. Revise la hoja ANOVA: los términos con valor p menor que α son "
     "significativos. Si la interacción es significativa, interprete el "
     "gráfico de interacción antes que los efectos principales.", f_n),
    ("4. En Modelo, ajuste el modelo reducido si sus términos significativos "
     "son otros, escriba el punto que quiere predecir y anote los "
     "resultados de las corridas de confirmación.", f_n),
    ("", f_n),
    ("Convenciones", f_sub),
    ("Celdas amarillas con texto azul: datos que el usuario escribe. Celdas "
     "verdes: parámetros (α). Todo lo demás son fórmulas: no las "
     "sobrescriba.", f_n),
    ("Las sumas de cuadrados usan SC = contraste² / (n · 2^k) y los efectos "
     "usan efecto = contraste / (n · 2^(k − 1)), con n réplicas y k "
     "factores.", f_n),
]
for i, (t, f) in enumerate(txt, start=1):
    c = ws[f"A{i}"]
    c.value = t
    c.font = f
    c.alignment = wrap

# ---------------- Datos ----------------
wd = wb.create_sheet("Datos")
titulo(wd, "Datos del experimento factorial 2³",
       "Escriba en las celdas amarillas; todo lo demás se calcula.")
for j, h in enumerate(["Factor", "Nombre", "Unidad", "Nivel bajo (−1)",
                       "Nivel alto (+1)", "Centro", "Semirrango"]):
    hdr(wd, f"{'ABCDEFG'[j]}3", h)
for i, (f, nom, un, lo, hi) in enumerate(factores):
    r = 4 + i
    val(wd, f"A{r}", f, f_b)
    val(wd, f"B{r}", nom, f_in, fill=fill_in)
    val(wd, f"C{r}", un, f_in, fill=fill_in)
    val(wd, f"D{r}", lo, f_in, fill=fill_in)
    val(wd, f"E{r}", hi, f_in, fill=fill_in)
    val(wd, f"F{r}", f"=(D{r}+E{r})/2", fmt="0.0")
    val(wd, f"G{r}", f"=(E{r}-D{r})/2", fmt="0.0")
heads = ["Corrida (orden estándar)", "Combinación", "A", "B", "C",
         "Temperatura", "Tiempo", "Blanqueador",
         "Orden aleatorio réplica 1", "Réplica 1 (%)",
         "Orden aleatorio réplica 2", "Réplica 2 (%)", "Total", "Media",
         "(y1 − y2)² / 2"]
for j, h in enumerate(heads):
    hdr(wd, f"{chr(65 + j)}9", h)
wd["F8"].value = "Niveles reales (se toman de la tabla de niveles)"
wd["F8"].font = f_note
for i in range(8):
    r = 10 + i
    a, b, c = (-1 if not i & 1 else 1, -1 if not i & 2 else 1,
               -1 if not i & 4 else 1)
    val(wd, f"A{r}", i + 1)
    val(wd, f"B{r}", nombres[i], f_b)
    val(wd, f"C{r}", a)
    val(wd, f"D{r}", b)
    val(wd, f"E{r}", c)
    val(wd, f"F{r}", f"=IF(C{r}=-1,$D$4,$E$4)")
    val(wd, f"G{r}", f"=IF(D{r}=-1,$D$5,$E$5)")
    val(wd, f"H{r}", f"=IF(E{r}=-1,$D$6,$E$6)")
    val(wd, f"I{r}", ord1[i], f_in, fill=fill_in)
    val(wd, f"J{r}", rep1[i], f_in, "0.0", fill_in)
    val(wd, f"K{r}", ord2[i], f_in, fill=fill_in)
    val(wd, f"L{r}", rep2[i], f_in, "0.0", fill_in)
    val(wd, f"M{r}", f"=J{r}+L{r}", fmt="0.0")
    val(wd, f"N{r}", f"=M{r}/2", fmt="0.000")
    val(wd, f"O{r}", f"=(J{r}-L{r})^2/2", fmt="0.0000")
val(wd, "L18", "Suma", f_b)
val(wd, "M18", "=SUM(M10:M17)", f_b, "0.0")
val(wd, "N18", "=AVERAGE(N10:N17)", f_b, "0.0000")
val(wd, "O18", "=SUM(O10:O17)", f_b, "0.0000")
wd["A20"].value = ("Total = suma de las dos réplicas. La última columna es "
                   "el aporte de cada combinación a la SC del error "
                   "(variación entre réplicas).")
wd["A20"].font = f_note
wd["A21"].value = ("Las corridas se hicieron en el orden aleatorio indicado "
                   "(1 a 16); las filas se muestran en orden estándar para "
                   "el análisis.")
wd["A21"].font = f_note
wd["J10"].comment = Comment("Respuesta medida: remoción de manchas (%). "
                            "Escriba aquí sus datos.", "Guía")
wd.column_dimensions["A"].width = 12
wd.column_dimensions["B"].width = 16
for col in "CDE":
    wd.column_dimensions[col].width = 7
for col in "FGHIJKLMNO":
    wd.column_dimensions[col].width = 12
wd.row_dimensions[9].height = 42

# ---------------- Signos ----------------
wsg = wb.create_sheet("Signos")
titulo(wsg, "Tabla de signos, contrastes, efectos y sumas de cuadrados",
       "Cada columna de interacción es el producto de las columnas de sus "
       "factores.")
wsg["A3"].value = "Réplicas (n)"
wsg["A3"].font = f_b
val(wsg, "B3", "=COUNT(Datos!J10,Datos!L10)")
wsg["C3"].value = "Factores (k)"
wsg["C3"].font = f_b
val(wsg, "D3", 3)
wsg["E3"].value = "Corridas (N = n · 2^k)"
wsg["E3"].font = f_b
val(wsg, "H3", "=B3*2^D3")
terms = ["I", "A", "B", "AB", "C", "AC", "BC", "ABC"]
for j, h in enumerate(["Combinación"] + terms + ["Total (y)"]):
    hdr(wsg, f"{chr(65 + j)}5", h)
src = {"A": "C", "B": "D", "C": "E"}
for i in range(8):
    r = 6 + i
    dr = 10 + i
    val(wsg, f"A{r}", f"=Datos!B{dr}", f_b)
    val(wsg, f"B{r}", 1, fmt="+0;-0;0")
    for j, t in enumerate(terms[1:]):
        prod = "*".join(f"Datos!{src[x]}{dr}" for x in t)
        val(wsg, f"{chr(67 + j)}{r}", f"={prod}", fmt='+0;-0;0')
    val(wsg, f"J{r}", f"=Datos!M{dr}", fmt="0.0")
labels = [("Contraste", "=SUMPRODUCT({c}6:{c}13,$J$6:$J$13)", "0.0"),
          ("Efecto", "={c}14/($B$3*2^($D$3-1))", "0.000"),
          ("Coeficiente (efecto / 2)", "={c}15/2", "0.000"),
          ("Suma de cuadrados", "={c}14^2/($B$3*2^$D$3)", "0.0000")]
for k, (lab, f, fmt) in enumerate(labels):
    r = 14 + k
    val(wsg, f"A{r}", lab, f_b, fill=fill_h)
    for j in range(7):
        c = chr(67 + j)
        val(wsg, f"{c}{r}", f.format(c=c), fmt=fmt, fill=fill_k)
val(wsg, "B14", "=SUMPRODUCT(B6:B13,$J$6:$J$13)", fmt="0.0", fill=fill_k)
val(wsg, "B15", "—", fill=fill_k)
val(wsg, "B16", "=B14/$H$3", fmt="0.000", fill=fill_k)
val(wsg, "B17", "—", fill=fill_k)
wsg["A19"].value = ("Columna I: el contraste es el total general y el "
                    "coeficiente es la media general (intercepto del "
                    "modelo).")
wsg["A19"].font = f_note
wsg["A20"].value = ("Comprobación de ortogonalidad: suma de productos de "
                    "las columnas A y B (debe ser 0)")
wsg["A20"].font = f_note
val(wsg, "J20", "=SUMPRODUCT(C6:C13,D6:D13)")
wsg.column_dimensions["A"].width = 24
for c in "BCDEFGHIJ":
    wsg.column_dimensions[c].width = 11

# ---------------- Yates ----------------
wy = wb.create_sheet("Yates")
titulo(wy, "Algoritmo de Yates (1937)",
       "Primera mitad de cada columna: sumas de pares consecutivos; segunda "
       "mitad: diferencias (segundo menos primero).")
for j, h in enumerate(["Combinación", "Total (y)", "Columna 1", "Columna 2",
                       "Columna 3 (contraste)", "Término", "Efecto",
                       "Suma de cuadrados"]):
    hdr(wy, f"{chr(65 + j)}4", h)
for i in range(8):
    r = 5 + i
    val(wy, f"A{r}", f"=Datos!B{10 + i}", f_b)
    val(wy, f"B{r}", f"=Datos!M{10 + i}", fmt="0.0")
    for j, (cprev, ccur) in enumerate([("B", "C"), ("C", "D"), ("D", "E")]):
        if i < 4:
            p1, p2 = 5 + 2 * i, 6 + 2 * i
            fml = f"={cprev}{p1}+{cprev}{p2}"
        else:
            p1, p2 = 5 + 2 * (i - 4), 6 + 2 * (i - 4)
            fml = f"={cprev}{p2}-{cprev}{p1}"
        val(wy, f"{ccur}{r}", fml, fmt="0.0")
    val(wy, f"F{r}", ["Total general", "A", "B", "AB", "C", "AC", "BC",
                      "ABC"][i], f_b)
    if i == 0:
        val(wy, f"G{r}", "—")
        val(wy, f"H{r}", "—")
    else:
        val(wy, f"G{r}", f"=E{r}/(Signos!$B$3*2^(Signos!$D$3-1))",
            fmt="0.000")
        val(wy, f"H{r}", f"=E{r}^2/(Signos!$B$3*2^Signos!$D$3)",
            fmt="0.0000")
wy["A14"].value = ("Con k factores se repite el paso k veces. La columna "
                   "final da el total general y los contrastes en orden "
                   "estándar; deben coincidir con la hoja Signos.")
wy["A14"].font = f_note
for c, w in zip("ABCDEFGH", [14, 11, 11, 11, 13, 14, 11, 13]):
    wy.column_dimensions[c].width = w
wy.row_dimensions[4].height = 30

# ---------------- ANOVA ----------------
wa = wb.create_sheet("ANOVA")
titulo(wa, "Tabla ANOVA del factorial 2³ (modelo completo)")
wa["A3"].value = "Nivel de significancia (α)"
wa["A3"].font = f_b
val(wa, "B3", 0.05, f_in, "0.00", fill_k)
hd = ["Fuente", "Grados de libertad", "Suma de cuadrados",
      "Cuadrado medio", "F", "Valor p", "F crítico", "¿Significativo?",
      "Contribución (%)", "Efecto estandarizado |t|"]
for j, h in enumerate(hd):
    hdr(wa, f"{chr(65 + j)}4", h)
orden = ["A", "B", "C", "AB", "AC", "BC", "ABC"]
colsig = {t: chr(67 + j) for j, t in enumerate(terms[1:])}
for i, t in enumerate(orden):
    r = 5 + i
    val(wa, f"A{r}", t, f_b)
    val(wa, f"B{r}", 1)
    val(wa, f"C{r}", f"=Signos!{colsig[t]}17", fmt="0.0000")
    val(wa, f"D{r}", f"=C{r}/B{r}", fmt="0.0000")
    val(wa, f"E{r}", f"=D{r}/$D$12", fmt="0.00")
    val(wa, f"F{r}", f"=FDIST(E{r},B{r},$B$12)", fmt="0.0000")
    val(wa, f"G{r}", f"=FINV($B$3,B{r},$B$12)", fmt="0.00")
    val(wa, f"H{r}", f'=IF(F{r}<$B$3,"Sí","No")')
    val(wa, f"I{r}", f"=C{r}/$C$13*100", fmt="0.0")
    val(wa, f"J{r}", f"=SQRT(E{r})", fmt="0.00")
val(wa, "A12", "Error", f_b)
val(wa, "B12", "=2^Signos!D3*(Signos!B3-1)")
val(wa, "C12", "=Datos!O18", fmt="0.0000")
val(wa, "D12", "=C12/B12", fmt="0.0000")
val(wa, "I12", "=C12/$C$13*100", fmt="0.0")
val(wa, "A13", "Total", f_b)
val(wa, "B13", "=Signos!H3-1")
val(wa, "C13", "=DEVSQ(Datos!J10:J17,Datos!L10:L17)", fmt="0.0000")
val(wa, "I13", "=SUM(I5:I12)", fmt="0.0")
wa["A15"].value = "Comprobación: suma de SC de los términos y del error"
wa["A15"].font = f_note
val(wa, "E15", "=SUM(C5:C12)", fmt="0.0000")
wa["A16"].value = "t crítico (dos colas, gl del error)"
wa["A16"].font = f_note
val(wa, "E16", "=TINV($B$3,$B$12)", fmt="0.000")
wa["A17"].value = ("SC total = desviaciones al cuadrado de las 16 respuestas "
                   "respecto de la media general. SC del error = variación "
                   "entre réplicas (hoja Datos). |t| = raíz de F.")
wa["A17"].font = f_note
wa.column_dimensions["A"].width = 24
for c in "BCDEFGHIJ":
    wa.column_dimensions[c].width = 14
wa.row_dimensions[4].height = 45

# ---------------- Gráficos ----------------
wg = wb.create_sheet("Gráficos")
titulo(wg, "Gráficos de efectos principales, interacción y Pareto")
hdr(wg, "A3", "Nivel")
for j, t in enumerate(["A: temperatura", "B: tiempo", "C: blanqueador"]):
    hdr(wg, f"{'BCD'[j]}3", t)
for i, (lab, s) in enumerate([("bajo (−1)", -1), ("alto (+1)", 1)]):
    r = 4 + i
    val(wg, f"A{r}", lab, f_b)
    for j, c in enumerate("CDE"):
        val(wg, f"{'BCD'[j]}{r}",
            f"=AVERAGEIF(Datos!${c}$10:${c}$17,{s},Datos!$N$10:$N$17)",
            fmt="0.00")
hdr(wg, "A8", "Tiempo (B)")
hdr(wg, "B8", "A bajo (60 °C)")
hdr(wg, "C8", "A alto (80 °C)")
for i, (lab, s) in enumerate([("B bajo (30 min)", -1),
                              ("B alto (50 min)", 1)]):
    r = 9 + i
    val(wg, f"A{r}", lab, f_b)
    for j, sa in enumerate([-1, 1]):
        val(wg, f"{'BC'[j]}{r}",
            f"=AVERAGEIFS(Datos!$N$10:$N$17,Datos!$C$10:$C$17,{sa},"
            f"Datos!$D$10:$D$17,{s})", fmt="0.00")
hdr(wg, "A13", "Orden")
hdr(wg, "B13", "Término")
hdr(wg, "C13", "|t|")
hdr(wg, "D13", "t crítico")
for k in range(7):
    r = 14 + k
    val(wg, f"A{r}", k + 1)
    val(wg, f"C{r}", f"=LARGE(ANOVA!$J$5:$J$11,A{r})", fmt="0.00")
    val(wg, f"B{r}",
        f"=INDEX(ANOVA!$A$5:$A$11,MATCH(C{r},ANOVA!$J$5:$J$11,0))", f_b)
    val(wg, f"D{r}", "=ANOVA!$E$16", fmt="0.00")
wg.column_dimensions["A"].width = 16
for c in "BCD":
    wg.column_dimensions[c].width = 15

grises = ["000000", "595959", "A6A6A6"]
ch = LineChart()
ch.title = "Efectos principales"
for j in range(3):
    s = Series(Reference(wg, min_col=2 + j, min_row=4, max_row=5),
               title_from_data=False)
    s.tx = SeriesLabel(strRef=StrRef(f"'Gráficos'!${'BCD'[j]}$3"))
    s.marker.symbol = ["circle", "square", "triangle"][j]
    s.graphicalProperties.line.dashStyle = ["solid", "dash", "sysDot"][j]
    s.graphicalProperties.line.solidFill = grises[j]
    s.marker.graphicalProperties.solidFill = grises[j]
    s.smooth = False
    ch.series.append(s)
ch.set_categories(Reference(wg, min_col=1, min_row=4, max_row=5))
chart_fmt(ch, "Remoción media (%)", "Nivel del factor")
ch.y_axis.scaling.min = 80
ch.y_axis.number_format = "0"
ch.height, ch.width = 7.5, 12
wg.add_chart(ch, "F3")

ci = LineChart()
ci.title = "Interacción temperatura × tiempo"
for j in range(2):
    s = Series(Reference(wg, min_col=2, max_col=3, min_row=9 + j),
               title_from_data=False)
    s.tx = SeriesLabel(strRef=StrRef(f"'Gráficos'!$A${9 + j}"))
    s.marker.symbol = ["square", "circle"][j]
    s.graphicalProperties.line.dashStyle = ["dash", "solid"][j]
    s.graphicalProperties.line.solidFill = grises[j]
    s.marker.graphicalProperties.solidFill = grises[j]
    s.smooth = False
    ci.series.append(s)
ci.set_categories(Reference(wg, min_col=2, max_col=3, min_row=8))
chart_fmt(ci, "Remoción media (%)", "Temperatura")
ci.y_axis.scaling.min = 78
ci.y_axis.number_format = "0"
ci.height, ci.width = 7.5, 12
wg.add_chart(ci, "N3")

cp = BarChart()
cp.type = "bar"
cp.title = "Pareto de efectos (|t|)"
s = Series(Reference(wg, min_col=3, min_row=14, max_row=20),
           title_from_data=False)
s.tx = SeriesLabel(v="|t| del efecto")
s.graphicalProperties.solidFill = "A6A6A6"
s.graphicalProperties.line.solidFill = "000000"
s2 = Series(Reference(wg, min_col=4, min_row=14, max_row=20),
            title_from_data=False)
s2.tx = SeriesLabel(v="t crítico")
s2.graphicalProperties.noFill = True
s2.graphicalProperties.line.solidFill = "000000"
s2.graphicalProperties.line.dashStyle = "dash"
cp.series.append(s2)
cp.series.append(s)
cp.set_categories(Reference(wg, min_col=2, min_row=14, max_row=20))
chart_fmt(cp, "|t|", "Término")
cp.x_axis.scaling.orientation = "maxMin"
cp.gapWidth = 60
cp.overlap = 100
cp.x_axis.tickLblSkip = 1
cp.y_axis.number_format = "0"
cp.height, cp.width = 9, 12
wg.add_chart(cp, "F19")

# ---------------- Modelo ----------------
wm = wb.create_sheet("Modelo")
titulo(wm, "Modelo reducido, predicción y corridas de confirmación",
       "Términos significativos: A, B y AB (con su jerarquía).")
for j, h in enumerate(["Término", "Coeficiente (codificado)"]):
    hdr(wm, f"{'AB'[j]}4", h)
coef = [("Intercepto", "=Signos!B16"), ("A", "=Signos!C16"),
        ("B", "=Signos!D16"), ("AB", "=Signos!E16")]
for i, (t, f) in enumerate(coef):
    val(wm, f"A{5 + i}", t, f_b)
    val(wm, f"B{5 + i}", f, fmt="0.000")
wm["A10"].value = "R²"
wm["A10"].font = f_b
val(wm, "B10", "=(ANOVA!C5+ANOVA!C6+ANOVA!C8)/ANOVA!C13", fmt="0.000")
wm["A11"].value = "R² ajustado"
wm["A11"].font = f_b
val(wm, "B11", "=1-(1-B10)*(Signos!H3-1)/(Signos!H3-3-1)", fmt="0.000")
wm["A12"].value = "CM del error (modelo reducido)"
wm["A12"].font = f_b
val(wm, "B12", "=(ANOVA!C13-ANOVA!C5-ANOVA!C6-ANOVA!C8)/(Signos!H3-4)",
    fmt="0.0000")
wm["A13"].value = "gl del error (modelo reducido)"
wm["A13"].font = f_b
val(wm, "B13", "=Signos!H3-4")

hdr(wm, "D4", "Predicción")
hdr(wm, "E4", "Temperatura")
hdr(wm, "F4", "Tiempo")
val(wm, "D5", "Valor real", f_b)
val(wm, "E5", 80, f_in, fill=fill_in)
val(wm, "F5", 50, f_in, fill=fill_in)
val(wm, "D6", "Valor codificado", f_b)
val(wm, "E6", "=(E5-Datos!F4)/Datos!G4", fmt="0.00")
val(wm, "F6", "=(F5-Datos!F5)/Datos!G5", fmt="0.00")
val(wm, "D7", "Remoción predicha (%)", f_b)
val(wm, "E7", "=B5+B6*E6+B7*F6+B8*E6*F6", f_b, "0.00", fill_k)
wm["D8"].value = ("Codificado = (real − centro) / semirrango. Fuera de "
                  "−1 a +1 el modelo extrapola.")
wm["D8"].font = f_note

hdr(wm, "D10", "Corridas de confirmación")
hdr(wm, "E10", "Remoción (%)")
for i, v in enumerate([89.8, 90.6, 90.1]):
    val(wm, f"D{11 + i}", f"Confirmación {i + 1}", f_b)
    val(wm, f"E{11 + i}", v, f_in, "0.0", fill_in)
rows = [("Media de las confirmaciones", "=AVERAGE(E11:E13)", "0.00"),
        ("Número de corridas (m)", "=COUNT(E11:E13)", "0"),
        ("Apalancamiento del punto (h)",
         "=(1+E6^2+F6^2+(E6*F6)^2)/Signos!H3", "0.000"),
        ("t (dos colas, gl del error reducido)", "=TINV(ANOVA!B3,B13)",
         "0.000"),
        ("Semiamplitud del intervalo",
         "=E17*SQRT(B12)*SQRT(1/E15+E16)", "0.00"),
        ("Límite inferior de predicción", "=E7-E18", "0.00"),
        ("Límite superior de predicción", "=E7+E18", "0.00"),
        ("¿El modelo se confirma?",
         '=IF(AND(E14>=E19,E14<=E20),"Sí","No")', None)]
for i, (lab, f, fmt) in enumerate(rows):
    r = 14 + i
    val(wm, f"D{r}", lab, f_b)
    val(wm, f"E{r}", f, fmt=fmt, fill=fill_k if i == 7 else None)
wm["D23"].value = ("Intervalo de predicción para la media de m corridas "
                   "nuevas: ŷ ± t · s · √(1/m + h), con s = √CM del error "
                   "del modelo reducido. En un 2^k con variables "
                   "codificadas, h = (1 + suma de los términos al cuadrado) "
                   "/ N.")
wm["D23"].font = f_note
wm["D23"].alignment = wrap
wm.merge_cells("D23:F27")
wm.column_dimensions["A"].width = 30
wm.column_dimensions["B"].width = 14
wm.column_dimensions["C"].width = 3
wm.column_dimensions["D"].width = 36
for c in "EF":
    wm.column_dimensions[c].width = 14

# Impresión: cada hoja en horizontal y ajustada al ancho de la página
for _ws in wb.worksheets:
    _ws.page_setup.orientation = "landscape"
    _ws.sheet_properties.pageSetUpPr.fitToPage = True
    _ws.page_setup.fitToWidth = 1
    _ws.page_setup.fitToHeight = 0

wb.save("LSSBB_AnexoG_Factorial_2k.xlsx")
