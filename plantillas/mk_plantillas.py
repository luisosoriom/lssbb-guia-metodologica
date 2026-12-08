"""Genera las plantillas del mapa de flujo de valor y del mapeo de procesos
basado en métricas (anexo G, caps. 12 y 16)."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter as L

F = "Arial"
thin = Side(style="thin", color="808080")
B = Border(left=thin, right=thin, top=thin, bottom=thin)
HEAD = PatternFill("solid", fgColor="404040")
SUB = PatternFill("solid", fgColor="D9D9D9")
INP = PatternFill("solid", fgColor="FFF2CC")
CALC = PatternFill("solid", fgColor="E2EFDA")
wb = Workbook()


def put(ws, ref, v, bold=False, fill=None, color="000000", size=10,
        italic=False, wrap=True, align="left", border=True, fmt=None):
    c = ws[ref]
    c.value = v
    c.font = Font(name=F, bold=bold, color=color, size=size, italic=italic)
    if fill:
        c.fill = fill
    c.alignment = Alignment(wrap_text=wrap, vertical="center",
                            horizontal=align)
    if border:
        c.border = B
    if fmt:
        c.number_format = fmt
    return c


def title(ws, rng, text):
    ws.merge_cells(rng)
    put(ws, rng.split(":")[0], text, bold=True, fill=HEAD, color="FFFFFF",
        size=12, align="center")


def section(ws, rng, text):
    ws.merge_cells(rng)
    put(ws, rng.split(":")[0], text, bold=True, fill=SUB)


def boxes(ws, rng, fill):
    a, b = rng.split(":")
    for row in ws[a:b]:
        for c in row:
            c.border = B
            if fill:
                c.fill = fill
            c.font = Font(name=F, size=10, color="0000FF" if fill is INP
                          else "000000")
            c.alignment = Alignment(wrap_text=True, vertical="center")

# ---------- Léame
ws = wb.active
ws.title = "Léame"
ws.column_dimensions["A"].width = 26
ws.column_dimensions["B"].width = 90
title(ws, "A1:B1", "Anexo G. Plantillas para el mapa de flujo de valor (VSM) "
      "y el mapeo de procesos basado en métricas (MBPM)")
rows = [
    ("Hoja", "Para qué sirve"),
    ("Charter VSM", "Preparar la actividad de mapeo: alcance, problemas, "
     "condición objetivo, responsables, equipo, logística y acuerdo "
     "(capítulo 12, sección 12.3)."),
    ("VSM actual / VSM futuro", "Registrar los bloques de proceso y "
     "calcular las métricas resumen con la regla de los procesos en "
     "paralelo (capítulo 12, sección 12.5)."),
    ("Indicadores", "Comparar el estado actual con el futuro: la tabla "
     "final de indicadores (capítulo 12, sección 12.10)."),
    ("Plan de transformación", "Convertir las explosiones kaizen en "
     "acciones con método de ejecución, responsable y fechas "
     "(capítulo 12, sección 12.7)."),
    ("MBPM", "Mapa de procesos basado en métricas: actividades por área y "
     "paso, con PT, LT y %C&A, y sus totales (capítulo 16)."),
    ("Convenciones", "Celdas amarillas: datos que el equipo llena (texto "
     "azul). Celdas verdes: fórmulas, no se editan. El texto en cursiva "
     "gris es un ejemplo del caso del capítulo 12 (admisión y matrícula "
     "universitaria); reemplácelo con sus datos."),
    ("Unidades", "LT en días hábiles en las hojas VSM y en horas en la hoja "
     "MBPM; PT en minutos. La jornada se define en la celda de horas por "
     "día de cada hoja."),
    ("Base metodológica", "Martin, K., y Osterling, M. (2014). Value "
     "stream mapping. McGraw-Hill Education. Plantillas de elaboración "
     "propia."),
]
for i, (a, b) in enumerate(rows, start=3):
    put(ws, f"A{i}", a, bold=True, fill=SUB if i == 3 else None)
    put(ws, f"B{i}", b, bold=(i == 3), fill=SUB if i == 3 else None)

# ---------- Charter VSM
ws = wb.create_sheet("Charter VSM")
for col, w in zip("ABCDEFGH", [5, 30, 18, 18, 5, 24, 26, 30]):
    ws.column_dimensions[col].width = w
title(ws, "A1:H1", "Charter del mapa de flujo de valor")
EJ = dict(italic=True, color="7F7F7F")
section(ws, "A3:D3", "1. Alcance")
alc = [("Flujo de valor", "Admisión y matrícula de pregrado"),
       ("Condiciones específicas", "Solo aspirantes nacionales; excluye "
        "posgrado y transferencias"),
       ("Tasa de demanda", "120 solicitudes por semana"),
       ("Disparador", "El aspirante envía la solicitud"),
       ("Primer paso", "Recibir solicitud"),
       ("Último paso", "Matrícula confirmada"),
       ("Límites y restricciones", "Sin cambios al reglamento académico; "
        "sin personal nuevo"),
       ("Horizonte de mejora", "6 meses")]
r = 4
for k, v in alc:
    put(ws, f"A{r}", "")
    ws.merge_cells(f"A{r}:B{r}")
    put(ws, f"A{r}", k, bold=True)
    ws.merge_cells(f"C{r}:D{r}")
    put(ws, f"C{r}", v, fill=INP, **EJ)
    ws[f"D{r}"].border = B
    r += 1
section(ws, f"A{r}:D{r}", "2. Problemas del estado actual y necesidades "
        "del negocio")
r += 1
probs = ["Uno de cada cuatro admitidos no se matricula",
         "El proceso tarda unas seis semanas", "", "", ""]
for i, p in enumerate(probs, 1):
    put(ws, f"A{r}", i, align="center")
    ws.merge_cells(f"B{r}:D{r}")
    put(ws, f"B{r}", p, fill=INP, **EJ)
    boxes(ws, f"C{r}:D{r}", INP)
    r += 1
section(ws, f"A{r}:D{r}", "3. Condición objetivo medible")
r += 1
for k, t in zip("BCD", ["Métrica o condición", "Actual", "Objetivo"]):
    put(ws, f"{k}{r}", t, bold=True, fill=SUB)
put(ws, f"A{r}", "", fill=SUB)
r += 1
metas = [("Tiempo de entrega (días hábiles)", "29", "< 10"),
         ("%C&A acumulado", "32 %", "> 65 %"), ("", "", ""), ("", "", ""),
         ("", "", "")]
for i, (m, a, o) in enumerate(metas, 1):
    put(ws, f"A{r}", i, align="center")
    for k, v in zip("BCD", (m, a, o)):
        put(ws, f"{k}{r}", v, fill=INP, **EJ)
    r += 1
section(ws, f"A{r}:D{r}", "4. Beneficios para el cliente y el negocio")
r += 1
for i, p in enumerate(["Respuesta más rápida al aspirante",
                       "Más admitidos que se matriculan", "", ""], 1):
    put(ws, f"A{r}", i, align="center")
    ws.merge_cells(f"B{r}:D{r}")
    put(ws, f"B{r}", p, fill=INP, **EJ)
    boxes(ws, f"C{r}:D{r}", INP)
    r += 1
section(ws, f"A{r}:D{r}", "5. Datos e información necesarios antes del "
        "mapeo")
r += 1
for i, p in enumerate(["Solicitudes por semana del último año",
                       "Tiempos registrados en el portal y en el sistema "
                       "académico", "", ""], 1):
    put(ws, f"A{r}", i, align="center")
    ws.merge_cells(f"B{r}:D{r}")
    put(ws, f"B{r}", p, fill=INP, **EJ)
    boxes(ws, f"C{r}:D{r}", INP)
    r += 1
# Columna derecha: responsables, equipo, logística, acuerdo
s = 3
section(ws, f"F{s}:H{s}", "6. Partes responsables")
roles = [("Patrocinador ejecutivo", "Rector(a)"),
         ("Champion del flujo de valor", "Vicerrectora académica"),
         ("Facilitador", "Black Belt"),
         ("Coordinador logístico", "Asistente de vicerrectoría")]
s += 1
for k, v in roles:
    put(ws, f"F{s}", k, bold=True)
    ws.merge_cells(f"G{s}:H{s}")
    put(ws, f"G{s}", v, fill=INP, **EJ)
    ws[f"H{s}"].border = B
    s += 1
section(ws, f"F{s}:H{s}", "7. Equipo de mapeo (5 a 7 personas, máximo 10)")
s += 1
for k, t in zip("FGH", ["Función o área", "Nombre", "Contacto"]):
    put(ws, f"{k}{s}", t, bold=True, fill=SUB)
s += 1
equipo = ["Admisiones", "Bienestar", "Finanzas", "Facultad (decano)",
          "Sistemas", "Vicerrectoría", "", "", "", ""]
for e in equipo:
    put(ws, f"F{s}", e, fill=INP, **EJ)
    put(ws, f"G{s}", "", fill=INP)
    put(ws, f"H{s}", "", fill=INP)
    s += 1
section(ws, f"F{s}:H{s}", "8. Apoyo (expertos a llamar si se necesitan)")
s += 1
for _ in range(3):
    for k in "FGH":
        put(ws, f"{k}{s}", "", fill=INP)
    s += 1
section(ws, f"F{s}:H{s}", "9. Logística")
s += 1
for k, v in [("Fechas y horario (3 días)", "Lunes a miércoles, 8:00–17:00"),
             ("Lugar", "Sala de proyectos"),
             ("Sesiones informativas", "Viernes previo y jueves posterior"),
             ("Alimentación", "Refrigerios y almuerzo")]:
    put(ws, f"F{s}", k, bold=True)
    ws.merge_cells(f"G{s}:H{s}")
    put(ws, f"G{s}", v, fill=INP, **EJ)
    ws[f"H{s}"].border = B
    s += 1
section(ws, f"F{s}:H{s}", "10. Acuerdo")
s += 1
for k, t in zip("FGH", ["Patrocinador ejecutivo", "Champion del flujo",
                        "Facilitador"]):
    put(ws, f"{k}{s}", t, bold=True, fill=SUB)
s += 1
for lab in ("Firma:", "Fecha:"):
    for k in "FGH":
        put(ws, f"{k}{s}", lab, fill=INP)
    ws.row_dimensions[s].height = 24
    s += 1

# ---------- VSM actual / futuro
COLS = ["N.º", "Etapa", "Proceso", "Área", "Personas", "LT (días)",
        "PT (min)", "%C&A", "¿Ruta crítica?"]
WID = [6, 8, 26, 16, 10, 11, 10, 9, 14]
datos = {
    "VSM actual": [(1, "Recibir solicitud", "Admisiones", 3, 2, 15, .70),
                   (2, "Verificar documentos", "Admisiones", 2, 3, 20, .85),
                   (3, "Evaluar expediente", "Facultad", 4, 5, 45, .90),
                   (3, "Estudiar beca", "Bienestar", 2, 4, 60, .80),
                   (4, "Entrevistar", "Facultad", 3, 6, 30, .95),
                   (5, "Comité de admisión", "Comité", 7, 7, 10, .98),
                   (6, "Emitir carta", "Admisiones", 2, 2, 15, .92),
                   (7, "Matricular", "Finanzas", 3, 4, 25, .88)],
    "VSM futuro": [(1, "Solicitud en línea", "Admisiones", 2, .5, 10, .95),
                   (2, "Verificar documentos", "Admisiones", 2, 1, 15, .95),
                   (3, "Evaluar expediente", "Facultad", 3, 2, 40, .95),
                   (3, "Estudiar beca", "Bienestar", 2, 1.5, 45, .92),
                   (4, "Entrevistar", "Facultad", 3, 2, 30, .97),
                   (5, "Comité de admisión", "Comité", 5, 2, 10, .98),
                   (6, "Emitir carta", "Admisiones", 1, .5, 5, .99),
                   (7, "Matricular", "Finanzas", 2, 1, 15, .95)]}
N0, N1 = 6, 25                       # filas de datos
for nombre, filas in datos.items():
    ws = wb.create_sheet(nombre)
    for i, w in enumerate(WID, 1):
        ws.column_dimensions[L(i)].width = w
    ws.column_dimensions["K"].width = 30
    ws.column_dimensions["L"].width = 14
    title(ws, "A1:L1", f"Métricas del mapa de flujo de valor: "
          f"{nombre.split()[1]}")
    put(ws, "A3", "Horas de trabajo por día", bold=True, border=False)
    ws.merge_cells("A3:C3")
    put(ws, "D3", 8, fill=INP, color="0000FF", align="center")
    put(ws, "E3", "Procesos en paralelo: misma etapa. A la línea de tiempo "
        "baja el de mayor LT.", italic=True, border=False, size=9)
    ws.merge_cells("E3:L3")
    for i, c in enumerate(COLS, 1):
        put(ws, f"{L(i)}5", c, bold=True, fill=SUB, align="center")
    for r in range(N0, N1 + 1):
        k = r - N0
        put(ws, f"A{r}", f'=IF(C{r}="","",ROW()-{N0 - 1})', fill=CALC,
            align="center")
        vals = filas[k] if k < len(filas) else [None] * 7
        for col, v, fmt in zip("BCDEFGH", vals,
                               [None, None, None, "0", "0.0", "0", "0%"]):
            put(ws, f"{col}{r}", v, fill=INP, color="0000FF", fmt=fmt,
                align="left" if col in "CD" else "center")
        put(ws, f"I{r}",
            f'=IF(C{r}="","",IF(F{r}=_xlfn.MAXIFS($F${N0}:$F${N1},'
            f'$B${N0}:$B${N1},B{r}),"Sí","No (paralelo)"))', fill=CALC,
            align="center")
    rng = lambda c: f"${c}${N0}:${c}${N1}"
    res = [("LT total (días)", f'=SUMIFS({rng("F")},{rng("I")},"Sí")',
            "0.0"),
           ("PT total (min)", f'=SUMIFS({rng("G")},{rng("I")},"Sí")', "0"),
           ("Razón de actividad", "=IFERROR(L7/(L6*$D$3*60),0)", "0.0%"),
           ("%C&A acumulado", f'=PRODUCT({rng("H")})', "0.0%"),
           ("PT total de trabajo (min)", f'=SUM({rng("G")})', "0")]
    put(ws, "K5", "Métricas resumen", bold=True, fill=SUB)
    put(ws, "L5", "Valor", bold=True, fill=SUB, align="center")
    for i, (k, f, fmt) in enumerate(res, 6):
        put(ws, f"K{i}", k, bold=True)
        put(ws, f"L{i}", f, fill=CALC, fmt=fmt, align="center")
    put(ws, "K12", "LT y PT: solo la ruta crítica. %C&A y PT total de "
        "trabajo: todos los bloques, incluidos los paralelos. Si una rama "
        "paralela es un proceso sin salida, escriba su LT en la columna F "
        "pero márquela aparte y no la use como ruta crítica.",
        italic=True, size=9, border=False)
    ws.merge_cells("K12:L16")
    ws.freeze_panes = "A6"

# ---------- Indicadores
ws = wb.create_sheet("Indicadores")
for col, w in zip("ABCD", [30, 14, 14, 14]):
    ws.column_dimensions[col].width = w
title(ws, "A1:D1", "Tabla final de indicadores: estado actual frente a "
      "estado futuro")
for k, t in zip("ABCD", ["Métrica", "Estado actual", "Estado futuro",
                         "Cambio"]):
    put(ws, f"{k}3", t, bold=True, fill=SUB, align="center")
mets = ["LT total (días)", "PT total (min)", "Razón de actividad",
        "%C&A acumulado", "PT total de trabajo (min)"]
fmts = ["0.0", "0", "0.0%", "0.0%", "0"]
for i, (m, fmt) in enumerate(zip(mets, fmts)):
    r = 4 + i
    put(ws, f"A{r}", m, bold=True)
    put(ws, f"B{r}", f"='VSM actual'!L{6 + i}", fill=CALC, fmt=fmt,
        align="center", color="008000")
    put(ws, f"C{r}", f"='VSM futuro'!L{6 + i}", fill=CALC, fmt=fmt,
        align="center", color="008000")
    put(ws, f"D{r}", f"=IFERROR(C{r}/B{r}-1,0)", fill=CALC,
        fmt='+0.0%;-0.0%;0.0%', align="center")
put(ws, "A10", "Lectura: una gran reducción del LT con poca reducción del "
    "PT indica que la mejora está en las esperas y la calidad, no en "
    "trabajar más rápido.", italic=True, size=9, border=False)
ws.merge_cells("A10:D12")

# ---------- Plan de transformación
ws = wb.create_sheet("Plan de transformación")
hd = ["N.º", "Explosión kaizen (mejora)", "Bloque", "Objetivo medible",
      "Método de ejecución", "Responsable", "Inicio", "Fin", "Estado",
      "Notas"]
for i, (h, w) in enumerate(zip(hd, [6, 30, 10, 28, 18, 22, 12, 12, 14,
                                    26]), 1):
    ws.column_dimensions[L(i)].width = w
title(ws, "A1:J1", "Plan de transformación del flujo de valor")
put(ws, "A2", "Método: Hacerlo ya (un día o menos) · Evento kaizen (2 a 5 "
    "días) · Proyecto (análisis de datos, inversión o sistemas). Revisar "
    "con el champion cada 2 a 3 semanas.", italic=True, size=9,
    border=False)
ws.merge_cells("A2:J2")
for i, h in enumerate(hd, 1):
    put(ws, f"{L(i)}4", h, bold=True, fill=SUB, align="center")
plan = [("Lista de verificación en línea", "1", "%C&A de la solicitud "
         "≥ 95 %", "Hacerlo ya", "Jefe de admisiones"),
        ("Validación automática de documentos", "2", "LT ≤ 1 día",
         "Evento kaizen", "Jefe de admisiones"),
        ("Rúbrica de evaluación estándar", "3", "LT ≤ 2 días",
         "Evento kaizen", "Decano"),
        ("Entrevista agendada desde la solicitud", "4", "LT ≤ 2 días",
         "Evento kaizen", "Decano"),
        ("Comité dos veces por semana", "5", "LT ≤ 2 días",
         "Evento kaizen", "Vicerrectora académica"),
        ("Carta automática", "6", "LT ≤ 0.5 días", "Hacerlo ya",
         "Jefe de admisiones"),
        ("Integrar portal y sistemas", "Todos", "LT total ≤ 9 días",
         "Proyecto", "Jefe de sistemas (Black Belt)")]
dv1 = DataValidation(type="list", formula1='"Hacerlo ya,Evento kaizen,'
                     'Proyecto"', allow_blank=True)
dv2 = DataValidation(type="list", formula1='"Pendiente,En curso,'
                     'Terminado,Cancelado"', allow_blank=True)
ws.add_data_validation(dv1)
ws.add_data_validation(dv2)
for r in range(5, 20):
    k = r - 5
    put(ws, f"A{r}", f'=IF(B{r}="","",ROW()-4)', fill=CALC, align="center")
    v = plan[k] if k < len(plan) else ("",) * 5
    for col, val in zip("BCDEF", v):
        put(ws, f"{col}{r}", val, fill=INP, color="0000FF")
    for col in "GHIJ":
        put(ws, f"{col}{r}", "Pendiente" if (col == "I" and k < len(plan))
            else None, fill=INP, color="0000FF",
            fmt="dd/mm/yyyy" if col in "GH" else None)
    dv1.add(f"E{r}")
    dv2.add(f"I{r}")
ws.freeze_panes = "A5"

# ---------- MBPM
ws = wb.create_sheet("MBPM")
title(ws, "A1:V1", "Mapa de procesos basado en métricas: estado actual")
ws.column_dimensions["A"].width = 18
det = [("Nombre del proceso", "Emitir carta de admisión"),
       ("Condiciones específicas", "Admitidos de pregrado"),
       ("Ocurrencias por año", "4 800"),
       ("Horas de trabajo por día", 8), ("Fecha del mapeo", "")]
for i, (k, v) in enumerate(det, 3):
    ws.merge_cells(f"A{i}:C{i}")
    put(ws, f"A{i}", k, bold=True)
    ws.merge_cells(f"D{i}:H{i}")
    put(ws, f"D{i}", v, fill=INP, color="0000FF")
put(ws, "J3", "Unidades: PT en minutos; LT en horas de trabajo",
    italic=True, size=9, border=False)
ws.merge_cells("J3:P3")
ws.merge_cells("J4:L4")
put(ws, "J4", "Equipo de mapeo", bold=True, fill=SUB)
ws.merge_cells("M4:R4")
put(ws, "M4", "", fill=INP)
ws.merge_cells("J5:L5")
put(ws, "J5", "Facilitador", bold=True, fill=SUB)
ws.merge_cells("M5:R5")
put(ws, "M5", "", fill=INP)
PASOS, AREAS = 5, ["Admisiones", "Secretaría académica", "Rectoría",
                   "Comunicaciones", "", ""]
R0 = 10
put(ws, "A8", "Paso →", bold=True, fill=SUB)
put(ws, "A9", "Área", bold=True, fill=SUB)
ej = {(0, 0): ("Descargar resolución del comité", 5, 1, .90),
      (0, 1): ("Redactar la carta", 4, 3, .85),
      (1, 2): ("Revisar la carta", 3, 4, .95),
      (2, 3): ("Firmar", 1, 6, .98),
      (3, 4): ("Enviar al admitido", 2, 2, .99)}
for p in range(PASOS):
    c0 = 2 + 4 * p
    ws.merge_cells(f"{L(c0)}8:{L(c0 + 3)}8")
    put(ws, f"{L(c0)}8", p + 1, bold=True, fill=SUB, align="center")
    for j, (h, w) in enumerate(zip(["Actividad", "PT", "LT", "%C&A"],
                                   [22, 6, 6, 7])):
        put(ws, f"{L(c0 + j)}9", h, bold=True, fill=SUB, align="center")
        ws.column_dimensions[L(c0 + j)].width = w
    for a, area in enumerate(AREAS):
        r = R0 + a
        if p == 0:
            put(ws, f"A{r}", area, bold=True, fill=INP, color="0000FF")
        v = ej.get((a, p), (None,) * 4)
        for j, val in enumerate(v):
            put(ws, f"{L(c0 + j)}{r}", val, fill=INP, color="0000FF",
                fmt="0%" if j == 3 else None)
        ws.row_dimensions[r].height = 30
RL = R0 + len(AREAS) - 1
etiquetas = ["PT de la ruta crítica", "LT de la ruta crítica",
             "%C&A del paso", "PT total de trabajo"]
for i, e in enumerate(etiquetas):
    put(ws, f"A{RL + 2 + i}", e, bold=True, fill=SUB)
for p in range(PASOS):
    c0 = 2 + 4 * p
    pt, lt, ca = (f"{L(c0 + k)}{R0}:{L(c0 + k)}{RL}" for k in (1, 2, 3))
    f = [f"=IFERROR(INDEX({pt},MATCH(MAX({lt}),{lt},0)),0)",
         f"=MAX({lt})", f"=IF(COUNT({ca})=0,1,PRODUCT({ca}))",
         f"=SUM({pt})"]
    for i, fx in enumerate(f):
        col = L(c0 + [1, 2, 3, 1][i])
        put(ws, f"{col}{RL + 2 + i}", fx, fill=CALC, align="center",
            fmt="0%" if i == 2 else "0.0")
tot = RL + 7
ws.merge_cells(f"A{tot - 1}:F{tot - 1}")
put(ws, f"A{tot - 1}", "Totales del proceso", bold=True, fill=SUB)
r1 = RL + 2
cols_pt = ",".join(f"{L(2 + 4 * p + 1)}{r1}" for p in range(PASOS))
cols_lt = ",".join(f"{L(2 + 4 * p + 2)}{r1 + 1}" for p in range(PASOS))
cols_ca = ",".join(f"{L(2 + 4 * p + 3)}{r1 + 2}" for p in range(PASOS))
cols_tt = ",".join(f"{L(2 + 4 * p + 1)}{r1 + 3}" for p in range(PASOS))
tots = [("PT total, ruta crítica (min)", f"=SUM({cols_pt})", "0.0"),
        ("LT total, ruta crítica (h)", f"=SUM({cols_lt})", "0.0"),
        ("Razón de actividad", f"=IFERROR(C{tot}/(C{tot + 1}*60),0)",
         "0.0%"),
        ("%C&A acumulado", f"=PRODUCT({cols_ca})", "0.0%"),
        ("PT total de trabajo (min)", f"=SUM({cols_tt})", "0.0")]
for i, (k, fx, fmt) in enumerate(tots):
    r = tot + i
    ws.merge_cells(f"A{r}:B{r}")
    put(ws, f"A{r}", k, bold=True)
    put(ws, f"C{r}", fx, fill=CALC, fmt=fmt, align="center")
put(ws, f"E{tot}", "Una actividad por paso en la ruta principal. Si dos "
    "áreas trabajan en paralelo en el mismo paso, se anotan ambas: el LT "
    "del paso toma la mayor y el %C&A multiplica las dos.", italic=True,
    size=9, border=False)
ws.merge_cells(f"E{tot}:P{tot + 2}")
ws.freeze_panes = "B10"
for sh in wb.worksheets:
    sh.sheet_view.showGridLines = False
    sh.page_setup.orientation = "landscape"
    sh.sheet_properties.pageSetUpPr.fitToPage = True
    sh.page_setup.fitToWidth = 1
    sh.page_setup.fitToHeight = 0
wb.save("LSSBB_AnexoG_Plantillas_VSM_MBPM.xlsx")
