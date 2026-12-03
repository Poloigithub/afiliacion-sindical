"""Cruce con el repositorio de huelgas: afiliación sindical, mujeres y huelga.

Propósito: contrastar cinco hipótesis sobre la relación entre la afiliación sindical, el
peso de las mujeres y la actividad huelguística en España, con los datos de este proyecto
(ESS y CIS) y las series del repositorio huelgas-2026 (Ministerio de Trabajo: estadística de
huelgas; Seguridad Social: afiliados en huelga y afiliados por cuenta ajena).

Hipótesis (formuladas antes de calcular nada):
    H1 Tiempo: los años con más afiliación sindical son los de más huelga.
    H2 Mujeres: las mujeres pesan más entre quienes hacen huelga que entre los afiliados
       sindicales y que entre los asalariados.
    H3 Sector: esa sobrerrepresentación se explica por los sectores donde trabajan las
       mujeres (servicios), no por el sexo en sí.
    H4 Actividad: las actividades con más afiliación sindical hacen más huelga, y las más
       feminizadas también; se comprueba si lo segundo se sostiene a igual afiliación.
    H5 Territorio: las comunidades autónomas con más afiliación hacen más huelga.

Fuentes y medidas:
    Afiliación sindical  ESS, asalariados ocupados de 16 a 64 años, peso pspwght.
                         Por ronda (H1), por sexo (H2), por gran sector y actividad CNAE-2009
                         a 2 dígitos (nacer2, rondas 7-11, 2014-2023; H3 y H4) y por región
                         NUTS-2 (rondas 7-11; H5). CIS 3462 y 3506 (serie A2, PESOFIN) para el
                         % de mujeres entre los afiliados en 2024-2025.
    Huelga               Conflictos (MITES): participantes y jornadas en huelgas ordinarias,
                         1982-2025 (H1). Seguridad Social (HUE-SS): afiliados en huelga por
                         sexo y ámbito (empresa, sector, general), por sexo y gran sector, y
                         tasas por 1.000 afiliados por actividad y comunidad, 2018-2026.
    Asalariados          Seguridad Social, afiliados por cuenta ajena por sexo (H2).

Las correlaciones son de Spearman con p-valor por permutación (9.999 permutaciones). Con
10-17 observaciones solo detectan relaciones fuertes: un resultado no significativo no
prueba que no haya relación.

Entradas: data/interim/ess_es.parquet, data/raw/ess/sav/ (nacer2), output/tablas/tasas_ronda.csv,
output/tablas/cis_serie_perfil.csv y analisis/series/ del repositorio de huelgas (por defecto
../evolucion huelgas/huelgas-2026, o la ruta que se pase como argumento).
Salidas: output/tablas/hu_*.csv (+ .md) y output/graficos/hu_*.png.
Uso: .venv/bin/python -I src/cruce_huelgas/cruce.py ["ruta/a/huelgas-2026"]
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pyreadstat
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun import INTERIM, RAW, TABLAS, tasa_ponderada  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
HUELGAS = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ.parent / "evolucion huelgas" / "huelgas-2026"
SERIES = HUELGAS / "analisis" / "series"
FICHEROS_NACE = {7: "ESS7e02_3", 8: "ESS8e02_3", 9: "ESS9e03_3", 10: "ESS10SCe03_2", 11: "ESS11e04_2"}

# Grupos de actividad del repositorio de huelgas (analisis/scripts/extraer_perfil.py).
GRUPOS = [
    ("Educación", [85]), ("Sanidad", [86]), ("Residencias y servicios sociales", [87, 88]),
    ("Administración pública", [84]), ("Transporte, logística y correos", list(range(49, 54))),
    ("Metal y vehículos", list(range(24, 31)) + [33]),
    ("Otra industria y energía", list(range(5, 24)) + [31, 32] + list(range(35, 40))),
    ("Construcción", [41, 42, 43]), ("Comercio", [45, 46, 47]), ("Hostelería", [55, 56]),
    ("Información, telecom. y medios", list(range(58, 64))), ("Finanzas y seguros", [64, 65, 66]),
    ("Limpieza, seguridad y serv. a empresas", list(range(77, 83))),
    ("Actividades profesionales e inmobiliarias", list(range(68, 76))),
    ("Cultura, deporte y otros servicios", list(range(90, 100))), ("Agrario", [1, 2, 3]),
]
GRUPO_DE = {d: g for g, ds in GRUPOS for d in ds}
NUTS_CCAA = {"ES11": "Galicia", "ES12": "Asturias", "ES13": "Cantabria", "ES21": "País Vasco",
             "ES22": "Navarra", "ES23": "La Rioja", "ES24": "Aragón", "ES30": "Madrid",
             "ES41": "Castilla y León", "ES42": "Castilla-La Mancha", "ES43": "Extremadura",
             "ES51": "Cataluña", "ES52": "C. Valenciana", "ES53": "Baleares", "ES61": "Andalucía",
             "ES62": "Murcia", "ES70": "Canarias"}  # Ceuta y Melilla: muestra insignificante


def serie(nombre: str) -> pd.DataFrame:
    rutas = list(SERIES.glob(f"{nombre}*.csv"))
    if len(rutas) != 1:
        sys.exit(f"No encuentro una única serie {nombre}* en {SERIES}")
    return pd.read_csv(rutas[0])


def spearman(x, y) -> dict:
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = ~(np.isnan(x) | np.isnan(y))
    x, y = x[ok], y[ok]
    rho = stats.spearmanr(x, y).statistic
    perm = stats.permutation_test((x,), lambda a: stats.spearmanr(a, y).statistic,
                                  permutation_type="pairings", n_resamples=9999, random_state=1)
    return {"n": int(ok.sum()), "rho": round(float(rho), 2), "p": round(float(perm.pvalue), 3)}


def parcial(x, y, z) -> dict:
    """Spearman parcial de x e y controlando z: correlación de los residuos de los rangos."""
    rx, ry, rz = (pd.Series(v).rank().to_numpy() for v in (x, y, z))
    res = lambda a: a - np.polyval(np.polyfit(rz, a, 1), rz)
    r = spearman(res(rx), res(ry))
    return r


def guardar(df: pd.DataFrame, nombre: str):
    df.to_csv(TABLAS / f"{nombre}.csv", index=False)
    print(f"\n== {nombre}\n{df.to_string(index=False)}")


# ---------------------------------------------------------------------------
def ess_con_nace() -> pd.DataFrame:
    """ESS armonizada (asalariados ocupados 16-64) con nacer2 de las rondas 7-11."""
    e = pd.read_parquet(INTERIM / "ess_es.parquet")
    e = e[(e["asalariado_ocupado"] == 1) & (e["edad_16_64"] == 1)].copy()
    partes = []
    for r, f in FICHEROS_NACE.items():
        d, _ = pyreadstat.read_sav(str(RAW / "ess" / "sav" / f"{f}.sav"),
                                   usecols=["cntry", "idno", "nacer2"], apply_value_formats=False)
        d = d[d["cntry"] == "ES"].drop(columns="cntry")
        d["ronda"] = r
        partes.append(d)
    n = pd.concat(partes)
    e = e.merge(n, on=["ronda", "idno"], how="left")
    e["nace"] = e["nacer2"].where(e["nacer2"].between(1, 99))
    e["grupo"] = e["nace"].map(GRUPO_DE)
    e["gran_sector"] = np.select([e["nace"].between(5, 39), e["nace"].between(41, 43), e["nace"] >= 45],
                                 ["Industria", "Construcción", "Servicios"], None)
    e.loc[e["nace"].isna(), "gran_sector"] = None
    e["mujer"] = (e["sexo"].astype(str) == "Mujer").astype(float).where(e["sexo"].notna())
    e["publico"] = (e["sector"].astype(str) == "Público").astype(float).where(e["sector"].notna())
    return e


def h1_tiempo() -> pd.DataFrame:
    tr = pd.read_csv(TABLAS / "tasas_ronda.csv")
    tr = tr[(tr["universo"] == "U1") & tr["tasa"].notna()][["ronda", "anio", "modo", "n", "tasa", "ic_inf", "ic_sup"]]
    s = serie("01_serie_larga")
    s["part_ordinarias"] = s["participantes"] - s["participantes_generales"]
    s["jorn_ordinarias"] = s["jornadas"] - s["jornadas_generales"]
    t = serie("24_tasas_huelga")
    t = t[t["grupo"] == "Solo huelgas ordinarias"][["anio", "participantes_por_100", "jornadas_por_1000"]]
    d = tr.merge(s[["anio", "huelgas", "part_ordinarias", "jorn_ordinarias"]], on="anio", how="left") \
          .merge(t, on="anio", how="left")
    d = d.rename(columns={"tasa": "afiliacion_ess", "participantes_por_100": "ss_part_por_100_ordinarias",
                          "jornadas_por_1000": "ss_jorn_por_1000_ordinarias"})
    guardar(d, "hu_h1_tiempo")
    filas = []
    for y in ["huelgas", "part_ordinarias", "jorn_ordinarias"]:
        for etiqueta, sub in [("todas las rondas", d), ("sin 2020 (autocumplimentado)", d[d["anio"] != 2020])]:
            filas.append({"hipotesis": "H1", "x": "afiliación ESS", "y": y, "muestra": etiqueta,
                          **spearman(sub["afiliacion_ess"], sub[y])})
    return pd.DataFrame(filas)


def h2_mujeres(e: pd.DataFrame) -> pd.DataFrame:
    c = serie("20_ss_cruces_sexo")
    p = c[(c["variable"] == "participantes")]
    amb = p[p["grupo"].str.startswith("ÁMBITO")].copy()
    amb["tipo"] = np.where(amb["categoria"] == "General", "general", "ordinaria")
    h = amb.groupby(["anio", "tipo"])[["hombres", "mujeres"]].sum().reset_index()
    h["pct_mujeres"] = 100 * h["mujeres"] / (h["hombres"] + h["mujeres"])
    h = h.pivot(index="anio", columns="tipo", values=["pct_mujeres", "mujeres", "hombres"])
    out = pd.DataFrame({"anio": h.index,
                        "pct_mujeres_huelga_ordinaria": h[("pct_mujeres", "ordinaria")].round(1).values,
                        "pct_mujeres_huelga_general": h[("pct_mujeres", "general")].round(1).values})
    a = serie("23_afiliacion_medias_anuales")
    a = a[(a["cruce"] == "sexo_edad") & (a["n3"] == "TOTAL")].pivot(index="anio", columns="n1", values="afiliados")
    out["pct_mujeres_asalariados_ss"] = out["anio"].map((100 * a["Mujeres"] / a["TOTAL"]).round(1))
    # tasa de participación en huelga ordinaria por 100 afiliados, por sexo
    out["part_ordinaria_por_100_mujeres"] = (100 * h[("mujeres", "ordinaria")].values /
                                             out["anio"].map(a["Mujeres"]).values).round(2)
    out["part_ordinaria_por_100_hombres"] = (100 * h[("hombres", "ordinaria")].values /
                                             out["anio"].map(a["Varones"]).values).round(2)
    # mujeres entre los afiliados sindicales y tasa por sexo
    filas = {}
    for r, anio in [(9, 2018), (10, 2020), (11, 2023)]:
        g = e[e["ronda"] == r]
        af = g[g["afiliado"] == 1]
        filas[anio] = {"pct_mujeres_afiliados_sind": round(100 * np.average(af["mujer"], weights=af["pspwght"]), 1),
                       "fuente_afiliados_sind": f"ESS R{r} (n afiliados = {len(af)})",
                       "afiliacion_mujeres": round(tasa_ponderada(g[g["mujer"] == 1])["tasa"], 1),
                       "afiliacion_hombres": round(tasa_ponderada(g[g["mujer"] == 0])["tasa"], 1)}
    cp = pd.read_csv(TABLAS / "cis_serie_perfil.csv")
    cp["estudio"] = cp["estudio"].astype(str)
    cg = pd.read_csv(TABLAS / "cis_serie_grupos.csv")
    cg["estudio"] = cg["estudio"].astype(str)
    for est, anio in [("3462", 2024), ("3506", 2025)]:
        r = cp[(cp["estudio"] == est) & (cp["variable"] == "Sexo") & (cp["categoria"] == "Mujer")].iloc[0]
        t = cg[(cg["estudio"] == est) & (cg["variable"] == "Sexo") & (cg["medida"] == "Actual")].set_index("categoria")
        filas[anio] = {"pct_mujeres_afiliados_sind": r["pct_afiliados"],
                       "fuente_afiliados_sind": f"CIS {est} (n afiliados = {int(r['n_afiliados'])})",
                       "afiliacion_mujeres": round(t.loc["Mujer", "tasa"], 1),
                       "afiliacion_hombres": round(t.loc["Hombre", "tasa"], 1)}
    out = out.merge(pd.DataFrame.from_dict(filas, orient="index").rename_axis("anio").reset_index(),
                    on="anio", how="left")
    out["indice_huelga_vs_empleo"] = (out["pct_mujeres_huelga_ordinaria"] / out["pct_mujeres_asalariados_ss"]).round(2)
    guardar(out, "hu_h2_mujeres")
    return out


def h3_sector(e: pd.DataFrame) -> pd.DataFrame:
    c = serie("20_ss_cruces_sexo")
    p = c[(c["variable"] == "participantes") & c["grupo"].str.startswith("SECTORES")
          & (c["categoria"] != "Agrario")]
    # Sin huelgas generales grandes: años en que la general es menos del 10 % de los participantes
    amb = c[(c["variable"] == "participantes") & c["grupo"].str.startswith("ÁMBITO")]
    peso_gen = amb[amb["categoria"] == "General"].set_index("anio")["total"] / amb.groupby("anio")["total"].sum()
    anios = sorted(peso_gen[peso_gen < 0.10].index)
    p = p[p["anio"].isin(anios)].groupby("categoria")[["total", "mujeres"]].sum()
    p["pct_mujeres_huelga"] = 100 * p["mujeres"] / p["total"]
    p["peso_en_la_huelga"] = 100 * p["total"] / p["total"].sum()
    # ESS 2018-2023 (rondas 9-11): mujeres entre los asalariados y afiliación por sexo en cada sector
    g = e[e["ronda"].isin([9, 10, 11]) & e["gran_sector"].notna()]
    filas = []
    for s, gs in g.groupby("gran_sector"):
        filas.append({"categoria": s, "n_ess": len(gs),
                      "pct_mujeres_asalariados": 100 * np.average(gs["mujer"], weights=gs["pspwght"]),
                      "afiliacion_mujeres": tasa_ponderada(gs[gs["mujer"] == 1])["tasa"],
                      "afiliacion_hombres": tasa_ponderada(gs[gs["mujer"] == 0])["tasa"],
                      "n_mujeres": int((gs["mujer"] == 1).sum())})
    ess = pd.DataFrame(filas).set_index("categoria")
    d = p.join(ess).reset_index().rename(columns={"categoria": "gran_sector"})
    d["pct_mujeres_afiliados_sind"] = 100 * d["pct_mujeres_asalariados"] * d["afiliacion_mujeres"] / (
        d["pct_mujeres_asalariados"] * d["afiliacion_mujeres"] + (100 - d["pct_mujeres_asalariados"]) * d["afiliacion_hombres"])
    total = {"gran_sector": "Total (observado)", "total": d["total"].sum(), "mujeres": d["mujeres"].sum()}
    total["pct_mujeres_huelga"] = 100 * total["mujeres"] / total["total"]
    # contrafactual: si en cada sector las mujeres hicieran huelga en la misma proporción que su peso en el empleo
    esperado = (d["peso_en_la_huelga"] * d["pct_mujeres_asalariados"]).sum() / 100
    d = pd.concat([d, pd.DataFrame([total, {"gran_sector": "Esperado solo por el sector",
                                            "pct_mujeres_huelga": esperado}])], ignore_index=True)
    d["anios_huelga"] = ", ".join(map(str, anios))
    guardar(d.round(1), "hu_h3_sector")
    # Año a año (incluye las huelgas generales, que el cruce por sector no separa)
    q = c[(c["variable"] == "participantes") & c["grupo"].str.startswith("SECTORES") & (c["categoria"] != "Agrario")]
    w = ess.set_index(ess.index)["pct_mujeres_asalariados"]
    filas = []
    for anio, g in q.groupby("anio"):
        g = g.set_index("categoria")
        obs = 100 * g["mujeres"].sum() / g["total"].sum()
        esp = (g["total"] * w.reindex(g.index)).sum() / g["total"].sum()
        filas.append({"anio": anio, "pct_mujeres_huelga": round(obs, 1), "esperado_por_sector": round(esp, 1),
                      "diferencia": round(obs - esp, 1), "pct_servicios_en_huelga": round(100 * g.loc["Servicios", "total"] / g["total"].sum(), 1),
                      "pct_huelga_general": round(100 * peso_gen.get(anio, np.nan), 1)})
    anual = pd.DataFrame(filas)
    # Más fino: 16 grupos de actividad (participantes por división CNAE, Seguridad Social) con el
    # % de mujeres de cada grupo entre los asalariados de la ESS (rondas 7-11, 2014-2023).
    g7 = e[e["ronda"].between(7, 11) & e["grupo"].notna()]
    w_act = g7.groupby("grupo").apply(lambda x: 100 * np.average(x["mujer"], weights=x["pspwght"]))
    pa = serie("15_ss_participantes_division").groupby(["anio", "grupo"])["participantes"].sum().reset_index()
    pa["w"] = pa["grupo"].map(w_act)
    esp_act = pa.dropna(subset=["w"]).groupby("anio").apply(lambda x: np.average(x["w"], weights=x["participantes"]))
    anual["esperado_por_actividad"] = anual["anio"].map(esp_act).round(1)
    anual["diferencia_actividad"] = (anual["pct_mujeres_huelga"] - anual["esperado_por_actividad"]).round(1)
    guardar(anual, "hu_h3_sector_anual")
    return d


def h4_actividad(e: pd.DataFrame) -> pd.DataFrame:
    t = serie("24_tasas_huelga")
    t = t[(t["dimension"] == "Actividad") & t["anio"].between(2019, 2025)]
    hu = t.groupby("grupo").agg(jorn_por_1000=("jornadas_por_1000", "mean"),
                                part_por_100=("participantes_por_100", "mean"))
    filas = []
    for gname, g in e[e["grupo"].notna()].groupby("grupo"):
        r = tasa_ponderada(g)
        filas.append({"grupo": gname, "n_ess": r["n"], "afiliacion": r["tasa"], "ic_inf": r["ic_inf"],
                      "ic_sup": r["ic_sup"], "aviso": r["aviso"],
                      "pct_mujeres": 100 * np.average(g["mujer"], weights=g["pspwght"]),
                      "pct_publico": 100 * np.average(g["publico"].dropna(), weights=g.loc[g["publico"].notna(), "pspwght"])})
    d = pd.DataFrame(filas).set_index("grupo").join(hu, how="inner").reset_index()
    d = d.sort_values("jorn_por_1000", ascending=False)
    guardar(d.round(1), "hu_h4_actividad")
    res = []
    for y in ["jorn_por_1000", "part_por_100"]:
        res.append({"hipotesis": "H4", "x": "afiliación", "y": y, "muestra": "15 actividades", **spearman(d["afiliacion"], d[y])})
        res.append({"hipotesis": "H4", "x": "% mujeres", "y": y, "muestra": "15 actividades", **spearman(d["pct_mujeres"], d[y])})
        res.append({"hipotesis": "H4", "x": "% mujeres | afiliación", "y": y, "muestra": "15 actividades (parcial)",
                    **parcial(d["pct_mujeres"], d[y], d["afiliacion"])})
        res.append({"hipotesis": "H4", "x": "afiliación | % mujeres", "y": y, "muestra": "15 actividades (parcial)",
                    **parcial(d["afiliacion"], d[y], d["pct_mujeres"])})
    res.append({"hipotesis": "H4", "x": "% mujeres", "y": "afiliación", "muestra": "15 actividades",
                **spearman(d["pct_mujeres"], d["afiliacion"])})
    # Alternativa: ¿es el sector público, y no la afiliación, lo que separa a las actividades?
    for y in ["jorn_por_1000", "part_por_100"]:
        res.append({"hipotesis": "H4", "x": "% sector público", "y": y, "muestra": "15 actividades",
                    **spearman(d["pct_publico"], d[y])})
        res.append({"hipotesis": "H4", "x": "afiliación | % público", "y": y, "muestra": "15 actividades (parcial)",
                    **parcial(d["afiliacion"], d[y], d["pct_publico"])})
    return pd.DataFrame(res)


def h5_territorio(e: pd.DataFrame) -> pd.DataFrame:
    t = serie("24_tasas_huelga")
    t = t[(t["dimension"] == "Comunidad autónoma") & t["anio"].between(2019, 2025)]
    hu = t.groupby("grupo").agg(jorn_por_1000=("jornadas_por_1000", "mean"),
                                part_por_100=("participantes_por_100", "mean"))
    filas = []
    g7 = e[e["ronda"].between(7, 11)]
    for nuts, ccaa in NUTS_CCAA.items():
        g = g7[g7["nuts2"] == nuts]
        r = tasa_ponderada(g)
        filas.append({"ccaa": ccaa, "n_ess": r["n"], "afiliacion": r["tasa"], "ic_inf": r["ic_inf"],
                      "ic_sup": r["ic_sup"], "aviso": r["aviso"]})
    d = pd.DataFrame(filas).set_index("ccaa").join(hu, how="inner").reset_index()
    d = d.sort_values("jorn_por_1000", ascending=False)
    guardar(d.round(1), "hu_h5_territorio")
    res = []
    for y in ["jorn_por_1000", "part_por_100"]:
        res.append({"hipotesis": "H5", "x": "afiliación", "y": y, "muestra": "17 comunidades", **spearman(d["afiliacion"], d[y])})
        big = d[d["aviso"] != "n<100"]
        res.append({"hipotesis": "H5", "x": "afiliación", "y": y, "muestra": f"{len(big)} comunidades con n >= 100",
                    **spearman(big["afiliacion"], big[y])})
    return pd.DataFrame(res)


def main():
    if not SERIES.exists():
        sys.exit(f"No encuentro {SERIES}. Pasa la ruta del repositorio de huelgas como argumento.")
    e = ess_con_nace()
    print(f"ESS con CNAE (rondas 7-11): {e.loc[e['ronda'] >= 7, 'nace'].notna().mean():.1%} con actividad")
    pruebas = [h1_tiempo()]
    h2_mujeres(e)
    h3_sector(e)
    pruebas += [h4_actividad(e), h5_territorio(e)]
    guardar(pd.concat(pruebas, ignore_index=True), "hu_pruebas")


if __name__ == "__main__":
    main()
