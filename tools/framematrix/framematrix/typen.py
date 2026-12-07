"""Typisierte Werte: jeder Wert trägt (Frame, Größenart), Status und Prämissen.

Ein Werkzeug nimmt nur Werte in seinem Heimat-Frame an; ein Wert im falschen Frame ist ein Typfehler.
Transport längs eines Pfads (Liste von Matrixkoordinaten) gibt einen neuen Wert; er erbt den schwächsten Status.
"""
from __future__ import annotations

from dataclasses import dataclass, field, replace
from typing import Optional

from .gruppoid import ARTEN, FRAMES, Typfehler, schwaechster, transport


@dataclass(frozen=True)
class Wert:
    frame: str
    art: str
    zahl: Optional[float]
    status: str = "hergeleitet"
    praemissen: tuple = field(default_factory=tuple)
    herkunft: tuple = field(default_factory=tuple)  # Pfade, über die der Wert transportiert wurde

    def __post_init__(self):
        if self.frame not in FRAMES:
            raise Typfehler(f"unbekannter Frame {self.frame!r}")
        if self.art not in ARTEN:
            raise Typfehler(f"unbekannte Größenart {self.art!r}")


def transportiere(w: Wert, pfad, konvention: Optional[str] = None) -> Wert:
    if not pfad:
        return w
    start = pfad[0][0]
    if start != w.frame:
        raise Typfehler(f"Wert liegt in {w.frame}, Pfad beginnt in {start}")
    tr = transport(pfad, konvention)
    f = tr.faktoren[w.art]
    zahl = None if (f is None or w.zahl is None) else w.zahl * f
    st = schwaechster(w.status, tr.status[w.art])
    pr = w.praemissen + tuple(p for p in tr.praemissen if p not in w.praemissen)
    return replace(w, frame=tr.nach, zahl=zahl, status=st, praemissen=pr, herkunft=w.herkunft + (tuple(pfad),))


def pruefe_typ(w: Wert, frame: str, art: Optional[str] = None, name: str = "") -> None:
    if w.frame != frame:
        raise Typfehler(f"{name or 'Wert'} liegt in {w.frame}, verlangt {frame} – erst transportieren")
    if art is not None and w.art != art:
        raise Typfehler(f"{name or 'Wert'} hat Art {w.art}, verlangt {art}")
