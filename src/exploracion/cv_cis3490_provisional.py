"""Estimación provisional de la afiliación sindical con el CIS 3490 (diciembre de 2024).

Propósito: tasa de afiliación actual a un sindicato (ASOCIACIONES_2 en 1-2) entre
asalariados de 18-64 años (SITLAB = 1, RELALAB = 1) en España (peso PESO) y en la
Comunitat Valenciana (CCAA = 10, peso PESOCCAA). IC de Wilson con n efectivo de Kish.
Entradas: data/raw/cis/3490/3490.sav — primer argumento.
Salidas: tablas por pantalla.
Paso del pipeline: 6 (exploración; se integrará en src/03_load_cis.py y src/06_cv.py).

Uso:
    .venv/bin/python -I src/exploracion/cv_cis3490_provisional.py data/raw/cis/3490/3490.sav
"""
import sys

import numpy as np
import pyreadstat

COLS = ["CCAA", "SITLAB", "RELALAB", "SEXO", "EDAD", "OCU", "PESO", "PESOCCAA", "ASOCIACIONES_2"]


def tasa(g, peso):
    g = g[g.ASOCIACIONES_2.isin([1, 2, 3, 4])]          # fuera N.S./N.R. (8) y N.C. (9)
    y = g.ASOCIACIONES_2.isin([1, 2]).astype(float)     # pertenece (participe o no)
    w = g[peso]
    p = np.average(y, weights=w)
    ne = w.sum() ** 2 / (w ** 2).sum()
    z = 1.96
    den = 1 + z * z / ne
    c = (p + z * z / (2 * ne)) / den
    h = z * np.sqrt(p * (1 - p) / ne + z * z / (4 * ne * ne)) / den
    aviso = "n<100" if len(g) < 100 else ""
    return f"n={len(g):5d}  tasa={100*p:5.1f}%  IC95=[{100*(c-h):4.1f}, {100*(c+h):4.1f}]  n_ef={ne:6.1f}  {aviso}"


def main() -> None:
    d, _ = pyreadstat.read_sav(sys.argv[1], usecols=COLS, user_missing=True)
    u = d[(d.SITLAB == 1) & (d.RELALAB == 1) & d.EDAD.between(18, 64)]
    cv = u[u.CCAA == 10]
    print("España (PESO)        ", tasa(u, "PESO"))
    print("C. Valenciana (PESOCCAA)", tasa(cv, "PESOCCAA"))
    for cod, nombre in [(1, "Hombres"), (2, "Mujeres")]:
        print(f"  CV {nombre:8s}           ", tasa(cv[cv.SEXO == cod], "PESOCCAA"))


if __name__ == "__main__":
    main()
