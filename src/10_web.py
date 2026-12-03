"""Genera los datos de la web (web/datos.js) a partir de las tablas de output/tablas/.

Propósito: reunir en un único objeto JavaScript (window.DATOS) las cifras que dibujan los
gráficos de la web, sin recalcular nada: todo sale de los CSV que producen los pasos 4 a 9.
Así la web es estática (se abre con doble clic o en GitHub Pages) y cada cifra se puede
rastrear hasta su tabla.

Formatos:
    barra  {l: etiqueta, v: valor, lo: IC inferior, hi: IC superior, n: casos, w: n<100}
    serie  {nombre, puntos: [{x, y, lo, hi, n}]}

Entradas: output/tablas/*.csv (pasos 4-9).
Salidas: web/datos.js, y la marca de versión (?v=hash) de los scripts en web/index.html
Paso del pipeline: 10 (web).
"""
import json
import math
import sys

import pandas as pd

from comun import RAIZ, TABLAS

WEB = RAIZ / "web"


def leer(nombre: str) -> pd.DataFrame:
    ruta = TABLAS / f"{nombre}.csv"
    if not ruta.exists():
        sys.exit(f"Falta {ruta}: ejecuta antes el pipeline (run_pipeline.sh)")
    return pd.read_csv(ruta)


def num(x, dec=1):
    return None if x is None or (isinstance(x, float) and math.isnan(x)) else round(float(x), dec)


def barra(f, etiqueta=None, valor="tasa"):
    return {"l": etiqueta if etiqueta is not None else str(f["categoria"]), "v": num(f[valor]),
            "lo": num(f.get("ic_inf")), "hi": num(f.get("ic_sup")),
            "n": int(f["n"]) if pd.notna(f.get("n")) else None, "w": str(f.get("aviso")) == "n<100"}


def serie(nombre, df, x="anio", y="tasa", lo="ic_inf", hi="ic_sup"):
    pts = [{"x": int(r[x]), "y": num(r[y]), "lo": num(r[lo]) if lo in r else None,
            "hi": num(r[hi]) if hi in r else None, "n": int(r["n"]) if "n" in r and pd.notna(r["n"]) else None}
           for _, r in df.sort_values(x).iterrows() if pd.notna(r[y])]
    return {"nombre": nombre, "puntos": pts}


def main() -> None:
    D = {}
    # 1. Evolución en España
    tr = leer("tasas_ronda")
    D["evolucion"] = [serie("Asalariados ocupados 16-64", tr[tr.universo == "U1"]),
                      serie("Asalariados actuales o pasados 16+", tr[tr.universo == "U2"])]
    # 2. Desafiliación (U1)
    dz = leer("es_desafiliacion")
    dz = dz[dz.universo.str.startswith("Asalariados")]
    D["desafiliacion"] = [serie("Afiliados ahora", dz[dz.situacion == "Actual"], y="pct"),
                          serie("Lo estuvieron antes", dz[dz.situacion == "Antes"], y="pct")]
    # 3. Grupos (U1 agregado)
    tg = leer("tasas_grupo")
    PER = ["2020-2023", "2014-2018", "2002-2010"]   # por defecto, el más reciente
    tg = tg[(tg.universo == "U1") & (tg.ronda == "Periodo")]
    D["periodos"] = PER
    D["grupos"] = {v: {per: [barra(f) for _, f in g[g.anio == per].iterrows()] for per in PER}
                   for v, g in tg.groupby("variable", sort=False)}
    # 4. Tamaño
    tm = leer("es_tamano")
    D["tamano"] = {per: [barra(f, etiqueta=f["tamano"] + " empleados") for _, f in tm[tm.periodo == per].iterrows()]
                   for per in PER}
    # 5. Género y edad
    ge = leer("es_genero_edad")
    def cruce(analisis, fila_col, serie_col="sexo", periodo="2002-2023"):
        s = ge[(ge.analisis == analisis) & (ge.periodo == periodo)]
        cats = list(dict.fromkeys(s[fila_col].astype(str)))
        out = {"categorias": cats, "series": []}
        for nombre, g in s.groupby(serie_col, sort=False):
            g = g.set_index(g[fila_col].astype(str))
            out["series"].append({"nombre": str(nombre), "valores": [barra(g.loc[c], etiqueta=c) if c in g.index
                                                                      else {"l": c, "v": None} for c in cats]})
        return out
    porper = lambda *a, **k: {per: cruce(*a, periodo=per, **k) for per in PER}  # noqa: E731
    D["sexo_edad"] = porper("Sexo × edad (3 grupos)", "edad3")
    D["sexo_sector"] = porper("Sexo × sector", "sector")
    D["sexo_contrato"] = porper("Sexo × contrato", "contrato")
    D["edad_contrato"] = porper("Edad × contrato", "contrato", "edad3")
    sr = ge[ge.analisis == "Sexo × ronda"].merge(tr[tr.universo == "U1"][["ronda", "anio"]], on="ronda")
    D["sexo_ronda"] = [serie(s, g) for s, g in sr.groupby("sexo")]
    mj = ge[ge.analisis == "Mujeres entre afiliados y asalariados"].merge(tr[tr.universo == "U1"][["ronda", "anio"]], on="ronda")
    D["mujeres"] = [serie("% de mujeres entre los afiliados", mj, y="pct_mujeres_afiliados", lo="_", hi="_"),
                    serie("% de mujeres entre los asalariados", mj, y="pct_mujeres_asalariados", lo="_", hi="_")]
    ba = leer("es_brechas_ajustadas")
    D["brechas_ajustadas"] = [{"variable": r.variable, "l": r.categoria, "bruta": num(r.tasa_bruta),
                               "ajustada": num(r.tasa_ajustada), "n": int(r.n)} for r in ba.itertuples()]
    # 6. Envejecimiento y generaciones
    ev = leer("es_envejecimiento")
    D["edad_media"] = [serie("Afiliados", ev, y="edad_media_afiliados", lo="_", hi="_"),
                       serie("Todos los asalariados", ev, y="edad_media_asalariados", lo="_", hi="_")]
    D["envejecimiento"] = [{"anio": int(r.anio), "edad_af": num(r.edad_media_afiliados),
                            "pct50": num(r.pct_50_mas_afiliados), "pct_muj": num(r.pct_mujeres_afiliados),
                            "pct_pub": num(r.pct_publico_afiliados), "pct_univ": num(r.pct_universitarios_afiliados)}
                           for r in ev.itertuples()]
    co = leer("es_cohortes")
    D["cohortes"] = [serie(c, g[g.n >= 50], x="edad_media") for c, g in co.groupby("cohorte", sort=False)]
    # 7. Clase y renta
    cr = leer("es_clase_renta")
    perdec = {"2002-2010": "2008-2010"}   # los deciles de ingresos empiezan en 2008
    for clave, var in [("clase_nivel", "Clase: nivel de cualificación"), ("clase_logica", "Clase: lógica de trabajo"),
                       ("deciles", "Decil de ingresos del hogar"), ("percepcion", "Percepción de los ingresos")]:
        g = cr[cr.variable == var]
        D[clave] = {per: [barra(f, etiqueta=(f"Decil {int(float(f.categoria))}" if clave == "deciles" else None))
                          for _, f in g[g.periodo == (perdec.get(per, per) if clave == "deciles" else per)].iterrows()]
                    for per in PER}
    cs_all = cr[cr.variable == "Clase: nivel × sexo"]
    D["sexo_clase"] = {}
    for per in PER:
        cs = cs_all[cs_all.periodo == per]
        cats = list(dict.fromkeys(cs.categoria))
        D["sexo_clase"][per] = {"categorias": cats, "series": [
            {"nombre": s, "valores": [barra(g.set_index("categoria").loc[c], etiqueta=c) for c in cats]}
            for s, g in cs.groupby("sexo")]}
    # 8. Modelo
    md = leer("es_modelo")
    md = md[md.variable.notna() & (md.variable != "ronda")]
    nombres = {"sexo": "Sexo", "grupo_edad": "Edad", "estudios4": "Estudios", "contrato": "Contrato",
               "jornada": "Jornada", "sector": "Sector", "tamano": "Tamaño"}
    D["modelo"] = {"n": int(md.n.iloc[0]), "r2": num(md.pseudo_r2_mcfadden.iloc[0], 3), "terminos": [
        {"l": f"{nombres[r.variable]}: {r.categoria} (ref. {r.referencia})", "v": num(r.odds_ratio, 2),
         "lo": num(r.or_ic_inf, 2), "hi": num(r.or_ic_sup, 2), "p": num(r.p_valor, 3)} for r in md.itertuples()]}
    # 9. Actitudes y voto
    ac = leer("es_actitudes")
    D["actitudes"] = [{"periodo": r.periodo, "situacion": r.situacion, "n": int(r.n),
                       "izq_der": num(r.izquierda_derecha_0_10, 2), "igualitarismo": num(r.igualitarismo_1_5, 2),
                       "democracia": num(r.satisfaccion_democracia_0_10, 2), "religiosidad": num(r.religiosidad_0_10, 2),
                       "dificil": num(r.pct_ingresos_dificiles)} for r in ac.itertuples()]
    vo = leer("es_voto")
    sit_nombre = {"Actual": "Afiliados", "Antes": "Antiguos afiliados", "Nunca": "Nunca afiliados"}
    vb = vo[(vo.analisis == "Bloque votado (votantes)") & (vo.ronda == 11)]
    cats = list(dict.fromkeys(vb.categoria))
    D["voto_ess_2023"] = {"categorias": cats, "series": [
        {"nombre": s, "valores": [barra(g.set_index("categoria").loc[c], etiqueta=c) for c in cats]}
        for s, g in vb.groupby("situacion") if s in ("Afiliados", "Nunca afiliados")]}
    vp = vo[vo.analisis == "Votó en las últimas generales"]
    D["participacion_ess"] = [serie(s, g) for s, g in vp.groupby("situacion")]
    cp = leer("cis_politica")
    e = cp[cp.ambito == "España"]
    vc = e[e.bloque == "Voto 2023 (votantes)"]
    cats = ["PSOE", "Sumar", "Nacionalistas y regionalistas", "PP", "Vox", "Otros, blanco y nulo"]
    D["voto_cis_2023"] = {"categorias": cats, "series": [
        {"nombre": s, "valores": [barra(g.set_index("categoria").loc[c], etiqueta=c, valor="valor") for c in cats]}
        for s, g in vc.groupby("grupo") if s in ("Afiliados", "Nunca afiliados")]}
    def bloque_cis(b, amb="España", orden=False):
        g = cp[(cp.bloque == b) & (cp.ambito == amb)]
        if orden:
            g = g.sort_values("valor", ascending=False)
        return [barra(f, etiqueta=(f["categoria"] if f["categoria"] not in ("Sí", "Media") else f["grupo"]),
                      valor="valor") for _, f in g.iterrows()]
    D["cis_activos"] = bloque_cis("Participación activa")
    D["cis_motivos"] = bloque_cis("Motivo para pertenecer (afiliados)", orden=True)
    D["cis_abandono"] = bloque_cis("Motivo para dejarlo (antiguos afiliados)", orden=True)
    D["cis_clase_subjetiva"] = bloque_cis("Tasa de afiliación por clase subjetiva")
    D["cis_ideologia"] = bloque_cis("Ideología media (1-10)")
    D["cis_voto_participo"] = bloque_cis("Votó en 2023")
    # 10. Europa
    rk = leer("eu_ranking_2023")
    D["eu_ranking"] = [dict(barra(f, etiqueta=f["pais"]), c=f["cntry"]) for _, f in rk.iterrows()]
    me = leer("eu_mediana")
    D["eu_evolucion"] = [{"nombre": "Mediana de los países europeos",
                          "puntos": [{"x": int(r.anio), "y": num(r.mediana), "lo": num(r.p25), "hi": num(r.p75),
                                      "n": int(r.n_paises)} for r in me.itertuples()]},
                         {"nombre": "España", "puntos": [{"x": int(r.anio), "y": num(r.espana), "puesto": int(r.puesto_espana),
                                                           "paises": int(r.n_paises)} for r in me.itertuples() if pd.notna(r.espana)]}]
    br = leer("eu_brechas")
    D["eu_brechas"] = {k: [{"l": r.pais, "c": r.cntry, "v": num(getattr(r, k)), "nmin": int(getattr(r, f"{k}_n_min")),
                            "g": r.grupo} for r in br.itertuples()]
                       for k in ["brecha_mujeres_hombres", "brecha_jovenes_mayores", "brecha_publico_privado",
                                 "brecha_temporal_indefinido", "brecha_noculificados_serviciosalto"]}
    # 11. Comunitat Valenciana
    cv = leer("cv_tasas")
    tot = cv[cv.variable == "Total"]
    filas = [("ESS", "2006-2023 agregado"), ("ESS", "2006-2010 (R3-R5)"), ("ESS", "2014-2018 (R7-R9)"),
             ("ESS", "2020-2023 (R10-R11)"), ("CIS 3490", "Diciembre de 2024")]
    D["cv_comparacion"] = {"categorias": [f"{f} · {p}" for f, p in filas], "series": [
        {"nombre": amb, "valores": [barra(tot[(tot.fuente == f) & (tot.periodo == p) & (tot.ambito == amb)].iloc[0],
                                          etiqueta=f"{f} · {p}") for f, p in filas]}
        for amb in ["España", "Comunitat Valenciana"]]}
    gcv = cv[(cv.ambito == "Comunitat Valenciana") & (cv.fuente == "ESS") & (cv.variable != "Total")
             & (cv.variable != "Edad (5 grupos)")]
    D["cv_grupos"] = [barra(f, etiqueta=f"{f['variable']}: {f['categoria']}") for _, f in gcv.iterrows()]
    D["cv_rondas"] = [barra(f, etiqueta=f["periodo"]) for _, f in
                      cv[(cv.ambito == "Comunitat Valenciana") & cv.periodo.str.contains(r"\(R\d+\)", regex=True)].iterrows()]
    # Perfil del afiliado (composición por periodo frente a todos los asalariados)
    pf = leer("es_perfil")
    pp = pf[pf.nivel == "periodo"]
    periodos = ["2002-2010", "2014-2018", "2020-2023"]
    orden = {"Edad": ["16-34", "35-49", "50-64"], "Estudios": ["Primarios", "Secundarios", "FP", "Universitarios"],
             "Contrato": ["Indefinido", "Temporal", "Sin contrato"], "Jornada": ["Completa", "Parcial"],
             "Sector": ["Público", "Privado"], "Sexo": ["Hombre", "Mujer"],
             "Tamaño del centro": ["<10", "10-24", "25-99", "100-499", "500+"],
             "Clase (cualificación)": ["Servicio alto (directivos y profesionales)", "Servicio bajo (técnicos)",
                                       "Trabajadores cualificados", "Trabajadores no cualificados"],
             "Clase (tipo de trabajo)": ["Producción", "Servicios", "Administrativa", "Organizativa", "Técnica",
                                         "Sociocultural"]}
    def fila_pf(g, c):
        r = g[g.categoria == c]
        if not len(r):
            return {"l": c, "v": None}
        r = r.iloc[0]
        return {"l": c, "v": num(r.pct), "lo": num(r.ic_inf), "hi": num(r.ic_sup), "n": int(r.n_validos),
                "w": r.aviso == "n<100"}
    D["perfil"] = {}
    for var, cats in orden.items():
        a = pp[(pp.grupo == "Afiliados") & (pp.variable == var)]
        s = pp[(pp.grupo == "Todos los asalariados") & (pp.variable == var) & (pp.periodo == "2020-2023")]
        D["perfil"][var] = {
            "periodos": {"categorias": cats, "series": [
                {"nombre": f"Afiliados {per}", "valores": [fila_pf(a[a.periodo == per], c) for c in cats]}
                for per in periodos if (a.periodo == per).any()]},
            "frente": {"categorias": cats, "series": [
                {"nombre": "Afiliados 2020-2023", "valores": [fila_pf(a[a.periodo == "2020-2023"], c) for c in cats]},
                {"nombre": "Todos los asalariados 2020-2023", "valores": [fila_pf(s, c) for c in cats]}]}}
    pr = pf[(pf.nivel == "ronda") & (pf.grupo == "Afiliados")]
    def serie_pf(nombre, var, cat):
        g = pr[(pr.variable == var) & (pr.categoria == cat)].sort_values("anio")
        return {"nombre": nombre, "puntos": [{"x": int(r.anio), "y": num(r.pct), "lo": num(r.ic_inf),
                                               "hi": num(r.ic_sup), "n": int(r.n_validos)} for r in g.itertuples()]}
    D["perfil_rondas"] = [serie_pf("Mujeres", "Sexo", "Mujer"), serie_pf("50 años o más", "Edad", "50-64"),
                          serie_pf("Trabajo de producción", "Clase (tipo de trabajo)", "Producción")]
    def val(grupo, per, var, cat):
        r = pp[(pp.grupo == grupo) & (pp.periodo == per) & (pp.variable == var) & (pp.categoria == cat)]
        return num(r.pct.iloc[0]) if len(r) else None
    rasgos = [("Edad media (años)", "Edad media", "Años"), ("Mujeres", "Sexo", "Mujer"), ("50 años o más", "Edad", "50-64"),
              ("Universitarios", "Estudios", "Universitarios"), ("Directivos y profesionales", "Clase (cualificación)",
              "Servicio alto (directivos y profesionales)"), ("Trabajo de producción", "Clase (tipo de trabajo)", "Producción"),
              ("Enseñanza, sanidad y servicios sociales", "Clase (tipo de trabajo)", "Sociocultural"),
              ("Centros de más de 500 personas", "Tamaño del centro", "500+"), ("Sector público*", "Sector", "Público"),
              ("Contrato indefinido", "Contrato", "Indefinido"), ("Jornada parcial", "Jornada", "Parcial")]
    D["perfil_retrato"] = [{"rasgo": n, "a1": val("Afiliados", "2002-2010", v, c), "a2": val("Afiliados", "2014-2018", v, c),
                            "a3": val("Afiliados", "2020-2023", v, c), "s3": val("Todos los asalariados", "2020-2023", v, c)}
                           for n, v, c in rasgos]

    # Serie CIS (src/cis_serie/): tasas por estudio, grupos de las series A agrupadas y perfil
    ct = pd.concat([leer("cis_serie_tasas"), leer("cis_serie_tasas_b")])
    ct["estudio"] = ct["estudio"].astype(str)
    sel = ct[(ct.ambito == "España") & (ct.universo == "Asalariados 18-64") & (ct.medida == "Actual")]
    filas_cis = [("A1", "3005", "Batería, presencial · nov. 2013"), ("A1", "3195", "Batería, presencial · nov. 2017"),
                 ("A2", "3462", "Pregunta directa, autoadm. · 2024"), ("A2", "3506", "Pregunta directa, autoadm. · 2025"),
                 ("B", "3135", "Pregunta directa, presencial · 2016"), ("B", "3490", "Batería, telefónica · dic. 2024")]
    color_serie = {"A1": 0, "A2": 1, "B": 2}
    D["cis_serie"] = []
    for s, e, txt in filas_cis:
        f = sel[sel.estudio == e].iloc[0]
        D["cis_serie"].append(dict(barra(f, etiqueta=f"{s} · {txt}"), col=color_serie[s], hueco=s == "B",
                                   extra=f"CIS {e} · peso {f['peso_usado']}"))
    cg = leer("cis_serie_grupos")
    cg = cg[(cg.medida == "Actual") & cg.estudio.str.contains("agrupada")]
    D["cis_grupos"] = {}
    for var in ["Sector", "Edad", "Sexo", "Estudios", "Ocupación", "Contrato", "Jornada"]:
        g = cg[cg.variable == var]
        cats = list(dict.fromkeys(g.categoria))
        D["cis_grupos"][var] = {"categorias": cats, "series": [
            {"nombre": nombre, "valores": [barra(r.iloc[0]) if len(r := g[(g.serie == s) & (g.categoria == c)]) else None
                                          for c in cats]}
            for s, nombre in [("A1", "A1 · 2013 y 2017"), ("A2", "A2 · 2024 y 2025")]]}
    cp = leer("cis_serie_perfil")
    cp = cp[cp.estudio.str.contains("agrupada")]
    def pct_cis(s, col, var, cat):
        r = cp[(cp.serie == s) & (cp.variable == var) & (cp.categoria == cat)]
        return num(r[col].iloc[0]) if len(r) else None
    rasgos_cis = [("Sector público", "Sector", "Público"), ("55 a 64 años", "Edad", "55-64"),
                  ("Menores de 35 años", "Edad", None), ("Mujeres", "Sexo", "Mujer"),
                  ("Estudios superiores", "Estudios", "Superiores"), ("Ocupaciones manuales", "Ocupación", "Manuales"),
                  ("Contrato temporal", "Contrato", "Temporal"), ("Jornada parcial", "Jornada", "Parcial")]
    D["cis_perfil"] = []
    for nombre, var, cat in rasgos_cis:
        fila = {"rasgo": nombre}
        for s in ["A1", "A2"]:
            for col, k in [("pct_afiliados", "af"), ("pct_asalariados", "as")]:
                if cat is None:  # menores de 35 = 18-24 + 25-34
                    vs = [pct_cis(s, col, var, c) for c in ["18-24", "25-34"]]
                    fila[f"{k}_{s}"] = num(sum(vs)) if None not in vs else None
                else:
                    fila[f"{k}_{s}"] = pct_cis(s, col, var, cat)
        D["cis_perfil"].append(fila)

    # 12. Tipología
    tc = leer("tipologia_clusters")
    tc = tc[(tc.version == "replica") & tc.elegido]
    D["tipologia"] = [{"periodo": r.periodo, "clase": r.etiqueta, "pct": num(r.pct), "ref": num(r.referencia_ma, 0)}
                      for r in tc.itertuples()]

    WEB.mkdir(exist_ok=True)
    js = "// Generado por src/10_web.py a partir de output/tablas/*.csv. No editar a mano.\n"
    js += "window.DATOS = " + json.dumps(D, ensure_ascii=False, separators=(",", ":")) + ";\n"
    (WEB / "datos.js").write_text(js, encoding="utf-8")
    # Marca de versión en los enlaces a los scripts y estilos para que el navegador no use una copia antigua
    import hashlib
    import re
    html = (WEB / "index.html").read_text(encoding="utf-8")
    for fichero in ["datos.js", "graficos.js", "app.js", "estilos.css"]:
        h = hashlib.sha1((WEB / fichero).read_bytes()).hexdigest()[:8]
        html = re.sub(rf'(["\']){re.escape(fichero)}(\?v=[0-9a-f]+)?(["\'])', rf"\g<1>{fichero}?v={h}\g<3>", html)
    (WEB / "index.html").write_text(html, encoding="utf-8")
    print(f"Guardado: {WEB / 'datos.js'} ({len(js) / 1024:.0f} KB, {len(D)} bloques)")


if __name__ == "__main__":
    main()
