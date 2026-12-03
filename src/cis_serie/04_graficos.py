"""Serie CIS de afiliación sindical, paso 4: gráficos.

Propósito:
    cis_serie_tasas.png   tasa de afiliación actual de los asalariados de 18 a 64 años por
                          estudio, con IC 95 %. Las series A1 y A2 se dibujan con colores
                          distintos y NO se unen entre sí (pregunta y modo diferentes); los
                          estudios B van como puntos huecos, sin línea.
    cis_serie_grupos.png  tasa por grupo en las series A1 (2013+2017) y A2 (2024+2025)
                          agrupadas. Las barras con menos de 100 casos van rayadas.

Pesos: los de cada tabla (3005 y 3195 ninguno; 3135 PESO2; 3490 PESO; 3462 y 3506 PESOFIN).

Entradas: output/tablas/cis_serie_tasas.csv, cis_serie_tasas_b.csv, cis_serie_grupos.csv.
Salidas: output/graficos/cis_serie_tasas.png y cis_serie_grupos.png.
Paso: serie CIS, 4.
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import GRAFICOS, TABLAS  # noqa: E402

SUP, TXT, TXT2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e2dc"
COLOR = {"A1": "#2a78d6", "A2": "#eb6834", "B": "#52514e"}
ETIQ = {"A1": "A1 · batería, presencial", "A2": "A2 · pregunta directa, autoadministrada",
        "B": "B · otros modos (aparte)"}
# Fecha central del campo, para situar cada estudio en el eje.
X = {"3005": 2013.85, "3135": 2016.4, "3195": 2017.85, "3462": 2024.5, "3490": 2024.95,
     "3506": 2025.3}


def coma(x, dec=1):
    return f"{x:.{dec}f}".replace(".", ",")


def estilo(ax):
    ax.set_facecolor(SUP)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=TXT2, labelsize=9, length=0)
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)


def grafico_serie():
    t = pd.concat([pd.read_csv(TABLAS / "cis_serie_tasas.csv"),
                   pd.read_csv(TABLAS / "cis_serie_tasas_b.csv")])
    t["estudio"] = t["estudio"].astype(str)
    t = t[(t["ambito"] == "España") & (t["universo"] == "Asalariados 18-64") & (t["medida"] == "Actual")]
    fig, ax = plt.subplots(figsize=(8, 4.6), dpi=150, facecolor=SUP)
    estilo(ax)
    for serie, g in t.groupby("serie"):
        g = g.assign(x=g["estudio"].map(X)).sort_values("x")
        hueco = serie == "B"
        if not hueco:
            ax.plot(g["x"], g["tasa"], color=COLOR[serie], lw=2, zorder=2)
        ax.errorbar(g["x"], g["tasa"], yerr=[g["tasa"] - g["ic_inf"], g["ic_sup"] - g["tasa"]],
                    fmt="o", ms=7, color=COLOR[serie], mfc=SUP if hueco else COLOR[serie],
                    mew=1.8, elinewidth=1.2, capsize=0, zorder=3, label=ETIQ[serie])
        for _, r in g.iterrows():
            # B debajo del intervalo, para no pisar las etiquetas de A1 y A2.
            ancla, va, dx, dy, ha = ((r["ic_inf"], "top", -3, -2, "right") if hueco
                                     else (r["ic_sup"], "bottom", 0, 4, "center"))
            ax.annotate(f"{coma(r['tasa'])} %\n{r['estudio']}", (r["x"], ancla),
                        xytext=(dx, dy), textcoords="offset points", ha=ha, va=va,
                        fontsize=8, color=TXT2 if hueco else TXT)
    ax.set_xlim(2012.5, 2026.3)
    ax.set_ylim(0, 35)
    ax.set_xticks(range(2013, 2026, 2))
    ax.yaxis.set_major_formatter(lambda v, _: f"{v:.0f} %")
    ax.legend(frameon=False, fontsize=8.5, loc="upper left", labelcolor=TXT2)
    fig.suptitle("Afiliación sindical actual de los asalariados de 18 a 64 años (CIS)",
                 x=0.02, ha="left", fontsize=11.5, color=TXT, weight="bold")
    fig.text(0.02, 0.005, "IC 95 % (Wilson, n efectivo de Kish). A1 y A2 no se unen: cambian la pregunta "
             "y el modo.\nPesos: 3005 y 3195 ninguno; 3135 PESO2; 3490 PESO; 3462 y 3506 PESOFIN.",
             fontsize=7.5, color=TXT2)
    fig.tight_layout(rect=(0, 0.07, 1, 0.97))
    fig.savefig(GRAFICOS / "cis_serie_tasas.png", facecolor=SUP)
    plt.close(fig)


def grafico_grupos():
    g = pd.read_csv(TABLAS / "cis_serie_grupos.csv")
    g = g[(g["medida"] == "Actual") & g["estudio"].str.contains("agrupada")]
    variables = ["Sexo", "Edad", "Estudios", "Ocupación", "Sector"]
    filas, ys, pos = [], [], 0.0
    for v in variables:
        cats = list(dict.fromkeys(g.loc[g["variable"] == v, "categoria"]))
        pos += 0.9  # hueco para el título del grupo
        for c in cats:
            filas.append((v, c)); ys.append(pos); pos += 1
    fig, ax = plt.subplots(figsize=(8, 0.36 * pos + 1.6), dpi=150, facecolor=SUP)
    estilo(ax)
    ax.grid(axis="x", color=GRID, lw=0.8)
    ax.grid(axis="y", visible=False)
    y = pos - np.array(ys)
    alto = 0.38
    for k, (serie, desp) in enumerate([("A1", alto / 2), ("A2", -alto / 2)]):
        d = g[g["serie"] == serie].set_index(["variable", "categoria"])
        vals = [d["tasa"].get((v, c), np.nan) for v, c in filas]
        avisos = [d["aviso"].get((v, c), "") for v, c in filas]
        barras = ax.barh(y + desp, vals, height=alto, color=COLOR[serie],
                         label=ETIQ[serie].split(" · ")[0] + (" · 2013+2017" if serie == "A1" else " · 2024+2025"))
        for b, val, av in zip(barras, vals, avisos):
            if isinstance(av, str) and av:
                b.set_hatch("////"); b.set_facecolor(SUP); b.set_edgecolor(COLOR[serie])
            if not np.isnan(val):
                ax.text(val + 0.4, b.get_y() + b.get_height() / 2, coma(val), va="center",
                        fontsize=7.5, color=TXT)
    ax.set_yticks(y, [f"{c}" for _, c in filas], fontsize=8.5, color=TXT)
    ax.set_ylim(0.3, pos + 0.2)
    previo = None
    for yy, (v, _) in zip(y, filas):
        if v != previo:
            ax.text(-0.01, yy + 0.85, v, transform=ax.get_yaxis_transform(), ha="right",
                    fontsize=8.5, weight="bold", color=TXT2)
            previo = v
    ax.xaxis.set_major_formatter(lambda v, _: f"{v:.0f} %")
    ax.legend(frameon=False, fontsize=8.5, loc="lower right", labelcolor=TXT2)
    fig.suptitle("Afiliación actual por grupo, asalariados de 18 a 64 años (CIS, series A agrupadas)",
                 x=0.02, ha="left", fontsize=11, color=TXT, weight="bold")
    fig.text(0.02, 0.005, "Rayado: menos de 100 casos. Pesos: A1 ninguno; A2 PESOFIN. "
             "A1 y A2 no son comparables entre sí en nivel.", fontsize=7.5, color=TXT2)
    fig.tight_layout(rect=(0, 0.03, 1, 0.97))
    fig.savefig(GRAFICOS / "cis_serie_grupos.png", facecolor=SUP)
    plt.close(fig)


def main():
    GRAFICOS.mkdir(parents=True, exist_ok=True)
    grafico_serie()
    grafico_grupos()


if __name__ == "__main__":
    main()
