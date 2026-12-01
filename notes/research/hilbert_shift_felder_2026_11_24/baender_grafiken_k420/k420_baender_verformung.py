#!/usr/bin/env python3
"""Grafik 2 (Erkundung): Wie verformt sich die Sphäre, wenn die fünf Bänder aus H192 darum liegen?

Aufruf:  python k420_baender_verformung.py [--lang de|en] [--out ORDNER] [--amp 0.28] [--m2 6] [--formats ...] [--style ...]
Setzungen (nichts davon hergeleitet):
  S1 Jedes Band will möglichst lang sein, Zug nach außen proportional zum Gewicht w_i = Dimension.
  S2 Die Sphäre ist eine elastische Haut: Energie (1/2) Int (|grad u|^2 + m2 u^2), u = radiale Auslenkung, Volumen fest.
  S3 Die Bänder bleiben auf ihren Lagen aus H192 (keine Rückwirkung der Form auf die Lage).
  S4 Die Stärke der Kopplung ist frei; gezeichnet wird mit größter Auslenkung = amp.
Lineare Antwort: u(x) = sum_i w_i G(n_i.x), G(c) = sum_{l gerade >= 2} (2l+1)/2 P_l(0) P_l(c) / (l(l+1) + m2).
Seit 28.11.2026 liegt die Rechnung und Zeichnung im QAM-Grafikmodul (qam/tools/plot_bands.py).
"""
import argparse, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]))
from qam.tools.plot_figures import write


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--lang", default="de"); ap.add_argument("--out", default=".")
    ap.add_argument("--amp", type=float, default=0.28); ap.add_argument("--m2", type=float, default=6.0)
    ap.add_argument("--formats", nargs="+"); ap.add_argument("--style", default="screen")
    a = ap.parse_args()
    rendered, _ = write("baender_verformung", pathlib.Path(a.out), a.lang, a.style, a.formats, amp=a.amp, m2=a.m2)
    print("\n".join(rendered.log))
    print("geschrieben")


if __name__ == "__main__":
    main()
