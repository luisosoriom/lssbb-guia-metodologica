"""Genera el libro de cálculo del ANOVA de dos factores con interacción
(anexo G, cap. 24). Todos los cálculos son fórmulas de la hoja."""
import numpy as np
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import LineChart, ScatterChart, Reference, Series
from openpyxl.formatting.rule import FormulaRule
from openpyxl.comments import Comment
from openpyxl.chart.series import SeriesLabel
from openpyxl.chart.data_source import StrRef

rng = np.random.default_rng(15)
A = {'R1': 0, 'R2': 2.5, 'R3': 1.0}
B = {'8': -1.5, '9': 1.0, '10': 0.0}
AB = {('R2', '10'): -2.5, ('R3', '8'): 1.0}
datos = {}
for a in A:
    for b in B:
        datos[(a, b)] = [round(85 + A[a] + B[b] + AB.get((a, b), 0)
                               + rng.normal(0, 1.0), 1) for _ in range(4)]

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
    c = ws[cell]; c.value = text; c.font = f_b; c.fill = fill_h
    c.alignment = center; c.border = box

def val(ws, cell, v, font=f_n, fmt=None, fill=None):
    c = ws[cell]; c.value = v; c.font = font; c.border = box
    c.alignment = Alignment(horizontal="center")
    if fmt: c.number_format = fmt
    if fill: c.fill = fill
    return c

# ---------------- Léame ----------------
ws = wb.active; ws.title = "Léame"
ws.column_dimensions["A"].width = 110
txt = [
 ("ANOVA de dos factores con interacción, hecho en hoja de cálculo", f_tit),
 ("Lean Six Sigma Black Belt: Guía Metodológica Completa · Capítulo 24 y anexo G", f_note),
 ("", f_n),
 ("Para qué sirve", f_sub),
 ("Este libro resuelve completo un ANOVA de dos factores con réplicas: efectos principales, interacción, pruebas F, valores p, porcentaje de contribución, revisión de supuestos (residuos, normalidad e igualdad de varianzas con la prueba de Levene en su versión de Brown-Forsythe) y comparaciones de Tukey. Todos los resultados son fórmulas: si se cambian los datos, todo se recalcula.", f_n),
 ("", f_n),
 ("El ejemplo", f_sub),
 ("Una planta de flotación de una empresa minera mediana quiere aumentar la recuperación del mineral (%). El equipo prueba tres reactivos colectores (R1, R2 y R3) con tres niveles de pH del baño (8, 9 y 10), con 4 réplicas por combinación: 36 corridas en orden aleatorio. Preguntas: ¿influye el reactivo?, ¿influye el pH?, ¿el mejor reactivo depende del pH (interacción)? El caso es anónimo y los datos son didácticos.", f_n),
 ("", f_n),
 ("Cómo usarlo", f_sub),
 ("1. Hoja Datos: escribir las respuestas en las celdas de fondo amarillo y texto azul (3 niveles del factor A × 3 niveles del factor B × 4 réplicas). Los nombres de los niveles también se pueden cambiar.", f_n),
 ("2. Hoja ANOVA: fijar el nivel de significancia α (celda amarilla). La tabla ANOVA, las decisiones y el gráfico de interacción se calculan solos.", f_n),
 ("3. Hoja Supuestos: revisar el gráfico de residuos frente a ajustados, el gráfico de probabilidad normal y la prueba de Levene. Si los supuestos fallan, los valores p del ANOVA no son confiables.", f_n),
 ("4. Hoja Tukey: si un efecto es significativo, ver qué medias difieren entre sí. Si la interacción es significativa, usar la matriz de las 9 combinaciones, no los efectos principales.", f_n),
 ("", f_n),
 ("Leyenda de colores", f_sub),
 ("Fondo amarillo, texto azul: datos que el usuario escribe. Texto negro: fórmulas (no modificar). Fondo verde: valores de tabla documentados (q de Tukey). Fondo gris: encabezados.", f_n),
 ("", f_n),
 ("Orden de lectura del ANOVA", f_sub),
 ("Primero la interacción. Si es significativa, el efecto de un factor depende del nivel del otro y los efectos principales no se interpretan solos: se comparan las combinaciones. Si no lo es, se interpretan los efectos principales.", f_n),
 ("", f_n),
 ("Fórmulas usadas (diseño balanceado: a niveles de A, b de B, r réplicas)", f_sub),
 ("SC total = DEVSQ de los 36 datos (DESVIA2 en la hoja en español). SC A = b·r·DEVSQ(medias de A). SC B = a·r·DEVSQ(medias de B). SC celdas = r·DEVSQ(medias de las 9 combinaciones). SC AB = SC celdas − SC A − SC B. SC error = SC total − SC celdas. gl: a−1, b−1, (a−1)(b−1), ab(r−1), abr−1. CM = SC/gl; F = CM del efecto / CM del error; p = F.DIST.RT(F; gl1; gl2) (DISTR.F.CD en español).", f_n),
 ("", f_n),
 ("Limitaciones", f_sub),
 ("La hoja está hecha para un diseño balanceado de 3 × 3 con 4 réplicas. Con otros tamaños hay que ampliar los rangos. La hoja de cálculo no trae la distribución del rango estudentizado, por eso el valor q de Tukey se escribe a mano desde una tabla (hoja Tukey). El análisis completo con Python y R está en el capítulo 24.", f_n),
]
for i, (t, f) in enumerate(txt, 1):
    c = ws.cell(row=i, column=1, value=t); c.font = f; c.alignment = wrap

# ---------------- Datos ----------------
wd = wb.create_sheet("Datos")
wd["A1"].value = "Datos: recuperación del mineral (%)"; wd["A1"].font = f_tit
wd["A2"].value = "Escriba los datos en las celdas amarillas (texto azul). Factor A en filas, factor B en columnas, 4 réplicas por combinación."
wd["A2"].font = f_note
wd["A3"].value = "Factor A:"; wd["A3"].font = f_b
val(wd, "B3", "Reactivo", f_in, fill=fill_in)
wd["C3"].value = "Factor B:"; wd["C3"].font = f_b
val(wd, "D3", "pH", f_in, fill=fill_in)
hdr(wd, "A5", "Nivel de A"); hdr(wd, "B5", "Réplica")
for j, b in enumerate(B):
    val(wd, f"{'CDE'[j]}5", f"pH {b}", Font(name=F, size=10, bold=True, color="0000FF"), fill=fill_in)
row = 6
for i, a in enumerate(A):
    for k in range(4):
        if k == 0:
            val(wd, f"A{row}", a, f_in, fill=fill_in)
        else:
            val(wd, f"A{row}", f"=A{row - k}")
        val(wd, f"B{row}", k + 1)
        for j, b in enumerate(B):
            val(wd, f"{'CDE'[j]}{row}", datos[(a, b)][k], f_in, "0.0", fill_in)
        row += 1
wd["A19"].value = "n total"; wd["A19"].font = f_b
val(wd, "B19", "=COUNT(C6:E17)")
for col, w in zip("ABCDE", (14, 10, 12, 12, 12)):
    wd.column_dimensions[col].width = w

# ---------------- ANOVA ----------------
wa = wb.create_sheet("ANOVA")
wa["A1"].value = "ANOVA de dos factores con interacción"; wa["A1"].font = f_tit
wa["A3"].value = "Nivel de significancia α"; wa["A3"].font = f_b
val(wa, "B3", 0.05, f_in, "0.00", fill_in)
wa["A4"].value = "a (niveles de A)"; val(wa, "B4", 3)
wa["A5"].value = "b (niveles de B)"; val(wa, "B5", 3)
wa["A6"].value = "r (réplicas)"; val(wa, "B6", "=Datos!B19/(B4*B5)")
for c in ("A4", "A5", "A6"):
    wa[c].font = f_n

# medias de celda
wa["A8"].value = "Medias por combinación"; wa["A8"].font = f_sub
hdr(wa, "A9", "=Datos!B3&\" \\ \"&Datos!D3")
for j in range(3):
    hdr(wa, f"{'BCD'[j]}9", f"=Datos!{'CDE'[j]}5")
hdr(wa, "E9", "Media de A")
for i in range(3):
    r0 = 6 + 4 * i
    val(wa, f"A{10 + i}", f"=Datos!A{r0}", f_b)
    for j in range(3):
        col = "CDE"[j]
        val(wa, f"{'BCD'[j]}{10 + i}", f"=AVERAGE(Datos!{col}{r0}:{col}{r0 + 3})", fmt="0.000")
    val(wa, f"E{10 + i}", f"=AVERAGE(Datos!C{r0}:E{r0 + 3})", f_b, "0.000")
val(wa, "A13", "Media de B", f_b)
for j in range(3):
    col = "CDE"[j]
    val(wa, f"{'BCD'[j]}13", f"=AVERAGE(Datos!{col}6:{col}17)", f_b, "0.000")
val(wa, "E13", "=AVERAGE(Datos!C6:E17)", f_b, "0.000")
wa["F13"].value = "← media general"; wa["F13"].font = f_note

# tabla ANOVA
wa["A15"].value = "Tabla ANOVA"; wa["A15"].font = f_sub
heads = ["Fuente", "SC", "gl", "CM", "F", "Valor p", "F crítico", "Decisión", "% contribución"]
for j, h in enumerate(heads):
    hdr(wa, f"{'ABCDEFGHI'[j]}16", h)
src = [("=\"Factor A: \"&Datos!B3", "=B5*B6*DEVSQ(E10:E12)", "=B4-1"),
       ("=\"Factor B: \"&Datos!D3", "=B4*B6*DEVSQ(B13:D13)", "=B5-1"),
       ("=\"Interacción A×B\"", "=B6*DEVSQ(B10:D12)-B17-B18", "=(B4-1)*(B5-1)"),
       ("Error", "=B21-B6*DEVSQ(B10:D12)", "=B4*B5*(B6-1)"),
       ("Total", "=DEVSQ(Datos!C6:E17)", "=Datos!B19-1")]
for i, (s, sc, gl) in enumerate(src):
    rr = 17 + i
    val(wa, f"A{rr}", s, f_b)
    val(wa, f"B{rr}", sc, fmt="0.000")
    val(wa, f"C{rr}", gl, fmt="0")
    if i < 4:
        val(wa, f"D{rr}", f"=B{rr}/C{rr}", fmt="0.000")
    else:
        val(wa, f"D{rr}", "")
    if i < 3:
        val(wa, f"E{rr}", f"=D{rr}/$D$20", fmt="0.00")
        val(wa, f"F{rr}", f"=_xlfn.F.DIST.RT(E{rr},C{rr},$C$20)", fmt="0.0000")
        val(wa, f"G{rr}", f"=_xlfn.F.INV.RT($B$3,C{rr},$C$20)", fmt="0.00")
        val(wa, f"H{rr}", f"=IF(F{rr}<$B$3,\"Significativo\",\"No significativo\")")
    else:
        for c in "EFGH":
            val(wa, f"{c}{rr}", "")
    val(wa, f"I{rr}", f"=B{rr}/$B$21", fmt="0.0%")
wa["A23"].value = "R²"; wa["A23"].font = f_b
val(wa, "B23", "=1-B20/B21", fmt="0.0%")
wa["A24"].value = "R² ajustado"; wa["A24"].font = f_b
val(wa, "B24", "=1-D20/(B21/C21)", fmt="0.0%")
wa["A25"].value = "s = √CM error"; wa["A25"].font = f_b
val(wa, "B25", "=SQRT(D20)", fmt="0.000")
wa["A26"].value = "Verificación: SC error por celdas"; wa["A26"].font = f_note
val(wa, "B26", "=" + "+".join(f"DEVSQ(Datos!{c}{6 + 4 * i}:{c}{9 + 4 * i})"
                               for i in range(3) for c in "CDE"), fmt="0.000")
wa["C26"].value = "debe ser igual a SC error"; wa["C26"].font = f_note

wa["A28"].value = "Conclusión automática"; wa["A28"].font = f_sub
wa["A29"].value = ('=IF(F19<B3,"La interacción es significativa (p = "&TEXT(F19,"0.0000")&"): el efecto del "'
                   '&LOWER(Datos!B3)&" depende del "&Datos!D3&". Compare las 9 combinaciones en la hoja Tukey; '
                   'no interprete los efectos principales por separado.","La interacción no es significativa: '
                   'interprete los efectos principales y compare sus medias en la hoja Tukey.")')
wa["A30"].value = ('="Media más alta: "&TEXT(MAX(B10:D12),"0.00")&" % en "&'
                   'IF(COUNTIF(B10:B12,MAX(B10:D12)),INDEX(A10:A12,MATCH(MAX(B10:D12),B10:B12,0))&" con "&B9,'
                   'IF(COUNTIF(C10:C12,MAX(B10:D12)),INDEX(A10:A12,MATCH(MAX(B10:D12),C10:C12,0))&" con "&C9,'
                   'INDEX(A10:A12,MATCH(MAX(B10:D12),D10:D12,0))&" con "&D9))')
for c in ("A29", "A30"):
    wa[c].font = f_n; wa[c].alignment = wrap
wa.merge_cells("A29:I29"); wa.merge_cells("A30:I30")
wa.row_dimensions[29].height = 42
for col, w in zip("ABCDEFGHI", (30, 11, 7, 10, 9, 10, 10, 17, 14)):
    wa.column_dimensions[col].width = w

ch = LineChart()
ch.title = "Gráfico de interacción"
ch.y_axis.title = "Recuperación media (%)"
ch.x_axis.title = "pH"
for i in range(3):
    s = Series(Reference(wa, min_col=2, max_col=4, min_row=10 + i),
               title_from_data=False)
    s.tx = SeriesLabel(strRef=StrRef(f"'ANOVA'!$A${10 + i}"))
    s.marker.symbol = ["circle", "square", "triangle"][i]
    s.graphicalProperties.line.dashStyle = ["solid", "dash", "sysDot"][i]
    s.graphicalProperties.line.solidFill = ["000000", "595959", "A6A6A6"][i]
    s.marker.graphicalProperties.solidFill = ["000000", "595959", "A6A6A6"][i]
    s.smooth = False
    ch.series.append(s)
ch.set_categories(Reference(wa, min_col=2, max_col=4, min_row=9))
ch.height, ch.width = 7.5, 15
ch.roundedCorners = False
ch.legend.overlay = False
ch.title.overlay = False
ch.x_axis.title.overlay = False
ch.y_axis.title.overlay = False
ch.x_axis.delete = False; ch.y_axis.delete = False
ch.y_axis.scaling.min = 80
ch.y_axis.number_format = "0.0"
ch.y_axis.majorGridlines = None
wa.add_chart(ch, "K8")

# ---------------- Supuestos ----------------
wsu = wb.create_sheet("Supuestos")
wsu["A1"].value = "Supuestos: residuos, normalidad e igualdad de varianzas"; wsu["A1"].font = f_tit
heads = ["Corrida", "Nivel A", "Nivel B", "Grupo", "Dato", "Ajustado", "Residuo",
         "|dato − mediana del grupo|"]
for j, h in enumerate(heads):
    hdr(wsu, f"{'ABCDEFGH'[j]}3", h)
k = 0
for i in range(3):
    for j in range(3):
        col = "CDE"[j]
        for rep in range(4):
            rr = 4 + k
            drow = 6 + 4 * i + rep
            val(wsu, f"A{rr}", k + 1)
            val(wsu, f"B{rr}", f"=Datos!A{drow}")
            val(wsu, f"C{rr}", f"=Datos!{col}5")
            val(wsu, f"D{rr}", 3 * i + j + 1)
            val(wsu, f"E{rr}", f"=Datos!{col}{drow}", fmt="0.0")
            val(wsu, f"F{rr}", f"=INDEX(ANOVA!$B$10:$D$12,{i + 1},{j + 1})", fmt="0.000")
            val(wsu, f"G{rr}", f"=E{rr}-F{rr}", fmt="0.000")
            r0 = 6 + 4 * i
            val(wsu, f"H{rr}", f"=ABS(E{rr}-MEDIAN(Datos!{col}{r0}:{col}{r0 + 3}))", fmt="0.000")
            k += 1
# Normal probability
hdr(wsu, "J3", "k"); hdr(wsu, "K3", "Residuo ordenado"); hdr(wsu, "L3", "Cuantil normal")
for k in range(36):
    rr = 4 + k
    val(wsu, f"J{rr}", k + 1)
    val(wsu, f"K{rr}", f"=SMALL($G$4:$G$39,J{rr})", fmt="0.000")
    val(wsu, f"L{rr}", f"=_xlfn.NORM.S.INV((J{rr}-0.375)/(36+0.25))", fmt="0.000")
wsu["N3"].value = "Normalidad"; wsu["N3"].font = f_sub
wsu["N4"].value = "Correlación del gráfico de probabilidad"; wsu["N4"].font = f_n
val(wsu, "O4", "=CORREL(K4:K39,L4:L39)", fmt="0.000")
wsu["N5"].value = "Valor crítico aproximado (n = 36, α = 0.05)"; wsu["N5"].font = f_n
val(wsu, "O5", "=1.0063-0.1288/SQRT(36)-0.6118/36+1.3505/36^2", fmt="0.000")
wsu["O5"].comment = Comment("Valor crítico aproximado (α = 0.05) de la prueba de correlación del gráfico de probabilidad normal: 1.0063 − 0.1288/√n − 0.6118/n + 1.3505/n². Si la correlación es mayor o igual, no se rechaza la normalidad.", "Guía")
wsu["N6"].value = "Decisión"; wsu["N6"].font = f_n
val(wsu, "O6", '=IF(O4>=O5,"Residuos compatibles con la normal","Revisar normalidad")')
# Levene (Brown-Forsythe)
wsu["N8"].value = "Igualdad de varianzas: Levene (Brown-Forsythe)"; wsu["N8"].font = f_sub
hdr(wsu, "N9", "Grupo"); hdr(wsu, "O9", "Media de |desv.|")
for g in range(9):
    rr = 10 + g
    val(wsu, f"N{rr}", g + 1)
    val(wsu, f"O{rr}", f"=AVERAGEIF($D$4:$D$39,N{rr},$H$4:$H$39)", fmt="0.000")
labels = [("SC entre grupos", "=4*DEVSQ(O10:O18)", "0.000"),
          ("SC dentro", "=DEVSQ(H4:H39)-O20", "0.000"),
          ("gl entre", "=9-1", "0"), ("gl dentro", "=36-9", "0"),
          ("F", "=(O20/O22)/(O21/O23)", "0.00"),
          ("Valor p", "=_xlfn.F.DIST.RT(O24,O22,O23)", "0.0000"),
          ("Decisión", '=IF(O25<ANOVA!B3,"Varianzas distintas: revisar","Varianzas iguales: supuesto cumplido")', None)]
for i, (l, f, fm) in enumerate(labels):
    rr = 20 + i
    wsu[f"N{rr}"].value = l; wsu[f"N{rr}"].font = f_n
    val(wsu, f"O{rr}", f, fmt=fm)
wsu["N28"].value = "Independencia: revise los residuos en el orden de las corridas (columna A)."
wsu["N28"].font = f_note
for col, w in zip("ABCDEFGHIJKLMNO", (8, 9, 9, 7, 8, 10, 10, 14, 2, 5, 12, 12, 2, 38, 30)):
    wsu.column_dimensions[col].width = w

sc = ScatterChart()
sc.title = "Residuos frente a ajustados"
sc.x_axis.title = "Ajustado"; sc.y_axis.title = "Residuo"
s = Series(Reference(wsu, min_col=7, min_row=4, max_row=39),
           Reference(wsu, min_col=6, min_row=4, max_row=39), title="Residuos")
s.marker.symbol = "circle"; s.graphicalProperties.line.noFill = True
s.marker.graphicalProperties.solidFill = "000000"
sc.series.append(s)
sc.legend = None
sc.style = 1
sc.height, sc.width = 7, 13
sc.roundedCorners = False
for t in (sc.title, sc.x_axis.title, sc.y_axis.title):
    t.overlay = False
sc.x_axis.delete = False; sc.y_axis.delete = False
sc.x_axis.scaling.min = 80
sc.x_axis.crosses = "min"; sc.y_axis.crosses = "min"
sc.x_axis.number_format = "0.0"; sc.y_axis.number_format = "0.0"
sc.y_axis.majorGridlines = None; sc.x_axis.majorGridlines = None
wsu.add_chart(sc, "Q3")

sp = ScatterChart()
sp.title = "Gráfico de probabilidad normal de los residuos"
sp.x_axis.title = "Residuo ordenado"; sp.y_axis.title = "Cuantil normal"
s2 = Series(Reference(wsu, min_col=12, min_row=4, max_row=39),
            Reference(wsu, min_col=11, min_row=4, max_row=39), title="Residuos")
s2.marker.symbol = "circle"; s2.graphicalProperties.line.noFill = True
s2.marker.graphicalProperties.solidFill = "000000"
sp.series.append(s2)
sp.legend = None
sp.height, sp.width = 7, 13
sp.roundedCorners = False
for t in (sp.title, sp.x_axis.title, sp.y_axis.title):
    t.overlay = False
sp.x_axis.delete = False; sp.y_axis.delete = False
sp.x_axis.crosses = "min"; sp.y_axis.crosses = "min"
sp.x_axis.number_format = "0.0"; sp.y_axis.number_format = "0.0"
sp.y_axis.majorGridlines = None; sp.x_axis.majorGridlines = None
wsu.add_chart(sp, "Q18")

# ---------------- Tukey ----------------
wt = wb.create_sheet("Tukey")
wt["A1"].value = "Comparaciones múltiples de Tukey"; wt["A1"].font = f_tit
wt["A2"].value = ("HSD = q × √(CM error / n por media). Dos medias difieren si su diferencia es mayor que el HSD. "
                  "El valor q viene de la tabla del rango estudentizado (α = 0.05, gl del error = 27); cámbielo si cambia el diseño o el α.")
wt["A2"].font = f_note; wt["A2"].alignment = wrap; wt.merge_cells("A2:K2"); wt.row_dimensions[2].height = 30

wt["A4"].value = "1. Combinaciones (usar si la interacción es significativa)"; wt["A4"].font = f_sub
wt["A5"].value = "q (k = 9 medias, gl = 27)"; wt["A5"].font = f_n
val(wt, "B5", 4.758, f_in, "0.000", fill_k)
wt["B5"].comment = Comment("Percentil 95 del rango estudentizado con 9 medias y 27 gl del error (tabla de Tukey). Verificado con Python: scipy.stats.studentized_range.ppf(0.95, 9, 27) = 4.758.", "Guía")
wt["A6"].value = "HSD"; wt["A6"].font = f_b
val(wt, "B6", "=B5*SQRT(ANOVA!D20/ANOVA!B6)", fmt="0.000")
names = []
for i in range(3):
    for j in range(3):
        names.append((f'=ANOVA!A{10 + i}&" / "&ANOVA!{"BCD"[j]}9', f"=ANOVA!{'BCD'[j]}{10 + i}"))
hdr(wt, "A8", "Combinación"); hdr(wt, "B8", "Media")
cols = "CDEFGHIJK"
for k, (nm, mn) in enumerate(names):
    val(wt, f"A{9 + k}", nm, f_b)
    val(wt, f"B{9 + k}", mn, fmt="0.00")
    hdr(wt, f"{cols[k]}8", nm)
for k in range(9):
    for m in range(9):
        c = f"{cols[m]}{9 + k}"
        if m == k:
            val(wt, c, "—")
        else:
            val(wt, c, f"=ABS($B{9 + k}-INDEX($B$9:$B$17,{m + 1}))", fmt="0.00")
wt.conditional_formatting.add("C9:K17", FormulaRule(
    formula=['AND(ISNUMBER(C9),C9>$B$6)'], fill=PatternFill("solid", fgColor="BFBFBF"),
    font=Font(name=F, bold=True)))
wt["A18"].value = "Celdas en gris y negrita: la diferencia supera el HSD (las dos combinaciones difieren)."
wt["A18"].font = f_note

wt["A20"].value = "2. Efectos principales (usar si la interacción no es significativa)"; wt["A20"].font = f_sub
wt["A21"].value = "q (k = 3 medias, gl = 27)"; wt["A21"].font = f_n
val(wt, "B21", 3.506, f_in, "0.000", fill_k)
wt["B21"].comment = Comment("Percentil 95 del rango estudentizado con 3 medias y 27 gl (tabla de Tukey). Python: studentized_range.ppf(0.95, 3, 27) = 3.506.", "Guía")
hdr(wt, "A23", "Comparación"); hdr(wt, "B23", "Diferencia"); hdr(wt, "C23", "HSD"); hdr(wt, "D23", "¿Difieren?")
pairs = [(0, 1), (0, 2), (1, 2)]
rr = 24
for fac, (lab, means, n_e) in enumerate([
        ("A", [f"ANOVA!E{10 + i}" for i in range(3)], "ANOVA!B5*ANOVA!B6"),
        ("B", [f"ANOVA!{'BCD'[j]}13" for j in range(3)], "ANOVA!B4*ANOVA!B6")]):
    labs = ([f"ANOVA!A{10 + i}" for i in range(3)] if fac == 0
            else [f"ANOVA!{'BCD'[j]}9" for j in range(3)])
    for (p, q) in pairs:
        val(wt, f"A{rr}", f'={labs[p]}&" vs "&{labs[q]}', f_b)
        val(wt, f"B{rr}", f"=ABS({means[p]}-{means[q]})", fmt="0.00")
        val(wt, f"C{rr}", f"=$B$21*SQRT(ANOVA!$D$20/({n_e}))", fmt="0.00")
        val(wt, f"D{rr}", f'=IF(B{rr}>C{rr},"Sí","No")')
        rr += 1
wt.column_dimensions["A"].width = 26
for c in "BCDEFGHIJK":
    wt.column_dimensions[c].width = 11
wt.row_dimensions[8].height = 30

# Impresión: cada hoja en horizontal y ajustada al ancho de la página
for _ws in wb.worksheets:
    _ws.page_setup.orientation = "landscape"
    _ws.sheet_properties.pageSetUpPr.fitToPage = True
    _ws.page_setup.fitToWidth = 1
    _ws.page_setup.fitToHeight = 0
wb.save("LSSBB_AnexoG_ANOVA_Dos_Factores.xlsx")
