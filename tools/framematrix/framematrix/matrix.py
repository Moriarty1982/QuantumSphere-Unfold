"""Umrechnungsmatrix Frame -> Frame je Größenart, aus den Erzeugern zusammengesetzt (siehe gruppoid.py).

Eintrag (a, b) = Transport längs des Standard-Pfads von a nach b. Diagonale = Identität. Skalare sind überall 1
(auch zum Lichtpunkt P); alle anderen Einträge mit P sind singulär.
Fachliche Doku: notes/anleitungen/frame-werkzeug-matrix.md
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

from .gruppoid import (ART_BESCHREIBUNG, ARTEN, BETA_SYM, ETA, FRAMES, GAMMA_L, ID, STANDARD_PFAD, Singulaer,  # noqa: F401
                       Typfehler, pfad_text, transport)


@dataclass(frozen=True)
class Umrechnung:
    von: str
    nach: str
    art: str
    faktor: Optional[float]  # None: Abbildung (Maske) oder im Bestand offen
    abbildung: str
    status: str
    beleg: str
    hinweis: str = ""
    pfad: tuple = ()
    praemissen: tuple = field(default_factory=tuple)

    def anwenden(self, wert: float) -> float:
        if self.faktor is None:
            raise TypeError(f"{self.art} von {self.von} nach {self.nach}: kein Faktor ({self.hinweis})")
        return wert * self.faktor


def _pruefe(f):
    if f not in FRAMES:
        raise Typfehler(f"unbekannter Frame {f!r}; erlaubt: {FRAMES}")


def umrechnung(a: str, b: str, art: str, konvention: Optional[str] = None, pfad=None) -> Umrechnung:
    """Eintrag (a -> b) für eine Größenart; pfad = Liste von Matrixkoordinaten (Standard: kürzester Pfad)."""
    _pruefe(a)
    _pruefe(b)
    if art not in ARTEN:
        raise KeyError(f"unbekannte Größenart {art!r}; erlaubt: {ARTEN}")
    if pfad is None:
        if a == b:
            f = None if art == "maske_mischung" else 1.0
            return Umrechnung(a, b, art, f, "Identität", "hergeleitet", "Diagonale")
        if art == "skalar":
            return Umrechnung(a, b, art, 1.0, "Identität", "hergeleitet", "Lorentz-Skalar",
                              "invariant, auch zum Lichtpunkt")
        if (a, b) not in STANDARD_PFAD:
            raise Singulaer(f"kein Transport {a} → {b}" + (" (Lichtpunkt P, nur als Grenzwert)" if "P" in (a, b) else ""))
        pfad = STANDARD_PFAD[(a, b)]
    tr = transport(pfad, konvention)
    if (tr.von, tr.nach) != (a, b):
        raise Typfehler(f"Pfad {pfad_text(pfad)} führt {tr.von} → {tr.nach}, verlangt {a} → {b}")
    f = tr.faktoren[art]
    if art == "maske_mischung":
        abb = tr.hinweise[art]
    elif tr.matrix == ID:
        abb = "Identität"
    else:
        abb = pfad_text(pfad)
    return Umrechnung(a, b, art, f, abb, tr.status[art], "; ".join(tr.praemissen) or "Identität", tr.hinweise[art],
                      tuple(pfad), tr.praemissen)


def matrix(art: str, konvention: Optional[str] = None) -> dict:
    tab = {}
    for a in FRAMES:
        for b in FRAMES:
            try:
                tab[(a, b)] = umrechnung(a, b, art, konvention)
            except Singulaer as e:
                tab[(a, b)] = e
    return tab


MARKE = {"hergeleitet": " ", "gesetzt": "°", "Lesart": "*", "offen": "?"}


def als_text(art: str, konvention: Optional[str] = None) -> str:
    tab = matrix(art, konvention)
    z = [f"{art}: {ART_BESCHREIBUNG[art]}", "von\\nach " + "".join(f"{b:>16}" for b in FRAMES)]
    for a in FRAMES:
        r = f"{a:<9}"
        for b in FRAMES:
            e = tab[(a, b)]
            if isinstance(e, Singulaer):
                r += f"{'singulär':>16}"
            elif e.faktor is None:
                if a == b:
                    txt = "Id"
                elif art == "maske_mischung" and e.status != "offen":
                    txt = "Maske"
                else:
                    txt = "offen"
                r += f"{txt:>15}{MARKE[e.status]}"
            else:
                r += f"{e.faktor:>15.7f}{MARKE[e.status]}"
        z.append(r)
    z.append("(° gesetzt, * Lesart, ? offen; Standard-Pfade R–M Schub S, M–T J_B, R–T Dualitätsdrehung D_RT)")
    return "\n".join(z)
