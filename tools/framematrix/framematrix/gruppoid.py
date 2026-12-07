"""Frames als Gruppoid: gespeichert sind nur Erzeuger, jeder Eintrag entsteht durch Transport längs eines Pfads.

Idee des Autors (07.12.2026): Umrechnungsmatrix Frame -> Frame, Diagonale = Identität; ein Transport einer Werkzeugkette
ist eine Liste von Matrixkoordinaten, z. B. [("R", "M"), ("M", "T")]. Die Gesamtumrechnung ist das Produkt längs des Pfads.
Verschiedene Pfade mit gleichen Endpunkten werden verglichen (Holonomie); eine Abweichung ist ein Befund, kein Fehler.

Geometrie: Höhenlinie t = tan(θ/2) der Frame-Kugel (r70, H285). Lage R 0, M β_sym, P 1, T 1/β_sym, Gegenpol ∞.
Jeder Erzeuger ist eine Möbius-Abbildung (2×2-Matrix) auf t (H285 A1):
- Schub S(a):            t ↦ (t + tanh a)/(1 + t tanh a)    [[cosh a, sinh a], [sinh a, cosh a]]
- Dualitätsdrehung D(α): t ↦ (t + tan α)/(1 − t tan α)      [[cos α, sin α], [−sin α, cos α]]
- Frame-Tausch J_B:      t ↦ 1/t                             [[0, 1], [1, 0]]

Größenarten sind Darstellungen: jeder Erzeuger trägt je Größenart eine Wirkung mit eigenem Status.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Callable, Optional

BETA_SYM = 0.5494056
ETA = math.atanh(BETA_SYM)
GAMMA_L = math.cosh(2 * ETA)

FRAMES = ("R", "M", "T", "P")
FRAME_NAMEN = {"R": "Ruheframe", "M": "Materie-Frame", "T": "Dual-Frame", "P": "Lichtpunkt"}
HOEHE_T = {"R": 0.0, "M": BETA_SYM, "T": 1.0 / BETA_SYM, "P": 1.0}

# Status-Ordnung: das Ergebnis erbt den schwächsten Schritt
STATUS_ORDNUNG = ("hergeleitet", "gesetzt", "Lesart", "offen")


def schwaechster(*st: str) -> str:
    return max(st, key=STATUS_ORDNUNG.index)


ARTEN = ("skalar", "zeit", "rate", "doppler", "feldenergie", "zeit_z1", "maske_mischung", "temperatur")
TEMPERATUR_KONVENTIONEN = ("planck_einstein", "ott", "landsberg")

ART_BESCHREIBUNG = {
    "skalar": "Lorentz-Skalar (euklidische Wirkung, Ruhemasse, Bounce-Exponent B, Γ/V): Faktor 1",
    "zeit": "Eigenzeit/Lebensdauer: cosh y, y = Summe der Schub-Rapiditäten (nur reine Schub-Pfade)",
    "rate": "Rate pro Zeit eines lokalisierten Systems: 1/cosh y (nur reine Schub-Pfade)",
    "doppler": "Energie/Frequenz längs: exp(−y) (nur reine Schub-Pfade; Richtung im Vorab festlegen)",
    "feldenergie": "Energiedichte u desselben Feldes: Schub ×b_C(t)/b_C(t′) (E·B invariant), Drehung ×1, J_B offen",
    "zeit_z1": "Zeit mit γ_L-Lesart (thm:frame-offset, hinter Z1): cosh 2y (nur reine Schub-Pfade)",
    "maske_mischung": "Mischung: Maske D = exp(ε W_l), ε = y (H45, H134; nur reine Schub-Pfade)",
    "temperatur": "Temperatur unter Schub: Konvention (planck_einstein 1/cosh y, ott cosh y, landsberg 1)",
}


class Typfehler(TypeError):
    """Wert im falschen Frame / Pfad passt nicht zusammen."""


class Singulaer(ValueError):
    """Kein Transport definiert (z. B. Lichtpunkt P, Bild außerhalb der Frames)."""


def b_C(t: float) -> float:
    """Höhe h = b_C = (1 − t²)/(1 + t²) (r70, H285)."""
    return (1 - t * t) / (1 + t * t)


def moebius(m, t: float) -> float:
    (a, b), (c, d) = m
    den = c * t + d
    return math.inf if den == 0 else (a * t + b) / den


def matmul(x, y):
    return ((x[0][0] * y[0][0] + x[0][1] * y[1][0], x[0][0] * y[0][1] + x[0][1] * y[1][1]),
            (x[1][0] * y[0][0] + x[1][1] * y[1][0], x[1][0] * y[0][1] + x[1][1] * y[1][1]))


ID = ((1.0, 0.0), (0.0, 1.0))


def projektiv_gleich(x, y, tol=1e-9) -> bool:
    """Gleich als Möbius-Abbildung (bis auf Skalar, auch Vorzeichen)."""
    fx = [x[0][0], x[0][1], x[1][0], x[1][1]]
    fy = [y[0][0], y[0][1], y[1][0], y[1][1]]
    i = max(range(4), key=lambda k: abs(fy[k]))
    if abs(fy[i]) < tol:
        return False
    lam = fx[i] / fy[i]
    return all(abs(fx[k] - lam * fy[k]) < tol for k in range(4))


@dataclass(frozen=True)
class Erzeuger:
    name: str
    art: str  # "schub" | "drehung" | "tausch"
    matrix: tuple
    domaene: dict  # Frame -> Bild-Frame
    status: str
    praemissen: tuple
    parameter: float = 0.0  # Rapidität (Schub) bzw. Winkel (Drehung)
    hinweis: str = ""


def _schub(a: float):
    return ((math.cosh(a), math.sinh(a)), (math.sinh(a), math.cosh(a)))


def _drehung(alpha: float):
    return ((math.cos(alpha), math.sin(alpha)), (-math.sin(alpha), math.cos(alpha)))


ALPHA_MT = math.atan((1 - BETA_SYM ** 2) / (2 * BETA_SYM))
ALPHA_RT = math.atan(1 / BETA_SYM)

ERZEUGER: dict[str, Erzeuger] = {}


def _reg(e: Erzeuger, inverse: Optional[str] = None):
    ERZEUGER[e.name] = e


_reg(Erzeuger("S", "schub", _schub(ETA), {"R": "M"}, "gesetzt",
              ("β_sym über Zählpostulat (Z1)", "Schub quer zum Feld als Möbius auf t (H285 A1, H521)"), ETA,
              "R → M"))
_reg(Erzeuger("S⁻¹", "schub", _schub(-ETA), {"M": "R"}, "gesetzt",
              ("β_sym über Zählpostulat (Z1)", "Schub quer zum Feld als Möbius auf t (H285 A1, H521)"), -ETA,
              "M → R"))
_reg(Erzeuger("J_B", "tausch", ((0.0, 1.0), (1.0, 0.0)), {"M": "T", "T": "M", "P": "P"}, "hergeleitet",
              ("Frame-Tausch J_B: t ↦ 1/t, Konvention V1 (H297, r02.3)",), 0.0,
              "M ↔ T, P fest; R hat kein Bild (Gegenpol)"))
_reg(Erzeuger("D_MT", "drehung", _drehung(ALPHA_MT), {"M": "T"}, "Lesart",
              ("Dualitätsdrehung tauscht M und T (r70.2, H297)", "Möbius auf Rand-Vertretern (H285 A1)"), ALPHA_MT,
              "M → T, α = arctan((1 − β²)/(2β))"))
_reg(Erzeuger("D_MT⁻¹", "drehung", _drehung(-ALPHA_MT), {"T": "M"}, "Lesart",
              ("Dualitätsdrehung tauscht M und T (r70.2, H297)", "Möbius auf Rand-Vertretern (H285 A1)"), -ALPHA_MT,
              "T → M"))
_reg(Erzeuger("D_RT", "drehung", _drehung(ALPHA_RT), {"R": "T"}, "Lesart",
              ("T von R nur per Dualitätsdrehung (H296)", "Möbius auf Rand-Vertretern (H285 A1)"), ALPHA_RT,
              "R → T, α = arctan(1/β)"))
_reg(Erzeuger("D_RT⁻¹", "drehung", _drehung(-ALPHA_RT), {"T": "R"}, "Lesart",
              ("T von R nur per Dualitätsdrehung (H296)", "Möbius auf Rand-Vertretern (H285 A1)"), -ALPHA_RT,
              "T → R"))

# Standard-Erzeuger je Matrixkoordinate (a, b); weitere über (a, b, "Name")
STANDARD = {("R", "M"): "S", ("M", "R"): "S⁻¹", ("M", "T"): "J_B", ("T", "M"): "J_B", ("P", "P"): "J_B",
            ("R", "T"): "D_RT", ("T", "R"): "D_RT⁻¹"}
# Standard-Pfade für die Matrix (kürzeste Pfade aus Standard-Erzeugern)
STANDARD_PFAD = {("R", "M"): [("R", "M")], ("M", "R"): [("M", "R")], ("M", "T"): [("M", "T")],
                 ("T", "M"): [("T", "M")], ("R", "T"): [("R", "T")], ("T", "R"): [("T", "R")]}

ZUSATZ_SETZUNG_GEMISCHT = "Frame = Höhe, neuer reiner Vertreter je Schritt (H285 B2, Setzung)"


def pruefe_erzeuger() -> list[str]:
    """Jeder Erzeuger muss die Lage seiner Frames treffen; gibt Abweichungen zurück (leer = gut)."""
    fehler = []
    for e in ERZEUGER.values():
        for a, b in e.domaene.items():
            ist = moebius(e.matrix, HOEHE_T[a])
            if not math.isclose(ist, HOEHE_T[b], rel_tol=1e-12, abs_tol=1e-12):
                fehler.append(f"{e.name}: {a} ↦ t = {ist}, erwartet {b} = {HOEHE_T[b]}")
    return fehler


@dataclass(frozen=True)
class Schritt:
    von: str
    nach: str
    erzeuger: Erzeuger


INVERS = {"S": "S⁻¹", "S⁻¹": "S", "J_B": "J_B", "D_MT": "D_MT⁻¹", "D_MT⁻¹": "D_MT", "D_RT": "D_RT⁻¹", "D_RT⁻¹": "D_RT"}


def kuerze(st: list) -> list:
    """Streicht benachbarte Paare Erzeuger·Inverses (freie Reduktion); das Produkt bleibt gleich."""
    aus: list = []
    for s in st:
        if aus and INVERS[aus[-1].erzeuger.name] == s.erzeuger.name and aus[-1].von == s.nach:
            aus.pop()
        else:
            aus.append(s)
    return aus


def schritte(pfad) -> list[Schritt]:
    """Pfad = Liste von Matrixkoordinaten (a, b) oder (a, b, Erzeugername)."""
    aus = []
    for i, k in enumerate(pfad):
        if len(k) == 2:
            a, b = k
            name = STANDARD.get((a, b))
        else:
            a, b, name = k
        for f in (a, b):
            if f not in FRAMES:
                raise Typfehler(f"unbekannter Frame {f!r}")
        if aus and aus[-1].nach != a:
            raise Typfehler(f"Pfad bricht ab: Schritt {i} beginnt in {a}, vorher endete er in {aus[-1].nach}")
        if name is None:
            raise Singulaer(f"kein Erzeuger für ({a}, {b})" + (" – Lichtpunkt P" if "P" in (a, b) else ""))
        e = ERZEUGER[name]
        if e.domaene.get(a) != b:
            raise Typfehler(f"{name} bildet {a} nicht auf {b} ab (Domäne {e.domaene})")
        aus.append(Schritt(a, b, e))
    return aus


@dataclass(frozen=True)
class Transport:
    pfad: tuple
    von: str
    nach: str
    matrix: tuple
    faktoren: dict  # Art -> Faktor | None
    status: dict  # Art -> Status
    praemissen: tuple
    hinweise: dict  # Art -> Text


def transport(pfad, konvention: Optional[str] = None) -> Transport:
    """Produkt längs des Pfads für alle Größenarten."""
    roh = schritte(pfad)
    if not roh:
        raise Typfehler("leerer Pfad")
    start, ende = roh[0].von, roh[-1].nach
    st = kuerze(roh)
    if not st:  # Pfad kürzt sich zur Identität
        f = {a: 1.0 for a in ARTEN}
        f["maske_mischung"] = None
        f["temperatur"] = 1.0
        return Transport(tuple(pfad), start, ende, ID, f, {a: "hergeleitet" for a in ARTEN}, (),
                         {a: "Pfad kürzt sich zur Identität" for a in ARTEN})
    g = ID
    pr: list[str] = []
    basis = "hergeleitet"
    for s in st:
        g = matmul(s.erzeuger.matrix, g)
        basis = schwaechster(basis, s.erzeuger.status)
        pr += [p for p in s.erzeuger.praemissen if p not in pr]
    arten_im_pfad = {s.erzeuger.art for s in st}
    if "schub" in arten_im_pfad and len(arten_im_pfad) > 1:
        pr.append(ZUSATZ_SETZUNG_GEMISCHT)
        basis = schwaechster(basis, "gesetzt")

    nur_schub = arten_im_pfad == {"schub"}
    y = sum(s.erzeuger.parameter for s in st) if nur_schub else None
    f, stat, hin = {}, {}, {}

    def setze(art, wert, s_art, h=""):
        f[art] = wert
        stat[art] = schwaechster(basis, s_art)
        hin[art] = h

    setze("skalar", 1.0, "hergeleitet", "invariant")
    grund = "Pfad enthält Drehung oder J_B: kein kinematischer Faktor im Bestand"
    if nur_schub:
        setze("zeit", math.cosh(y), "hergeleitet", f"y = {y:+.7f}")
        setze("rate", 1 / math.cosh(y), "hergeleitet", "Γ/V je 4-Volumen ist skalar")
        setze("doppler", math.exp(-y), "hergeleitet", "Richtungsvorzeichen im Vorab festlegen")
        setze("zeit_z1", math.cosh(2 * y), "Lesart", "γ_L als Zeitfaktor ist Setzung hinter Z1")
        setze("maske_mischung", None, "hergeleitet" if (start, ende) == ("R", "M") else "Lesart",
              f"D = exp(ε W_l), ε = {y:+.7f} (H45 belegt für R → M)")
        if konvention is None:
            setze("temperatur", None, "offen", "Konvention wählen: " + ", ".join(TEMPERATUR_KONVENTIONEN))
        else:
            tf = {"planck_einstein": 1 / math.cosh(y), "ott": math.cosh(y), "landsberg": 1.0}[konvention]
            setze("temperatur", tf, "offen", f"Konvention {konvention}")
    else:
        for art in ("zeit", "rate", "doppler", "zeit_z1", "maske_mischung", "temperatur"):
            setze(art, None, "offen", grund)

    # Feldenergie als Kozyklus: Schub ×b_C(t)/b_C(t′) (E·B invariant), Drehung ×1 (E² + B² invariant), J_B offen
    fe, fe_st, fe_h = 1.0, "hergeleitet", []
    for s in st:
        if s.erzeuger.art == "schub":
            fe *= b_C(HOEHE_T[s.von]) / b_C(HOEHE_T[s.nach])
        elif s.erzeuger.art == "drehung":
            fe_st = schwaechster(fe_st, "gesetzt")
            fe_h.append("Dualitätsdrehung erhält E² + B² (Standard)")
        else:
            fe, fe_st = None, "offen"
            fe_h.append("Wirkung von J_B auf u nicht im Bestand")
            break
    setze("feldenergie", fe, fe_st, "; ".join(fe_h) or "u_M/u_R = 1/b_C(M) = γ_L (H296, H521)")
    return Transport(tuple(pfad), start, ende, g, f, stat, tuple(pr), hin)


@dataclass(frozen=True)
class Holonomie:
    pfad1: tuple
    pfad2: tuple
    abbildung_gleich: bool
    abweichungen: dict  # Art -> (Faktor1, Faktor2)
    schleife: tuple  # Möbius-Matrix pfad2⁻¹ ∘ pfad1 (bildet den Start auf sich ab)
    multiplikator: float  # Ableitung der Schleife am Startpunkt (det/(c t + d)²); ±1 bei Drehung/Spiegelung um den Punkt

    @property
    def trivial(self) -> bool:
        return self.abbildung_gleich and not self.abweichungen


def _inv(m):
    (a, b), (c, d) = m
    det = a * d - b * c
    return ((d / det, -b / det), (-c / det, a / det))


def holonomie(pfad1, pfad2, konvention: Optional[str] = "landsberg", tol=1e-9) -> Holonomie:
    """Vergleicht zwei Pfade mit gleichen Endpunkten. Abweichungen sind Befunde, keine Fehler."""
    t1, t2 = transport(pfad1, konvention), transport(pfad2, konvention)
    if (t1.von, t1.nach) != (t2.von, t2.nach):
        raise Typfehler(f"Endpunkte verschieden: {t1.von}→{t1.nach} gegen {t2.von}→{t2.nach}")
    abw = {}
    for art in ARTEN:
        a, b = t1.faktoren[art], t2.faktoren[art]
        if a is None and b is None:
            continue
        if a is None or b is None or abs(a - b) > tol * max(1.0, abs(a), abs(b)):
            abw[art] = (a, b)
    schleife = matmul(_inv(t2.matrix), t1.matrix)
    (a, b), (c, d) = schleife
    det = a * d - b * c
    n = math.sqrt(abs(det)) if det else 1.0
    schleife = ((a / n, b / n), (c / n, d / n))
    t0 = HOEHE_T[t1.von]
    mult = det / (c * t0 + d) ** 2
    return Holonomie(tuple(pfad1), tuple(pfad2), projektiv_gleich(t1.matrix, t2.matrix), abw, schleife, mult)


# Bekannte Pfadpaare mit gleichen Endpunkten (für Bericht und Tests)
PFADPAARE = [
    ([("M", "T")], [("M", "T", "D_MT")]),
    ([("R", "T")], [("R", "M"), ("M", "T")]),
    ([("R", "T")], [("R", "M"), ("M", "T", "D_MT")]),
    ([("R", "M"), ("M", "T")], [("R", "M"), ("M", "T", "D_MT")]),
    ([("M", "T"), ("T", "M")], [("M", "R"), ("R", "M")]),
    ([("R", "M"), ("M", "R")], [("R", "T"), ("T", "R")]),
]


def pfad_text(pfad) -> str:
    return " · ".join(f"({k[0]},{k[1]}{',' + k[2] if len(k) > 2 else ''})" for k in pfad)


def holonomie_bericht() -> str:
    z = ["Holonomie (gleiche Endpunkte, verschiedene Pfade; Abweichung = Befund):"]
    for p1, p2 in PFADPAARE:
        h = holonomie(p1, p2)
        kopf = f"- {pfad_text(p1)}  gegen  {pfad_text(p2)}: "
        if h.trivial:
            z.append(kopf + "trivial")
            continue
        teile = []
        if not h.abbildung_gleich:
            (a, b), (c, d) = h.schleife
            teile.append(f"Möbius-Abbildungen verschieden (Schleife [[{a:+.7f},{b:+.7f}],[{c:+.7f},{d:+.7f}]], "
                         f"Multiplikator am Start {h.multiplikator:+.7f})")
        for art, (x, y) in h.abweichungen.items():
            fx = "offen" if x is None else f"{x:.7f}"
            fy = "offen" if y is None else f"{y:.7f}"
            teile.append(f"{art} {fx} gegen {fy}")
        z.append(kopf + "; ".join(teile))
    return "\n".join(z)
