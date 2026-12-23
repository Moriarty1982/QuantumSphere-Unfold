"""k916d (Test H641): Wertevergleich der Python-Hauptrechnung (k916) mit der Wolfram-Gegenprobe (k916b).

Liest vergleich.json aus dem eigenen Ordner. Jedes Muster muss genau einmal passen. Ganze Zahlen werden exakt
verglichen, Gleitkommawerte (A2) auf 6 Stellen nach dem Komma (|Differenz| <= abs aus vergleich.json).
Aufruf: python3 k916d_vergleich.py > k916d_out.txt
"""
import json
import pathlib
import re
import sys

ORDNER = pathlib.Path(__file__).resolve().parent


def lies(name):
    return (ORDNER / name).read_text(encoding="utf-8").replace("\r\n", "\n")


def main():
    eintraege = json.loads(lies("vergleich.json"))
    ungleich = 0
    nicht_eindeutig = 0
    for e in eintraege:
        werte = []
        for seite in ("main", "cross"):
            treffer = re.findall(e[seite]["pattern"], lies(e[seite]["path"]))
            if len(treffer) != 1:
                nicht_eindeutig += 1
                werte.append(None)
            else:
                werte.append(float(treffer[0]) if "." in treffer[0] else int(treffer[0]))
        if None in werte:
            gleich = False
        elif all(isinstance(w, int) for w in werte):
            gleich = werte[0] == werte[1]
        else:
            gleich = abs(werte[0] - werte[1]) <= float(e["abs"])
        ungleich += not gleich
        print(f"{e['name']}: python = {werte[0]}, wolfram = {werte[1]}, {'gleich' if gleich else 'UNGLEICH'}")
    print(f"paare = {len(eintraege)}")
    print(f"ungleich = {ungleich}")
    print(f"muster_nicht_eindeutig = {nicht_eindeutig}")
    return 1 if ungleich or nicht_eindeutig else 0


if __name__ == "__main__":
    sys.exit(main())
