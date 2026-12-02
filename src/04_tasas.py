"""Tasas de afiliación sindical ponderadas por grupo y ronda (ESS, España).

Propósito: calcular la proporción de afiliados actuales (mbtru = 1) con IC 95 % (Wilson
con n efectivo de Kish), n sin ponderar y aviso n < 100 en cada celda, para dos universos:
    U1  asalariados ocupados de 16 a 64 años (planteamiento del proyecto)
    U2  asalariados actuales o pasados de 16 años o más (mejor aproximación al universo
        de Martín Artiles, 2023; ver docs/validacion.md)
Por ronda y por edad, sexo, estudios, contrato, jornada, sector y ocupación (ISCO a 1 dígito),
cada una por ronda, por periodo (2002-2010, 2014-2018, 2020-2023; filas con ronda = «Periodo»)
y agregada. Compara con las cifras publicadas (umbral 2 puntos).
Peso: pspwght (post-estratificación, recomendado por ESS ERIC para un solo país).

Entradas: data/interim/ess_es.parquet (paso 1).
Salidas:
    output/tablas/tasas_ronda.csv        (+ .md)
    output/tablas/tasas_grupo.csv        (+ .md)
    output/tablas/tasas_validacion.csv   (+ .md)
    output/graficos/tasas_ronda.png
    output/graficos/tasas_grupo.png
Paso del pipeline: 4 (tasas y validación).
"""
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from comun import GRAFICOS, INTERIM, TABLAS, tabla_tasas, tasa_ponderada  # noqa: E402

PESO = "pspwght"
UNIVERSOS = {
    "U1": ("Asalariados ocupados 16-64", lambda d: d.asalariado_ocupado & d.edad_16_64),
    "U2": ("Asalariados actuales o pasados 16+", lambda d: d.asalariado & (d.edad >= 16)),
}
ISCO1 = {0: "0 Fuerzas armadas", 1: "1 Directores y gerentes", 2: "2 Profesionales científicos",
         3: "3 Técnicos de nivel medio", 4: "4 Administrativos", 5: "5 Servicios y ventas",
         6: "6 Agricultura cualificada", 7: "7 Oficiales y artesanos", 8: "8 Operadores y montadores",
         9: "9 Ocupaciones elementales"}
VARIABLES = {"grupo_edad": "Edad", "sexo": "Sexo", "estudios4": "Estudios", "contrato": "Contrato",
             "jornada": "Jornada", "sector": "Sector", "ocupacion": "Ocupación (ISCO 1 dígito)"}
PUBLICADAS = [  # (estudio, indicador, ronda, universo, valor publicado, fuente)
    ("Martín Artiles (2023)", "Tasa de afiliación 2002", 1, "U2", 11.5, "p. 42"),
    ("Martín Artiles (2023)", "Tasa de afiliación 2020", 10, "U2", 14.4, "p. 42"),
]
UMBRAL_PP = 2.0
PERIODOS = ["2002-2010", "2014-2018", "2020-2023"]   # rondas 1-5, 7-9 (sin la 6) y 10-11

# Paleta (dataviz, paleta de referencia, modo claro)
SUP, TXT, TXT2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e2dc"
SERIE = {"U1": "#2a78d6", "U2": "#eb6834"}


def coma(x, dec=1):
    return f"{x:.{dec}f}".replace(".", ",")


def preparar() -> pd.DataFrame:
    ruta = INTERIM / "ess_es.parquet"
    if not ruta.exists():
        sys.exit(f"Falta {ruta}: ejecuta antes src/01_load_ess.py")
    d = pd.read_parquet(ruta)
    d["ocupacion"] = pd.Categorical(d["isco1"].map(ISCO1), categories=list(ISCO1.values()), ordered=True)
    d["periodo"] = pd.cut(d["ronda"], [0, 5, 9, 11], labels=PERIODOS)
    return d


def por_ronda(d: pd.DataFrame) -> pd.DataFrame:
    filas = []
    for u, (nombre, filtro) in UNIVERSOS.items():
        t = tabla_tasas(d[filtro(d)], ["ronda"], peso=PESO)
        t.insert(0, "universo", u)
        t.insert(1, "universo_desc", nombre)
        filas.append(t)
    t = pd.concat(filas, ignore_index=True)
    info = d.groupby("ronda")[["anio", "modo"]].first().reset_index()
    t = t.merge(info, on="ronda", how="left")
    t["peso"] = PESO
    cols = ["universo", "universo_desc", "ronda", "anio", "modo", "n", "n_afiliados", "tasa",
            "ic_inf", "ic_sup", "n_ef", "aviso", "peso"]
    return t[cols].sort_values(["universo", "ronda"])


def por_grupo(d: pd.DataFrame) -> pd.DataFrame:
    filas = []
    for u, (nombre, filtro) in UNIVERSOS.items():
        du = d[filtro(d) & d.afiliado.notna()]
        for var, etiqueta in VARIABLES.items():
            agregada = tabla_tasas(du, [var], peso=PESO).assign(ronda="Todas (R1-R11 sin R6)", anio="2002-2023")
            rondas = tabla_tasas(du, ["ronda", var], peso=PESO)
            rondas["anio"] = rondas["ronda"].map(du.groupby("ronda")["anio"].first()).astype(str)
            rondas["ronda"] = rondas["ronda"].astype(str)
            periodos = tabla_tasas(du, ["periodo", var], peso=PESO)
            periodos["anio"] = periodos["periodo"].astype(str)
            periodos["ronda"] = "Periodo"
            periodos = periodos.drop(columns="periodo")
            for t in (agregada, rondas, periodos):
                t = t.rename(columns={var: "categoria"})
                t.insert(0, "universo", u)
                t.insert(1, "universo_desc", nombre)
                t.insert(2, "variable", etiqueta)
                filas.append(t)
    t = pd.concat(filas, ignore_index=True)
    t["categoria"] = t["categoria"].astype(str)
    t["peso"] = PESO
    cols = ["universo", "universo_desc", "variable", "categoria", "ronda", "anio", "n", "n_afiliados",
            "tasa", "ic_inf", "ic_sup", "n_ef", "aviso", "peso"]
    return t[cols]


def validacion(d: pd.DataFrame) -> pd.DataFrame:
    filas = []
    for estudio, indicador, ronda, u, pub, fuente in PUBLICADAS:
        g = d[(d.ronda == ronda) & UNIVERSOS[u][1](d)]
        r = tasa_ponderada(g, peso=PESO)
        dif = r["tasa"] - pub
        filas.append({"estudio": estudio, "indicador": indicador, "fuente": fuente, "ronda": ronda,
                      "universo": u, "universo_desc": UNIVERSOS[u][0], "publicado": pub,
                      "obtenido": r["tasa"], "ic_inf": r["ic_inf"], "ic_sup": r["ic_sup"], "n": r["n"],
                      "diferencia_pp": dif,
                      "estado": "OK" if abs(dif) <= UMBRAL_PP else f"AVISO: > {UMBRAL_PP:g} pp",
                      "peso": PESO})
    return pd.DataFrame(filas)


def estilo(ax):
    ax.set_facecolor(SUP)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=TXT2, labelsize=10, length=0)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def grafico_ronda(t: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(10, 5.6), dpi=200, facecolor=SUP)
    estilo(ax)
    for u in UNIVERSOS:
        s = t[t.universo == u].set_index("anio").reindex(sorted(t.anio.unique()))
        x = s.index.to_numpy()
        ax.fill_between(x, s.ic_inf, s.ic_sup, color=SERIE[u], alpha=0.14, linewidth=0)
        ax.plot(x, s.tasa, color=SERIE[u], linewidth=2, label=UNIVERSOS[u][0])
        ok = s.tasa.notna()
        ax.scatter(x[ok], s.tasa[ok], s=36, color=SERIE[u], edgecolor=SUP, linewidth=2, zorder=3)
        ult = s[ok].iloc[-1]
        ax.annotate(f"{coma(ult.tasa)} %", (x[ok][-1], ult.tasa), xytext=(8, 0), textcoords="offset points",
                    va="center", fontsize=10, color=TXT)
    ax.axvspan(2011, 2013, color=GRID, alpha=0.6, linewidth=0)
    ax.text(2012, 1, "2012:\nsin dato", ha="center", va="bottom", fontsize=9, color=TXT2)
    ax.text(2020, 1, "2020:\nautocumpl.", ha="center", va="bottom", fontsize=9, color=TXT2)
    ax.set_xticks(sorted(t.anio.unique()))
    ax.set_ylim(0, max(30, float(t.ic_sup.max()) + 2))
    ax.yaxis.set_major_formatter(lambda v, _: f"{v:.0f} %")
    ax.set_xlim(2001, 2025)
    ax.legend(loc="upper left", frameon=False, fontsize=10, labelcolor=TXT)
    fig.suptitle("Afiliación sindical actual en España, por ronda de la ESS", x=0.06, ha="left",
                 fontsize=14, color=TXT, fontweight="bold")
    ax.set_title("Porcentaje de afiliados, con intervalo de confianza del 95 %", loc="left", fontsize=10,
                 color=TXT2, pad=10)
    fig.text(0.06, 0.015, "Fuente: European Social Survey, rondas 1-11 (España). Peso pspwght. "
             "2012: la ESS6 no recoge la afiliación en España. 2020: modo autocumplimentado.",
             fontsize=8, color=TXT2)
    fig.tight_layout(rect=(0.02, 0.04, 1, 0.97))
    fig.savefig(GRAFICOS / "tasas_ronda.png", facecolor=SUP)
    plt.close(fig)


def grafico_grupo(t: pd.DataFrame) -> None:
    s = t[(t.universo == "U1") & (t.ronda.str.startswith("Todas"))]
    vars_ = list(VARIABLES.values())
    alturas = [max(2, (s.variable == v).sum()) for v in vars_]
    fig, axes = plt.subplots(len(vars_), 1, figsize=(10, 13), dpi=200, facecolor=SUP,
                             gridspec_kw={"height_ratios": alturas})
    xmax = float(s.ic_sup.max()) + 14
    for ax, v in zip(axes, vars_):
        g = s[s.variable == v].iloc[::-1]
        y = np.arange(len(g))
        poco = g.aviso.eq("n<100").to_numpy()
        colores = np.where(poco, "#a9c8ee", SERIE["U1"])
        estilo(ax)
        ax.grid(axis="y", visible=False)
        ax.grid(axis="x", color=GRID, linewidth=0.8)
        ax.barh(y, g.tasa, height=0.55, color=colores)
        ax.errorbar(g.tasa, y, xerr=[g.tasa - g.ic_inf, g.ic_sup - g.tasa], fmt="none", ecolor=TXT2,
                    elinewidth=1, capsize=0)
        for yi, (_, r) in zip(y, g.iterrows()):
            n_txt = f"{r.n:,}".replace(",", ".")
            ax.text(r.ic_sup + 0.6, yi, f"{coma(r.tasa)} %  (n = {n_txt})"
                    + ("  · n<100" if r.aviso == "n<100" else ""), va="center", fontsize=8.5, color=TXT)
        ax.set_yticks(y, g.categoria, fontsize=9.5, color=TXT)
        ax.set_xlim(0, xmax)
        ax.xaxis.set_major_formatter(lambda val, _: f"{val:.0f} %")
        ax.set_title(v, loc="left", fontsize=11, color=TXT, fontweight="bold")
    fig.suptitle("Afiliación sindical por grupo: asalariados ocupados de 16 a 64 años", x=0.03, y=0.99,
                 ha="left", fontsize=14, color=TXT, fontweight="bold")
    fig.text(0.03, 0.962, "ESS 2002-2023 agregada (sin 2012). Barras: % de afiliados; líneas: IC 95 %. "
             "Barras claras: menos de 100 casos.", fontsize=9.5, color=TXT2)
    fig.text(0.03, 0.006, "Fuente: European Social Survey (España). Peso pspwght. Contrato desde 2004; "
             "sector desde 2008; ocupación ISCO-88 hasta 2010 e ISCO-08 desde 2012.", fontsize=8, color=TXT2)
    fig.tight_layout(rect=(0, 0.015, 1, 0.95))
    fig.savefig(GRAFICOS / "tasas_grupo.png", facecolor=SUP)
    plt.close(fig)


def main() -> None:
    d = preparar()
    TABLAS.mkdir(parents=True, exist_ok=True)
    GRAFICOS.mkdir(parents=True, exist_ok=True)
    tr, tg, tv = por_ronda(d), por_grupo(d), validacion(d)
    for t, nombre in [(tr, "tasas_ronda"), (tg, "tasas_grupo"), (tv, "tasas_validacion")]:
        t.round({"tasa": 2, "ic_inf": 2, "ic_sup": 2, "n_ef": 1, "obtenido": 2, "diferencia_pp": 2}) \
         .to_csv(TABLAS / f"{nombre}.csv", index=False)
    grafico_ronda(tr)
    grafico_grupo(tg)
    pd.set_option("display.width", 220)
    print(tr.round(1).to_string(index=False))
    print()
    print(tv.round(2).to_string(index=False))
    avisos = tv[tv.estado != "OK"]
    if len(avisos):
        print(f"\n¡ATENCIÓN! {len(avisos)} cifra(s) se desvían más de {UMBRAL_PP:g} puntos de lo publicado.")


if __name__ == "__main__":
    main()
