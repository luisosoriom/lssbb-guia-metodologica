"""Capítulo 11. SMED: tiempos de un cambio de formato antes y después,
separando las actividades internas (con la línea detenida) de las
externas (con la línea en marcha). Caso: panificadora industrial."""
import pandas as pd
import matplotlib.pyplot as plt

cambio = pd.DataFrame([
    # actividad, minutos antes, tipo antes, minutos después, tipo después
    ("Buscar moldes del nuevo formato", 8, "Interna", 8, "Externa"),
    ("Traer ingredientes y empaque", 6, "Interna", 6, "Externa"),
    ("Limpiar la tolva", 10, "Interna", 6, "Interna"),
    ("Cambiar los moldes", 12, "Interna", 6, "Interna"),
    ("Ajustar las guías", 9, "Interna", 3, "Interna"),
    ("Producir y medir piezas de prueba", 7, "Interna", 3, "Interna"),
    ("Llenar el registro del cambio", 3, "Interna", 3, "Externa"),
], columns=["actividad", "min_antes", "tipo_antes", "min_despues",
            "tipo_despues"])

resumen = pd.DataFrame({
    "Antes": cambio.groupby("tipo_antes").min_antes.sum(),
    "Después": cambio.groupby("tipo_despues").min_despues.sum(),
}).fillna(0).astype(int)
print(resumen.to_string())
reduccion = 1 - resumen.loc["Interna", "Después"] / \
    resumen.loc["Interna", "Antes"]
print(f"\nReducción del tiempo con la línea detenida: {reduccion:.0%}")

# Gráfico: tiempo interno y externo, antes y después
fig, ax = plt.subplots(figsize=(7, 2.8))
for i, momento in enumerate(["Antes", "Después"]):
    interno = resumen.loc["Interna", momento]
    externo = resumen.loc["Externa", momento]
    ax.barh(i, interno, color="dimgray", edgecolor="black", lw=0.6,
            label="Interna (línea detenida)" if i == 0 else None)
    ax.barh(i, externo, left=interno, color="white", hatch="///",
            edgecolor="black", lw=0.6,
            label="Externa (línea en marcha)" if i == 0 else None)
    ax.text(interno / 2, i, f"{interno} min", ha="center", va="center",
            color="white", fontsize=8.5, fontweight="bold")
    if externo:
        ax.text(interno + externo / 2, i, f"{externo} min", ha="center",
                va="center", fontsize=8.5, bbox=dict(fc="white", ec="none"))
ax.set_yticks([0, 1], ["Antes", "Después"])
ax.invert_yaxis()
ax.set_xlabel("Minutos por cambio de formato")
ax.legend(frameon=False, fontsize=8, ncol=2, loc="upper center",
          bbox_to_anchor=(0.5, 1.3))
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap11_smed.png", dpi=300)
