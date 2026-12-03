"""Gráficos del cruce afiliación sindical, mujeres y huelga.

Propósito: dibujar los resultados de cruce.py.
    hu_actividad.png   afiliación sindical (ESS 2014-2023) frente a jornadas de huelga por
                       1.000 afiliados (Seguridad Social, media 2019-2025) en 15 actividades,
                       con el % de mujeres de cada actividad en el color (H4)
    hu_mujeres.png     % de mujeres entre huelguistas, afiliados sindicales y asalariados,
                       2018-2026, y lo esperado por la actividad de quienes hacen huelga (H2, H3)
    hu_territorio.png  afiliación sindical frente a jornadas por 1.000 en 17 comunidades (H5)
    hu_tiempo.png      afiliación sindical y jornadas en huelgas ordinarias por ronda de la ESS (H1)

Pesos: ESS pspwght; CIS PESOFIN. Huelga y asalariados: recuentos de la Seguridad Social y del
Ministerio de Trabajo (sin muestreo).

Entradas: output/tablas/hu_*.csv. Salidas: output/graficos/hu_*.png.
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import GRAFICOS, TABLAS  # noqa: E402

SUP, TXT, TXT2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e2dc"
AZUL, NARANJA, VERDE, GRIS = "#2a78d6", "#eb6834", "#1baf7a", "#8a8984"
CORTO = {"Limpieza, seguridad y serv. a empresas": "Limpieza y seguridad",
         "Actividades profesionales e inmobiliarias": "Act. profesionales",
         "Cultura, deporte y otros servicios": "Cultura y otros",
         "Transporte, logística y correos": "Transporte",
         "Información, telecom. y medios": "Información y telecom.",
         "Residencias y servicios sociales": "Residencias y serv. sociales",
         "Otra industria y energía": "Otra industria"}


def coma(x, dec=1):
    return f"{x:.{dec}f}".replace(".", ",")


def lienzo(w=8, h=5):
    fig, ax = plt.subplots(figsize=(w, h), dpi=150, facecolor=SUP)
    ax.set_facecolor(SUP)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    for s in ["left", "bottom"]:
        ax.spines[s].set_color(GRID)
    ax.tick_params(colors=TXT2, labelsize=9, length=0)
    ax.grid(color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    return fig, ax


def cerrar(fig, nombre, titulo, nota):
    fig.suptitle(titulo, x=0.02, ha="left", fontsize=11.5, color=TXT, weight="bold")
    fig.text(0.02, 0.01, nota, fontsize=7.5, color=TXT2, va="bottom")
    fig.tight_layout(rect=(0, 0.08, 1, 0.94))
    fig.savefig(GRAFICOS / f"{nombre}.png", facecolor=SUP)
    plt.close(fig)


def actividad():
    d = pd.read_csv(TABLAS / "hu_h4_actividad.csv")
    fig, ax = lienzo(8, 5.6)
    sc = ax.scatter(d["afiliacion"], d["jorn_por_1000"], c=d["pct_mujeres"], cmap="cividis_r", vmin=0, vmax=100,
                    s=70, edgecolor=SUP, lw=1, zorder=3)
    desp = {"Limpieza, seguridad y serv. a empresas": (0, 8, "center"), "Otra industria y energía": (-6, 6, "right"),
            "Residencias y servicios sociales": (6, -10, "left"), "Transporte, logística y correos": (6, -11, "left"),
            "Finanzas y seguros": (-6, 5, "right"), "Construcción": (0, 8, "center"),
            "Actividades profesionales e inmobiliarias": (-6, 0, "right"), "Administración pública": (-4, -12, "right"),
            "Cultura, deporte y otros servicios": (6, -11, "left"), "Comercio": (6, -9, "left"), "Hostelería": (6, -3, "left")}
    for _, r in d.iterrows():
        dx, dy, ha = desp.get(r["grupo"], (6, 3, "left"))
        ax.annotate(CORTO.get(r["grupo"], r["grupo"]), (r["afiliacion"], r["jorn_por_1000"]), xytext=(dx, dy),
                    textcoords="offset points", fontsize=7.8, color=TXT, ha=ha)
    cb = fig.colorbar(sc, ax=ax, fraction=0.035, pad=0.02)
    cb.set_label("% de mujeres entre los asalariados", fontsize=8.5, color=TXT2)
    cb.ax.tick_params(labelsize=8, colors=TXT2)
    cb.outline.set_visible(False)
    ax.set_xlabel("Afiliación sindical, % de asalariados (ESS 2014-2023)", fontsize=9, color=TXT2)
    ax.set_ylabel("Jornadas de huelga por 1.000 afiliados a la SS (media 2019-2025)", fontsize=9, color=TXT2)
    ax.set_xlim(0, 40)
    ax.set_ylim(0, 200)
    cerrar(fig, "hu_actividad", "Las actividades con más afiliación sindical hacen más huelga;\nlas feminizadas, no por serlo",
           "Spearman: afiliación y jornadas ρ = 0,78 (p = 0,002); % de mujeres y jornadas ρ = −0,08 (p = 0,79). 15 actividades.\n"
           "ESS: asalariados ocupados de 16 a 64 años, peso pspwght. Huelga: Seguridad Social, ordinarias y generales.")


def mujeres():
    m = pd.read_csv(TABLAS / "hu_h2_mujeres.csv")
    a = pd.read_csv(TABLAS / "hu_h3_sector_anual.csv")
    d = m.merge(a[["anio", "pct_mujeres_huelga", "esperado_por_actividad"]], on="anio")
    fig, ax = lienzo(8, 5.6)
    ax.plot(d["anio"], d["pct_mujeres_huelga_ordinaria"], color=NARANJA, lw=2.2, marker="o", ms=5,
            label="Huelguistas en huelgas ordinarias (SS)")
    ax.plot(d["anio"], d["pct_mujeres_huelga"], color=NARANJA, lw=1.2, ls=":", label="Huelguistas, incluidas las generales (SS)")
    ax.plot(d["anio"], d["esperado_por_actividad"], color=GRIS, lw=1.6, ls="--",
            label="Esperado según la actividad (frente a la punteada)")
    ax.plot(d["anio"], d["pct_mujeres_asalariados_ss"], color=TXT2, lw=1.6, label="Asalariados (SS)")
    s = d.dropna(subset=["pct_mujeres_afiliados_sind"])
    ess, cis = s[s["anio"] <= 2023], s[s["anio"] >= 2024]
    ax.scatter(ess["anio"], ess["pct_mujeres_afiliados_sind"], color=AZUL, s=45, zorder=4, label="Afiliados sindicales (ESS)")
    ax.scatter(cis["anio"], cis["pct_mujeres_afiliados_sind"], color=AZUL, marker="D", s=40, zorder=4,
               facecolor=SUP, lw=1.8, label="Afiliados sindicales (CIS, serie A2)")
    ax.annotate("8M: huelgas generales feministas", (2018.15, 71), xytext=(8, 0), textcoords="offset points", fontsize=7.8, color=TXT2, va="center")
    ax.set_ylim(35, 75)
    ax.set_xticks(range(2018, 2027))
    ax.yaxis.set_major_formatter(lambda v, _: f"{v:.0f} %")
    ax.legend(frameon=False, fontsize=7.8, loc="upper center", bbox_to_anchor=(0.5, -0.08), labelcolor=TXT2, ncol=3)
    cerrar(fig, "hu_mujeres", "% de mujeres entre quienes hacen huelga, entre los afiliados\nsindicales y entre los asalariados",
           "Seguridad Social: afiliados en huelga (HUE-SS) y afiliados por cuenta ajena; 2026, enero-octubre. «Esperado»: % de mujeres de cada\n"
           "actividad (ESS 2014-2023) ponderado por los huelguistas de esa actividad. Afiliados sindicales: ESS pspwght; CIS PESOFIN.")


def territorio():
    d = pd.read_csv(TABLAS / "hu_h5_territorio.csv")
    fig, ax = lienzo(8, 5)
    peq = d["aviso"] == "n<100"
    ax.errorbar(d["afiliacion"], d["jorn_por_1000"], xerr=[d["afiliacion"] - d["ic_inf"], d["ic_sup"] - d["afiliacion"]],
                fmt="none", ecolor=GRID, elinewidth=1.2, zorder=2)
    ax.scatter(d.loc[~peq, "afiliacion"], d.loc[~peq, "jorn_por_1000"], color=AZUL, s=50, zorder=3, label="n ≥ 100")
    ax.scatter(d.loc[peq, "afiliacion"], d.loc[peq, "jorn_por_1000"], color=SUP, edgecolor=AZUL, s=50, lw=1.5,
               zorder=3, label="n < 100 (poco fiable)")
    desp = {"Murcia": (-5, 0, "right"), "Baleares": (0, -12, "center"), "Extremadura": (0, 7, "center"),
            "Madrid": (5, 3, "left"), "Castilla-La Mancha": (-5, 3, "right"), "C. Valenciana": (0, -12, "center"),
            "Canarias": (0, -12, "center"), "Asturias": (5, -2, "left"), "Andalucía": (-5, -2, "right"),
            "Castilla y León": (5, 2, "left")}
    for _, r in d.iterrows():
        dx, dy, ha = desp.get(r["ccaa"], (5, 3, "left"))
        ax.annotate(r["ccaa"], (r["afiliacion"], r["jorn_por_1000"]), xytext=(dx, dy), textcoords="offset points",
                    fontsize=7.8, color=TXT, ha=ha, va="center")
    ax.set_yscale("log")
    ax.set_yticks([10, 20, 50, 100, 200], ["10", "20", "50", "100", "200"])
    ax.set_ylim(7, 300)
    ax.set_xlabel("Afiliación sindical, % de asalariados (ESS 2014-2023), con IC 95 %", fontsize=9, color=TXT2)
    ax.set_ylabel("Jornadas por 1.000 afiliados a la SS (media 2019-2025, escala log.)", fontsize=9, color=TXT2)
    ax.legend(frameon=False, fontsize=8, labelcolor=TXT2)
    cerrar(fig, "hu_territorio", "Entre comunidades, la afiliación no predice la huelga",
           "Spearman ρ = 0,27 (p = 0,29), 17 comunidades; 0,05 (p = 0,89) con las 11 que tienen 100 o más casos en la ESS.\n"
           "ESS: asalariados ocupados de 16 a 64 años, peso pspwght. Huelga: Seguridad Social, ordinarias y generales.")


def tiempo():
    d = pd.read_csv(TABLAS / "hu_h1_tiempo.csv")
    fig, ax = lienzo(8, 4.6)
    ax.plot(d["anio"], d["afiliacion_ess"], color=AZUL, lw=2, marker="o", ms=5)
    ax.fill_between(d["anio"], d["ic_inf"], d["ic_sup"], color=AZUL, alpha=0.12, lw=0)
    ax.set_ylabel("Afiliación sindical (ESS, %)", fontsize=9, color=AZUL)
    ax.set_ylim(0, 30)
    ax2 = ax.twinx()
    ax2.bar(d["anio"], d["jorn_ordinarias"] / 1e6, width=0.8, color=NARANJA, alpha=0.55)
    ax2.set_ylabel("Jornadas en huelgas ordinarias (millones)", fontsize=9, color=NARANJA)
    ax2.tick_params(colors=TXT2, labelsize=9, length=0)
    for s in ["top", "right", "left", "bottom"]:
        ax2.spines[s].set_visible(False)
    ax.set_zorder(ax2.get_zorder() + 1)
    ax.patch.set_visible(False)
    ax.set_xticks(d["anio"])
    cerrar(fig, "hu_tiempo", "Los años de más afiliación no son los de más huelga",
           "Spearman ρ = −0,76 (p = 0,014), 10 rondas; −0,73 sin 2020 (autocumplimentado). Desde 2017 la estadística de conflictos excluye\n"
           "las huelgas de sector estatales, lo que rebaja los años recientes. ESS U1, peso pspwght; conflictos, MITES.")


def main():
    GRAFICOS.mkdir(parents=True, exist_ok=True)
    actividad()
    mujeres()
    territorio()
    tiempo()


if __name__ == "__main__":
    main()
