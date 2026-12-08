"""Genera el libro de cálculo del fraccional 2^(6-2) con puntos centrales
y su plegado (anexo G, cap. 29). Todos los cálculos son fórmulas."""
import csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import ScatterChart, LineChart, Reference, Series
from openpyxl.chart.series import SeriesLabel
from openpyxl.chart.data_source import StrRef

R = "../cap29/"
d1 = list(csv.DictReader(open(R + "cap29_cribado.csv")))
cen = [float(r["y"]) for r in csv.DictReader(open(R + "cap29_centros.csv"))]
y2 = [float(r["y"]) for r in csv.DictReader(open(R + "cap29_plegado.csv"))]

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


def fmt_chart(ch, ytit, xtit):
    ch.roundedCorners = False
    if ch.legend is not None:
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
    ("Fraccional 2^(6-2) con puntos centrales y plegado, en hoja de "
     "cálculo", f_tit),
    ("Lean Six Sigma Black Belt: Guía Metodológica Completa · "
     "Capítulo 29 y anexo G", f_note),
    ("", f_n),
    ("Para qué sirve", f_sub),
    ("Resuelve un experimento de cribado con seis factores en 16 corridas "
     "(fraccional de resolución IV) más 4 puntos centrales: construye el "
     "diseño con sus generadores, calcula los 15 efectos, aplica el método "
     "de Lenth para decidir cuáles son activos sin réplicas, dibuja el "
     "gráfico seminormal, prueba la curvatura con los puntos centrales y "
     "separa interacciones con una segunda fracción plegada. Todo son "
     "fórmulas.", f_n),
    ("", f_n),
    ("El ejemplo", f_sub),
    ("Línea de pintura electrostática en polvo de una fábrica de muebles "
     "metálicos (caso del capítulo 29). Respuesta: adherencia (MPa) por "
     "ensayo de arrancamiento. Factores: A temperatura del horno, B "
     "tiempo de curado, C voltaje de la pistola, D concentración del "
     "pretratamiento, E espesor de película y F presión de aire. Los "
     "datos son los mismos de los ejemplos 1 y 2 de Python.", f_n),
    ("", f_n),
    ("Hojas", f_sub),
    ("Diseño: niveles, diseño base 2^4 en orden estándar, columnas E = ABC "
     "y F = BCD calculadas, respuestas y puntos centrales.", f_n),
    ("Alias: relación de definición y cadenas de alias de las 15 columnas.",
     f_n),
    ("Efectos: tabla de signos de las 15 columnas, contrastes y efectos.",
     f_n),
    ("Lenth: pseudo error estándar (PSE), margen de error (ME) y decisión.",
     f_n),
    ("Curvatura: prueba con los puntos centrales y error puro.", f_n),
    ("Gráficos: gráfico seminormal con el ME y efectos principales con el "
     "punto central.", f_n),
    ("Plegado: segunda fracción con A invertida y separación de las "
     "interacciones de A de sus alias.", f_n),
    ("", f_n),
    ("Convenciones", f_sub),
    ("Celdas amarillas con texto azul: datos que el usuario escribe. "
     "Celdas verdes: parámetros. Todo lo demás son fórmulas.", f_n),
]
for i, (t, f) in enumerate(txt, start=1):
    c = ws[f"A{i}"]
    c.value = t
    c.font = f
    c.alignment = wrap

# ---------------- Diseño ----------------
wd = wb.create_sheet("Diseño")
titulo(wd, "Diseño fraccional 2^(6-2) con generadores E = ABC y F = BCD",
       "Las columnas A a D son el diseño base 2^4; E y F se calculan.")
fac = [("A", "Temperatura del horno", "°C", 180, 200),
       ("B", "Tiempo de curado", "min", 10, 20),
       ("C", "Voltaje de la pistola", "kV", 60, 80),
       ("D", "Concentración del pretratamiento", "%", 2, 4),
       ("E", "Espesor de película", "µm", 60, 90),
       ("F", "Presión de aire", "bar", 1.5, 2.5)]
for j, h in enumerate(["Factor", "Nombre", "Unidad", "Nivel bajo (−1)",
                       "Nivel alto (+1)", "Centro (0)"]):
    hdr(wd, f"{'ABCDEF'[j]}3", h)
for i, (f, nom, un, lo, hi) in enumerate(fac):
    r = 4 + i
    val(wd, f"A{r}", f, f_b)
    val(wd, f"B{r}", nom, f_in, fill=fill_in)
    val(wd, f"C{r}", un, f_in, fill=fill_in)
    val(wd, f"D{r}", lo, f_in, fill=fill_in)
    val(wd, f"E{r}", hi, f_in, fill=fill_in)
    val(wd, f"F{r}", f"=(D{r}+E{r})/2")
for j, h in enumerate(["Corrida", "A", "B", "C", "D", "E = ABC",
                       "F = BCD", "Adherencia (MPa)"]):
    hdr(wd, f"{'ABCDEFGH'[j]}12", h)
for i, r0 in enumerate(d1):
    r = 13 + i
    val(wd, f"A{r}", i + 1)
    for j, k in enumerate("ABCD"):
        val(wd, f"{'BCDE'[j]}{r}", int(r0[k]), fmt="+0;-0;0")
    val(wd, f"F{r}", f"=B{r}*C{r}*D{r}", fmt="+0;-0;0")
    val(wd, f"G{r}", f"=C{r}*D{r}*E{r}", fmt="+0;-0;0")
    val(wd, f"H{r}", float(r0["y"]), f_in, "0.00", fill_in)
hdr(wd, "J12", "Punto central")
hdr(wd, "K12", "Adherencia (MPa)")
for i, v in enumerate(cen):
    val(wd, f"J{13 + i}", i + 1)
    val(wd, f"K{13 + i}", v, f_in, "0.00", fill_in)
nota(wd, "A30", "Las corridas se hacen en orden aleatorio, con los puntos "
     "centrales repartidos al inicio, en medio y al final.")
wd.column_dimensions["B"].width = 30
for c in "ACDEFGHIJK":
    wd.column_dimensions[c].width = 13
wd.row_dimensions[12].height = 30

# ---------------- Alias ----------------
wa = wb.create_sheet("Alias")
titulo(wa, "Relación de definición y estructura de alias",
       "Cada efecto se multiplica por las palabras de la relación de "
       "definición (A · A = I).")
filas_alias = [
    ("Generadores", "I = ABCE (de E = ABC) e I = BCDF (de F = BCD)"),
    ("Producto de los generadores", "ABCE · BCDF = ADEF"),
    ("Relación de definición", "I = ABCE = BCDF = ADEF"),
    ("Resolución", "IV (la palabra más corta tiene 4 letras)")]
for i, (a, b) in enumerate(filas_alias):
    val(wa, f"A{4 + i}", a, f_b)
    c = val(wa, f"B{4 + i}", b)
    c.alignment = Alignment(horizontal="left")
cad = [("A", "A = BCE = ABCDF = DEF"), ("B", "B = ACE = CDF = ABDEF"),
       ("C", "C = ABE = BDF = ACDEF"), ("D", "D = ABCDE = BCF = AEF"),
       ("E", "E = ABC = BCDEF = ADF"), ("F", "F = ABCEF = BCD = ADE"),
       ("AB", "AB = CE = ACDF = BDEF"), ("AC", "AC = BE = ABDF = CDEF"),
       ("AD", "AD = BCDE = ABCF = EF"), ("AE", "AE = BC = ABCDEF = DF"),
       ("AF", "AF = BCEF = ABCD = DE"), ("BD", "BD = ACDE = CF = ABEF"),
       ("BF", "BF = ACEF = CD = ABDE"), ("ABD", "ABD = CDE = ACF = BEF"),
       ("ABF", "ABF = CEF = ACD = BDE")]
hdr(wa, "A10", "Columna")
hdr(wa, "B10", "Cadena de alias completa")
for i, (a, b) in enumerate(cad):
    val(wa, f"A{11 + i}", a, f_b)
    c = val(wa, f"B{11 + i}", b)
    c.alignment = Alignment(horizontal="left")
nota(wa, "A27", "Efectos principales: con interacciones de tres o más "
     "factores. Interacciones de dos factores: con otras de dos factores "
     "(resolución IV).")
wa.column_dimensions["A"].width = 28
wa.column_dimensions["B"].width = 60

# ---------------- Efectos ----------------
we = wb.create_sheet("Efectos")
titulo(we, "Tabla de signos, contrastes y efectos",
       "Cada columna es el producto de las columnas de la hoja Diseño.")
cols = ["A", "B", "C", "D", "E", "F", "AB", "AC", "AD", "AE", "AF", "BD",
        "BF", "ABD", "ABF"]
src = {"A": "B", "B": "C", "C": "D", "D": "E", "E": "F", "F": "G"}
hdr(we, "A4", "Corrida")
for j, c in enumerate(cols):
    hdr(we, f"{chr(66 + j)}4", c)
hdr(we, "Q4", "y")
for i in range(16):
    r = 5 + i
    val(we, f"A{r}", i + 1)
    for j, c in enumerate(cols):
        prod = "*".join(f"Diseño!{src[x]}{13 + i}" for x in c)
        val(we, f"{chr(66 + j)}{r}", f"={prod}", fmt="+0;-0;0")
    val(we, f"Q{r}", f"=Diseño!H{13 + i}", fmt="0.00")
for k, (lab, fml, fmt) in enumerate([
        ("Contraste", "=SUMPRODUCT({c}5:{c}20,$Q$5:$Q$20)", "0.00"),
        ("Efecto (contraste / 8)", "={c}21/8", "0.000")]):
    r = 21 + k
    val(we, f"A{r}", lab, f_b, fill=fill_h)
    for j in range(15):
        c = chr(66 + j)
        val(we, f"{c}{r}", fml.format(c=c), fmt=fmt, fill=fill_k)
we.column_dimensions["A"].width = 22
for j in range(17):
    we.column_dimensions[chr(66 + j)].width = 7.5

# ---------------- Lenth ----------------
wl = wb.create_sheet("Lenth")
titulo(wl, "Método de Lenth (1989) para un diseño sin réplicas",
       "s0 = 1.5 · mediana(|efecto|); PSE = 1.5 · mediana de los |efecto| "
       "menores que 2.5 · s0; ME = t(0.975; m/3) · PSE.")
for j, h in enumerate(["Columna", "Cadena de alias (corta)", "Efecto",
                       "|Efecto|", "|Efecto| < 2.5 · s0", "¿Activo?"]):
    hdr(wl, f"{'ABCDEF'[j]}4", h)
corta = ["A", "B", "C", "D", "E", "F", "AB = CE", "AC = BE", "AD = EF",
         "AE = BC = DF", "AF = DE", "BD = CF", "BF = CD", "ABD = ACF",
         "ABF = ACD"]
for j, c in enumerate(cols):
    r = 5 + j
    val(wl, f"A{r}", c, f_b)
    val(wl, f"B{r}", corta[j])
    val(wl, f"C{r}", f"=Efectos!{chr(66 + j)}22", fmt="0.000")
    val(wl, f"D{r}", f"=ABS(C{r})", fmt="0.000")
    val(wl, f"E{r}", f'=IF(D{r}<2.5*$I$6,D{r},"")', fmt="0.000")
    val(wl, f"F{r}", f'=IF(D{r}>$I$10,"Sí","No")')
pars = [("Número de efectos (m)", "=COUNT(C5:C19)", "0"),
        ("s0 = 1.5 · mediana(|efecto|)", "=1.5*MEDIAN(D5:D19)", "0.0000"),
        ("Límite 2.5 · s0", "=2.5*I6", "0.0000"),
        ("PSE", "=1.5*MEDIAN(E5:E19)", "0.0000"),
        ("gl = m / 3", "=I5/3", "0"),
        ("Margen de error (ME)", "=TINV(0.05,I9)*I8", "0.000")]
for i, (lab, f, fmt) in enumerate(pars):
    r = 5 + i
    val(wl, f"H{r}", lab, f_b)
    val(wl, f"I{r}", f, fmt=fmt, fill=fill_k if i == 5 else None)
wl.column_dimensions["A"].width = 10
wl.column_dimensions["B"].width = 18
for c in "CDEF":
    wl.column_dimensions[c].width = 14
wl.column_dimensions["G"].width = 3
wl.column_dimensions["H"].width = 30
wl.column_dimensions["I"].width = 12
wl.row_dimensions[4].height = 30

# ---------------- Curvatura ----------------
wc = wb.create_sheet("Curvatura")
titulo(wc, "Prueba de curvatura con los puntos centrales",
       "SC curvatura = nF · nC · (ȳF − ȳC)² / (nF + nC); el error puro "
       "sale de la variación entre los puntos centrales.")
filas = [("Corridas factoriales (nF)", "=COUNT(Diseño!H13:H28)", "0"),
         ("Puntos centrales (nC)", "=COUNT(Diseño!K13:K16)", "0"),
         ("Media factorial (ȳF)", "=AVERAGE(Diseño!H13:H28)", "0.0000"),
         ("Media de los centros (ȳC)", "=AVERAGE(Diseño!K13:K16)",
          "0.0000"),
         ("Diferencia ȳF − ȳC", "=B6-B7", "0.0000"),
         ("SC curvatura (1 gl)", "=B4*B5*B8^2/(B4+B5)", "0.0000"),
         ("CM del error puro", "=VAR(Diseño!K13:K16)", "0.0000"),
         ("gl del error puro", "=B5-1", "0"),
         ("F de curvatura", "=B9/B10", "0.00"),
         ("Valor p", "=FDIST(B12,1,B11)", "0.0000"),
         ("¿Hay curvatura? (α = 0.05)", '=IF(B13<0.05,"Sí","No")', None),
         ("Error estándar de un efecto con el error puro",
          "=2*SQRT(B10)/SQRT(B4)", "0.0000")]
for i, (lab, f, fmt) in enumerate(filas):
    r = 4 + i
    val(wc, f"A{r}", lab, f_b)
    val(wc, f"B{r}", f, fmt=fmt, fill=fill_k if i == 10 else None)
nota(wc, "A17", "La curvatura no dice qué factor la causa: para eso hace "
     "falta un diseño de superficie de respuesta (capítulo 30).")
wc.column_dimensions["A"].width = 44
wc.column_dimensions["B"].width = 14

# ---------------- Gráficos ----------------
wg = wb.create_sheet("Gráficos")
titulo(wg, "Gráfico seminormal de efectos y efectos principales")
for j, h in enumerate(["Orden i", "|Efecto| ordenado",
                       "Cuantil seminormal"]):
    hdr(wg, f"{'ABC'[j]}3", h)
for i in range(15):
    r = 4 + i
    val(wg, f"A{r}", i + 1)
    val(wg, f"B{r}", f"=SMALL(Lenth!$D$5:$D$19,A{r})", fmt="0.000")
    val(wg, f"C{r}", f"=NORMSINV(0.5+0.5*(A{r}-0.5)/15)", fmt="0.000")
hdr(wg, "A20", "Línea del ME")
hdr(wg, "B20", "x")
hdr(wg, "C20", "y")
val(wg, "B21", "=Lenth!$I$10", fmt="0.000")
val(wg, "C21", 0)
val(wg, "B22", "=Lenth!$I$10", fmt="0.000")
val(wg, "C22", 2.2)
hdr(wg, "A25", "Nivel")
for j, h in enumerate(["A: temperatura", "B: tiempo", "D: pretratamiento"]):
    hdr(wg, f"{'BCD'[j]}25", h)
for i, (lab, s) in enumerate([("bajo (−1)", -1), ("centro (0)", 0),
                              ("alto (+1)", 1)]):
    r = 26 + i
    val(wg, f"A{r}", lab, f_b)
    for j, c in enumerate("BCE"):
        f = (f"=AVERAGEIF(Diseño!${c}$13:${c}$28,{s},Diseño!$H$13:$H$28)"
             if s else "=AVERAGE(Diseño!$K$13:$K$16)")
        val(wg, f"{'BCD'[j]}{r}", f, fmt="0.00")
nota(wg, "A30", "La fila del centro repite la media de los puntos "
     "centrales en las tres columnas: muestra que el centro no cae en "
     "la recta que une los niveles bajo y alto.")
wg.column_dimensions["A"].width = 14
for c in "BCD":
    wg.column_dimensions[c].width = 18

sc = ScatterChart()
sc.title = "Gráfico seminormal de efectos"
sc.style = 1
s = Series(Reference(wg, min_col=3, min_row=4, max_row=18),
           Reference(wg, min_col=2, min_row=4, max_row=18),
           title="Efectos")
s.marker.symbol = "circle"
s.marker.size = 6
s.marker.graphicalProperties.solidFill = "000000"
s.graphicalProperties.line.noFill = True
sc.series.append(s)
s2 = Series(Reference(wg, min_col=3, min_row=21, max_row=22),
            Reference(wg, min_col=2, min_row=21, max_row=22),
            title="ME de Lenth")
s2.marker.symbol = "none"
s2.graphicalProperties.line.solidFill = "000000"
s2.graphicalProperties.line.dashStyle = "dash"
sc.series.append(s2)
fmt_chart(sc, "Cuantil seminormal", "|Efecto| (MPa)")
sc.x_axis.number_format = "0.0"
sc.x_axis.majorGridlines = None
sc.y_axis.number_format = "0.0"
sc.height, sc.width = 8, 12
wg.add_chart(sc, "F3")

lc = LineChart()
lc.title = "Efectos principales y punto central"
for j in range(3):
    s = Series(Reference(wg, min_col=2 + j, min_row=26, max_row=28),
               title_from_data=False)
    s.tx = SeriesLabel(strRef=StrRef(f"'Gráficos'!${'BCD'[j]}$25"))
    s.marker.symbol = ["circle", "square", "triangle"][j]
    s.graphicalProperties.line.dashStyle = ["solid", "dash", "sysDot"][j]
    s.graphicalProperties.line.solidFill = ["000000", "595959",
                                            "A6A6A6"][j]
    s.marker.graphicalProperties.solidFill = ["000000", "595959",
                                              "A6A6A6"][j]
    s.smooth = False
    lc.series.append(s)
lc.set_categories(Reference(wg, min_col=1, min_row=26, max_row=28))
fmt_chart(lc, "Adherencia media (MPa)", "Nivel")
lc.y_axis.scaling.min = 11
lc.y_axis.number_format = "0.0"
lc.height, lc.width = 8, 12
wg.add_chart(lc, "F21")

# ---------------- Plegado ----------------
wp = wb.create_sheet("Plegado")
titulo(wp, "Plegado sobre A: segunda fracción con el signo de A invertido",
       "E y F conservan sus columnas; solo cambia A. Término con A = "
       "(l1 + l2) / 2; su alias sin A = (l1 − l2) / 2.")
for j, h in enumerate(["Corrida", "A (invertida)", "B", "C", "D", "E",
                       "F", "Adherencia (MPa)"]):
    hdr(wp, f"{'ABCDEFGH'[j]}4", h)
for i in range(16):
    r = 5 + i
    val(wp, f"A{r}", i + 1)
    val(wp, f"B{r}", f"=-Diseño!B{13 + i}", fmt="+0;-0;0")
    for j, c in enumerate("CDEFG"):
        val(wp, f"{'CDEFG'[j]}{r}", f"=Diseño!{c}{13 + i}", fmt="+0;-0;0")
    val(wp, f"H{r}", y2[i], f_in, "0.00", fill_in)
for j, h in enumerate(["Término con A", "Su alias sin A", "l1 (fracción 1)",
                       "l2 (fracción 2)", "Término con A = (l1 + l2) / 2",
                       "Alias = (l1 − l2) / 2"]):
    hdr(wp, f"{'JKLMNO'[j]}4", h)
pares = [("A", "BCE", "B"), ("AB", "CE", "B*C"), ("AC", "BE", "B*D"),
         ("AD", "EF", "B*E"), ("AE", "BC", "B*F"), ("AF", "DE", "B*G")]
efc = {"A": "B", "AB": "H", "AC": "I", "AD": "J", "AE": "K", "AF": "L"}
for i, (ca, sa, cols2) in enumerate(pares):
    r = 5 + i
    val(wp, f"J{r}", ca, f_b)
    val(wp, f"K{r}", sa, f_b)
    val(wp, f"L{r}", f"=Efectos!{efc[ca]}22", fmt="0.000")
    prod = "*".join(f"{c}5:{c}20" for c in cols2.split("*"))
    val(wp, f"M{r}", f"=SUMPRODUCT({prod},$H$5:$H$20)/8", fmt="0.000")
    val(wp, f"N{r}", f"=(L{r}+M{r})/2", fmt="0.000", fill=fill_k)
    val(wp, f"O{r}", f"=(L{r}-M{r})/2", fmt="0.000", fill=fill_k)
val(wp, "J12", "Diferencia entre fracciones (bloque)", f_b)
val(wp, "N12", "=AVERAGE(H5:H20)-AVERAGE(Diseño!H13:H28)", fmt="0.000")
wp.merge_cells("J12:M12")
nota(wp, "J14", "Si el alias sin A es casi cero y el término con A se "
     "mantiene, la interacción real es la que contiene a A.")
for c in "ABCDEFG":
    wp.column_dimensions[c].width = 9
wp.column_dimensions["B"].width = 12
wp.column_dimensions["H"].width = 13
wp.column_dimensions["I"].width = 3
for c in "JKLMNO":
    wp.column_dimensions[c].width = 15
wp.row_dimensions[4].height = 45

for _ws in wb.worksheets:
    _ws.page_setup.orientation = "landscape"
    _ws.sheet_properties.pageSetUpPr.fitToPage = True
    _ws.page_setup.fitToWidth = 1
    _ws.page_setup.fitToHeight = 0

wb.save("LSSBB_AnexoG_Fraccional_Cribado.xlsx")
