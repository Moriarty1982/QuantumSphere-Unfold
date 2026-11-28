#!/usr/bin/env python3
"""Fünf Bänder (HS-Stufen R, C, H, O, S) als Großkreise auf der Sphäre, Lagen aus der Minimierung von H192 (k400).

Aufruf:  python k420_baender_sphaere.py [--lang de|en] [--out ORDNER] [--formats png pdf svg pgf] [--style screen|paper]
Die Lagen werden neu gerechnet (dasselbe Modell wie k400: E = sum w_i w_j / sin^s theta_ij), nichts wird eingegeben.
Seit 28.11.2026 liegt die Zeichnung im QAM-Grafikmodul (qam/tools/plot_bands.py); dieses Skript ruft es nur auf
und erzeugt dieselben Bilder wie zuvor.
"""
import argparse, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]))
from qam.tools.plot_bands import *  # noqa: F401,F403  (frühere Namen bleiben importierbar)
from qam.tools.plot_figures import write


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--lang", default="de"); ap.add_argument("--out", default=".")
    ap.add_argument("--formats", nargs="+"); ap.add_argument("--style", default="screen")
    a = ap.parse_args(); out = pathlib.Path(a.out)
    rendered, _ = write("baender_sphaere", out, a.lang, a.style, a.formats)
    print("\n".join(rendered.log))
    print("geschrieben:", out / f"baender_sphaere_{a.lang}.png")


if __name__ == "__main__":
    main()
