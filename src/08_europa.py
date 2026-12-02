"""Comparación europea de la afiliación sindical (ESS, todos los países).

Propósito: situar a España en Europa con los ficheros integrados de la ESS:
    - tasa de afiliación por país y ronda (asalariados ocupados de 16 a 64 años, U1);
    - ranking de 2023 (ronda 11) con IC 95 %;
    - evolución de España frente a la mediana de los países presentes en cada ronda;
    - brechas por país en 2018-2023 (rondas 9-11 agregadas): mujeres − hombres,
      16-34 − 50-64 años, público − privado, temporal − indefinido y no cualificados −
      directivos/profesionales (clase de Oesch).
La ronda 10 combina el fichero cara a cara y el autocumplimentado (cada país está en uno).
Peso pspwght (dentro de cada país); la mediana europea no pondera por población, de modo
que cada país cuenta lo mismo. La composición de países cambia entre rondas.

Entradas: data/raw/ess/sav/ESS*.sav (todos los países).
Salidas (output/tablas/, cada una con su .md):
    eu_pais_ronda.csv, eu_ranking_2023.csv, eu_mediana.csv, eu_brechas.csv
  output/graficos/eu_ranking_2023.png
Paso del pipeline: 8 (Europa).
"""
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import pyreadstat  # noqa: E402

from comun import GRAFICOS, RAW, TABLAS, clase_oesch, tabla_tasas, tasa_ponderada  # noqa: E402

FICHEROS = {1: ["ESS1e06_7"], 2: ["ESS2e03_6"], 3: ["ESS3e03_7"], 4: ["ESS4e04_6"], 5: ["ESS5e03_6"],
            6: ["ESS6e02_7"], 7: ["ESS7e02_3"], 8: ["ESS8e02_3"], 9: ["ESS9e03_3"],
            10: ["ESS10e03_3", "ESS10SCe03_2"], 11: ["ESS11e04_2"]}
ANIO = {1: 2002, 2: 2004, 3: 2006, 4: 2008, 5: 2010, 6: 2012, 7: 2014, 8: 2016, 9: 2018, 10: 2020, 11: 2023}
COLS = ["cntry", "mbtru", "agea", "gndr", "pdwrk", "emplrel", "tporgwk", "wrkctra", "iscoco", "isco08", "pspwght"]
PAISES = {"AL": "Albania", "AT": "Austria", "BE": "Bélgica", "BG": "Bulgaria", "CH": "Suiza", "CY": "Chipre",
          "CZ": "Chequia", "DE": "Alemania", "DK": "Dinamarca", "EE": "Estonia", "ES": "España",
          "FI": "Finlandia", "FR": "Francia", "GB": "Reino Unido", "GR": "Grecia", "HR": "Croacia",
          "HU": "Hungría", "IE": "Irlanda", "IL": "Israel", "IS": "Islandia", "IT": "Italia", "LT": "Lituania",
          "LU": "Luxemburgo", "LV": "Letonia", "ME": "Montenegro", "MK": "Macedonia del Norte",
          "NL": "Países Bajos", "NO": "Noruega", "PL": "Polonia", "PT": "Portugal", "RO": "Rumanía",
          "RS": "Serbia", "RU": "Rusia", "SE": "Suecia", "SI": "Eslovenia", "SK": "Eslovaquia",
          "TR": "Turquía", "UA": "Ucrania", "XK": "Kosovo"}
GANTE = {"DK", "SE", "FI", "IS", "BE"}          # sistemas de Gante (sindicatos gestionan el paro)
MEDITERRANEO = {"ES", "PT", "IT", "GR", "FR", "CY"}

SUP, TXT, TXT2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e2dc"
AZUL, NARANJA = "#2a78d6", "#eb6834"


def cargar() -> pd.DataFrame:
    partes = []
    for ronda, ficheros in FICHEROS.items():
        for f in ficheros:
            ruta = RAW / "ess" / "sav" / f"{f}.sav"
            if not ruta.exists():
                sys.exit(f"Falta {ruta} (README, sección «Datos»).")
            _, meta = pyreadstat.read_sav(str(ruta), metadataonly=True)
            d, _ = pyreadstat.read_sav(str(ruta), usecols=[c for c in COLS if c in meta.column_names])
            for c in COLS:
                if c not in d:
                    d[c] = np.nan
            d["ronda"] = ronda
            partes.append(d)
    d = pd.concat(partes, ignore_index=True)
    d = d[d.mbtru.notna()]
    d["afiliado"] = (d.mbtru == 1).astype(float)
    d["anio"] = d.ronda.map(ANIO)
    d["pais"] = d.cntry.map(PAISES).fillna(d.cntry)
    d["sexo"] = d.gndr.map({1: "Hombre", 2: "Mujer"})
    d["edad3"] = pd.cut(d.agea, [15, 34, 49, 64], labels=["16-34", "35-49", "50-64"]).astype(str)
    d["sector"] = d.tporgwk.map({1: "Público", 2: "Público", 3: "Público", 4: "Privado", 5: "Privado"})
    d["contrato"] = d.wrkctra.map({1: "Indefinido", 2: "Temporal"})
    d["isco_version"] = np.where(d.isco08.notna(), "ISCO-08", "ISCO-88")
    d["isco"] = d.isco08.fillna(d.iscoco)
    _, nivel = clase_oesch(d["isco"].to_numpy(), d["isco_version"].to_numpy())
    d["clase_nivel"] = np.asarray(nivel, dtype=object)
    u = d[(d.pdwrk == 1) & (d.emplrel == 1) & d.agea.between(16, 64)].copy()
    return u


def brecha(g, var, a, b):
    ra, rb = tasa_ponderada(g[g[var] == a]), tasa_ponderada(g[g[var] == b])
    return ra["tasa"] - rb["tasa"], ra["n"], rb["n"]


def brechas(u) -> pd.DataFrame:
    s = u[u.ronda.between(9, 11)]
    filas = []
    for c, g in s.groupby("cntry"):
        if g.ronda.nunique() < 2:
            continue
        t = tasa_ponderada(g)
        fila = {"cntry": c, "pais": PAISES.get(c, c), "rondas": g.ronda.nunique(), "n": t["n"], "tasa": t["tasa"]}
        for nombre, var, a, b in [("brecha_mujeres_hombres", "sexo", "Mujer", "Hombre"),
                                  ("brecha_jovenes_mayores", "edad3", "16-34", "50-64"),
                                  ("brecha_publico_privado", "sector", "Público", "Privado"),
                                  ("brecha_temporal_indefinido", "contrato", "Temporal", "Indefinido"),
                                  ("brecha_noculificados_serviciosalto", "clase_nivel",
                                   "Trabajadores no cualificados", "Servicio alto (directivos y profesionales)")]:
            dif, na, nb = brecha(g, var, a, b)
            fila[nombre] = dif
            fila[f"{nombre}_n_min"] = min(na, nb)
        fila["grupo"] = "Gante" if c in GANTE else ("Mediterráneo" if c in MEDITERRANEO else "Resto")
        filas.append(fila)
    return pd.DataFrame(filas).sort_values("tasa", ascending=False)


def grafico_ranking(r: pd.DataFrame) -> None:
    r = r.sort_values("tasa")
    fig, ax = plt.subplots(figsize=(10, 9), dpi=200, facecolor=SUP)
    ax.set_facecolor(SUP)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=TXT2, labelsize=9.5, length=0)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    y = np.arange(len(r))
    col = [NARANJA if c == "ES" else AZUL for c in r.cntry]
    ax.hlines(y, r.ic_inf, r.ic_sup, color=col, alpha=0.4, linewidth=2)
    ax.scatter(r.tasa, y, s=40, color=col, edgecolor=SUP, linewidth=1.5, zorder=3)
    for yi, (_, f) in zip(y, r.iterrows()):
        ax.text(f.ic_sup + 1, yi, f"{f.tasa:.1f} %".replace(".", ","), va="center", fontsize=8, color=TXT,
                fontweight="bold" if f.cntry == "ES" else "normal")
    ax.set_yticks(y, r.pais, fontsize=9.5, color=TXT)
    for lab in ax.get_yticklabels():
        if lab.get_text() == "España":
            lab.set_fontweight("bold")
            lab.set_color(NARANJA)
    ax.xaxis.set_major_formatter(lambda v, _: f"{v:.0f} %")
    ax.set_xlim(0, min(100, r.ic_sup.max() + 10))
    fig.suptitle("Afiliación sindical de los asalariados en Europa, 2023", x=0.03, y=0.995, ha="left",
                 fontsize=14, color=TXT, fontweight="bold")
    fig.text(0.03, 0.952, "Asalariados ocupados de 16 a 64 años, % de afiliados con IC 95 %. España en naranja.",
             fontsize=9.5, color=TXT2)
    fig.text(0.03, 0.008, "Fuente: European Social Survey, ronda 11 (2023-2024). Peso pspwght. "
             "Pregunta: «sindicato u organización similar».", fontsize=8, color=TXT2)
    fig.tight_layout(rect=(0, 0.02, 1, 0.93))
    fig.savefig(GRAFICOS / "eu_ranking_2023.png", facecolor=SUP)
    plt.close(fig)


def main() -> None:
    u = cargar()
    pr = tabla_tasas(u, ["cntry", "ronda"])
    pr["pais"] = pr.cntry.map(PAISES).fillna(pr.cntry)
    pr["anio"] = pr.ronda.map(ANIO)
    pr["peso"] = "pspwght"
    r11 = pr[pr.ronda == 11].sort_values("tasa", ascending=False).reset_index(drop=True)
    r11["puesto"] = np.arange(1, len(r11) + 1)
    med = pr.groupby("ronda").agg(anio=("anio", "first"), mediana=("tasa", "median"), p25=("tasa", lambda s: s.quantile(.25)),
                                  p75=("tasa", lambda s: s.quantile(.75)), n_paises=("tasa", "size")).reset_index()
    esp = pr[pr.cntry == "ES"].set_index("ronda").tasa
    med["espana"] = med.ronda.map(esp)
    med["puesto_espana"] = [int((pr[(pr.ronda == r)].tasa > e).sum() + 1) if pd.notna(e) else np.nan
                            for r, e in zip(med.ronda, med.espana)]
    br = brechas(u)
    for t, nombre in [(pr, "eu_pais_ronda"), (r11, "eu_ranking_2023"), (med, "eu_mediana"), (br, "eu_brechas")]:
        t.round(3).to_csv(TABLAS / f"{nombre}.csv", index=False)
    grafico_ranking(r11)
    pd.set_option("display.width", 220)
    print(r11[["puesto", "pais", "n", "tasa", "ic_inf", "ic_sup"]].round(1).to_string(index=False))
    print(med.round(1).to_string(index=False))
    print(br[["pais", "tasa", "brecha_mujeres_hombres", "brecha_jovenes_mayores", "brecha_publico_privado",
              "brecha_temporal_indefinido", "brecha_noculificados_serviciosalto"]].round(1).to_string(index=False))


if __name__ == "__main__":
    main()
