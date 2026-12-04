"""Lauftest (Wald-Wolfowitz): zu wenige Läufe = Symbole klumpen; zu viele = erzwungener Wechsel."""
NAME = "laeufe"
BESCHREIBUNG = "Abweichung der Zahl gleicher Läufe von der Erwartung bei gleichen Häufigkeiten (beidseitig)."
ANLASS = "Erster Eintrag beim Bau des Erweiterungspunkts, Thread „Krypto-Werkzeuge als Skills bauen“, 04.12.2026."

from collections import Counter


def _runs(s):
    return 1 + sum(1 for a, b in zip(s, s[1:]) if a != b) if s else 0


def _erwartung(s):
    n = len(s)
    if n < 2:
        return 0.0
    return 1 + (n * n - sum(c * c for c in Counter(s).values())) / n


def statistik(stream):
    return abs(_runs(stream) - _erwartung(stream))


def details(stream):
    return {"laeufe": _runs(stream), "erwartet": _erwartung(stream)}


def selbsttest():
    import random
    r = random.Random(11)
    klumpen = []
    while len(klumpen) < 400:
        klumpen += [r.choice("abc")] * r.randint(3, 8)
    return klumpen[:400], [r.choice("abc") for _ in range(400)]
