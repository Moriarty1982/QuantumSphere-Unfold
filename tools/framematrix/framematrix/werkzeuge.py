"""Register der Werkzeuge: Heimat-Frame + Größen mit Größenart.

Jedes Werkzeug fragt die Umrechnungsmatrix selbst nach seinen Einträgen (`Werkzeug.uebersetze`).
Neue Werkzeuge: `registriere(Werkzeug(...))` hier eintragen und eine Zeile in
notes/anleitungen/frame_werkzeug_matrix.json (Test prüft, dass beide Listen gleich sind).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

from .gruppoid import pfad_text
from .matrix import ARTEN, FRAMES, STANDARD_PFAD, Singulaer, Typfehler, Umrechnung, umrechnung
from .typen import Wert, pruefe_typ, transportiere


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

    def uebersetze(self, ziel: str = "M", konvention: Optional[str] = None, pfad=None) -> dict:
        """{Größe: Umrechnung | Singulaer} vom Heimat-Frame in den Ziel-Frame (pfad: Liste von Matrixkoordinaten)."""
        if pfad is not None and pfad and pfad[0][0] != self.heimat:
            raise Typfehler(f"{self.id}: Pfad beginnt in {pfad[0][0]}, Heimat-Frame ist {self.heimat}")
        aus = {}
        for g, art in self.groessen.items():
            try:
                aus[g] = umrechnung(self.heimat, ziel, art, konvention, pfad)
            except Singulaer as e:
                aus[g] = e
        return aus

    def nimm(self, **werte: Wert) -> dict:
        """Typprüfung der Eingaben: jede Größe muss im Heimat-Frame liegen und die registrierte Art haben."""
        for g, w in werte.items():
            if g not in self.groessen:
                raise Typfehler(f"{self.id} kennt keine Größe {g!r}")
            pruefe_typ(w, self.heimat, self.groessen[g], g)
        return werte

    def gib(self, ziel: str = "M", pfad=None, konvention: Optional[str] = None, **werte: Wert) -> dict:
        """Ausgaben (im Heimat-Frame) typgeprüft nach ziel transportieren; jeder Wert erbt Status und Prämissen."""
        self.nimm(**werte)
        if pfad is None:
            pfad = [] if ziel == self.heimat else STANDARD_PFAD.get((self.heimat, ziel))
            if pfad is None:
                raise Singulaer(f"kein Standard-Pfad {self.heimat} → {ziel}")
        return {g: transportiere(w, pfad, konvention) for g, w in werte.items()}

    def vorab_abschnitt(self, ziel: str = "M", konvention: Optional[str] = None, pfad=None) -> str:
        """Textbaustein für den Abschnitt „Frame und Versatz“ der Vorab-Notiz."""
        if pfad is None and ziel != self.heimat:
            pfad = STANDARD_PFAD.get((self.heimat, ziel))
        z = [f"## Frame und Versatz",
             f"- Werkzeug: {self.name} (Matrixzeile `{self.id}`, Status {self.status})",
             f"- Rechen-Frame: {self.heimat}; Vergleich in: {ziel}; Transport: {pfad_text(pfad) if pfad else 'keiner'}"]
        inv, ueb, sing = [], [], []
        for g, u in self.uebersetze(ziel, konvention, pfad).items():
            if isinstance(u, Singulaer):
                sing.append(f"{g} ({u})")
            elif u.faktor == 1.0 and u.art == "skalar":
                inv.append(g)
            else:
                f = f"×{u.faktor:.7f}" if u.faktor is not None else "kein Faktor"
                ueb.append(f"{g} ({u.art}): {f} [{u.status}; {u.hinweis}]")
        z.append(f"- invariant: {', '.join(inv) or '—'}")
        z.append(f"- übersetzt: {'; '.join(ueb) or '—'}")
        if sing:
            z.append(f"- nicht definiert: {'; '.join(sing)}")
        z.append(f"- offene Wahl: {', '.join(self.offen) or '—'}")
        if pfad:
            st = self.uebersetze(ziel, konvention, pfad)
            pr = sorted({p for u in st.values() if not isinstance(u, Singulaer) for p in u.praemissen})
            z.append(f"- Prämissen des Transports: {'; '.join(pr) or '—'}")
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
                     {"Rate des e₈-Wegs": "rate", "Wirkung des Wegs": "skalar"},
                     "offen", belege=("Erkundung flache Frames 60–66", "H497"),
                     offen=("Pfad aus R, M, T getrennt rechnen; Transport M → T über J_B oder D_MT (Holonomie)",)))
registriere(Werkzeug("kaskaden_attraktor_r282c", "Kaskaden-Attraktor (offenes System mit Tachyon-Reservoir)", "R",
                     {"|b|∞": "skalar"},
                     "offen (H671)", belege=("r28.2(c)", "r23.4(a)"),
                     hinweis="|b|∞ = sin²θ/(1−cos²θ·cos 2α); offenes System zwischen P und R; Ablesung als β = |b|∞ ist M-Lesart; α = π/6 wie r23.4(a)",
                     offen=("α festgesetzt auf π/6 (r23.4(a)); θ variiert im Test",)))
# --- Thermik ----------------------------------------------------------------
registriere(Werkzeug("zustandssumme", "Zustandssumme Z = Tr e^{−H/kT}", "R",
                     {"Entropie": "skalar", "Temperatur": "temperatur"},
                     "Standard", offen=("Temperatur-Konvention",)))
registriere(Werkzeug("tolman", "Tolman T√g₀₀", "R", {"T√g₀₀": "skalar"}, "belegt", belege=("H523",),
                     hinweis="Rotverschiebung, kein Frame-Faktor"))
registriere(Werkzeug("register_temperatur", "Register-Temperatur Δ/Θ = −2 ln t", "M",
                     {"Δ/Θ": "temperatur"}, "belegt, nur Etikett", belege=("H522",),
                     hinweis="J_B kehrt das Vorzeichen um (M +1,1978, T −1,1978); keine Zustandsgleichung"))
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
registriere(Werkzeug("op2_graduierung_kompression", "OP2-Graduierung/Kompression", "M",
                     {"Spektralversatz": "skalar", "Ladung H₋": "skalar"}, "offen",
                     belege=("H724", "H270", "H676"),
                     offen=("sektorerhaltendes D₋ oder separates ungerades 𝒟", "D3/D4/GOE"),
                     hinweis="H724-Hilfsrechnung reine Hilbertraum-Algebra ohne Frame-Wechsel; Heimat M nur für eine etwaige physikalische Spektralauslesung; alte D1-Kette nicht tragfähig; nativer Versatz 1/2 statt β_sym"))
# --- Kosmologie -------------------------------------------------------------
registriere(Werkzeug("frw", "FRW, H(t), Ω_i", "R", {"Krümmungsskalar": "skalar", "H": "rate"}, "offen",
                     offen=("CMB-Ruhesystem = R oder M?",)))
registriere(Werkzeug("lambda", "Λ, Vakuumenergie", "R", {"Λ": "skalar"}, "belegt", belege=("H159", "r56")))
registriere(Werkzeug("zustandsgleichung_w", "Zustandsgleichung w", "M", {"w": "skalar"}, "belegt",
                     belege=("H522",), hinweis="Ablesung a³ = J/t"))
registriere(Werkzeug("omega_m_beta2", "Ω_m = β²-Lesart", "M", {"Ω_m": "skalar"}, "Lesart", belege=("H323",)))
registriere(Werkzeug("hubble_rate", "Hubble-Rate, Alter", "R", {"H": "rate", "Alter": "zeit"}, "offen",
                     offen=("CMB-Ruhesystem = R oder M?",)))
