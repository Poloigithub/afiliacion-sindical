"""Afiliación sindical en la Comunitat Valenciana: ESS agregada y CIS 3490.

Propósito: estimar la tasa de afiliación actual de los asalariados en la Comunitat
Valenciana con dos fuentes que NO se combinan (pregunta, modo, universo y periodo distintos),
junto con el valor de España en la misma fuente y universo como referencia:
    ESS  asalariados ocupados de 16 a 64 años, rondas 3-11 (la 6 no tiene afiliación para
         España; las 1-2 no tienen región). Peso pspwght. Agregado total, por periodo,
         por ronda y por grupo.
    CIS  estudio 3490 (diciembre de 2024), asalariados de 18 a 64 años. Peso PESO para
         España y PESOCCAA para la Comunitat Valenciana. Total y por grupo.
IC 95 % de Wilson con n efectivo de Kish; aviso en toda celda con n < 100.

Entradas: data/interim/ess_es.parquet (paso 1), data/interim/cis3490.parquet (paso 3).
Salidas:
    output/tablas/cv_tasas.csv (+ .md)
    output/graficos/cv_comparacion.png
Paso del pipeline: 6 (Comunitat Valenciana).
"""
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from comun import GRAFICOS, INTERIM, TABLAS, tasa_ponderada  # noqa: E402

PERIODOS = {"2006-2010 (R3-R5)": (3, 5), "2014-2018 (R7-R9)": (7, 9), "2020-2023 (R10-R11)": (10, 11)}
GRUPOS_ESS = {"sexo": "Sexo", "edad2": "Edad", "grupo_edad": "Edad (5 grupos)", "estudios4": "Estudios",
              "contrato": "Contrato", "sector": "Sector", "jornada": "Jornada"}
GRUPOS_CIS = {"sexo": "Sexo", "edad2": "Edad", "estudios4": "Estudios"}

SUP, TXT, TXT2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e2dc"
COLOR = {"España": "#2a78d6", "Comunitat Valenciana": "#eb6834"}


def coma(x, dec=1):
    return f"{x:.{dec}f}".replace(".", ",")


def leer(nombre: str, paso: str) -> pd.DataFrame:
    ruta = INTERIM / nombre
    if not ruta.exists():
        sys.exit(f"Falta {ruta}: ejecuta antes {paso}")
    return pd.read_parquet(ruta)


def fila(fuente, universo, ambito, periodo, variable, categoria, g, peso) -> dict:
    return {"fuente": fuente, "universo": universo, "ambito": ambito, "periodo": periodo,
            "variable": variable, "categoria": categoria, **tasa_ponderada(g, peso=peso), "peso": peso}


def tasas_ess(e: pd.DataFrame) -> list:
    universo = "Asalariados ocupados 16-64"
    u = e[e.asalariado_ocupado & e.edad_16_64 & e.ronda.between(3, 11) & e.afiliado.notna()].copy()
    u["edad2"] = pd.cut(u.edad, [15, 44, 64], labels=["16-44", "45-64"])
    filas = []
    for ambito, d in [("España", u), ("Comunitat Valenciana", u[u.cv == True])]:  # noqa: E712
        filas.append(fila("ESS", universo, ambito, "2006-2023 agregado", "Total", "Total", d, "pspwght"))
        for per, (a, b) in PERIODOS.items():
            filas.append(fila("ESS", universo, ambito, per, "Total", "Total", d[d.ronda.between(a, b)], "pspwght"))
        for r, g in d.groupby("ronda"):
            filas.append(fila("ESS", universo, ambito, f"{int(g.anio.iloc[0])} (R{r})", "Total", "Total", g, "pspwght"))
        if ambito == "Comunitat Valenciana":
            for var, etiqueta in GRUPOS_ESS.items():
                for cat_, g in d.groupby(var, observed=True):
                    filas.append(fila("ESS", universo, ambito, "2006-2023 agregado", etiqueta, str(cat_), g, "pspwght"))
    return filas


def tasas_cis(c: pd.DataFrame) -> list:
    universo = "Asalariados 18-64"
    u = c[c.asalariado & c.edad_18_64 & c.afiliado.notna()]
    filas = []
    for ambito, d, peso in [("España", u, "peso"), ("Comunitat Valenciana", u[u.cv], "peso_ccaa")]:
        filas.append(fila("CIS 3490", universo, ambito, "Diciembre de 2024", "Total", "Total", d, peso))
        for var, etiqueta in GRUPOS_CIS.items():
            for cat_, g in d.groupby(var, observed=True):
                filas.append(fila("CIS 3490", universo, ambito, "Diciembre de 2024", etiqueta, str(cat_), g, peso))
    return filas


def grafico(t: pd.DataFrame) -> None:
    filas = [("ESS", p) for p in ["2006-2023 agregado", *PERIODOS]] + [("CIS 3490", "Diciembre de 2024")]
    etiquetas = [f"{f} · {p}" for f, p in filas]
    fig, ax = plt.subplots(figsize=(10, 5.6), dpi=200, facecolor=SUP)
    ax.set_facecolor(SUP)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=TXT2, labelsize=10, length=0)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    y = np.arange(len(filas))[::-1].astype(float)
    for i, ambito in enumerate(COLOR):
        dy = 0.17 if i == 0 else -0.17
        for yi, (f, p) in zip(y, filas):
            r = t[(t.fuente == f) & (t.periodo == p) & (t.ambito == ambito) & (t.variable == "Total")].iloc[0]
            ax.plot([r.ic_inf, r.ic_sup], [yi + dy] * 2, color=COLOR[ambito], linewidth=2, alpha=0.45,
                    solid_capstyle="round")
            ax.scatter([r.tasa], [yi + dy], s=60, color=COLOR[ambito], edgecolor=SUP, linewidth=2, zorder=3,
                       label=ambito if yi == y[0] else None)
            n_txt = f"{int(r.n):,}".replace(",", ".")
            txt = f"{coma(r.tasa)} %  (n = {n_txt})" + ("  · n<100" if r.aviso == "n<100" else "")
            ax.text(r.ic_sup + 0.6, yi + dy, txt, va="center", fontsize=8.5, color=TXT)
    ax.axhline(y[-1] + 0.5, color=GRID, linewidth=1)
    ax.set_yticks(y, etiquetas, fontsize=10, color=TXT)
    ax.set_xlim(0, 45)
    ax.xaxis.set_major_formatter(lambda v, _: f"{v:.0f} %")
    ax.legend(loc="upper right", frameon=False, fontsize=9.5, labelcolor=TXT)
    fig.suptitle("Afiliación sindical de los asalariados: Comunitat Valenciana y España", x=0.03, y=0.98,
                 ha="left", fontsize=14, color=TXT, fontweight="bold")
    fig.text(0.03, 0.915, "% de afiliados con IC 95 %. Las dos fuentes no son comparables entre sí: "
             "cada una se compara con España en la misma encuesta.", fontsize=9.5, color=TXT2)
    fig.text(0.03, 0.012, "ESS: asalariados ocupados de 16 a 64 años, rondas 3-11 sin la 6, peso pspwght. "
             "CIS 3490: asalariados de 18 a 64 años, pesos PESO y PESOCCAA.", fontsize=8, color=TXT2)
    fig.tight_layout(rect=(0, 0.03, 1, 0.9))
    fig.savefig(GRAFICOS / "cv_comparacion.png", facecolor=SUP)
    plt.close(fig)


def main() -> None:
    e = leer("ess_es.parquet", "src/01_load_ess.py")
    c = leer("cis3490.parquet", "src/03_load_cis.py")
    t = pd.DataFrame(tasas_ess(e) + tasas_cis(c))
    cols = ["fuente", "universo", "ambito", "periodo", "variable", "categoria", "n", "n_afiliados", "tasa",
            "ic_inf", "ic_sup", "n_ef", "aviso", "peso"]
    t = t[cols]
    TABLAS.mkdir(parents=True, exist_ok=True)
    GRAFICOS.mkdir(parents=True, exist_ok=True)
    t.round({"tasa": 2, "ic_inf": 2, "ic_sup": 2, "n_ef": 1}).to_csv(TABLAS / "cv_tasas.csv", index=False)
    grafico(t)
    pd.set_option("display.width", 220)
    print(t[t.variable == "Total"].round(1).to_string(index=False))
    cv = t[t.ambito == "Comunitat Valenciana"]
    print(f"\nCeldas de la Comunitat Valenciana con n < 100: {int((cv.aviso == 'n<100').sum())} de {len(cv)}")


if __name__ == "__main__":
    main()
