"""Prueft, ob jede Dezimalzahl der Paare zum Stand v5.9.0 und der Kernkarte im Repository belegt ist.

Gesucht wird in den Companion-Quellen (sources/research/parts/), den Ergebnis-Notizen und Skriptausgaben unter
notes/research/ (*.md, *.txt) und im deutschen Preprint (paper/preprint-de/). Eine Zahl 0,5494 gilt als belegt, wenn sie
dort als 0.5494 oder 0{,}5494 oder 0,5494 vorkommt (auch als Anfang einer laengeren Ziffernfolge).
Die Kernkarte selbst und dieser Trainingsordner werden nicht durchsucht.

Aufruf (aus dem Repository oder von hier):  python pruefe_zahlen.py
Rueckgabe-Code 1, wenn eine Zahl nicht gefunden wurde.
"""
import os
import re
import sys

here = os.path.dirname(os.path.abspath(__file__))
repo = os.path.abspath(os.path.join(here, "..", "..", "..", "..", ".."))
sys.path.insert(0, here)
from qa_v5_9_0 import QA_V5  # noqa: E402

KARTE = os.path.join(here, "..", "Kernkarte_Quantum_Sphaera_v1.md")
QUELLEN = [("sources/research/parts", (".tex",)), ("notes/research", (".md", ".txt")), ("paper/preprint-de", (".tex",))]
SKIP = os.path.normpath(os.path.join(here, ".."))


def korpus():
    teile = []
    for rel, endungen in QUELLEN:
        for wurzel, _, dateien in os.walk(os.path.join(repo, rel)):
            if os.path.normpath(wurzel).startswith(SKIP):
                continue
            for d in dateien:
                if d.endswith(endungen):
                    with open(os.path.join(wurzel, d), encoding="utf-8", errors="replace") as f:
                        teile.append(f.read())
    return "\n".join(teile)


def zahlen(text):
    return set(re.findall(r"(?<![\d,.])\d+,\d+", text))


def main():
    text = korpus()
    texte = {"Paare v5.9.0": " ".join(a for _, _, a in QA_V5),
             "Kernkarte": open(KARTE, encoding="utf-8").read()}
    fehlt = 0
    for name, t in texte.items():
        alle = sorted(zahlen(t))
        offen = [z for z in alle
                 if not any(form in text for form in (z.replace(",", "."), z.replace(",", "{,}"), z))]
        fehlt += len(offen)
        print(f"{name}: {len(alle)} Dezimalzahlen, {len(alle) - len(offen)} belegt, nicht gefunden: {offen or 'keine'}")
    return 1 if fehlt else 0


if __name__ == "__main__":
    sys.exit(main())
