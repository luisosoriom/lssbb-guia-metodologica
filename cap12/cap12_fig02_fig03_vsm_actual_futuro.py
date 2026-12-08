"""Capítulo 12. Figuras: mapa de flujo de valor del estado actual y del
estado futuro del caso de admisión y matrícula universitaria, con flujo de
información, sistemas de TI, colas, rama en paralelo, retrabajo, línea de
tiempo, métricas resumen y explosiones kaizen (estado futuro)."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle, FancyArrowPatch

MIN_DIA = 8 * 60
COLS = ["etapa", "nombre", "area", "personas", "LT", "PT", "CA"]
ACTUAL = dict(
    titulo=["Estado actual", "Admisión y matrícula de pregrado",
            "Demanda: 120 solicitudes por semana",
            "Champion: vicerrectora académica", "Días hábiles de 8 horas"],
    bloques=[(1, "Recibir solicitud", "Admisiones", 3, 2.0, 15, .70),
             (2, "Verificar documentos", "Admisiones", 2, 3.0, 20, .85),
             (3, "Evaluar expediente", "Facultad", 4, 5.0, 45, .90),
             (3, "Estudiar beca", "Bienestar", 2, 4.0, 60, .80),
             (4, "Entrevistar", "Facultad", 3, 6.0, 30, .95),
             (5, "Comité de admisión", "Comité", 7, 7.0, 10, .98),
             (6, "Emitir carta", "Admisiones", 2, 2.0, 15, .92),
             (7, "Matricular", "Finanzas", 3, 4.0, 25, .88)],
    colas=[35, 48, 22, 40, 15, 30],
    sistemas=["Portal web", "Correo", "Hoja de cálculo",
              "Sistema académico", "Sistema financiero", "Papel firmado"],
    usos={1: [0, 1, 2], 2: [1, 2, 3], 3: [2, 3], "3b": [1, 2],
          4: [1, 2], 5: [2, 5], 6: [1, 3, 5], 7: [1, 4]},
    retrabajo="30 % de las solicitudes\nse devuelve por documentos",
    explosiones=[])
FUTURO = dict(
    titulo=["Estado futuro (proyectado)",
            "Admisión y matrícula de pregrado",
            "Demanda: 120 solicitudes por semana",
            "Champion: vicerrectora académica", "Días hábiles de 8 horas"],
    bloques=[(1, "Solicitud en línea", "Admisiones", 2, 0.5, 10, .95),
             (2, "Verificar documentos", "Admisiones", 2, 1.0, 15, .95),
             (3, "Evaluar expediente", "Facultad", 3, 2.0, 40, .95),
             (3, "Estudiar beca", "Bienestar", 2, 1.5, 45, .92),
             (4, "Entrevistar", "Facultad", 3, 2.0, 30, .97),
             (5, "Comité de admisión", "Comité", 5, 2.0, 10, .98),
             (6, "Emitir carta", "Admisiones", 1, 0.5, 5, .99),
             (7, "Matricular", "Finanzas", 2, 1.0, 15, .95)],
    colas=[8, 12, 6, 10, 3, 6],
    sistemas=["Portal integrado", "Sistema académico",
              "Sistema financiero"],
    usos={1: [0], 2: [0, 1], 3: [1], "3b": [0], 4: [0], 5: [1],
          6: [0, 1], 7: [0, 2]},
    retrabajo=None,
    explosiones=[(1, "Lista de\nverificación"),
                 (2, "Validación\nautomática"), (3, "Rúbrica\nestándar"),
                 (4, "Agenda desde\nla solicitud"),
                 (5, "Comité 2 veces\npor semana"),
                 (6, "Carta\nautomática"),
                 ("TI", "Integrar portal\ny sistemas")])

W, H, X0, DX, YB = 1.95, 1.5, 0.5, 2.7, 6.7     # geometría de los bloques


def caja(ax, x, y, w, h, txt="", fc="white", lw=0.7, fs=5.5, **kw):
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec="black", lw=lw))
    if txt:
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center",
                fontsize=fs, **kw)


def fabrica(ax, x, y, w, h, txt):
    xs = np.linspace(x, x + w, 4)
    pts = [(x, y), (x, y + h * .7)]
    for a, b in zip(xs[:-1], xs[1:]):
        pts += [(b, y + h), (b, y + h * .7)]
    pts += [(x + w, y)]
    ax.add_patch(Polygon(pts, fc="0.88", ec="black", lw=0.7))
    ax.text(x + w / 2, y + h * .35, txt, ha="center", va="center",
            fontsize=6)


def bloque(ax, x, y, num, nombre, area, personas, paralelo=False):
    caja(ax, x, y + H * .45, W, H * .55, nombre.replace(" ", "\n", 1),
         fc="0.80" if paralelo else "0.88", fontweight="bold")
    caja(ax, x, y, W, H * .45)
    ax.text(x + W / 2, y + H * .3, area, ha="center", fontsize=5.5)
    ax.add_patch(Circle((x + .2, y + .14), .09, fc="white", ec="black",
                        lw=0.5))
    ax.text(x + .35, y + .14, personas, va="center", fontsize=5.5)
    ax.text(x + W - .05, y + H - .05, num, ha="right", va="top",
            fontsize=4.5)


def datos(ax, x, y, lt, pt, ca):
    for k, t in enumerate([f"LT = {lt:g} d", f"PT = {pt} min",
                           f"%C&A = {ca:.0%}"]):
        caja(ax, x, y - (k + 1) * .36, W * .78, .36, t, fs=5.3)


def cola(ax, x, y, n):
    ax.add_patch(Polygon([(x - .2, y), (x + .2, y), (x, y + .36)],
                         fc="white", ec="black", lw=0.6))
    ax.text(x, y + .1, "I", ha="center", fontsize=5, fontweight="bold")
    ax.text(x, y - .08, f"{n}", ha="center", va="top", fontsize=5.3)


def explosion(ax, x, y, txt):
    ang = np.linspace(0, 2 * np.pi, 29)
    r = np.where(np.arange(29) % 2 == 0, 1.0, .72)
    ax.add_patch(Polygon(np.c_[x + .85 * r * np.cos(ang),
                               y + .5 * r * np.sin(ang)],
                         fc="0.72", ec="black", lw=0.6, zorder=5))
    ax.text(x, y, txt, ha="center", va="center", fontsize=5, zorder=6,
            fontweight="bold")


def flecha(ax, p, q, ls="-", lw=0.5, estilo="-|>", **kw):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=estilo, ls=ls, lw=lw,
                                 mutation_scale=6, color="black", **kw))


def metricas(bloques):
    etapas = {}
    for b in bloques:
        if b[0] not in etapas or b[4] > etapas[b[0]][4]:
            etapas[b[0]] = b                     # rama de mayor LT
    rc = list(etapas.values())
    lt, pt = sum(b[4] for b in rc), sum(b[5] for b in rc)
    ar = 100 * pt / (lt * MIN_DIA)
    ca = 100 * np.prod([b[6] for b in bloques])   # todos los bloques
    return rc, lt, pt, ar, ca, sum(b[5] for b in bloques)


def mapa(estado, archivo):
    fig, ax = plt.subplots(figsize=(7.2, 5.4))
    ax.set_xlim(0, 19.6)
    ax.set_ylim(-0.5, 14.6)
    ax.axis("off")
    caja(ax, 0.3, 12.4, 4.8, 2.0, "\n".join(estado["titulo"]), fc="0.92",
         fs=5.8)
    fabrica(ax, 16.4, 12.6, 2.6, 1.5, "Aspirante")
    caja(ax, 7.8, 12.8, 3.6, 1.1, "Coordinación de\nadmisiones", fc="0.92",
         fs=6)
    flecha(ax, (16.3, 13.3), (11.5, 13.3), lw=0.6)
    ax.text(13.9, 13.45, "solicitud por portal o correo", ha="center",
            fontsize=5)
    ax.text(9.6, 12.55, "programa semanal del comité", ha="center",
            fontsize=5, style="italic")
    # Sistemas de TI
    n = len(estado["sistemas"])
    xs_sis = np.linspace(1.2, 16.6, n)
    for xs, s in zip(xs_sis, estado["sistemas"]):
        caja(ax, xs - .1, 10.6, 2.1, .55, s, fs=5.3)
    # Bloques, datos y colas
    rc, lt, pt, ar, ca, ptt = metricas(estado["bloques"])
    centros = {}
    for b in estado["bloques"]:
        x = X0 + DX * (b[0] - 1)
        paralelo = b not in rc
        y = 2.3 if paralelo else YB
        bloque(ax, x, y, str(b[0]) + ("b" if paralelo else ""), b[1], b[2],
               b[3], paralelo)
        if paralelo:
            datos(ax, x + W + .1, y + 1.1, b[4], b[5], b[6])
        else:
            datos(ax, x, y, b[4], b[5], b[6])
        centros["3b" if paralelo else b[0]] = (x + W / 2, y + H)
    for k, q in enumerate(estado["colas"]):           # colas y empujar
        x = X0 + DX * k + W
        flecha(ax, (x + .02, YB + 1.15), (x + DX - W - .02, YB + 1.15),
               ls=(0, (2, 1.4)), lw=1.1)
        cola(ax, x + (DX - W) / 2, YB + .35, q)
    xb = X0 + DX * 2
    flecha(ax, (X0 + DX + W * .9, YB), (xb, 2.3 + H * .7), ls=(0, (2, 1.4)),
           lw=1.1)
    flecha(ax, (xb + W, 2.3 + H * .7), (X0 + DX * 3 + W * .1, YB),
           ls=(0, (2, 1.4)), lw=1.1)
    # Flujo de información: sistemas hacia bloques
    for clave, idx in estado["usos"].items():
        cx, cy = centros[clave]
        for i in idx:
            flecha(ax, (xs_sis[i] + .95, 10.6), (cx, cy + .02), lw=0.35,
                   estilo="<|-|>")
    flecha(ax, (9.6, 12.8), centros[5], lw=0.5, ls="--")
    # Entrada desde el aspirante y entrega final
    ax.plot([17.0, 17.0, 0.15, 0.15], [12.6, 12.15, 12.15, YB + 1.15],
            color="black", lw=1.1, ls=(0, (2, 1.4)))
    flecha(ax, (0.15, YB + 1.15), (X0, YB + 1.15), lw=1.1, ls="-")
    ax.plot([X0 + DX * 6 + W, 19.4, 19.4], [YB + 1.15] * 2 + [12.3],
            color="black", lw=1.1, ls=(0, (2, 1.4)))
    flecha(ax, (19.4, 12.3), (18.7, 12.6), lw=1.1)
    if estado["retrabajo"]:
        ax.add_patch(FancyArrowPatch((X0 + DX + .4, YB + H),
                                     (X0 + 1.5, YB + H),
                                     connectionstyle="arc3,rad=0.6",
                                     arrowstyle="-|>", lw=0.8,
                                     mutation_scale=7, ls="--",
                                     color="black"))
        ax.text(X0 + DX * .55, YB + H + 1.55, estado["retrabajo"],
                ha="center", fontsize=5, style="italic")
    for clave, txt in estado["explosiones"]:
        if clave == "TI":
            explosion(ax, 6.6, 11.75, txt)
        else:
            cx, cy = centros[clave]
            explosion(ax, cx + .55, cy + .75, txt)
    # Línea de tiempo de la ruta crítica
    for b in rc:
        x = X0 + DX * (b[0] - 1)
        ax.plot([x - .35, x + W + .35], [1.05, 1.05], color="black",
                lw=0.6)
        ax.plot([x, x + W], [0.35, 0.35], color="black", lw=0.6)
        for xx in (x, x + W):
            ax.plot([xx, xx], [0.35, 1.05], color="black", lw=0.6)
        dias = f"{b[4]:g} día" + ("" if b[4] == 1 else "s")
        ax.text(x + W / 2, 1.15, dias, ha="center", fontsize=5.5)
        ax.text(x + W / 2, 0.47, f"{b[5]} min", ha="center", fontsize=5.5)
    resumen = (f"LT total = {lt:g} días\nPT total = {pt} min\n"
               f"Razón de actividad = {ar:.1f} %\n%C&A acumulado = "
               f"{ca:.1f} %\nPT total de trabajo = {ptt} min")
    ax.text(13.4, 3.2, resumen, fontsize=6, va="center",
            bbox=dict(fc="0.92", ec="black", lw=0.6))
    fig.tight_layout()
    fig.savefig(archivo, dpi=300)


mapa(ACTUAL, "cap12_vsm_actual.png")
mapa(FUTURO, "cap12_vsm_futuro.png")
