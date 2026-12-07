"""Bewertung und Strahlsuche (Modul zum späteren Ausbau).

Die exakten Suchen (``suche.py``, ``zuege.py``) brauchen keine Bewertung. Für Ziele, bei denen sie zu teuer werden, gibt es hier
eine Strahlsuche über Bausteine: In jeder Runde werden alle Zustände mit allen Zügen erweitert und nur die ``breite`` besten
nach einer Bewertung behalten. Das findet Lösungen, beweist aber keine Kürze. Eigene Bewertungen erfüllen das Protokoll
``Bewertung`` (kleiner ist besser).
"""
from __future__ import annotations

from typing import Protocol

import numpy as np

from .exakt import gleich_ziel
from .zuege import _key, _mal, _vp


class Bewertung(Protocol):
    def __call__(self, zustand, ziel) -> float: ...


def hamming(zustand, ziel) -> float:
    """Anzahl der Basisrichtungen, die anders abgebildet werden als vom Ziel (Vorzeichen eingeschlossen)."""
    (p, s), (q, t) = zustand, ziel
    return float(np.sum((p != q) | (s != t)))


def strahl_suche(ziel, bibliothek, breite: int = 2000, runden: int = 4, bewertung: Bewertung = hamming):
    """Strahlsuche über Produkte von Bausteinen. Rückgabe (Länge, Wort) exakt bestätigt oder None."""
    zuege = [(_vp(b.matrix), b.wort) for b in bibliothek.liste() if b.laenge > 0]
    T = _vp(ziel)
    strahl = [(_vp(np.eye(16, dtype=np.int64)), ())]
    beste = None
    for _ in range(runden):
        neu = {}
        for g, w in strahl:
            for x, ww in zuege:
                ng = _mal(g, x)
                k = _key(ng)
                nw = w + ww
                if k not in neu or len(neu[k][1]) > len(nw):
                    neu[k] = (ng, nw)
        tk = _key(T)
        if tk in neu:
            w = neu[tk][1]
            if beste is None or len(w) < len(beste[1]):
                beste = (len(w), w)
        strahl = sorted(neu.values(), key=lambda gw: (bewertung(gw[0], T), len(gw[1])))[:breite]
    if beste is not None:
        assert gleich_ziel(beste[1], ziel)
    return beste
