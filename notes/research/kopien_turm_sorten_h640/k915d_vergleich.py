"""k915d (Test H640): Wertevergleich der Python-Hauptrechnung (k915) mit der Wolfram-Gegenprobe (k915b).

Liest vergleich.json (Paare der QAM-Akte) und vergleich_rest.json (übrige Paare) aus dem eigenen Ordner.
Jedes Muster muss genau einmal passen; die Werte sind ganze Zahlen und werden exakt verglichen.
Aufruf: python3 k915d_vergleich.py > k915d_out.txt
"""
import json
import pathlib
import re
import sys

ORDNER = pathlib.Path(__file__).resolve().parent


def lies(name):
    return (ORDNER / name).read_text(encoding="utf-8").replace("\r\n", "\n")


def main():
    zahl = {}
    ungleich = 0
    nicht_eindeutig = 0
    for schluessel, datei in (("paare_akte", "vergleich.json"), ("paare_rest", "vergleich_rest.json")):
        eintraege = json.loads(lies(datei))
        zahl[schluessel] = len(eintraege)
        print(f"# {datei}")
        for e in eintraege:
            werte = []
            for seite in ("main", "cross"):
                treffer = re.findall(e[seite]["pattern"], lies(e[seite]["path"]))
                if len(treffer) != 1:
                    nicht_eindeutig += 1
                    werte.append(None)
                else:
                    werte.append(int(treffer[0]))
            gleich = None not in werte and werte[0] == werte[1]
            ungleich += not gleich
            print(f"{e['name']}: python = {werte[0]}, wolfram = {werte[1]}, {'gleich' if gleich else 'UNGLEICH'}")
    for schluessel, wert in zahl.items():
        print(f"{schluessel} = {wert}")
    print(f"ungleich = {ungleich}")
    print(f"muster_nicht_eindeutig = {nicht_eindeutig}")
    return 1 if ungleich or nicht_eindeutig else 0


if __name__ == "__main__":
    sys.exit(main())
