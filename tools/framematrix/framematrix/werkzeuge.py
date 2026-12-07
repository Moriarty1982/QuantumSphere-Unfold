"""Register der Werkzeuge: Heimat-Frame + Größen mit Größenart.

Jedes Werkzeug fragt die Umrechnungsmatrix selbst nach seinen Einträgen (`Werkzeug.uebersetze`).
Neue Werkzeuge: `registriere(Werkzeug(...))` hier eintragen und eine Zeile in
notes/anleitungen/frame_werkzeug_matrix.json (Test prüft, dass beide Listen gleich sind).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

from .matrix import ARTEN, FRAMES, Singulaer, Umrechnung, umrechnung


@dataclass(frozen=True)
class Werkzeug:
    id: str
    name: str
    heimat: str  # Frame, in dem die Lehrbuchform gilt (Rechen-Frame)
    groessen: dict  # Größe -> Größenart
    status: str
    belege: tuple = ()
    offen: tuple = ()  # offene Wahlen, die die Vorab-Notiz festlegen muss
    hinweis: str = ""

    def __post_init__(self):
        if self.heimat not in FRAMES:
            raise KeyError(self.heimat)
        for g, art in self.groessen.items():
            if art not in ARTEN:
                raise KeyError(f"{self.id}: {g} hat unbekannte Art {art}")

    def uebersetze(self, ziel: str = "M", konvention: Optional[str] = None) -> dict:
        """{Größe: Umrechnung | Singulaer} vom Heimat-Frame in den Ziel-Frame."""
        aus = {}
        for g, art in self.groessen.items():
            try:
                aus[g] = umrechnung(self.heimat, ziel, art, konvention)
            except Singulaer as e:
                aus[g] = e
        return aus

    def vorab_abschnitt(self, ziel: str = "M", konvention: Optional[str] = None) -> str:
        """Textbaustein für den Abschnitt „Frame und Versatz“ der Vorab-Notiz."""
        z = [f"## Frame und Versatz",
             f"- Werkzeug: {self.name} (Matrixzeile `{self.id}`, Status {self.status})",
             f"- Rechen-Frame: {self.heimat}; Vergleich in: {ziel}"]
        inv, ueb, sing = [], [], []
        for g, u in self.uebersetze(ziel, konvention).items():
            if isinstance(u, Singulaer):
                sing.append(f"{g} ({u})")
            elif u.abbildung == "Identität":
                inv.append(g)
            else:
                f = f"{u.faktor:.7f}" if u.faktor is not None else ""
                ueb.append(f"{g}: {u.abbildung} {f} [{u.status}; {u.beleg}]".replace("  ", " "))
        z.append(f"- invariant: {', '.join(inv) or '—'}")
        z.append(f"- übersetzt: {'; '.join(ueb) or '—'}")
        if sing:
            z.append(f"- nicht definiert: {'; '.join(sing)}")
        z.append(f"- offene Wahl: {', '.join(self.offen) or '—'}")
        z.append("- Datenvergleich erst nach Übersetzung nach M (Regel 25.11.2026, Maske H45).")
        return "\n".join(z)


REGISTER: dict[str, Werkzeug] = {}


def registriere(w: Werkzeug) -> Werkzeug:
    if w.id in REGISTER:
        raise KeyError(f"doppelt registriert: {w.id}")
    REGISTER[w.id] = w
    return w


def werkzeug(id_: str) -> Werkzeug:
    return REGISTER[id_]


# --- Tunneln und Übergänge -------------------------------------------------
registriere(Werkzeug("wkb_gamow", "WKB / Gamow-Faktor", "R",
                     {"S_E": "skalar", "Rate Γ": "rate", "Vorfaktor A": "rate"},
                     "Standard", offen=("Zeitfaktor cosh η oder γ_L (Z1)",)))
registriere(Werkzeug("coleman_bounce", "Instanton / Coleman-Bounce", "R",
                     {"B": "skalar", "Γ/V": "skalar", "Rate lokalisiert": "rate"},
                     "Standard", offen=("Ablesung als Λ in OP5",)))
registriere(Werkzeug("landau_zener", "Landau-Zener", "R",
                     {"P_LZ (Eigenzeit)": "skalar", "Niveauabstand": "doppler", "Durchlaufzeit": "zeit"},
                     "Standard", offen=("Zeitmaß des OP5-Laufs",)))
registriere(Werkzeug("hartle_hawking_vilenkin", "Hartle-Hawking / Vilenkin", "R",
                     {"S_E": "skalar", "T_dS": "temperatur"},
                     "Standard", offen=("Vorzeichen HH/Vilenkin", "Temperatur-Konvention", "Anschluss H528")))
registriere(Werkzeug("kern_pfad_e8", "Pfad durch den Kern (e₈)", "M",
                     {"Kernpfad": "dualitaet_jb"},
                     "offen", belege=("Erkundung flache Frames 60–66", "H497"),
                     offen=("Pfad aus R, M, T getrennt rechnen",)))
# --- Thermik ----------------------------------------------------------------
registriere(Werkzeug("zustandssumme", "Zustandssumme Z = Tr e^{−H/kT}", "R",
                     {"Entropie": "skalar", "Temperatur": "temperatur"},
                     "Standard", offen=("Temperatur-Konvention",)))
registriere(Werkzeug("tolman", "Tolman T√g₀₀", "R", {"T√g₀₀": "skalar"}, "belegt", belege=("H523",),
                     hinweis="Rotverschiebung, kein Frame-Faktor"))
registriere(Werkzeug("register_temperatur", "Register-Temperatur Δ/Θ = −2 ln t", "M",
                     {"Vorzeichen Θ": "dualitaet_jb"}, "belegt, nur Etikett", belege=("H522",)))
registriere(Werkzeug("zaehlregeln", "Zählregeln (DL, ABCK, Casimir/glatt)", "R",
                     {"Zustandszahl": "skalar"}, "belegt; Z1 Setzung", belege=("H519", "H520")))
# --- Teilchenphysik ---------------------------------------------------------
registriere(Werkzeug("ruhemassen", "Ruhe-/Polmassen", "R", {"m": "skalar"}, "belegt",
                     hinweis="Ablesung im Modell in M (Zählpostulat)"))
registriere(Werkzeug("energien_frequenzen", "Energien, Frequenzen", "R", {"E längs": "doppler"}, "Standard",
                     offen=("Richtungsvorzeichen",)))
registriere(Werkzeug("raten_lebensdauern", "Raten, Lebensdauern", "R",
                     {"Lebensdauer": "zeit", "Rate": "rate", "Breite (Ruhesystem)": "skalar"}, "Standard",
                     offen=("Zeitfaktor cosh η oder γ_L (Z1)",)))
registriere(Werkzeug("wirkungsquerschnitt", "Wirkungsquerschnitt", "R", {"σ": "skalar"}, "Standard"))
registriere(Werkzeug("mischungswinkel", "Mischungswinkel (PMNS)", "R", {"Mischung": "maske_mischung"},
                     "belegt", belege=("H45", "H134", "Regel 25.11.2026")))
registriere(Werkzeug("kopplungen", "Kopplungen (γ_BI …)", "R", {"γ": "zeit_z1"}, "Lesart (Z1), OP1 offen"))
registriere(Werkzeug("feldenergie_eb", "Feldenergie, E/B-Anteile", "R",
                     {"E²−B²": "skalar", "E·B": "skalar", "u": "feldenergie"}, "belegt", belege=("H296", "H297")))
# --- Kosmologie -------------------------------------------------------------
registriere(Werkzeug("frw", "FRW, H(t), Ω_i", "R", {"Krümmungsskalar": "skalar", "H": "rate"}, "offen",
                     offen=("CMB-Ruhesystem = R oder M?",)))
registriere(Werkzeug("lambda", "Λ, Vakuumenergie", "R", {"Λ": "skalar"}, "belegt", belege=("H159", "r56")))
registriere(Werkzeug("zustandsgleichung_w", "Zustandsgleichung w", "M", {"w": "skalar"}, "belegt",
                     belege=("H522",), hinweis="Ablesung a³ = J/t"))
registriere(Werkzeug("omega_m_beta2", "Ω_m = β²-Lesart", "M", {"Ω_m": "skalar"}, "Lesart", belege=("H323",)))
registriere(Werkzeug("hubble_rate", "Hubble-Rate, Alter", "R", {"H": "rate", "Alter": "zeit"}, "offen",
                     offen=("CMB-Ruhesystem = R oder M?",)))
