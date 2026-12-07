"""Umrechnungsmatrix Frame -> Frame (R, M, T, P) je Größenart.

Idee des Autors (07.12.2026): eine Matrix von jedem Frame zu jedem anderen, Diagonale = Identität;
Werkzeuge registrieren ihren Heimat-Frame und fragen die Matrix selbst nach dem Faktor.

Umsetzung: Jeder Frame bekommt eine Rapidität y auf der Frame-Linie. Der Eintrag (a -> b) ist
**keine einzelne Zahl**, sondern hängt von der Größenart ab (Skalar, Zeit, Rate, Doppler, Feldenergie,
Mischungsmaske, Temperatur, Dualität J_B). Komposition läuft über die Rapidität (additiv), nicht über
das Produkt der Faktoren: cosh(a + b) != cosh(a)·cosh(b) (Satz aus H520).

Status je Frame-Paar:
- R–M: belegt (H319, H521: M bewegt sich mit β_sym gegen R).
- M–T: belegt (H319: Frames ±β gegeneinander, Relativgeschwindigkeit 2β/(1+β²) = 0,8440, γ = γ_L).
- R–T: Lesart (H296: T ist von R aus nur per Dualitätsdrehung erreichbar; y_T = −η ist die ±β-Lesart von H319).
- mit P: singulär (Lichtpunkt, Rapidität unendlich); nur Skalare und die Identität sind definiert.

Fachliche Doku: notes/anleitungen/frame-werkzeug-matrix.md
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Optional

BETA_SYM = 0.5494056
ETA = math.atanh(BETA_SYM)
GAMMA_L = math.cosh(2 * ETA)

FRAMES = ("R", "M", "T", "P")
FRAME_NAMEN = {"R": "Ruheframe", "M": "Materie-Frame", "T": "Dual-Frame", "P": "Lichtpunkt"}
# Höhenlinie t (r70, H285)
HOEHE_T = {"R": 0.0, "M": BETA_SYM, "T": 1.0 / BETA_SYM, "P": 1.0}
# Rapidität auf der Frame-Linie (kinematische Lesart); P = Lichtpunkt, singulär
RAPIDITAET = {"R": 0.0, "M": ETA, "T": -ETA, "P": math.inf}

PAAR_STATUS = {
    frozenset("RM"): ("belegt", "H319, H521"),
    frozenset("MT"): ("belegt", "H319 (v = 2β/(1+β²), γ = γ_L)"),
    frozenset("RT"): ("Lesart", "H296: T von R nur per Dualitätsdrehung; y_T = −η als ±β-Lesart (H319)"),
}

ARTEN = (
    "skalar",
    "zeit",
    "rate",
    "doppler",
    "feldenergie",
    "zeit_z1",
    "maske_mischung",
    "temperatur",
    "dualitaet_jb",
)

ART_BESCHREIBUNG = {
    "skalar": "Lorentz-Skalar (euklidische Wirkung, Ruhemasse, Bounce-Exponent B, Γ/V): Faktor 1",
    "zeit": "Eigenzeit/Lebensdauer eines Systems, das in a ruht, gesehen aus b: Faktor cosh Δy",
    "rate": "Rate pro Zeit eines Systems, das in a ruht, gesehen aus b: Faktor 1/cosh Δy",
    "doppler": "Energie/Frequenz längs der Bewegung: Faktor exp(−Δy), Δy = y_b − y_a (Vorzeichen = Richtung, im Vorab festlegen)",
    "feldenergie": "Energiedichte desselben Feldes: u_b/u_a = cosh 2Δy (H296, H521; belegt nur R–M)",
    "zeit_z1": "Zeit mit γ_L-Lesart (thm:frame-offset, Setzung hinter Z1): Faktor cosh 2Δy",
    "maske_mischung": "Mischung: Maske D = exp(ε W_l) mit ε = Δy (H45, H134; belegt nur R → M)",
    "temperatur": "Temperatur eines Bads, das in a ruht: Konvention wählen (planck_einstein 1/cosh, ott cosh, landsberg 1)",
    "dualitaet_jb": "Frame-Tausch J_B: t ↦ 1/t; tauscht M ↔ T, P fest, R nicht definiert (H297, H522)",
}

TEMPERATUR_KONVENTIONEN = ("planck_einstein", "ott", "landsberg")


class Singulaer(ValueError):
    """Eintrag nicht definiert (Lichtpunkt P oder Abbildung ohne Bild)."""


@dataclass(frozen=True)
class Umrechnung:
    von: str
    nach: str
    art: str
    faktor: Optional[float]  # None, wenn die Umrechnung eine Abbildung ist
    abbildung: str
    status: str
    beleg: str
    hinweis: str = ""
    offen: tuple = field(default_factory=tuple)

    def anwenden(self, wert: float) -> float:
        if self.faktor is None:
            raise TypeError(f"{self.art} ist eine Abbildung ({self.abbildung}), kein Faktor")
        return wert * self.faktor


def _pruefe_frame(f: str) -> None:
    if f not in FRAMES:
        raise KeyError(f"unbekannter Frame {f!r}; erlaubt: {FRAMES}")


def relative_rapiditaet(a: str, b: str) -> float:
    """Δy = y_b − y_a. Singulär, sobald genau einer der beiden P ist."""
    _pruefe_frame(a)
    _pruefe_frame(b)
    if a == b:
        return 0.0
    if "P" in (a, b):
        raise Singulaer("Lichtpunkt P: Rapidität unendlich, nur als Grenzwert")
    return RAPIDITAET[b] - RAPIDITAET[a]


def _paar_status(a: str, b: str) -> tuple[str, str]:
    if a == b:
        return ("belegt", "Identität")
    if "P" in (a, b):
        return ("singulär", "Lichtpunkt P (r70, H319: c frame-fest)")
    return PAAR_STATUS[frozenset((a, b))]


def umrechnung(a: str, b: str, art: str, konvention: Optional[str] = None) -> Umrechnung:
    """Eintrag (a -> b) der Matrix für eine Größenart."""
    _pruefe_frame(a)
    _pruefe_frame(b)
    if art not in ARTEN:
        raise KeyError(f"unbekannte Größenart {art!r}; erlaubt: {ARTEN}")

    status, beleg = _paar_status(a, b)

    if art == "skalar":
        return Umrechnung(a, b, art, 1.0, "Identität", "belegt",
                          "Lorentz-Skalar", "invariant, auch zum Lichtpunkt")

    if art == "dualitaet_jb":
        bild = {"M": "T", "T": "M", "P": "P"}
        if a == b:
            return Umrechnung(a, b, art, None, "Identität", "belegt", "Identität")
        if bild.get(a) == b:
            return Umrechnung(a, b, art, None, "J_B: t ↦ 1/t (Frame-Tausch, kehrt Register-Temperatur um)",
                              "belegt", "H297, H522",
                              "kein Boost; im Kern span{1, e₈} wirkt J_B als M ↔ T (Kern-Pfade getrennt prüfen)")
        raise Singulaer(f"J_B bildet {a} nicht auf {b} ab")

    if a == b:
        return Umrechnung(a, b, art, 1.0, "Identität", "belegt", "Identität")

    dy = relative_rapiditaet(a, b)  # wirft Singulaer bei P
    offen: list[str] = []
    if status == "Lesart":
        offen.append("Frame-Paar nur als Lesart verbunden")

    if art == "zeit":
        return Umrechnung(a, b, art, math.cosh(dy), "×cosh Δy", status, beleg,
                          "kinematisch; für R→M = 1,1968, nicht γ_L", tuple(offen))
    if art == "rate":
        return Umrechnung(a, b, art, 1.0 / math.cosh(dy), "×1/cosh Δy", status, beleg,
                          "Rate pro Zeit eines lokalisierten Systems; Γ/V je 4-Volumen ist skalar", tuple(offen))
    if art == "doppler":
        return Umrechnung(a, b, art, math.exp(-dy), "×exp(−Δy)", status, beleg,
                          "längs; quer cosh Δy", tuple(offen + ["Richtungsvorzeichen im Vorab festlegen"]))
    if art == "feldenergie":
        st = status if frozenset((a, b)) == frozenset("RM") else "Lesart"
        return Umrechnung(a, b, art, math.cosh(2 * dy), "×cosh 2Δy", st, "H296, H521",
                          "u_M/u_R = γ_L", tuple(offen + ([] if st == "belegt" else ["nur R–M belegt"])))
    if art == "zeit_z1":
        return Umrechnung(a, b, art, math.cosh(2 * dy), "×cosh 2Δy", "Lesart", "thm:frame-offset, Seed-Liste Z1",
                          "γ_L als Zeitfaktor ist Setzung", tuple(offen + ["Z1"]))
    if art == "maske_mischung":
        st = "belegt" if (a, b) == ("R", "M") else "Lesart"
        return Umrechnung(a, b, art, None, f"D = exp(ε W_l), ε = {dy:+.7f}", st, "H45, H134",
                          "iz, z̄, HC-Schatten verschieben feste Spalten nicht",
                          tuple(offen + ([] if st == "belegt" else ["nur R → M belegt"])))
    if art == "temperatur":
        if konvention is None:
            raise ValueError(f"temperatur braucht konvention aus {TEMPERATUR_KONVENTIONEN} (offen im Bestand)")
        if konvention not in TEMPERATUR_KONVENTIONEN:
            raise KeyError(konvention)
        f = {"planck_einstein": 1.0 / math.cosh(dy), "ott": math.cosh(dy), "landsberg": 1.0}[konvention]
        return Umrechnung(a, b, art, f, f"Konvention {konvention}", "offen", "Standard (Konvention); Tolman H523 ist kein Frame-Faktor",
                          "Temperatur unter Boost ist konventionsabhängig", tuple(offen + ["Temperatur-Konvention"]))
    raise AssertionError(art)


def matrix(art: str, konvention: Optional[str] = None) -> dict:
    """4×4-Tabelle {(a, b): Umrechnung | Singulaer} für eine Größenart."""
    tab = {}
    for a in FRAMES:
        for b in FRAMES:
            try:
                tab[(a, b)] = umrechnung(a, b, art, konvention)
            except Singulaer as e:
                tab[(a, b)] = e
    return tab


def als_text(art: str, konvention: Optional[str] = None) -> str:
    tab = matrix(art, konvention)
    zeilen = [f"{art}: {ART_BESCHREIBUNG[art]}", "von\\nach " + "".join(f"{b:>16}" for b in FRAMES)]
    for a in FRAMES:
        z = f"{a:<9}"
        for b in FRAMES:
            e = tab[(a, b)]
            if isinstance(e, Singulaer):
                z += f"{'singulär':>16}"
            elif e.faktor is None:
                z += f"{('J_B' if art == 'dualitaet_jb' and a != b else ('Id' if a == b else 'Maske')):>16}"
            else:
                mark = "" if e.status == "belegt" else ("*" if e.status == "Lesart" else "?")
                z += f"{e.faktor:>15.7f}{mark or ' '}"
        zeilen.append(z)
    zeilen.append("(* Lesart, ? offen; Komposition über Rapidität, nicht über Produkt der Faktoren)")
    return "\n".join(zeilen)
