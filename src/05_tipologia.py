"""Tipología de afiliados sindicales: MCA + clúster de Ward (réplica de Martín Artiles, 2023).

Propósito: clasificar a los afiliados actuales (mbtru = 1, 16 años o más) a partir de un
análisis de correspondencias múltiples (prince.MCA) y un clúster jerárquico de Ward
(scipy) sobre las dos primeras dimensiones, probando k = 3, 4 y 5. Dos versiones:
    replica   las 5 variables activas del artículo: tipo de organización, tamaño del
              establecimiento, deciles de ingresos, percepción de ingresos y estudios (4 cat.)
    variante  las variables activas del planteamiento del proyecto: ocupación (ISCO 1 dígito
              agrupada), estudios, sector, contrato, edad y sexo (solo afiliados asalariados
              de 16 a 64 años, porque contrato y sector solo tienen sentido para ellos)
Cada versión se estima con las rondas 1-10 (réplica, 2002-2020) y 1-11 (actualización,
hasta 2023). La ronda 6 no aporta casos (sin mbtru para España).

Valores perdidos: tratamiento «pasivo». Un caso sin dato en una variable no activa ninguna
de sus columnas en la matriz indicadora, pero se mantiene en el análisis. Así lo sugiere la
«N filtrada 1532» del artículo (1.528 afiliados en 2002-2020), y es necesario porque
tipo de organización y deciles de ingresos no existen antes de 2008.
MCA y Ward sin ponderar (como es habitual en análisis geométrico de datos); los tamaños de
los clústeres se dan también ponderados con pspwght.

Entradas: data/interim/ess_es.parquet (paso 1).
Salidas (output/tablas/, cada una con su .md):
    tipologia_k.csv               diagnóstico de k = 3, 4, 5 por versión y periodo
    tipologia_clusters.csv        tamaño de cada clúster (y comparación con el artículo)
    tipologia_perfiles.csv        perfiles: % de columna y de fila por categoría (tabla 5)
    tipologia_discriminacion.csv  medidas de discriminación por dimensión (tabla 4)
  output/graficos/tipologia_comparacion.png, tipologia_mca_replica.png
Paso del pipeline: 5 (tipología).
"""
import sys
import warnings

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import prince  # noqa: E402
from scipy.cluster.hierarchy import fcluster, linkage  # noqa: E402
from sklearn.metrics import calinski_harabasz_score, silhouette_score  # noqa: E402

from comun import GRAFICOS, INTERIM, TABLAS  # noqa: E402

warnings.filterwarnings("ignore", category=FutureWarning)

K_PROBADOS = (3, 4, 5)
K_ELEGIDO = 4          # justificación en docs/metodologia.md y docs/decisiones.md
N_DIM = 2              # dimensiones retenidas, como en el artículo
UMBRAL_PP = 2.0
PERIODOS = {"R1-R10 (2002-2020)": 10, "R1-R11 (2002-2023)": 11}

ISCO_GRUPO = {0: "Militares y técnicos", 1: "Directivos y profesionales", 2: "Directivos y profesionales",
              3: "Militares y técnicos", 4: "Administrativos y servicios", 5: "Administrativos y servicios",
              6: "Manuales cualificados", 7: "Manuales cualificados", 8: "Manuales cualificados",
              9: "Ocupaciones elementales"}

VERSIONES = {
    "replica": {
        "desc": "Réplica Martín Artiles (5 variables activas)",
        "activas": {"organizacion_ma": "Tipo de organización", "tamano": "Tamaño del establecimiento",
                    "ingresos_decil": "Ingresos (decil)", "percepcion_ingresos": "Percepción de ingresos",
                    "estudios4": "Estudios"},
        "ilustrativas": {"sexo": "Sexo", "grupo_edad": "Edad"},
        "filtro": lambda d: (d.afiliado == 1) & (d.edad >= 16),
    },
    "variante": {
        "desc": "Variante del planteamiento (ocupación, estudios, sector, contrato, edad, sexo)",
        "activas": {"ocupacion4": "Ocupación (ISCO agrupada)", "estudios4": "Estudios", "sector": "Sector",
                    "contrato": "Contrato", "grupo_edad": "Edad", "sexo": "Sexo"},
        "ilustrativas": {"tamano": "Tamaño del establecimiento", "percepcion_ingresos": "Percepción de ingresos"},
        "filtro": lambda d: (d.afiliado == 1) & d.asalariado & d.edad_16_64,
    },
}

# Martín Artiles (2023): tabla 5 (fila «Medias») y texto p. 46; tabla 4 (discriminación).
MA_CLUSTERS = {"Clase trabajadora tradicional": 51, "Clase media funcionarial": 27,
               "Clase baja de servicios": 20, "Precariado": 3,
               "Clase baja de servicios y precariado": 23}   # suma de las dos, si salen fusionadas
ORDEN_CLASES = ["Clase trabajadora tradicional", "Clase intermedia", "Clase media funcionarial",
                "Clase media de pequeña empresa", "Clase baja de servicios", "Precariado",
                "Clase baja de servicios y precariado"]
MA_DISCRIM = {"Tamaño del establecimiento": (0.282, 0.064), "Tipo de organización": (0.167, 0.062),
              "Percepción de ingresos": (0.734, 0.831), "Ingresos (decil)": (0.402, 0.386),
              "Estudios": (0.760, 0.290)}

SUP, TXT, TXT2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e2dc"
SERIE3 = ["#2a78d6", "#eb6834", "#1baf7a"]


def coma(x, dec=0):
    return f"{x:.{dec}f}".replace(".", ",")


def preparar() -> pd.DataFrame:
    ruta = INTERIM / "ess_es.parquet"
    if not ruta.exists():
        sys.exit(f"Falta {ruta}: ejecuta antes src/01_load_ess.py")
    d = pd.read_parquet(ruta)
    d["ingresos_decil"] = pd.Categorical(
        d["ingresos_decil"].astype("float").map(lambda x: f"D{int(x)}" if pd.notna(x) else np.nan),
        categories=[f"D{i}" for i in range(1, 11)], ordered=True)
    d["ocupacion4"] = pd.Categorical(d["isco1"].astype("float").map(ISCO_GRUPO),
                                     categories=list(dict.fromkeys(ISCO_GRUPO.values())))
    return d


def indicadora(a: pd.DataFrame, activas: dict) -> pd.DataFrame:
    """Matriz indicadora; un perdido deja a 0 todas las columnas de su variable (pasivo)."""
    partes = []
    for v, etiqueta in activas.items():
        dums = pd.get_dummies(a[v].astype("object"), dummy_na=False).astype(float)
        dums.columns = [f"{etiqueta}__{c}" for c in dums.columns]
        partes.append(dums)
    return pd.concat(partes, axis=1)


def discriminacion(coords: np.ndarray, a: pd.DataFrame, activas: dict) -> pd.DataFrame:
    """Medida de discriminación = razón de correlación (eta²) de cada variable en cada dimensión."""
    filas = []
    for v, etiqueta in activas.items():
        ok = a[v].notna().to_numpy()
        fila = {"variable": etiqueta}
        for j in range(N_DIM):
            y = coords[ok, j]
            grupos = pd.Series(y).groupby(a[v].astype("object").to_numpy()[ok])
            ss_entre = sum(len(g) * (g.mean() - y.mean()) ** 2 for _, g in grupos)
            ss_total = ((y - y.mean()) ** 2).sum()
            fila[f"dim{j + 1}"] = ss_entre / ss_total if ss_total > 0 else np.nan
        fila["media"] = np.mean([fila[f"dim{j + 1}"] for j in range(N_DIM)])
        filas.append(fila)
    return pd.DataFrame(filas)


def etiquetar_replica(perfil: dict) -> str:
    """Nombre del clúster según los rasgos con que Martín Artiles describe cada clase (p. 48).

    Reglas, en orden (porcentajes dentro del clúster):
      universitarios ≥ 50 y AAPP + sanidad/educación ≥ 40  → Clase media funcionarial
      universitarios ≥ 50                                   → Clase media de pequeña empresa
      autónomos ≥ 40                                        → Precariado
      < 10 empleados ≥ 30 y ingresos difíciles ≥ 25         → Clase baja de servicios
          (… «y precariado» si además autónomos ≥ 20: las dos clases salen fusionadas)
      universitarios ≥ 25 o ingresos confortables ≥ 30      → Clase intermedia
      resto                                                 → Clase trabajadora tradicional
    """
    if perfil["universitarios"] >= 50 and perfil["publico"] >= 40:
        return "Clase media funcionarial"
    if perfil["universitarios"] >= 50:
        return "Clase media de pequeña empresa"
    if perfil["autonomo"] >= 40:
        return "Precariado"
    if perfil["micro"] >= 30 and perfil["dificil"] >= 25:
        return "Clase baja de servicios y precariado" if perfil["autonomo"] >= 20 else "Clase baja de servicios"
    if perfil["universitarios"] >= 25 or perfil["confortable"] >= 30:
        return "Clase intermedia"
    return "Clase trabajadora tradicional"


def etiquetar_variante(a: pd.DataFrame, c: np.ndarray, k: int, activas: dict) -> dict:
    """Nombre descriptivo: las dos categorías más sobrerrepresentadas (≥ 40 % del clúster)."""
    nombres = {}
    for g in range(1, k + 1):
        sel = c == g
        candidatos = []
        for v in activas:
            tot = a[v].value_counts(normalize=True)
            dent = a.loc[sel, v].value_counts(normalize=True)
            for cat_, p in dent.items():
                if p >= 0.40 and tot.get(cat_, 0) > 0:
                    candidatos.append((p / tot[cat_], str(cat_)))
        candidatos.sort(reverse=True)
        nombres[g] = " · ".join(x for _, x in candidatos[:2]) or f"Grupo {g}"
    return nombres


def perfil_replica(a, sel) -> dict:
    """% de cada rasgo sobre los casos VÁLIDOS de su variable (como el % de columna de las tablas)."""
    s = a[sel]

    def pct(col, valores):
        v = s[col].dropna()
        return 100 * v.isin(valores).sum() / max(1, len(v))

    return {"universitarios": pct("estudios4", ["Universitarios"]),
            "publico": pct("organizacion_ma", ["AAPP", "Sanidad y educación"]),
            "autonomo": pct("organizacion_ma", ["Autónomo"]),
            "micro": pct("tamano", ["<10"]),
            "dificil": pct("percepcion_ingresos", ["Difícil", "Muy difícil"]),
            "confortable": pct("percepcion_ingresos", ["Confortable"])}


def nombres_unicos(nombres: dict) -> dict:
    vistos = {}
    for g in sorted(nombres):
        n = nombres[g]
        vistos[n] = vistos.get(n, 0) + 1
        if vistos[n] > 1:
            nombres[g] = f"{n} ({vistos[n]})"
    return nombres


def analizar(d: pd.DataFrame, version: str, periodo: str, ronda_max: int):
    cfg = VERSIONES[version]
    a = d[cfg["filtro"](d) & (d.ronda <= ronda_max)].reset_index(drop=True)
    X = indicadora(a, cfg["activas"])
    # engine="scipy": SVD exacta. El motor por defecto (sklearn, aleatorizado) da una 2.ª dimensión
    # ligeramente distinta según n_components, y Ward es sensible a esas diferencias.
    mca = prince.MCA(n_components=N_DIM, one_hot=False, random_state=1, engine="scipy").fit(X)
    coords = mca.row_coordinates(X).to_numpy()[:, :N_DIM]
    L = linkage(coords, method="ward")

    diag, asignaciones = [], {}
    for k in K_PROBADOS:
        c = fcluster(L, k, criterion="maxclust")
        tam = np.bincount(c)[1:] / len(c) * 100
        diag.append({"version": version, "periodo": periodo, "k": k, "n": len(a),
                     "silueta": silhouette_score(coords, c), "calinski_harabasz": calinski_harabasz_score(coords, c),
                     "altura_fusion": L[-(k - 1), 2], "altura_siguiente": L[-k, 2],
                     "salto_relativo": L[-(k - 1), 2] / L[-k, 2], "cluster_min_pct": tam.min()})
        if version == "replica":
            nombres = {g: etiquetar_replica(perfil_replica(a, c == g)) for g in range(1, k + 1)}
        else:
            nombres = etiquetar_variante(a, c, k, cfg["activas"])
        asignaciones[k] = (c, nombres_unicos(nombres))

    clusters, perfiles = [], []
    for k, (c, nombres) in asignaciones.items():
        w = a["pspwght"].fillna(0).to_numpy()
        for g in range(1, k + 1):
            sel = c == g
            fila = {"version": version, "periodo": periodo, "k": k, "elegido": k == K_ELEGIDO,
                    "cluster": g, "etiqueta": nombres[g], "n": int(sel.sum()),
                    "pct": 100 * sel.mean(), "pct_ponderado": 100 * w[sel].sum() / w.sum()}
            ref = MA_CLUSTERS.get(nombres[g]) if (version == "replica" and k == K_ELEGIDO) else None
            fila["referencia_ma"] = ref
            fila["diferencia_pp"] = fila["pct"] - ref if ref is not None else np.nan
            fila["estado"] = ("" if ref is None else
                              ("OK" if abs(fila["diferencia_pp"]) <= UMBRAL_PP else f"AVISO: > {UMBRAL_PP:g} pp"))
            clusters.append(fila)
        if k != K_ELEGIDO:
            continue
        etiquetas = pd.Series(c).map(nombres)
        for v, etiqueta in {**cfg["activas"], **cfg["ilustrativas"]}.items():
            tipo = "activa" if v in cfg["activas"] else "ilustrativa"
            ct = pd.crosstab(a[v].astype("object"), etiquetas)
            col = ct.div(ct.sum(axis=0), axis=1) * 100
            fil = ct.div(ct.sum(axis=1), axis=0) * 100
            for cat_ in ct.index:
                for et in ct.columns:
                    perfiles.append({"version": version, "periodo": periodo, "k": k, "tipo": tipo,
                                     "variable": etiqueta, "categoria": str(cat_), "etiqueta": et,
                                     "n": int(ct.loc[cat_, et]), "pct_columna": col.loc[cat_, et],
                                     "pct_fila": fil.loc[cat_, et]})

    disc = discriminacion(coords, a, cfg["activas"])
    disc.insert(0, "periodo", periodo)
    disc.insert(0, "version", version)
    inercia = list(mca.percentage_of_variance_[:N_DIM])
    disc["inercia_dim1_pct"], disc["inercia_dim2_pct"] = inercia
    if version == "replica":
        disc["ma_dim1"] = disc.variable.map(lambda x: MA_DISCRIM.get(x, (np.nan, np.nan))[0])
        disc["ma_dim2"] = disc.variable.map(lambda x: MA_DISCRIM.get(x, (np.nan, np.nan))[1])
    plano = {"cols": mca.column_coordinates(X).iloc[:, :N_DIM], "rows": coords,
             "c": asignaciones[K_ELEGIDO][0], "nombres": asignaciones[K_ELEGIDO][1], "inercia": inercia}
    return diag, clusters, perfiles, disc, plano


def estilo(ax):
    ax.set_facecolor(SUP)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=TXT2, labelsize=10, length=0)
    ax.set_axisbelow(True)


def grafico_comparacion(cl: pd.DataFrame) -> None:
    elegidos = cl[(cl.version == "replica") & cl.elegido]
    publicadas = ["Clase trabajadora tradicional", "Clase media funcionarial", "Clase baja de servicios", "Precariado"]
    clases = [c for c in ORDEN_CLASES if c in publicadas or c in set(elegidos.etiqueta)]
    series = [("Martín Artiles (2023), publicado", {c: MA_CLUSTERS[c] for c in publicadas})]
    for periodo in PERIODOS:
        s = cl[(cl.version == "replica") & (cl.periodo == periodo) & cl.elegido].groupby("etiqueta").pct.sum()
        series.append((f"Réplica ESS {periodo}", {c: s[c] for c in clases if c in s}))
    fig, ax = plt.subplots(figsize=(10, 7.2), dpi=200, facecolor=SUP)
    estilo(ax)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    alto = 0.26
    y = np.arange(len(clases))[::-1]
    for i, (nombre, vals) in enumerate(series):
        yy = y + (1 - i) * (alto + 0.02)
        v = [vals.get(c, np.nan) for c in clases]
        ax.barh(yy, np.nan_to_num(v), height=alto, color=SERIE3[i], label=nombre)
        for yi, vi in zip(yy, v):
            if not np.isnan(vi):
                ax.text(vi + 0.8, yi, f"{coma(vi)} %", va="center", fontsize=9, color=TXT)
    ax.set_yticks(y, [c.replace(" y precariado", "\ny precariado") for c in clases], fontsize=10.5, color=TXT)
    ax.xaxis.set_major_formatter(lambda val, _: f"{val:.0f} %")
    ax.set_xlim(0, max(60, cl.pct.max() + 8))
    ax.legend(loc="lower right", frameon=False, fontsize=9.5, labelcolor=TXT)
    fig.suptitle("Tipología de afiliados: réplica frente a lo publicado", x=0.03, y=0.98, ha="left",
                 fontsize=14, color=TXT, fontweight="bold")
    fig.text(0.03, 0.915, f"% de afiliados en cada clase. MCA (2 dimensiones) + Ward, k = {K_ELEGIDO}, sin ponderar.",
             fontsize=9.5, color=TXT2)
    fig.text(0.03, 0.012, "Fuente: Martín Artiles (2023), tabla 5; European Social Survey (España), afiliados actuales "
             "de 16 años o más. Sin barra: la clase no aparece en esa fuente.", fontsize=8, color=TXT2)
    fig.tight_layout(rect=(0, 0.03, 1, 0.9))
    fig.savefig(GRAFICOS / "tipologia_comparacion.png", facecolor=SUP)
    plt.close(fig)


def grafico_plano(plano: dict, titulo: str) -> None:
    fig, ax = plt.subplots(figsize=(10, 8), dpi=200, facecolor=SUP)
    estilo(ax)
    ax.spines["left"].set_visible(True)
    ax.spines["left"].set_color(GRID)
    ax.axhline(0, color=GRID, linewidth=0.8)
    ax.axvline(0, color=GRID, linewidth=0.8)
    r = plano["rows"]
    ax.scatter(r[:, 0], r[:, 1], s=8, color="#c9c6bd", alpha=0.5, linewidth=0, label="Afiliados")
    cols = plano["cols"]
    ax.scatter(cols.iloc[:, 0], cols.iloc[:, 1], s=22, color=TXT2, zorder=6, label="Categorías activas")
    for nombre, (x, y_) in zip(cols.index, cols.to_numpy()):
        ax.annotate(nombre.split("__")[1], (x, y_), xytext=(4, 3), textcoords="offset points", fontsize=7.5,
                    color=TXT2, zorder=6)
    clave = []
    for g, nombre in plano["nombres"].items():
        cx, cy = r[plano["c"] == g].mean(axis=0)
        ax.scatter([cx], [cy], s=300, color=SERIE3[0], edgecolor=SUP, linewidth=2, zorder=7)
        ax.text(cx, cy, str(g), ha="center", va="center", fontsize=9, color=SUP, fontweight="bold", zorder=8)
        clave.append(f"{g}  {nombre} ({coma(100 * (plano['c'] == g).mean())} %)")
    ax.text(0.015, 0.98, "Clústeres de Ward\n" + "\n".join(clave), transform=ax.transAxes, ha="left", va="top",
            fontsize=9.5, color=TXT, linespacing=1.6,
            bbox={"boxstyle": "round,pad=0.5", "fc": SUP, "ec": GRID, "lw": 1})
    ax.scatter([], [], s=150, color=SERIE3[0], label="Centro de cada clúster (número)")
    ax.set_xlabel(f"Dimensión 1 ({coma(plano['inercia'][0], 1)} % de la inercia)", color=TXT2, fontsize=10)
    ax.set_ylabel(f"Dimensión 2 ({coma(plano['inercia'][1], 1)} % de la inercia)", color=TXT2, fontsize=10)
    ax.legend(loc="lower left", frameon=False, fontsize=9, labelcolor=TXT)
    fig.suptitle(titulo, x=0.03, y=0.985, ha="left", fontsize=14, color=TXT, fontweight="bold")
    fig.text(0.03, 0.945, "Plano factorial del MCA: categorías de las variables activas, afiliados y centros de "
             f"los {K_ELEGIDO} clústeres de Ward.", fontsize=9.5, color=TXT2)
    fig.text(0.03, 0.01, "Fuente: European Social Survey (España), rondas 1-10. Inercia sin corrección de Benzécri.",
             fontsize=8, color=TXT2)
    fig.tight_layout(rect=(0, 0.025, 1, 0.935))
    fig.savefig(GRAFICOS / "tipologia_mca_replica.png", facecolor=SUP)
    plt.close(fig)


def main() -> None:
    d = preparar()
    TABLAS.mkdir(parents=True, exist_ok=True)
    GRAFICOS.mkdir(parents=True, exist_ok=True)
    diag, clus, perf, disc, planos = [], [], [], [], {}
    for version in VERSIONES:
        for periodo, rmax in PERIODOS.items():
            dg, cl, pf, ds, pl = analizar(d, version, periodo, rmax)
            diag += dg
            clus += cl
            perf += pf
            disc.append(ds)
            planos[(version, periodo)] = pl
    tk, tc, tp, td = pd.DataFrame(diag), pd.DataFrame(clus), pd.DataFrame(perf), pd.concat(disc, ignore_index=True)
    for t, nombre in [(tk, "tipologia_k"), (tc, "tipologia_clusters"), (tp, "tipologia_perfiles"),
                      (td, "tipologia_discriminacion")]:
        t.round(3).to_csv(TABLAS / f"{nombre}.csv", index=False)
    grafico_comparacion(tc)
    grafico_plano(planos[("replica", "R1-R10 (2002-2020)")], "Réplica de Martín Artiles: plano del MCA (2002-2020)")

    pd.set_option("display.width", 220)
    print(tk.round(3).to_string(index=False))
    print()
    print(tc[tc.elegido].round(1).to_string(index=False))
    print()
    print(td.round(3).to_string(index=False))
    avisos = tc[tc.estado.str.startswith("AVISO")]
    if len(avisos):
        print(f"\n¡ATENCIÓN! {len(avisos)} clase(s) de la réplica se desvían más de {UMBRAL_PP:g} puntos de lo publicado.")


if __name__ == "__main__":
    main()
