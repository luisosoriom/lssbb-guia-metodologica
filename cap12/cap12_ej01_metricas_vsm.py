"""Capítulo 12. Métricas de un mapa de flujo de valor con un proceso en
paralelo: tiempo de entrega (LT) y de proceso (PT) de la ruta crítica,
razón de actividad, %C&A acumulado y PT total de trabajo, para el estado
actual y el futuro (Martin y Osterling, 2014). Caso: admisión y matrícula
universitaria. LT en días hábiles de 8 horas; PT en minutos."""
import pandas as pd
import matplotlib.pyplot as plt

cols = ["etapa", "proceso", "area", "LT", "PT", "CA"]
actual = pd.DataFrame([
    (1, "Recibir solicitud", "Admisiones", 2.0, 15, .70),
    (2, "Verificar documentos", "Admisiones", 3.0, 20, .85),
    (3, "Evaluar expediente", "Facultad", 5.0, 45, .90),
    (3, "Estudiar beca", "Bienestar", 4.0, 60, .80),
    (4, "Entrevistar", "Facultad", 6.0, 30, .95),
    (5, "Comité de admisión", "Comité", 7.0, 10, .98),
    (6, "Emitir carta", "Admisiones", 2.0, 15, .92),
    (7, "Matricular", "Finanzas", 4.0, 25, .88)], columns=cols)
futuro = pd.DataFrame([
    (1, "Solicitud en línea", "Admisiones", 0.5, 10, .95),
    (2, "Verificar documentos", "Admisiones", 1.0, 15, .95),
    (3, "Evaluar expediente", "Facultad", 2.0, 40, .95),
    (3, "Estudiar beca", "Bienestar", 1.5, 45, .92),
    (4, "Entrevistar", "Facultad", 2.0, 30, .97),
    (5, "Comité de admisión", "Comité", 2.0, 10, .98),
    (6, "Emitir carta", "Admisiones", 0.5, 5, .99),
    (7, "Matricular", "Finanzas", 1.0, 15, .95)], columns=cols)
MIN_DIA = 8 * 60                     # minutos de un día hábil


def ruta_critica(df):
    """En cada etapa con procesos en paralelo, conserva el de mayor LT."""
    return df.loc[df.groupby("etapa").LT.idxmax()]


def metricas(df):
    rc = ruta_critica(df)
    lt, pt = rc.LT.sum(), rc.PT.sum()
    return pd.Series({
        "LT total (días)": lt,
        "PT total (min)": pt,
        "Razón de actividad (%)": 100 * pt / (lt * MIN_DIA),
        "%C&A acumulado (%)": 100 * df.CA.prod(),   # todos los bloques
        "PT total de trabajo (min)": df.PT.sum()})   # incluye paralelos


tabla = pd.DataFrame({"Actual": metricas(actual),
                      "Futuro": metricas(futuro)})
tabla["Cambio (%)"] = 100 * (tabla.Futuro / tabla.Actual - 1)
print(tabla.round(1).to_string())

# Gráfico: tablero de indicadores del estado actual frente al futuro
fig, axs = plt.subplots(1, 4, figsize=(7, 2.6))
for ax, (nombre, fila) in zip(axs, tabla.iloc[:4].iterrows()):
    barras = ax.bar(["Actual", "Futuro"], fila[["Actual", "Futuro"]],
                    color=["0.55", "white"], edgecolor="black", lw=0.7,
                    hatch=["", "///"], width=0.6)
    ax.bar_label(barras, fmt="%.1f", fontsize=7, padding=2)
    ax.set_title(nombre, fontsize=7.5)
    ax.set_ylim(0, fila[["Actual", "Futuro"]].max() * 1.35)
    ax.text(0.5, 0.97, f"{fila['Cambio (%)']:+.0f} %", ha="center",
            va="top", transform=ax.transAxes, fontsize=8,
            fontweight="bold")
    ax.set_yticks([])
    ax.tick_params(axis="x", labelsize=7)
    ax.spines[["top", "right", "left"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap12_indicadores.png", dpi=300)
