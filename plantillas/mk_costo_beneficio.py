"""Genera el libro de cálculo de costo-beneficio de una mejora (anexo G,
cap. 31): evaluación del piloto con planta de control (diferencia en
diferencias), beneficio atribuible, flujo de caja con VPN, TIR, ROI y
recuperación, sensibilidad con gráfico de tornado, escenarios, Monte
Carlo y resumen de una página. Todo son fórmulas, salvo los datos."""
import csv
import numpy as np
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference
from openpyxl.chart.label import DataLabelList

R = "../cap31/"
pil = list(csv.DictReader(open(R + "cap31_piloto.csv")))

# Velocidad de la corrugadora: misma secuencia aleatoria del ejemplo 1
rng = np.random.default_rng(311)
for (pl, per) in [("p", 0), ("p", 1), ("c", 0), ("c", 1)]:
    rng.normal(0, 1, 20)
v0 = rng.normal(182, 6, 20).round(1)
v1 = rng.normal(184, 6, 20).round(1)

# Monte Carlo: mismas extracciones del ejemplo 3 (semilla 3131)
rng = np.random.default_rng(3131)
N = 20_000
tri = rng.triangular
mc = dict(efecto=tri(2.67, 3.35, 4.03, N),
          transf=rng.uniform(0.60, 1.00, (N, 2)),
          costo=tri(0.07, 0.09, 0.10, N),
          volumen=tri(2.1, 2.4, 2.6, N),
          recur=tri(9e3, 12e3, 18e3, N),
          inver=tri(250e3, 270e3, 330e3, N))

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
left = Alignment(horizontal="left", vertical="center", wrap_text=True)
USD = '#,##0;-#,##0'
wb = Workbook()


def hdr(ws, cell, text):
    c = ws[cell]
    c.value = text
    c.font = f_b
    c.fill = fill_h
    c.alignment = center
    c.border = box


def val(ws, cell, v, font=f_n, fmt=None, fill=None, al=None):
    c = ws[cell]
    c.value = v
    c.font = font
    c.border = box
    c.alignment = al or Alignment(horizontal="center", vertical="center")
    if fmt:
        c.number_format = fmt
    if fill:
        c.fill = fill
    return c


def lab(ws, cell, text):
    return val(ws, cell, text, f_b, al=left)


def nota(ws, cell, text):
    ws[cell].value = text
    ws[cell].font = f_note


def titulo(ws, texto, sub=None):
    ws["A1"].value = texto
    ws["A1"].font = f_tit
    if sub:
        nota(ws, "A2", sub)


# ---------------- Léame ----------------
ws = wb.active
ws.title = "Léame"
ws.column_dimensions["A"].width = 110
txt = [
    ("Costo-beneficio de una mejora, del piloto a la decisión de "
     "despliegue", f_tit),
    ("Lean Six Sigma Black Belt: Guía Metodológica Completa · "
     "Capítulo 31 y anexo G", f_note),
    ("", f_n),
    ("Para qué sirve", f_sub),
    ("Arma el caso financiero de una mejora con los datos del piloto. "
     "Calcula el efecto atribuible con una planta de control (diferencia "
     "en diferencias), lo lleva a dinero con un factor de transferencia "
     "para los lugares que todavía no tienen la solución, arma el flujo "
     "de caja y calcula VPN, TIR, ROI y recuperación. Después muestra el "
     "riesgo: sensibilidad de un supuesto a la vez con gráfico de "
     "tornado, tres escenarios y una simulación de Monte Carlo del VPN. "
     "La última hoja junta todo en un resumen de una página para la "
     "dirección. Todo son fórmulas.", f_n),
    ("", f_n),
    ("El ejemplo", f_sub),
    ("Fábrica de cartón corrugado con tres plantas (caso del capítulo "
     "31). Y: porcentaje diario de láminas rechazadas por alabeo. "
     "Solución: sensores de humedad y controladores en los "
     "precalentadores. Piloto de 20 días en la planta 1 con la planta 2 "
     "como control. Los datos son los mismos de los ejemplos 1, 2 y 3 "
     "de Python del capítulo.", f_n),
    ("", f_n),
    ("Hojas", f_sub),
    ("Piloto: datos diarios antes y durante en la planta piloto y en la "
     "de control, diferencia en diferencias con su intervalo de "
     "confianza, t de Welch y criterios de éxito.", f_n),
    ("Supuestos: efecto, factor de transferencia, costo por unidad, "
     "volumen, costos recurrentes, inversión, tasa y calendario.", f_n),
    ("Flujo: ahorro por planta, flujo de caja, VPN, TIR, ROI y "
     "recuperación simple y descontada; comparación con el antes y "
     "después sin control.", f_n),
    ("Sensibilidad: VPN con cada supuesto en su valor bajo y alto, "
     "orden de importancia y gráfico de tornado.", f_n),
    ("Escenarios: pesimista, esperado y optimista.", f_n),
    ("MonteCarlo: 20 000 escenarios con distribuciones triangulares y "
     "uniformes; VPN medio, percentiles y probabilidad de perder.", f_n),
    ("Resumen: la cifra con su rango, el riesgo y la recomendación, en "
     "una página.", f_n),
    ("", f_n),
    ("Convenciones", f_sub),
    ("Celdas amarillas con texto azul: datos que el usuario escribe. "
     "Celdas verdes: resultados clave. Todo lo demás son fórmulas. Para "
     "otro proyecto, cambie los datos del piloto y los supuestos; si su "
     "horizonte o su calendario de despliegue es distinto, ajuste las "
     "filas de la hoja Flujo.", f_n),
    ("Los valores de la hoja MonteCarlo se generaron con Python con la "
     "misma semilla del ejemplo 3 del capítulo, para que el resultado no "
     "cambie cada vez que se abre el archivo. Para generar valores "
     "nuevos dentro de la hoja de cálculo, cada celda puede reemplazarse "
     "por una fórmula con ALEATORIO; en ese caso los resultados cambian "
     "en cada recálculo.", f_n),
    ("", f_n),
    ("Las cifras en dólares (USD) son del caso del libro y se ajustaron "
     "para no identificar a ninguna empresa.", f_note),
]
for i, (t, f) in enumerate(txt, start=1):
    c = ws.cell(row=i, column=1, value=t)
    c.font = f
    c.alignment = Alignment(wrap_text=True, vertical="top")

# ---------------- Piloto ----------------
wp = wb.create_sheet("Piloto")
titulo(wp, "Evaluación del piloto con una planta de control",
       "Rechazo diario por alabeo (%), 20 días por periodo. Datos del "
       "ejemplo 1 de Python (cap31_piloto.csv).")
cols = [("A", "piloto", "0", "Piloto antes"),
        ("B", "piloto", "1", "Piloto durante"),
        ("C", "control", "0", "Control antes"),
        ("D", "control", "1", "Control durante")]
hdr(wp, "A4", "Día")
for k, (c, pl, per, t) in enumerate(cols):
    col = "BCDE"[k]
    hdr(wp, f"{col}4", t)
    xs = [float(r["rechazo"]) for r in pil
          if r["planta"] == pl and r["periodo"] == per]
    for i, x in enumerate(xs):
        val(wp, f"{col}{5 + i}", x, f_in, "0.00", fill_in)
for i in range(20):
    val(wp, f"A{5 + i}", i + 1)
hdr(wp, "F4", "Velocidad antes (m/min)")
hdr(wp, "G4", "Velocidad durante (m/min)")
for i in range(20):
    val(wp, f"F{5 + i}", float(v0[i]), f_in, "0.0", fill_in)
    val(wp, f"G{5 + i}", float(v1[i]), f_in, "0.0", fill_in)
lab(wp, "A25", "Media")
lab(wp, "A26", "Desviación estándar")
for col in "BCDEFG":
    fm = "0.0" if col in "FG" else "0.00"
    val(wp, f"{col}25", f"=AVERAGE({col}5:{col}24)", fmt=fm)
    val(wp, f"{col}26", f"=STDEV({col}5:{col}24)", fmt="0.00")

wp["I4"].value = "Resultados"
wp["I4"].font = f_sub
res = [
    ("Cambio en la planta piloto (pp)", "=C25-B25", "0.00"),
    ("Cambio en la planta de control (pp)", "=E25-D25", "0.00"),
    ("Diferencia en diferencias (pp)", "=J5-J6", "0.00", fill_k),
    ("Varianza combinada de las cuatro celdas",
     "=AVERAGE(B26^2,C26^2,D26^2,E26^2)", "0.0000"),
    ("Grados de libertad del error", "=4*(20-1)", "0"),
    ("Error estándar de la diferencia en diferencias",
     "=SQRT(J8*4/20)", "0.0000"),
    ("t crítica al 95 %", "=TINV(0.05,J9)", "0.0000"),
    ("Límite inferior del IC 95 % (pp)", "=J7-J11*J10", "0.00", fill_k),
    ("Límite superior del IC 95 % (pp)", "=J7+J11*J10", "0.00", fill_k),
    ("t de Welch, piloto antes frente a durante",
     "=(B25-C25)/SQRT(B26^2/20+C26^2/20)", "0.00"),
]
for i, it in enumerate(res):
    r = 5 + i
    lab(wp, f"I{r}", it[0])
    val(wp, f"J{r}", it[1], fmt=it[2], fill=it[3] if len(it) > 3 else None)

wp["I17"].value = "Criterios de éxito (fijados antes del piloto)"
wp["I17"].font = f_sub
hdr(wp, "I18", "Criterio")
hdr(wp, "J18", "Umbral")
hdr(wp, "K18", "Resultado")
hdr(wp, "L18", "¿Cumple?")
crit = [
    ("Reducción atribuible de al menos (pp)", 2.5, "=-J7", "0.00",
     '=IF(K19>=J19,"Sí","No")'),
    ("Rechazo de la planta piloto por debajo de (%)", 3.5, "=C25", "0.00",
     '=IF(K20<J20,"Sí","No")'),
    ("Velocidad sin bajar (m/min, antes)", "=F25", "=G25", "0.0",
     '=IF(K21>=J21,"Sí","No")'),
    ("Consumo de almidón sin subir más de (%)", 5, 3, "0",
     '=IF(K22<=J22,"Sí","No")'),
]
for i, (t, u, rr, fm, ok) in enumerate(crit):
    r = 19 + i
    lab(wp, f"I{r}", t)
    if isinstance(u, str):
        val(wp, f"J{r}", u, fmt=fm)
    else:
        val(wp, f"J{r}", u, f_in, fm, fill_in)
    if isinstance(rr, str):
        val(wp, f"K{r}", rr, fmt=fm)
    else:
        val(wp, f"K{r}", rr, f_in, fm, fill_in)
    val(wp, f"L{r}", ok, fill=fill_k)
nota(wp, "I24", "El efecto que va al costo-beneficio es la diferencia en "
     "diferencias, no el cambio de la planta piloto: la planta de control "
     "también mejoró sin la solución.")
wp.column_dimensions["A"].width = 18
for c in "BCDEFG":
    wp.column_dimensions[c].width = 12
wp.column_dimensions["H"].width = 3
wp.column_dimensions["I"].width = 46
for c in "JKL":
    wp.column_dimensions[c].width = 12
wp.row_dimensions[4].height = 30

# ---------------- Supuestos ----------------
wsu = wb.create_sheet("Supuestos")
titulo(wsu, "Supuestos del costo-beneficio",
       "Valor base, bajo y alto de cada supuesto. Los rangos alimentan "
       "las hojas Sensibilidad, Escenarios y MonteCarlo.")
for c, t in zip("ABCDEF", ["Supuesto", "Unidad", "Base", "Bajo (peor)",
                           "Alto (mejor)", "Fuente"]):
    hdr(wsu, f"{c}4", t)
sup = [
    ("Efecto atribuible (reducción del rechazo)", "pp", "=ROUND(-Piloto!J7,2)",
     "=ROUND(-Piloto!J13,2)", "=ROUND(-Piloto!J12,2)", "IC 95 % de la diferencia en "
     "diferencias (hoja Piloto), a dos decimales", "0.00"),
    ("Factor de transferencia a las plantas 2 y 3", "fracción", 0.80,
     0.60, 1.00, "Juicio del equipo; se confirma en la planta 2",
     "0.00"),
    ("Costo neto por m² rechazado", "USD/m²", 0.09, 0.07, 0.10,
     "Finanzas, neto de la venta del desperdicio", "0.000"),
    ("Volumen por planta", "millones de m²/mes", 2.4, 2.1, 2.6,
     "Plan de producción", "0.0"),
    ("Costo recurrente por planta", "USD/año", 12000, 18000, 9000,
     "Mantenimiento y calibración de sensores", USD),
    ("Inversión (tres plantas)", "USD", 270000, 330000, 250000,
     "Cotizaciones; el bajo incluye un sobrecosto de 22 %", USD),
]
for i, (t, u, b, lo, hi, src, fm) in enumerate(sup):
    r = 5 + i
    lab(wsu, f"A{r}", t)
    val(wsu, f"B{r}", u)
    for c, v in zip("CDE", (b, lo, hi)):
        if isinstance(v, str):
            val(wsu, f"{c}{r}", v, fmt=fm)
        else:
            val(wsu, f"{c}{r}", v, f_in, fm, fill_in)
    val(wsu, f"F{r}", src, al=left)
wsu["A12"].value = "Parámetros del cálculo"
wsu["A12"].font = f_sub
par = [("Tasa de descuento", "anual", 0.12, "0%"),
       ("Plantas adicionales (sin la piloto)", "plantas", 2, "0"),
       ("Fracción del año 1 con las plantas adicionales", "fracción",
        0.5, "0.00"),
       ("Efecto del antes y después sin control (comparación)", "pp",
        "=ROUND(-Piloto!J5,2)", "0.00")]
for i, (t, u, v, fm) in enumerate(par):
    r = 13 + i
    lab(wsu, f"A{r}", t)
    val(wsu, f"B{r}", u)
    if isinstance(v, str):
        val(wsu, f"C{r}", v, fmt=fm)
    else:
        val(wsu, f"C{r}", v, f_in, fm, fill_in)
nota(wsu, "A18", "Bajo y alto son el peor y el mejor valor razonable para "
     "el VPN: en costos e inversión el bajo es el valor más alto.")
wsu.column_dimensions["A"].width = 46
wsu.column_dimensions["B"].width = 18
for c in "CDE":
    wsu.column_dimensions[c].width = 13
wsu.column_dimensions["F"].width = 46
S = "Supuestos!"


def vpn_expr(e, t, c, v, rc, inv, t2=None):
    """Fórmula del VPN con las referencias de cada supuesto."""
    t2 = t2 or t
    a = f"({e}/100*{v}*1000000*12*{c})"
    p1 = f"({a}-{rc})"
    p23 = f"({a}*{t}-{rc}+{a}*{t2}-{rc})"
    y1 = f"({p1}+{S}$C$15*{p23})"
    y2 = f"({p1}+{p23})"
    i = f"{S}$C$13"
    return (f"=-{inv}+{y1}/(1+{i})+{y2}/(1+{i})^2+{y2}/(1+{i})^3")


# ---------------- Flujo ----------------
wf = wb.create_sheet("Flujo")
titulo(wf, "Ahorro, flujo de caja y métricas financieras",
       "Horizonte de tres años fijado por finanzas; las plantas 2 y 3 "
       "arrancan a mitad del año 1.")
items = [
    ("Ahorro anual por planta (USD)",
     f"={S}C5/100*{S}C8*1000000*12*{S}C7"),
    ("Neto de la planta piloto (USD/año)", f"=B4-{S}C9"),
    ("Neto de cada planta adicional (USD/año)",
     f"=B4*{S}C6-{S}C9"),
]
for i, (t, f) in enumerate(items):
    lab(wf, f"A{4 + i}", t)
    val(wf, f"B{4 + i}", f, fmt=USD)
for c, t in zip("ABCDE", ["Año", "Flujo (USD)", "Factor de descuento",
                         "Valor presente (USD)", "Flujo acumulado (USD)"]):
    hdr(wf, f"{c}8", t)
for k in range(4):
    r = 9 + k
    val(wf, f"A{r}", k)
    if k == 0:
        val(wf, f"B{r}", f"=-{S}C10", fmt=USD)
    elif k == 1:
        val(wf, f"B{r}", f"=B5+{S}C14*{S}C15*B6", fmt=USD)
    else:
        val(wf, f"B{r}", f"=B5+{S}C14*B6", fmt=USD)
    val(wf, f"C{r}", f"=1/(1+{S}$C$13)^A{r}", fmt="0.0000")
    val(wf, f"D{r}", f"=B{r}*C{r}", fmt=USD)
    val(wf, f"E{r}", f"=SUM($B$9:B{r})", fmt=USD)
lab(wf, "A14", "VPN (USD)")
val(wf, "B14", "=SUM(D9:D12)", fmt=USD, fill=fill_k)
lab(wf, "A15", "VPN con la función VNA (comprobación)")
val(wf, "B15", f"=NPV({S}C13,B10:B12)+B9", fmt=USD)
lab(wf, "A16", "TIR")
val(wf, "B16", "=IRR(B9:B12)", fmt="0.0%", fill=fill_k)
lab(wf, "A17", "ROI a tres años")
val(wf, "B17", "=(SUM(B10:B12)+B9)/-B9", fmt="0%", fill=fill_k)
lab(wf, "A18", "Recuperación simple (años)")
val(wf, "B18", "=IF(E10>=0,-E9/B10,IF(E11>=0,1-E10/B11,"
    "IF(E12>=0,2-E11/B12,\"más de 3\")))", fmt="0.00", fill=fill_k)
lab(wf, "A19", "Recuperación descontada (años)")
val(wf, "B19", "=IF(D9+D10>=0,-D9/D10,IF(D9+D10+D11>=0,"
    "1-(D9+D10)/D11,IF(D9+D10+D11+D12>=0,2-(D9+D10+D11)/D12,"
    "\"más de 3\")))", fmt="0.00")

wf["G3"].value = "Lo que habría dado el antes y después sin control"
wf["G3"].font = f_sub
lab(wf, "G4", "Efecto usado (pp)")
val(wf, "H4", f"={S}C16", fmt="0.00")
lab(wf, "G5", "VPN con ese efecto (USD)")
val(wf, "H5", vpn_expr(f"{S}C16", f"{S}C6", f"{S}C7", f"{S}C8",
                       f"{S}C9", f"{S}C10"), fmt=USD)
lab(wf, "G6", "Sobreestimación del VPN")
val(wf, "H6", "=H5/B14-1", fmt="0%", fill=fill_k)
nota(wf, "G8", "Atribuirle a la solución lo que hizo el clima infla el "
     "beneficio; finanzas lo descubre al comparar lo prometido con lo "
     "logrado.")
wf.column_dimensions["A"].width = 40
for c in "BCDE":
    wf.column_dimensions[c].width = 15
wf.column_dimensions["F"].width = 3
wf.column_dimensions["G"].width = 40
wf.column_dimensions["H"].width = 15
wf.row_dimensions[8].height = 30

# ---------------- Sensibilidad ----------------
wse = wb.create_sheet("Sensibilidad")
titulo(wse, "Sensibilidad de un supuesto a la vez",
       "Cada fila mueve un supuesto a su valor bajo o alto y deja los "
       "demás en la base.")
nombres = ["Efecto del piloto", "Transferencia", "Costo por m²",
           "Volumen", "Costo recurrente", "Inversión"]
for c, t in zip("ABCDEFGH", ["Supuesto", "VPN con el valor bajo",
                             "VPN con el valor alto", "Amplitud",
                             "Orden", "Bajo menos base",
                             "Alto menos base", "VPN base"]):
    hdr(wse, f"{c}4", t)
for i, nm in enumerate(nombres):
    r = 5 + i
    lab(wse, f"A{r}", nm)
    for col, src in (("B", "D"), ("C", "E")):
        refs = [f"{S}$C${5 + j}" for j in range(6)]
        refs[i] = f"{S}${src}${5 + i}"
        val(wse, f"{col}{r}", vpn_expr(*refs), fmt=USD)
    val(wse, f"D{r}", f"=ABS(C{r}-B{r})", fmt=USD)
    val(wse, f"E{r}", f"=RANK(D{r},$D$5:$D$10)+COUNTIF($D$5:D{r},D{r})-1")
    val(wse, f"F{r}", f"=B{r}-H{r}", fmt=USD)
    val(wse, f"G{r}", f"=C{r}-H{r}", fmt=USD)
    val(wse, f"H{r}", "=Flujo!$B$14", fmt=USD)

wse["A13"].value = "Gráfico de tornado (ordenado de menor a mayor amplitud)"
wse["A13"].font = f_sub
for c, t in zip("ABCD", ["Supuesto", "Bajo menos base", "Alto menos base",
                         "Amplitud"]):
    hdr(wse, f"{c}14", t)
for k in range(6):
    r = 15 + k
    pos = 6 - k
    m = f"MATCH({pos},$E$5:$E$10,0)"
    val(wse, f"A{r}", f"=INDEX($A$5:$A$10,{m})", al=left)
    val(wse, f"B{r}", f"=INDEX($F$5:$F$10,{m})", fmt=USD)
    val(wse, f"C{r}", f"=INDEX($G$5:$G$10,{m})", fmt=USD)
    val(wse, f"D{r}", f"=INDEX($D$5:$D$10,{m})", fmt=USD)
ch = BarChart()
ch.type = "bar"
ch.grouping = "clustered"
ch.overlap = 100
ch.gapWidth = 40
ch.title = "Cambio del VPN respecto de la base (USD)"
ch.add_data(Reference(wse, min_col=2, max_col=3, min_row=14, max_row=20),
            titles_from_data=True)
ch.set_categories(Reference(wse, min_col=1, min_row=15, max_row=20))
ch.series[0].graphicalProperties.solidFill = "7F7F7F"
ch.series[1].graphicalProperties.solidFill = "FFFFFF"
ch.series[1].graphicalProperties.line.solidFill = "000000"
ch.y_axis.numFmt = "#,##0"
ch.y_axis.majorGridlines = None
ch.x_axis.delete = False
ch.x_axis.tickLblPos = "low"
ch.y_axis.delete = False
ch.legend.position = "b"
ch.legend.overlay = False
ch.roundedCorners = False
ch.height = 7.5
ch.width = 17
wse.add_chart(ch, "F13")
nota(wse, "A22", "Arriba, el supuesto que más mueve el VPN: ahí conviene")
nota(wse, "A23", "invertir tiempo para reducir la incertidumbre.")
wse.column_dimensions["A"].width = 22
for c in "BCDFGH":
    wse.column_dimensions[c].width = 15
wse.column_dimensions["E"].width = 8
wse.row_dimensions[4].height = 30

# ---------------- Escenarios ----------------
wsc = wb.create_sheet("Escenarios")
titulo(wsc, "Tres escenarios",
       "Pesimista: todos los supuestos en su valor bajo a la vez. "
       "Optimista: todos en el alto.")
for c, t in zip("ABCD", ["Supuesto", "Pesimista", "Esperado",
                         "Optimista"]):
    hdr(wsc, f"{c}4", t)
fms = ["0.00", "0.00", "0.000", "0.0", USD, USD]
for i in range(6):
    r = 5 + i
    lab(wsc, f"A{r}", f"={S}A{5 + i}")
    for col, src in zip("BCD", "DCE"):
        val(wsc, f"{col}{r}", f"={S}{src}{5 + i}", fmt=fms[i])
lab(wsc, "A11", "VPN (USD)")
for col in "BCD":
    val(wsc, f"{col}11", vpn_expr(*[f"{col}{5 + j}" for j in range(6)]),
        fmt=USD, fill=fill_k)
nota(wsc, "A13", "Que todo salga mal a la vez es poco probable; la hoja "
     "MonteCarlo dice qué tan probable es cada resultado.")
wsc.column_dimensions["A"].width = 46
for c in "BCD":
    wsc.column_dimensions[c].width = 14

# ---------------- MonteCarlo ----------------
wm = wb.create_sheet("MonteCarlo")
titulo(wm, "Simulación de Monte Carlo del VPN (20 000 escenarios)",
       "Triangular (mín., más probable, máx.) para efecto, costo, "
       "volumen, recurrente e inversión; uniforme para la transferencia "
       "de cada planta. Semilla 3131, como el ejemplo 3 de Python.")
mh = ["Escenario", "Efecto (pp)", "Transf. planta 2", "Transf. planta 3",
      "Costo (USD/m²)", "Volumen (M m²/mes)", "Recurrente (USD/año)",
      "Inversión (USD)", "VPN (USD)"]
for c, t in zip("ABCDEFGHI", mh):
    hdr(wm, f"{c}29", t)
r0 = 30
for n in range(N):
    r = r0 + n
    wm.cell(row=r, column=1, value=n + 1)
    row = [mc["efecto"][n], mc["transf"][n, 0], mc["transf"][n, 1],
           mc["costo"][n], mc["volumen"][n], mc["recur"][n],
           mc["inver"][n]]
    for j, x in enumerate(row):
        c = wm.cell(row=r, column=2 + j, value=float(round(x, 6)))
    f = vpn_expr(f"B{r}", f"C{r}", f"E{r}", f"F{r}", f"G{r}", f"H{r}",
                 t2=f"D{r}")
    wm.cell(row=r, column=9, value=f)
for col, fm in zip("BCDEFGHI", ["0.00", "0.00", "0.00", "0.000", "0.00",
                               USD, USD, USD]):
    for r in range(r0, r0 + N):
        wm[f"{col}{r}"].number_format = fm
rN = r0 + N - 1
rg = f"$I${r0}:$I${rN}"
lab(wm, "A4", "VPN medio (USD)")
val(wm, "B4", f"=AVERAGE({rg})", fmt=USD, fill=fill_k)
lab(wm, "A5", "Percentil 5 (USD)")
val(wm, "B5", f"=PERCENTILE({rg},0.05)", fmt=USD, fill=fill_k)
lab(wm, "A6", "Percentil 50 (USD)")
val(wm, "B6", f"=PERCENTILE({rg},0.5)", fmt=USD)
lab(wm, "A7", "Percentil 95 (USD)")
val(wm, "B7", f"=PERCENTILE({rg},0.95)", fmt=USD, fill=fill_k)
lab(wm, "A8", "Probabilidad de VPN negativo")
val(wm, "B8", f'=COUNTIF({rg},"<0")/COUNT({rg})', fmt="0.0%",
    fill=fill_k)
lab(wm, "A9", "Umbral de interés (USD)")
val(wm, "B9", 100000, f_in, USD, fill_in)
lab(wm, "A10", "Probabilidad de VPN mayor que el umbral")
val(wm, "B10", f'=COUNTIF({rg},">"&B9)/COUNT({rg})', fmt="0.0%")
lab(wm, "A11", "VPN determinista con los valores base (USD)")
val(wm, "B11", "=Flujo!B14", fmt=USD)
nota(wm, "A12", "El VPN medio queda por debajo del determinista porque "
     "las distribuciones de costo, volumen y recurrente son asimétricas "
     "hacia el lado desfavorable.")
hdr(wm, "D3", "Clase hasta (miles de USD)")
hdr(wm, "E3", "Escenarios")
edges = list(range(-60, 281, 20))
for k, e in enumerate(edges):
    r = 4 + k
    val(wm, f"D{r}", e, fmt="0")
    lo = f'">"&D{r - 1}*1000' if k else None
    if k == 0:
        val(wm, f"E{r}", f'=COUNTIF({rg},"<="&D{r}*1000)', fmt="0")
    elif k == len(edges) - 1:
        val(wm, f"E{r}", f'=COUNTIF({rg},">"&D{r - 1}*1000)', fmt="0")
    else:
        val(wm, f"E{r}", f'=COUNTIFS({rg},{lo},{rg},"<="&D{r}*1000)',
            fmt="0")
hc = BarChart()
hc.type = "col"
hc.gapWidth = 5
hc.title = "Distribución del VPN (miles de USD)"
hc.add_data(Reference(wm, min_col=5, min_row=3, max_row=3 + len(edges)),
            titles_from_data=True)
hc.set_categories(Reference(wm, min_col=4, min_row=4,
                            max_row=3 + len(edges)))
hc.series[0].graphicalProperties.solidFill = "999999"
hc.legend = None
hc.x_axis.delete = False
hc.y_axis.delete = False
hc.y_axis.majorGridlines = None
hc.roundedCorners = False
hc.height = 7.5
hc.width = 16
wm.add_chart(hc, "G3")
wm.column_dimensions["A"].width = 40
for c in "BCDEFGHI":
    wm.column_dimensions[c].width = 14
wm.row_dimensions[29].height = 30
wm.row_dimensions[3].height = 30
wm.freeze_panes = "A30"

# ---------------- Resumen ----------------
wr = wb.create_sheet("Resumen")
titulo(wr, "Resumen para la dirección",
       "Se actualiza solo con las demás hojas.")
wr["A4"].value = "Recomendación"
wr["A4"].font = f_sub
val(wr, "A5", '="Desplegar por fases: planta 2 primero y verificar el '
    'efecto antes de la planta 3. VPN esperado de "&TEXT(Flujo!B14,'
    '"#,##0")&" USD, con "&TEXT(MonteCarlo!B8,"0.0%")&" de probabilidad '
    'de perder dinero."', al=left, fill=fill_k)
wr.merge_cells("A5:C5")
wr.row_dimensions[5].height = 48
wr["A7"].value = "Cifras clave"
wr["A7"].font = f_sub
claves = [
    ("Efecto atribuible del piloto (pp)", "=Supuestos!C5", "0.00"),
    ("IC 95 % del efecto (pp)", '=TEXT(Supuestos!D5,"0.00")&" a "&'
     'TEXT(Supuestos!E5,"0.00")', None),
    ("Inversión (USD)", "=Supuestos!C10", USD),
    ("VPN al 12 % (USD)", "=Flujo!B14", USD),
    ("TIR", "=Flujo!B16", "0.0%"),
    ("Recuperación simple (años)", "=Flujo!B18", "0.00"),
    ("ROI a tres años", "=Flujo!B17", "0%"),
    ("VPN medio simulado (USD)", "=MonteCarlo!B4", USD),
    ("Rango del VPN, percentiles 5 a 95 (USD)",
     '=TEXT(MonteCarlo!B5,"#,##0")&" a "&TEXT(MonteCarlo!B7,"#,##0")',
     None),
    ("Probabilidad de VPN negativo", "=MonteCarlo!B8", "0.0%"),
    ("Supuesto que más mueve el VPN", "=Sensibilidad!A20", None),
    ("Sobreestimación si se usara el antes y después", "=Flujo!H6", "0%"),
]
for i, (t, f, fm) in enumerate(claves):
    r = 8 + i
    lab(wr, f"A{r}", t)
    val(wr, f"B{r}", f, fmt=fm)
wr["A21"].value = "Supuestos que debe validar finanzas"
wr["A21"].font = f_sub
for i in range(6):
    r = 22 + i
    val(wr, f"A{r}", f"=Supuestos!A{5 + i}", al=left)
    val(wr, f"B{r}", f"=Supuestos!F{5 + i}", al=left)
wr.column_dimensions["A"].width = 46
wr.column_dimensions["B"].width = 46
wr.column_dimensions["C"].width = 10

for _ws in wb.worksheets:
    _ws.page_setup.orientation = "landscape"
    _ws.sheet_properties.pageSetUpPr.fitToPage = True
    _ws.page_setup.fitToWidth = 1
    _ws.page_setup.fitToHeight = 0
wm.print_area = "A1:P40"

wb.save("LSSBB_AnexoG_Costo_Beneficio.xlsx")
