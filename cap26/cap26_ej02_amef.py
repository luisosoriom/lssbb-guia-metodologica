"""Capítulo 26. AMEF de proceso del ensamble de tarjetas: número de
prioridad de riesgo (NPR), por qué el NPR solo engaña y una regla que
prioriza primero la severidad. Caso: ensamble de tarjetas electrónicas."""
import pandas as pd
import matplotlib.pyplot as plt

amef = pd.DataFrame([
    ("Impresión", "pasta insuficiente", 7, 4, 3),
    ("Impresión", "puente de soldadura", 6, 5, 3),
    ("Colocación", "componente faltante", 7, 3, 2),
    ("Colocación", "polaridad invertida", 9, 3, 4),
    ("Reflujo", "soldadura abierta J4", 8, 6, 5),
    ("Reflujo", "componente dañado por calor", 9, 2, 7),
    ("Prueba", "falso rechazo", 4, 6, 3),
    ("Empaque", "descarga electrostática", 10, 2, 8)],
    columns=["paso", "modo de falla", "S", "O", "D"])
amef["NPR"] = amef.S * amef.O * amef.D


# Regla del ejemplo: S >= 9 con O >= 2 va primero; luego por S × O
def prioridad(r):
    if r.S >= 9 and r.O >= 2:
        return "alta"
    return "alta" if r.S * r.O >= 40 else "media" if r.S * r.O >= 20 \
        else "baja"


amef["prioridad"] = amef.apply(prioridad, axis=1)
print(amef.sort_values("NPR", ascending=False).to_string(index=False))

# Acciones sobre la soldadura abierta: soporte central y perfil validado
desp = amef.copy()
i = desp.index[desp["modo de falla"] == "soldadura abierta J4"][0]
desp.loc[i, ["O", "D"]] = [2, 3]
desp["NPR"] = desp.S * desp.O * desp.D
print(f"\nSoldadura abierta J4: NPR {amef.NPR[i]} -> {desp.NPR[i]}")

# Gráfico: NPR antes y después, y mapa S frente a O
fig, ax = plt.subplots(1, 2, figsize=(7, 2.9),
                       gridspec_kw={"width_ratios": [1.5, 1]})
orden = amef.sort_values("NPR").index
nombres = [f"{k + 1}. {amef.loc[k, 'modo de falla']}" for k in orden]
ax[0].barh(range(8), amef.loc[orden, "NPR"], color="0.8",
           edgecolor="black", lw=0.5, label="antes")
ax[0].barh(range(8), desp.loc[orden, "NPR"], color="0.35", height=0.4,
           label="después")
ax[0].set_yticks(range(8), nombres)
ax[0].set_xlabel("NPR = S × O × D", fontsize=7)
ax[0].legend(fontsize=6.5, frameon=False, loc="lower right")
for k, r in amef.iterrows():
    ax[1].plot(r.O, r.S, "o", ms=4 + r.D / 1.5, mfc="0.7", mec="black",
               mew=0.5)
    ax[1].text(r.O + 0.45, r.S, str(k + 1), fontsize=6.5, va="center")
ax[1].set_xlim(0, 10)
ax[1].set_ylim(0, 11)
ax[1].set_xlabel("ocurrencia (O)", fontsize=7)
ax[1].set_ylabel("severidad (S)", fontsize=7)
ax[1].set_title("tamaño del punto: detección (D)", fontsize=6.5)
for a in ax:
    a.tick_params(labelsize=6.5)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("cap26_amef.png", dpi=300)
