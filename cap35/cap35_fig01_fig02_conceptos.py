"""Capítulo 35. Figuras conceptuales 35.1 y 35.2: del plan de control al
cierre y el seguimiento, y el flujo de un plan de reacción."""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


def caja(ax, x, y, w, h, t, fc="white", tc="black", fs=6.6):
    ax.add_patch(FancyBboxPatch((x, y), w, h, fc=fc, ec="black",
                                boxstyle="round,pad=0.05"))
    ax.text(x + w / 2, y + h / 2, t, ha="center", va="center",
            fontsize=fs, color=tc)


def flecha(ax, a, b):
    ax.annotate("", b, a, arrowprops=dict(arrowstyle="->", lw=0.9))


# Figura 35.1. Del plan de control al seguimiento
fig, ax = plt.subplots(figsize=(7, 2.1))
ax.set_xlim(0, 15.5)
ax.set_ylim(0, 3)
ax.axis("off")
pasos = ["Plan de control\ny plan de\nreacción", "Documentar\ny capacitar",
         "Transferir\nal dueño del\nproceso",
         "Verificar\nresultados y\nbeneficios",
         "Cierre formal:\nrevisión de fase\ny lecciones",
         "Seguimiento\n3, 6 y 12\nmeses"]
for i, t in enumerate(pasos):
    gris = "0.3" if i == 5 else "white"
    caja(ax, 0.2 + i * 2.6, 0.7, 2.1, 1.6, t, fc=gris,
         tc="white" if i == 5 else "black")
    if i < 5:
        flecha(ax, (2.35 + i * 2.6, 1.5), (2.75 + i * 2.6, 1.5))
fig.tight_layout()
fig.savefig("fig35_01_cierre.png", dpi=300)

# Figura 35.2. Plan de reacción ante una señal
fig, ax = plt.subplots(figsize=(7, 3.0))
ax.set_xlim(0, 15)
ax.set_ylim(-0.3, 5.2)
ax.axis("off")
fila = [("Señal: punto fuera\nde control o\npoka-yoke activado", "0.3"),
        ("1. Contener:\nproteger al cliente\n(retener, revisar)", "white"),
        ("2. Diagnosticar:\nlista de causas\nprobables", "white"),
        ("3. Corregir la\ncausa y\nregistrar", "white")]
for i, (t, c) in enumerate(fila):
    caja(ax, 0.2 + i * 3.7, 3.0, 3.1, 1.7, t, fc=c,
         tc="white" if c == "0.3" else "black")
    if i < 3:
        flecha(ax, (3.35 + i * 3.7, 3.85), (3.85 + i * 3.7, 3.85))
caja(ax, 11.3, 0.4, 3.1, 1.7,
     "4. Verificar:\n¿el proceso volvió\na control?", "white")
caja(ax, 6.0, 0.4, 3.9, 1.7,
     "Escalar al dueño\ndel proceso y\nrevisar el plan", "0.85")
flecha(ax, (12.85, 2.95), (12.85, 2.15))
flecha(ax, (11.25, 1.25), (9.95, 1.25))
ax.text(10.6, 1.45, "no", fontsize=6.5)
ax.text(12.85, 0.05, "sí: cerrar y registrar", fontsize=6.5,
        ha="center")
fig.tight_layout()
fig.savefig("fig35_02_reaccion.png", dpi=300)
