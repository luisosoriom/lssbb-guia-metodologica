"""Genera la plantilla de Gage R&R y kappa (anexo G, cap. 19): hoja de
recolección, reporte por promedios y rangos y análisis de acuerdo por
atributos. Se ejecuta desde la carpeta plantillas."""
import os, runpy
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

os.chdir("../cap19")
antes = pd.read_csv("cap19_gage_antes.csv")
kap = runpy.run_path("cap19_ej03_kappa.py")
os.chdir("../plantillas")
dfk, estd = kap["df"], kap["estandar"]

F = "Arial"
f = lambda **k: Font(name=F, size=k.pop("size", 10), **k)
AMA = PatternFill("solid", fgColor="FFF2CC")
GRI = PatternFill("solid", fgColor="D9D9D9")
CAL = PatternFill("solid", fgColor="EDEDED")
th = Side(style="thin", color="808080")
B = Border(left=th, right=th, top=th, bottom=th)
C = Alignment(horizontal="center", vertical="center", wrap_text=True)
L = Alignment(horizontal="left", vertical="center", wrap_text=True)

wb = Workbook()
# ---------------- Léame (manual de uso) ----------------
ws = wb.active
ws.title = "Léame"
ws.column_dimensions["A"].width = 110
txt = [
 ("Anexo G. Plantilla de análisis del sistema de medición: Gage R&R y kappa", True, 13),
 ("Lean Six Sigma Black Belt: Guía Metodológica Completa · capítulo 19", False, 10),
 ("", False, 10),
 ("1. Para qué sirve", True, 11),
 ("Evalúa si el sistema de medición (instrumento, método, personas y ambiente) es confiable antes de usar los datos para la línea base, la capacidad o el análisis de causas. La hoja Recolección y la hoja Reporte aplican el método de promedios y rangos (X̄ y R); la hoja Atributos calcula el acuerdo y el kappa para inspecciones por atributos. El método ANOVA, que además estima la interacción pieza × operador, está en el código Python del capítulo (cap19_ej01_gage_rr.py).", False, 10),
 ("", False, 10),
 ("2. Cómo preparar el estudio", True, 11),
 ("• Elegir 10 partes (mínimo 5) que cubran el rango real del proceso, no partes de una misma hora o de un mismo lote.", False, 10),
 ("• Elegir 2 o 3 evaluadores que midan en el día a día, no a los mejores.", False, 10),
 ("• Cada evaluador mide cada parte 2 o 3 veces (pruebas), en orden aleatorio y sin saber qué parte mide (estudio ciego).", False, 10),
 ("• Verificar antes la calibración y la resolución del instrumento: al menos un décimo de la tolerancia (regla de 10 a 1).", False, 10),
 ("", False, 10),
 ("3. Cómo llenar la plantilla", True, 11),
 ("• Celdas amarillas: datos que se escriben. Celdas grises: fórmulas; no se modifican.", False, 10),
 ("• Recolección: escribir cada lectura en la fila del evaluador y la prueba (A1, A2, A3, B1…) y en la columna de la parte. Si hay 2 evaluadores, dejar vacías las filas de C; si hay 2 pruebas, dejar vacías las filas de la prueba 3. Las filas de promedio, rango y los resúmenes se calculan solos.", False, 10),
 ("• Reporte: llenar el encabezado y los límites de especificación (LIE y LSE). El reporte toma de la hoja Recolección el número de partes, evaluadores y pruebas y busca las constantes K1, K2 y K3.", False, 10),
 ("• Atributos: escribir 1 (OK) o 0 (NO) para el estándar y para cada evaluación. La plantilla trae 30 piezas, 3 inspectores y 2 ensayos.", False, 10),
 ("• Los datos que trae la plantilla son los del caso del capítulo 19 (vástagos de válvula, 12.00 ± 0.05 mm, estudio inicial). Se reemplazan por los datos propios.", False, 10),
 ("", False, 10),
 ("4. Qué calcula el reporte", True, 11),
 ("• EV, repetibilidad = R doble barra × K1 (K1 depende del número de pruebas).", False, 10),
 ("• AV, reproducibilidad = √[(X dif × K2)² − EV² / (n × r)], con n partes y r pruebas; si sale negativo dentro de la raíz, AV = 0.", False, 10),
 ("• GRR = √(EV² + AV²).  PV, variación de las partes = Rp × K3 (K3 depende del número de partes).  TV, variación total = √(GRR² + PV²).", False, 10),
 ("• %EV, %AV, %GRR y %PV respecto de TV (% de variación del estudio); % de tolerancia = 6 × componente / (LSE − LIE); ndc = 1.41 × PV / GRR, truncado.", False, 10),
 ("• Las constantes K equivalen a 1/d2* y suponen 6σ. Algunas plantillas antiguas usan 5.15σ (99 % del área en lugar de 99.73 %); esta plantilla usa 6σ, como la edición vigente del manual de referencia (AIAG, 2010).", False, 10),
 ("", False, 10),
 ("5. Cómo interpretar", True, 11),
 ("• %GRR o % de tolerancia: menos de 10 %, aceptable; de 10 % a 30 %, puede aceptarse según la importancia de la característica y el costo; más de 30 %, el sistema necesita mejora.", False, 10),
 ("• ndc: 5 o más categorías distintas.", False, 10),
 ("• Si EV pesa más que AV: revisar el instrumento, la fijación, el mantenimiento o la resolución. Si AV pesa más que EV: estandarizar el método, capacitar y mejorar la definición operacional.", False, 10),
 ("• Use el % de variación del estudio si la medición sirve para controlar el proceso o estudiar causas, y el % de tolerancia si solo sirve para clasificar piezas.", False, 10),
 ("• Kappa: mayor que 0.75, acuerdo bueno; menor que 0.40, acuerdo pobre; entre ambos, el sistema necesita mejora. Revise además cuántas piezas malas acepta cada inspector.", False, 10),
 ("", False, 10),
 ("6. Después del estudio", True, 11),
 ("Corregir la causa principal y repetir el estudio para confirmar la mejora. Guardar el reporte con el instrumento, la fecha y los evaluadores, y programar la verificación de estabilidad con un patrón.", False, 10),
]
for i, (t, b, s) in enumerate(txt, 1):
    c = ws.cell(i, 1, t)
    c.font = f(bold=b, size=s)
    c.alignment = L
ws.cell(15, 1).fill = AMA

# ---------------- Recolección ----------------
rc = wb.create_sheet("Recolección")
rc.merge_cells("A1:N1")
rc["A1"] = "Gage R&R · Hoja de recolección de datos (mm)"
rc["A1"].font = f(bold=True, size=12)
rc.merge_cells("C2:L2")
rc["C2"] = "Parte"
hdr = ["Fila", "Evaluador / prueba"] + list(range(1, 11)) + ["Promedio / rango", "Evaluador / prueba"]
for j, h in enumerate(hdr, 1):
    c = rc.cell(3, j, h)
    c.font, c.fill, c.alignment, c.border = f(bold=True), GRI, C, B
rc["C2"].font, rc["C2"].alignment = f(bold=True), C
cols = "CDEFGHIJKL"
fila = 4
ref = {}
for op in "ABC":
    tr = []
    for t in (1, 2, 3):
        rc.cell(fila, 1, fila - 3)
        rc.cell(fila, 2, f"{op}{t}")
        rc.cell(fila, 14, f"{op}{t}")
        g = antes[(antes.operador == op) & (antes.rep == t)].sort_values("pieza")
        for k, col in enumerate(cols):
            c = rc[f"{col}{fila}"]
            c.value = float(g["mm"].iloc[k])
            c.fill, c.number_format = AMA, "0.000"
        rc[f"M{fila}"] = f'=IF(COUNT(C{fila}:L{fila})=0,"",AVERAGE(C{fila}:L{fila}))'
        tr.append(fila)
        fila += 1
    a, z = tr[0], tr[-1]
    rc.cell(fila, 1, fila - 3); rc.cell(fila, 2, f"Promedio {op}")
    rc.cell(fila + 1, 1, fila - 2); rc.cell(fila + 1, 2, f"Rango {op}")
    for col in cols:
        rc[f"{col}{fila}"] = f'=IF(COUNT({col}{a}:{col}{z})=0,"",AVERAGE({col}{a}:{col}{z}))'
        rc[f"{col}{fila + 1}"] = f'=IF(COUNT({col}{a}:{col}{z})<2,"",MAX({col}{a}:{col}{z})-MIN({col}{a}:{col}{z}))'
    rc[f"M{fila}"] = f'=IF(COUNT(C{fila}:L{fila})=0,"",AVERAGE(C{fila}:L{fila}))'
    rc[f"M{fila + 1}"] = f'=IF(COUNT(C{fila + 1}:L{fila + 1})=0,"",AVERAGE(C{fila + 1}:L{fila + 1}))'
    ref[op] = (fila, fila + 1)
    fila += 2
pp = fila  # 19
rc.cell(pp, 1, pp - 3); rc.cell(pp, 2, "Promedio de parte")
pr = ",".join(f"{{c}}{ref[o][0]}" for o in "ABC")
for col in cols:
    rc[f"{col}{pp}"] = f'=IF(COUNT({pr.format(c=col)})=0,"",AVERAGE({pr.format(c=col)}))'
rc[f"M{pp}"] = f'=AVERAGE(C{pp}:L{pp})'
res = [("Rp = máximo promedio de parte − mínimo promedio de parte", f"=MAX(C{pp}:L{pp})-MIN(C{pp}:L{pp})"),
       ("R doble barra = promedio de los rangos de los evaluadores", f'=AVERAGE(M{ref["A"][1]},M{ref["B"][1]},M{ref["C"][1]})'),
       ("X dif = máximo promedio de evaluador − mínimo promedio de evaluador", f'=MAX(M{ref["A"][0]},M{ref["B"][0]},M{ref["C"][0]})-MIN(M{ref["A"][0]},M{ref["B"][0]},M{ref["C"][0]})'),
       ("Número de partes (n)", f"=COUNT(C{pp}:L{pp})"),
       ("Número de evaluadores", f'=COUNT(M{ref["A"][0]},M{ref["B"][0]},M{ref["C"][0]})'),
       ("Número de pruebas (r)", "=COUNT(C4:C6)")]
for i, (t, fo) in enumerate(res):
    r_ = pp + 1 + i
    rc.cell(r_, 1, r_ - 3)
    rc.merge_cells(start_row=r_, start_column=2, end_row=r_, end_column=12)
    rc.cell(r_, 2, t).alignment = Alignment(horizontal="right")
    rc[f"M{r_}"] = fo
for row in rc.iter_rows(min_row=4, max_row=pp + 6, max_col=14):
    for c in row:
        c.border = B
        c.font = f(bold=c.column == 2 and isinstance(c.value, str) and c.value.startswith(("Prom", "Rango")))
        if c.column >= 3 and c.column <= 13 and c.fill != AMA:
            c.fill = CAL
            c.number_format = "0.0000"
        if c.column in (1, 14):
            c.alignment = C
rc.column_dimensions["A"].width = 6
rc.column_dimensions["B"].width = 20
for col in cols + "M":
    rc.column_dimensions[col].width = 10
rc.column_dimensions["N"].width = 12
rc.freeze_panes = "C4"
RP, RBB, XD, NP, NE, NR = (f"Recolección!$M${pp + k}" for k in range(1, 7))

# ---------------- Reporte ----------------
rp = wb.create_sheet("Reporte")
rp.column_dimensions["A"].width = 34
for col, w in zip("BCDEFG", [16, 4, 12, 10, 34, 14]):
    rp.column_dimensions[col].width = w
rp.merge_cells("A1:G1")
rp["A1"] = "Gage R&R · Reporte (método de promedios y rangos)"
rp["A1"].font = f(bold=True, size=12)
enc = [("No. de parte y nombre:", "Vástago de válvula"), ("Característica:", "Diámetro del vástago"),
       ("Especificación:", "12.00 ± 0.05 mm"), ("Nombre del instrumento:", "Micrómetro de exteriores"),
       ("No. del instrumento:", "MIC-07"), ("Tipo de instrumento:", "Variable, resolución 0.001 mm"),
       ("Fecha:", "Estudio inicial"), ("Elaborado por:", "Black Belt del proyecto")]
for i, (k, v) in enumerate(enc):
    r_ = 3 + i // 2
    c0 = 1 if i % 2 == 0 else 5
    rp.cell(r_, c0, k).font = f(bold=True)
    c = rp.cell(r_, c0 + 1, v)
    c.fill, c.font = AMA, f()
rp["A8"], rp["B8"] = "Límite inferior de especificación (LIE)", 11.95
rp["A9"], rp["B9"] = "Límite superior de especificación (LSE)", 12.05
for c in ("B8", "B9"):
    rp[c].fill, rp[c].number_format = AMA, "0.000"
rp["A10"], rp["B10"] = "Tolerancia (LSE − LIE)", "=B9-B8"
for r_ in (8, 9, 10):
    rp[f"A{r_}"].font = f(bold=True)
rp["A12"] = "De la hoja de recolección"
rp["A12"].font = f(bold=True)
datos = [("R doble barra", f"={RBB}"), ("X dif", f"={XD}"), ("Rp", f"={RP}"),
         ("Partes (n)", f"={NP}"), ("Evaluadores", f"={NE}"), ("Pruebas (r)", f"={NR}")]
for i, (k, v) in enumerate(datos):
    rp.cell(13 + i, 1, k).font = f()
    c = rp.cell(13 + i, 2, v)
    c.fill, c.font = CAL, f()
    c.number_format = "0.0000" if i < 3 else "0"
# tablas K
rp["D12"], rp["E12"] = "Pruebas", "K1"
rp["D13"], rp["E13"], rp["D14"], rp["E14"] = 2, 0.8862, 3, 0.5908
rp["D16"], rp["E16"] = "Evaluadores", "K2"
rp["D17"], rp["E17"], rp["D18"], rp["E18"] = 2, 0.7071, 3, 0.5231
rp["D20"], rp["E20"] = "Partes", "K3"
for i, (n, k) in enumerate([(2, .7071), (3, .5231), (4, .4467), (5, .4030), (6, .3742),
                            (7, .3534), (8, .3375), (9, .3249), (10, .3146)]):
    rp.cell(21 + i, 4, n); rp.cell(21 + i, 5, k).number_format = "0.0000"
for r_ in (12, 16, 20):
    for col in "DE":
        rp[f"{col}{r_}"].font, rp[f"{col}{r_}"].fill = f(bold=True), GRI
for r_ in list(range(13, 15)) + list(range(17, 19)) + list(range(21, 30)):
    for col in "DE":
        rp[f"{col}{r_}"].border = B
        rp[f"{col}{r_}"].font = f()
        rp[f"{col}{r_}"].alignment = C
rp["A20"] = "Constantes usadas"
rp["A20"].font = f(bold=True)
rp["A21"], rp["B21"] = "K1", "=INDEX($E$13:$E$14,MATCH(B18,$D$13:$D$14,0))"
rp["A22"], rp["B22"] = "K2", "=INDEX($E$17:$E$18,MATCH(B17,$D$17:$D$18,0))"
rp["A23"], rp["B23"] = "K3", "=INDEX($E$21:$E$29,MATCH(B16,$D$21:$D$29,0))"
for r_ in (21, 22, 23):
    rp[f"B{r_}"].fill, rp[f"B{r_}"].number_format = CAL, "0.0000"
# análisis
rp["A31"], rp["B31"], rp["F31"], rp["G31"] = "Análisis de la unidad de medición", "Valor (mm)", "% de variación total (TV) / % de tolerancia", ""
for c in ("A31", "B31", "F31"):
    rp[c].font, rp[c].fill = f(bold=True), GRI
rp.merge_cells("F31:G31")
filas = [("Repetibilidad · variación del equipo (EV) = R doble barra × K1", "=B13*B21", "%EV"),
         ("Reproducibilidad · variación del evaluador (AV) = √[(X dif × K2)² − EV²/(n r)]", "=SQRT(MAX((B14*B22)^2-B32^2/(B16*B18),0))", "%AV"),
         ("Repetibilidad y reproducibilidad (GRR) = √(EV² + AV²)", "=SQRT(B32^2+B33^2)", "%GRR"),
         ("Variación de las partes (PV) = Rp × K3", "=B15*B23", "%PV"),
         ("Variación total (TV) = √(GRR² + PV²)", "=SQRT(B34^2+B35^2)", None)]
for i, (k, fo, pc) in enumerate(filas):
    r_ = 32 + i
    rp.cell(r_, 1, k).alignment = L
    rp.cell(r_, 1).font = f()
    c = rp.cell(r_, 2, fo)
    c.fill, c.number_format, c.font = CAL, "0.0000", f()
    rp.row_dimensions[r_].height = 30
    if pc:
        rp.cell(r_, 4, pc).font = f(bold=True)
        c = rp.cell(r_, 5, f"=B{r_}/$B$36")
        c.number_format, c.fill = "0.0%", CAL
        rp.cell(r_, 6, f"{pc} de tolerancia = 6 × componente / tolerancia").font = f(size=9)
        c = rp.cell(r_, 7, f"=6*B{r_}/$B$10")
        c.number_format, c.fill = "0.0%", CAL
rp["A38"], rp["B38"] = "Número de categorías distintas (ndc) = 1.41 × PV / GRR", "=IF(B34=0,\"\",INT(1.41*B35/B34))"
rp["A39"], rp["B39"] = "Decisión según %GRR (variación del estudio)", '=IF(E34<0.1,"Aceptable",IF(E34<=0.3,"Puede aceptarse según la aplicación","Inaceptable: necesita mejora"))'
rp["A40"], rp["B40"] = "Decisión según %GRR de tolerancia", '=IF(G34<0.1,"Aceptable",IF(G34<=0.3,"Puede aceptarse según la aplicación","Inaceptable: necesita mejora"))'
rp["A41"], rp["B41"] = "Decisión según ndc", '=IF(B38>=5,"Aceptable (5 o más)","Insuficiente (menos de 5)")'
rp["A42"], rp["B42"] = "Fuente dominante", '=IF(B32>=B33,"Repetibilidad: revisar instrumento y fijación","Reproducibilidad: estandarizar método y capacitar")'
for r_ in range(38, 43):
    rp[f"A{r_}"].font = f(bold=True)
    rp[f"A{r_}"].alignment = L
    rp[f"B{r_}"].fill, rp[f"B{r_}"].font = CAL, f(bold=True)
    rp.merge_cells(start_row=r_, start_column=2, end_row=r_, end_column=7)
    rp.row_dimensions[r_].height = 22
rp["A44"] = "Criterios (AIAG, 2010): menos de 10 % aceptable; de 10 % a 30 % puede aceptarse según la importancia y el costo; más de 30 % necesita mejora; ndc de 5 o más."
rp["A44"].font = f(size=9, italic=True)
rp.merge_cells("A44:G44")

# ---------------- Atributos (kappa) ----------------
at = wb.create_sheet("Atributos")
at["A1"] = "Análisis de acuerdo por atributos · 1 = OK, 0 = NO"
at["A1"].font = f(bold=True, size=12)
insp = ["Insp. 1", "Insp. 2", "Insp. 3"]
h = ["Pieza", "Estándar"] + [f"{i} · E{e}" for i in insp for e in (1, 2)]
for j, t in enumerate(h, 1):
    c = at.cell(3, j, t)
    c.font, c.fill, c.alignment, c.border = f(bold=True), GRI, C, B
for k in range(30):
    r_ = 4 + k
    at.cell(r_, 1, k + 1)
    at.cell(r_, 2, int(estd[k])).fill = AMA
    j = 3
    for i in insp:
        for e in (1, 2):
            v = dfk[(dfk.inspector == i) & (dfk.ensayo == e) & (dfk.pieza == k)]["eval"].iloc[0]
            at.cell(r_, j, int(v)).fill = AMA
            j += 1
    for c in at[r_][:8]:
        c.border, c.alignment, c.font = B, C, f()
dv = DataValidation(type="list", formula1='"0,1"', allow_blank=True)
at.add_data_validation(dv)
dv.add("B4:H33")
at["J3"] = "Resumen por inspector"
at["J3"].font = f(bold=True)
hh = ["Inspector", "% acuerdo dentro", "% acuerdo con el estándar", "Kappa con el estándar", "Piezas NO aceptadas al menos una vez"]
for j, t in enumerate(hh):
    c = at.cell(4, 10 + j, t)
    c.font, c.fill, c.alignment, c.border = f(bold=True), GRI, C, B
for i, nm in enumerate(insp):
    r_ = 5 + i
    e1 = f"{'CEG'[i]}4:{'CEG'[i]}33"
    e2 = f"{'DFH'[i]}4:{'DFH'[i]}33"
    s = "$B$4:$B$33"
    at.cell(r_, 10, nm)
    at.cell(r_, 11, f"=SUMPRODUCT(--({e1}={e2}))/30")
    at.cell(r_, 12, f"=SUMPRODUCT(({e1}={s})*({e2}={s}))/30")
    po = f"(SUMPRODUCT(--({e1}={s}))+SUMPRODUCT(--({e2}={s})))/60"
    p1 = f"((SUM({e1})+SUM({e2}))/60)"
    ps = f"(SUM({s})/30)"
    pe = f"({p1}*{ps}+(1-{p1})*(1-{ps}))"
    at.cell(r_, 13, f"=({po}-{pe})/(1-{pe})")
    at.cell(r_, 14, f"=SUMPRODUCT((({e1}=1)+({e2}=1)>0)*({s}=0))")
    for j in range(10, 15):
        c = at.cell(r_, j)
        c.border, c.alignment, c.font = B, C, f()
        if j > 10:
            c.fill = CAL
    at.cell(r_, 11).number_format = at.cell(r_, 12).number_format = "0.0%"
    at.cell(r_, 13).number_format = "0.00"
at["J9"] = "Kappa: mayor que 0.75, acuerdo bueno; menor que 0.40, pobre; entre ambos, necesita mejora (AIAG, 2010)."
at["J9"].font = f(size=9, italic=True)
at.column_dimensions["A"].width = 7
for col in "BCDEFGH":
    at.column_dimensions[col].width = 11
at.column_dimensions["J"].width = 10
for col in "KLMN":
    at.column_dimensions[col].width = 16
at.row_dimensions[4].height = 45
at.freeze_panes = "C4"

for w in wb.worksheets:
    w.sheet_view.showGridLines = False
wb.save("LSSBB_AnexoG_Plantilla_GageRR_Kappa.xlsx")
print("ok")
