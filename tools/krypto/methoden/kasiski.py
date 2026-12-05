"""Kasiski als Statistik mit Nullmodell: max_L s(L), s(L) = L · (Anteil der durch L teilbaren Wiederholungsabstände) − 1."""
NAME = "kasiski"
BESCHREIBUNG = "Größter Überschuss der durch L teilbaren Abstände wiederholter Dreierblöcke (L ≤ 21) gegenüber 1/L."
ANLASS = ("Thread „Persistenz-Analyse als Skill bauen“, 05.12.2026: Kasiski brauchte einen Permutations-p, "
          "um ihn fair mit Friedman zu vergleichen (tools/krypto/vergleich/).")

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import persistenz  # noqa: E402


def statistik(stream):
    return persistenz.kasiski_stat(stream, lmax=21)


def details(stream):
    k = persistenz.kasiski_scan(stream, lmax=21)
    return {"fundamental": k["fundamental"], "kamm": k["peaks"]}


def selbsttest():
    import random
    r = random.Random(17)
    muster = [r.choice("abcd") for _ in range(6)]
    periodisch = [muster[i % 6] if r.random() > 0.25 else r.choice("abcd") for i in range(400)]
    return periodisch, [r.choice("abcd") for _ in range(400)]
