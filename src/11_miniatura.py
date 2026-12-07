"""Imagen de miniatura de la web para compartir en redes (Open Graph y X).

Propósito: dibujar web/miniatura.png (1200 × 630 px), la imagen que aparece al compartir
https://poloigithub.github.io/afiliacion-sindical/. Muestra el titular de la web, la cifra
principal y la serie de afiliación de la ESS.

Datos: output/tablas/tasas_ronda.csv, universo U1 (asalariados ocupados de 16 a 64 años),
peso pspwght, IC 95 % de Wilson con n efectivo de Kish. 2012 sin dato para España.
Salida: web/miniatura.png.
Uso: .venv/bin/python -I src/11_miniatura.py
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import RAIZ, TABLAS  # noqa: E402

FONDO, FONDO2, TEXTO, TEXTO2, LINEA = "#fcfcfb", "#f3f2ee", "#0b0b0b", "#52514e", "#e4e2dc"
AZUL = "#2a78d6"
FUENTE = ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"]


def coma(x: float) -> str:
    return f"{x:.1f}".replace(".", ",")


def main() -> None:
    plt.rcParams["font.family"] = FUENTE
    t = pd.read_csv(TABLAS / "tasas_ronda.csv")
    s = t[t.universo == "U1"].sort_values("anio")

    fig = plt.figure(figsize=(12, 6.3), dpi=100, facecolor=FONDO)
    # Franja de acento a la izquierda
    fig.add_artist(plt.Rectangle((0, 0), 0.012, 1, color=AZUL, transform=fig.transFigure))

    fig.text(0.06, 0.86, "AFILIACIÓN SINDICAL EN ESPAÑA", fontsize=15, color=AZUL, weight="bold")
    fig.text(0.06, 0.575, "¿Quién está afiliado\na un sindicato?", fontsize=42, color=TEXTO, weight="bold",
             linespacing=1.05, va="bottom")
    fig.text(0.06, 0.335, "1 de cada 6", fontsize=58, color=AZUL, weight="bold", va="bottom")
    fig.text(0.06, 0.315, "asalariados está afiliado, y así lleva\nveinte años (ESS 2002-2023: 16,8 %)",
             fontsize=17, color=TEXTO2, va="top", linespacing=1.3)
    fig.text(0.06, 0.07, "poloigithub.github.io/afiliacion-sindical", fontsize=14, color=TEXTO, weight="bold")
    fig.text(0.06, 0.035, "ESS y CIS · quién se afilia, qué vota, Europa y C. Valenciana · @poloi",
             fontsize=12, color=TEXTO2)

    ax = fig.add_axes((0.575, 0.2, 0.39, 0.6), facecolor=FONDO2)
    for lado in ax.spines.values():
        lado.set_visible(False)
    tramos = [s[s.anio <= 2010], s[s.anio >= 2014]]  # 2012 sin dato: la línea se corta
    for tr in tramos:
        ax.fill_between(tr.anio, tr.ic_inf, tr.ic_sup, color=AZUL, alpha=0.15, lw=0)
        ax.plot(tr.anio, tr.tasa, color=AZUL, lw=4, marker="o", ms=8, markeredgecolor=FONDO2, markeredgewidth=2)
    ultimo = s.iloc[-1]
    ax.annotate(f"{coma(ultimo.tasa)} %", (ultimo.anio, ultimo.tasa), xytext=(8, -4), textcoords="offset points",
                fontsize=15, color=TEXTO, weight="bold", va="center")
    ax.set_ylim(0, 25)
    ax.set_xlim(2000.5, 2026)
    ax.set_yticks([0, 10, 20], ["0 %", "10 %", "20 %"])
    ax.set_xticks([2002, 2010, 2016, 2023])
    ax.tick_params(colors=TEXTO2, labelsize=13, length=0)
    ax.grid(axis="y", color=LINEA, lw=1)
    ax.set_axisbelow(True)
    ax.set_title("% de asalariados afiliados, ESS", loc="left", fontsize=14, color=TEXTO2, pad=10)

    salida = RAIZ / "web" / "miniatura.png"
    fig.savefig(salida, facecolor=FONDO)
    print(f"Guardado: {salida}")


if __name__ == "__main__":
    main()
