#!/usr/bin/env python3
"""Frames der Konvention F und der HC als Bild auf der Zustandskugel (Erkundung, nicht blind, 26.11.2026).

Aufruf:  python frames_kugelbild.py [--lang de|en] [--out ORDNER] [--formats pdf png svg pgf] [--style screen|paper]

Teilbilder (je PDF und PNG) und ein Gesamtbild:
  A  Halbkugel der Feldzustaende mit R, M, P, T, Schub-Meridian und den drei Abbildungen
  B  Schnitt durch die Meridianebene: Rapiditaet, Portgewichte
  C  je Frame: Feldvektoren E und B, Schwingungsellipse, Portgewichte
  D  was der HC macht: Achse der Kugel, Schatten auf der Achse, Sprung in einen Port
Die Kontrollrechnung (sympy, exakt) wird vor dem Zeichnen ausgegeben.
Seit 28.11.2026 liegen Rechnung und Zeichnung im QAM-Grafikmodul (qam/tools/plot_frames.py);
dieses Skript ruft es nur auf und erzeugt dieselben Bilder wie zuvor.
"""
import argparse
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from qam.tools.plot_frames import kontrolle
from qam.tools.plot_figures import write

PANELS = ["frames_A_kugel", "frames_B_schnitt", "frames_C_je_frame", "frames_D_hc", "frames_gesamt"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=["de", "en"], default="de")
    ap.add_argument("--out", default=str(pathlib.Path(__file__).resolve().parent))
    ap.add_argument("--formats", nargs="+"); ap.add_argument("--style", default="screen")
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    print("\n".join(kontrolle()))
    for name in PANELS:
        write(name, out, a.lang, a.style, a.formats)
    print("geschrieben nach", out.name)


if __name__ == "__main__":
    main()
