# -*- coding: utf-8 -*-
r"""
k798 — H543-Kandidaten-Inventur (v5-r62, Punkt 116; Anschluss an k796/k797, H543)

AUFRAG (H543, v5_r61_h543_registrierung/README.md): systematische Suche im Bestand
nach Posten, die die Anforderungswerte der Stelle treffen:
  (C)   geerdeter Koeffizient des einzigen fallenden Terms C·sech(2η):
        C_req = 0,06504 ω_T² (Var. b, ε=½) | 0,33483 ω_T² (Var. b, ε=1)
              | 0,0379   ω_T² (Var. a, ε=½) | 0,1814  ω_T² (Var. a, ε=1)
        (Var. b = k771-konforme Kopplung M–T + M–V; Var. a = direkt. Die registrierten
        Zahlen sind die gedruckten Werte aus k796/k797; Rundung ±5e-5 bzw. ±5e-4,
        vernachlässigbar gegen die Nullmodell-Skala ~1e-2.)
  (T_U) dokumentierter Umlauf-/Perioden-Posten an der Wand mit
        γ_L·T_U ≡ τ₀ (mod 2π); Referenz T_U,req(m=1) = 2,1572 ω_T⁻¹.

VORAB-PROTOKOLL (fixiert vor der Auswertung; keine Wertebetrachtung vorher):
  V1 Korpus: notes/research, wiki, project_state, sources/research, qam — Dateien
     .md/.txt/.py/.wl/.tex/.json; AUSGESCHLOSSEN: alle run/-Ordner, der Stellen-Ordner
     selbst (op_stelle_aufbau_2026_12_09 — die Anforderungswerte stehen dort; Zirkularität),
     v5_r61_h543_registrierung (dito), llm/ (enthält die heutigen H543-Einträge; der frühere
     Inhalt ist in notes/research dupliziert), build/, .git, assets.
  V2 Kandidatenklassen (Keyword-Regeln an der Zeile, VOR Wertebetrachtung fixiert):
     KLASSE C ("Koeffizient/Stärke", Einheit ω_T²): Zeile.match
       /(kopplung|kopplungsstärke|koeffizient|stärke|amplitude|gewicht|konstant|ε\s*[=:])|epsilon\s*[=:]/i
     KLASSE T_U ("Umlauf/Periode", Einheit 1/ω_T): Zeile.match
       /(umlauf|periode|perioden|periodisch|zyklus|takt|wellenlänge|schwingung|dauer|intervall|phasen)/i
     Frequenz-Posten (Einheit ω_T) sind KEINE T_U-Kandidaten (T_U ist eine Länge; ihr
     Kehrwert wäre ein neuer, abgeleiteter Posten — Grenze dokumentiert).
     VORAB-LISTEN als Kandidaten (dokumentierte Posten aus Skriptköpfen = Bestand):
       k771-ε-Liste (15 Kopplungsstärken), k797-W5-Wandkonstanten (12),
       k797-W4-Umlauf-Lesarten (8), Register v5.12.0 (27 Einträge, nur Einheiten
       None/dimensionless/ω_T² → Klasse C; ω_T-Frequenzen → weder C noch T_U, vermerkt).
  V3 Zahlenextraktion je Klassen-Zeile: Dezimalzahlen (deutsch/komma und punktierte),
     Brüche a/b, Unicode-Brüche, benannte Konstanten (τ₀, c, d, β, γ_L, φ, η, sech 2η,
     ln 2, ln 3, √2, √3, π) mit Bestandswerten; Vorzeichen wie dokumentiert (negative
     T_U-Werte zusätzlich als Betrag, gekennzeichnet — W4-Präzedenz |τ₀|).
  V4 Toleranz/HIT (vorab): dokumentierte Unsicherheit σ in der Zeile (Muster '[±] x')
     → HIT wenn Abstand ≤ 3σ. Sonst lokales Nullmodell (k797-W3-Muster):
       Klasse C je Ziel z: Fenster z ± 0,5; ρ = #Kandidaten im Fenster / 1,0;
       E[Abstand] = 1/(2ρ); p = 1 − exp(−Abstand/E[Abstand]); HIT wenn p ≤ 0,05.
       Klasse T_U: Phasenabstand δ(T) = min_k |γ_L·T − τ₀ − 2πk| (Rad, auf [0,π]);
       ρ = #Kandidaten mit δ ≤ 0,5 / 1,0; E[δ] = 1/(2ρ); p analog; HIT wenn p ≤ 0,05.
     Doppeltor: (1) Klassen-Posten (Keyword-Zeile bzw. Vorab-Liste), (2) p ≤ 0,05.
  V5 Look-elsewhere-Buchführung je Prüfung: Klasse C: #Kandidaten × 4 Ziele (davon
     2 registrierte Var-b-Ziele separat gezählt). Klasse T_U: #Kandidaten × 1 Bedingung
     (die min_k-Bedingung umfasst alle m; konservativ zusätzlich ×4 für m = 1..4 berichtet).
  V6 Nicht blind: η_target = 0,617530 und alle Zielwerte sind vor dem Lauf bekannt;
     die Inventur ist eine Verträglichkeitsprüfung, keine Blindvorhersage.
  V7 Grenzen: Zeilen-basierte Klassifikation (ein Posten, dessen Zahl in der Folgerzeile
     steht, wird nicht gefunden); nur dokumentierte Posten (abgeleitete Ausdrücke wie
     c²/2 sind keine Posten); Keyword-Netz kann zu weit oder zu eng sein — beides
     dokumentiert; die Toleranz folgt dem W3/W5-Muster, keine freie Wahl.

Ausgabe: run/k798_out.txt (vollständig); Konsole nur Zusammenfassung (AGENTS.md).
"""
import json
import re
import sys
from pathlib import Path

import mpmath as mp

mp.mp.dps = 30

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent.parent
OUT = HERE / "run" / "k798_out.txt"
OUT.parent.mkdir(exist_ok=True)

# ---------------------------------------------------------------- Konstanten (Bestand)
ETA = mp.mpf("0.617530")
TAU0 = -2 * mp.atan(3 / mp.sqrt(2))          # −2.260571…
CQ = TAU0 / (2 * mp.pi)                      # −0.359781…
DQ = mp.log(3) / 2                           # 0.549306…
BETA = 2 / (4 + CQ)                          # β⁺ = 0.549418…
GAMMA_L = mp.cosh(2 * ETA)                   # 1.8647011…
PHI = 1 / GAMMA_L                            # sech 2η = 0.536279…

TARGETS_C = [
    ("Var b, ε=½", mp.mpf("0.06504")),
    ("Var b, ε=1", mp.mpf("0.33483")),
    ("Var a, ε=½", mp.mpf("0.0379")),
    ("Var a, ε=1", mp.mpf("0.1814")),
]

# Vorab-Listen (dokumentierte Posten)
EPS_LIST = [
    ("ε=½", mp.mpf(1) / 2), ("ε=⅔", mp.mpf(2) / 3), ("ε=¾", mp.mpf(3) / 4),
    ("ε=1", mp.mpf(1)), ("ε=5/4", mp.mpf(5) / 4), ("ε=3/2", mp.mpf(3) / 2),
    ("ε=2", mp.mpf(2)), ("ε=ln2", mp.log(2)), ("ε=2ln2", 2 * mp.log(2)),
    ("ε=ln3", mp.log(3)), ("ε=ln4", mp.log(4)), ("ε=√2", mp.sqrt(2)),
    ("ε=√3", mp.sqrt(3)), ("ε=π/2", mp.pi / 2), ("ε=5/3", mp.mpf(5) / 3),
]
W5_LIST = [
    ("c", CQ), ("c/2", CQ / 2), ("2c", 2 * CQ), ("d", DQ), ("d/2", DQ / 2),
    ("β", BETA), ("β/2", BETA / 2), ("β²", BETA ** 2), ("1/(2β)", 1 / (2 * BETA)),
    ("τ₀/π", TAU0 / mp.pi), ("½", mp.mpf(1) / 2), ("¼", mp.mpf(1) / 4),
]
W4_LIST = [
    ("4π/β (=8π+τ₀)", 4 * mp.pi / BETA), ("2π/β", 2 * mp.pi / BETA),
    ("8π", 8 * mp.pi), ("π", mp.pi), ("|τ₀|", abs(TAU0)), ("1/β", 1 / BETA),
    ("β", BETA), ("d", DQ),
]

# ---------------------------------------------------------------- Klassen-Keywords (V2)
KW_C = re.compile(
    r"(?i)(kopplung|kopplungsst\u00e4rke|koeffizient|st\u00e4rke|amplitude|gewicht"
    r"|konstant|\u03b5\s*[=:])|epsilon\s*[=:]"
)
KW_TU = re.compile(
    r"(?i)(umlauf|periode|perioden|periodisch|zyklus|takt|wellenl\u00e4nge"
    r"|schwingung|dauer|intervall|phasen)"
)

# ---------------------------------------------------------------- Zahlenextraktion (V3)
RE_DEC = re.compile(r"(?<![\w.,])([+\-\u2212]?\d+)[.,](\d+)(?![\d])")
RE_INT = re.compile(r"(?<![\w.,\d])([+\-\u2212]?\d+)(?![.,\d])")
RE_FRAC = re.compile(r"(?<![\w.,])(\d+)\s*/\s*(\d+)(?![\w.,\d])")
UNI_FRAC = {"½": mp.mpf(1) / 2, "⅓": mp.mpf(1) / 3, "⅔": mp.mpf(2) / 3,
            "¼": mp.mpf(1) / 4, "¾": mp.mpf(3) / 4, "⅕": mp.mpf(1) / 5,
            "⅖": mp.mpf(2) / 5, "⅗": mp.mpf(3) / 5, "⅘": mp.mpf(4) / 5,
            "⅙": mp.mpf(1) / 6, "⅚": mp.mpf(5) / 6, "⅛": mp.mpf(1) / 8,
            "⅜": mp.mpf(3) / 8, "⅝": mp.mpf(5) / 8, "⅞": mp.mpf(7) / 8}
NAMED = [
    ("τ₀", TAU0), ("c", CQ), ("d", DQ), ("β", BETA), ("γ_L", GAMMA_L),
    ("γL", GAMMA_L), ("φ", PHI), ("sech 2η", PHI), ("η", ETA),
    ("ln 2", mp.log(2)), ("ln 3", mp.log(3)), ("√2", mp.sqrt(2)),
    ("√3", mp.sqrt(3)), ("π", mp.pi),
]
RE_SIGMA = re.compile(r"[±\u00b1]\s*([0-9]+[.,][0-9]+)")
NAMED_PAT = [
    (name, re.compile(r"(?<![A-Za-z0-9_\u03b1-\u03c9])" + re.escape(name)
                      + r"(?![A-Za-z0-9_])"))
    for name, _v in NAMED
]


def _num(s: str):
    s = s.replace("\u2212", "-").replace(",", ".")
    try:
        return mp.mpf(s)
    except Exception:
        return None


def extract_values(line: str):
    """Alle Zahlen/Konstanten einer Zeile als (wert, herkunft) — Vorab-Regexe V3."""
    out = []
    taken = []

    def free(a, b):
        return all(b <= s or a >= e for s, e in taken)

    for m in RE_DEC.finditer(line):
        v = _num(m.group(0))
        if v is not None and free(m.start(), m.end()):
            out.append((v, "Dezimal")); taken.append((m.start(), m.end()))
    for m in RE_FRAC.finditer(line):
        if m.group(2) == "0":
            continue
        v = mp.mpf(m.group(1)) / mp.mpf(m.group(2))
        if free(m.start(), m.end()):
            out.append((v, "Bruch")); taken.append((m.start(), m.end()))
    for ch, v in UNI_FRAC.items():
        idx = line.find(ch)
        while idx != -1:
            if free(idx, idx + 1):
                out.append((v, "Unicode-Bruch")); taken.append((idx, idx + 1))
            idx = line.find(ch, idx + 1)
    for m in RE_INT.finditer(line):
        v = _num(m.group(0))
        if v is not None and free(m.start(), m.end()):
            out.append((v, "Ganzzahl")); taken.append((m.start(), m.end()))
    for name, pat in NAMED_PAT:
        if pat.search(line):
            v = dict(NAMED)[name]
            out.append((v, f"benannt:{name}"))
    return out


# ---------------------------------------------------------------- Korpus (V1)
EXCL_DIR_PARTS = {"run", ".git", "op_stelle_aufbau_2026_12_09",
                  "v5_r61_h543_registrierung", "__pycache__", "assets", "node_modules"}
SCANDIRS = ["notes/research", "wiki", "project_state", "sources/research", "qam"]
EXTS = {".md", ".txt", ".py", ".wl", ".tex", ".json"}
MAX_FILE = 20 * 1024 * 1024


def corpus_files():
    files = []
    for d in SCANDIRS:
        base = REPO / d
        if not base.exists():
            continue
        for p in base.rglob("*"):
            if not p.is_file() or p.suffix not in EXTS:
                continue
            if any(part in EXCL_DIR_PARTS for part in p.parts):
                continue
            try:
                if p.stat().st_size > MAX_FILE:
                    continue
            except OSError:
                continue
            files.append(p)
    return sorted(set(files))


# ---------------------------------------------------------------- Kandidatenspeicher
class Cand:
    __slots__ = ("value", "cls", "refs", "kind", "flag")

    def __init__(self, value, cls, kind, flag=""):
        self.value = value
        self.cls = cls
        self.kind = kind
        self.flag = flag
        self.refs = []


CANDS = {"C": {}, "T_U": {}}
stats = {"files": 0, "lines": 0, "kwC_lines": 0, "kwTU_lines": 0}


def add_cand(cls, value, kind, src, excerpt, flag=""):
    if value is None:
        return
    key = (cls, mp.nstr(value, 12))
    c = CANDS[cls].get(key)
    if c is None:
        c = Cand(value, cls, kind, flag)
        CANDS[cls][key] = c
    if len(c.refs) < 2 and src not in [r[0] for r in c.refs]:
        c.refs.append((src, excerpt))


def scan_line(line: str, src: str):
    stats["lines"] += 1
    if KW_C.search(line):
        stats["kwC_lines"] += 1
        for v, her in extract_values(line):
            add_cand("C", v, f"Zeile ({her})", src, line.strip()[:110])
    if KW_TU.search(line):
        stats["kwTU_lines"] += 1
        for v, her in extract_values(line):
            add_cand("T_U", v, f"Zeile ({her})", src, line.strip()[:110])
            if v < 0:
                add_cand("T_U", abs(v), f"Zeile ({her}, Betrag)", src,
                         line.strip()[:110], flag="Betrag-Lesart")


def scan_corpus():
    for p in corpus_files():
        stats["files"] += 1
        try:
            text = p.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        rel = str(p.relative_to(REPO))
        for line in text.splitlines():
            scan_line(line, rel)


def add_vorablisten():
    for name, v in EPS_LIST:
        add_cand("C", v, f"Vorab-Liste k771 ({name})", "k771_gleichgewicht_eta.py (Kopf)",
                 "vorab festgelegte ε-Liste (15 Kopplungsstärken)")
    for name, v in W5_LIST:
        add_cand("C", v, f"Vorab-Liste k797-W5 ({name})", "k797_wand_bedingungsprofil.py",
                 "12 dokumentierte Wand-Konstanten")
    for name, v in W4_LIST:
        add_cand("T_U", v, f"Vorab-Liste k797-W4 ({name})", "k797_wand_bedingungsprofil.py",
                 "8 dokumentierte Umlauf-Lesarten")


def add_register():
    path = REPO / "qam/recipes/data/register_v5_12_0.json"
    if not path.exists():
        return
    reg = json.loads(path.read_text(encoding="utf-8"))
    for e in reg.get("entries", []):
        pred = e.get("prediction", {})
        raw = pred.get("value")
        unit = e.get("unit") or ""
        if not isinstance(raw, str):
            continue
        v = _num(raw)
        if v is None:
            continue
        tag = f"Register {e.get('id','?')} [{unit or 'ohne Einheit'}]"
        if unit in ("", "dimensionless", "ω_T²", "omega_T^2"):
            add_cand("C", v, "Register v5.12.0", "qam/recipes/data/register_v5_12_0.json",
                     tag)
        elif unit in ("ω_T", "omega_T"):
            # Frequenz-Posten: weder Koeffizient noch Periode (V2) — nur vermerkt
            add_cand("T_U", v, "Register v5.12.0 (Frequenz, NUR vermerkt)",
                     "qam/recipes/data/register_v5_12_0.json", tag,
                     flag="Frequenz-Posten, keine T_U-Lesart")


# ---------------------------------------------------------------- Bewertung (V4/V5)
def phase_dist(t):
    r = (GAMMA_L * t - TAU0) % (2 * mp.pi)
    return min(r, 2 * mp.pi - r)


def nullmodel_p(dist, rho):
    if rho <= 0:
        return None
    expected = 1 / (2 * rho)
    return 1 - mp.e ** (-dist / expected)


def sigma_gate(c, d):
    """V4: dokumentierte Unsicherheit σ in der Quellenzeile → HIT wenn d ≤ 3σ."""
    for _src, ex in c.refs:
        m = RE_SIGMA.search(ex)
        if m:
            s = _num(m.group(1))
            if s is not None and s > 0 and d <= 3 * s:
                return True
    return False


def evaluate():
    lines = []
    A = lines.append
    A("=" * 78)
    A("k798 — H543-Kandidaten-Inventur (Punkt 116)")
    A("=" * 78)
    A("")
    A("Korpus (V1): %d Dateien, %d Zeilen gescannt" % (stats["files"], stats["lines"]))
    A("  Klassen-C-Zeilen (Keyword): %d ; Klassen-T_U-Zeilen: %d"
      % (stats["kwC_lines"], stats["kwTU_lines"]))
    nC = len(CANDS["C"]); nTU = len(CANDS["T_U"])
    A("  Distinkte Kandidaten: Klasse C = %d ; Klasse T_U = %d" % (nC, nTU))
    A("")

    hits = []

    # ---- Klasse C gegen 4 Ziele
    A("-" * 78)
    A("PRÜFUNG C: Kandidaten gegen C_req-Ziele (ω_T²)")
    A("-" * 78)
    le_total_C = 0
    for zname, z in TARGETS_C:
        window = [c for c in CANDS["C"].values() if abs(c.value - z) <= mp.mpf("0.5")]
        rho = mp.mpf(len(window))
        exp_d = 1 / (2 * rho) if rho > 0 else None
        A("")
        A("Ziel %s = %s  (Fenster ±0,5: %d Kandidaten, ρ=%s, E[d]=%s)"
          % (zname, mp.nstr(z, 6), len(window), mp.nstr(rho, 4),
             mp.nstr(exp_d, 4) if exp_d else "—"))
        ranked = sorted(window, key=lambda c: abs(c.value - z))[:8]
        for c in ranked:
            d = abs(c.value - z)
            p = nullmodel_p(d, rho)
            sigma = None
            A("  d=%-10s rel=%-8s p=%-8s | %s | %s" % (
                mp.nstr(d, 3), mp.nstr(d / z, 3),
                mp.nstr(p, 3) if p is not None else "—",
                mp.nstr(c.value, 8), c.refs[0][0] if c.refs else "?"))
            A("      »%s«" % (c.refs[0][1] if c.refs else ""))
            le_total_C += 1
        # HIT-Gate (Doppeltor: Klassen-Posten per Konstruktion + Toleranz V4)
        for c in CANDS["C"].values():
            d = abs(c.value - z)
            path = None
            if d == 0:
                path = "d=0"
            elif sigma_gate(c, d):
                path = "σ-Tor"
            elif rho > 0:
                p = nullmodel_p(d, rho)
                if p is not None and p <= mp.mpf("0.05"):
                    path = "p-Tor"
            if path:
                hits.append(("C", zname, c, path))
    A("")
    A("Look-elsewhere Prüfung C: %d distinkte Kandidaten × 4 Ziele = %d Vergleiche"
      % (nC, 4 * nC))

    # ---- Klasse T_U gegen Phasenbedingung
    A("")
    A("-" * 78)
    A("PRÜFUNG T_U: γ_L·T ≡ τ₀ (mod 2π) — Phasenabstand δ (Rad)")
    A("-" * 78)
    tu_all = list(CANDS["T_U"].values())
    for c in tu_all:
        c.flag = (c.flag + ";" if c.flag else "") + "δ=%s" % mp.nstr(phase_dist(c.value), 4)
    window = [c for c in tu_all if phase_dist(c.value) <= mp.mpf("0.5")]
    rho = mp.mpf(len(window))
    A("Kandidaten mit δ ≤ 0,5: %d (ρ=%s pro Rad, E[δ]=%s)"
      % (len(window), mp.nstr(rho, 4),
         mp.nstr(1 / (2 * rho), 4) if rho > 0 else "—"))
    req1 = (TAU0 + 2 * mp.pi) / GAMMA_L
    A("Referenz: T_U,req(m=1) = %s ω_T⁻¹" % mp.nstr(req1, 6))
    ranked = sorted(tu_all, key=lambda c: phase_dist(c.value))[:8]
    for c in ranked:
        d = phase_dist(c.value)
        p = nullmodel_p(d, rho)
        A("  δ=%-10s p=%-8s | T=%s %s | %s" % (
            mp.nstr(d, 3), mp.nstr(p, 3) if p is not None else "—",
            mp.nstr(c.value, 8), ("[%s]" % c.flag if c.flag else ""),
            c.refs[0][0] if c.refs else "?"))
        A("      »%s«" % (c.refs[0][1] if c.refs else ""))
    for c in tu_all:
        d = phase_dist(c.value)
        path = None
        if d == 0:
            path = "d=0"
        elif sigma_gate(c, d):
            path = "σ-Tor"
        elif rho > 0:
            p = nullmodel_p(d, rho)
            if p is not None and p <= mp.mpf("0.05"):
                path = "p-Tor"
        if path:
            hits.append(("T_U", "Phasenbedingung", c, path))
    A("")
    A("Look-elsewhere Prüfung T_U: %d Kandidaten × 1 Bedingung = %d (konservativ ×4 m=1..4: %d)"
      % (nTU, nTU, 4 * nTU))

    # ---- HIT-Liste
    A("")
    A("=" * 78)
    A("HIT-LISTE (Doppeltor V4: Klassen-Posten UND Toleranz-Tor): %d" % len(hits))
    A("=" * 78)
    for cls, zname, c, path in hits:
        A("  HIT [%s/%s] Ziel %s : Wert %s (%s) — Tor: %s"
          % (cls, "C" if cls == "C" else "T_U", zname, mp.nstr(c.value, 10), c.kind, path))
        for src, ex in c.refs:
            A("      %s »%s«" % (src, ex))
    if not hits:
        A("  (leer — kein Bestands-Posten der Klassen C/T_U trifft die H543-Werte)")
    A("")
    A("Vorab-Protokoll: siehe Skriptkopf (V1–V7). Nicht blind (V6).")
    return lines


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    scan_corpus()
    add_vorablisten()
    add_register()
    lines = evaluate()
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    # Konsole: nur Zusammenfassung (AGENTS.md)
    print("Ausgabe: %s (%d Zeilen)" % (OUT.name, len(lines)))
    nC = len(CANDS["C"]); nTU = len(CANDS["T_U"])
    print("Kandidaten: C=%d, T_U=%d; Dateien=%d, Zeilen=%d"
          % (nC, nTU, stats["files"], stats["lines"]))
    hit_block = [l for l in lines if l.startswith("HIT-LISTE")]
    if hit_block:
        print(hit_block[0])
    # Top-Näher je Ziel für die Konsole
    for zname, z in TARGETS_C:
        best = min(CANDS["C"].values(), key=lambda c: abs(c.value - z))
        print("Ziel %-10s nächster Kandidat: d=%s (%s)"
              % (zname, mp.nstr(abs(best.value - z), 3), best.refs[0][0] if best.refs else "?"))
    best = min(CANDS["T_U"].values(), key=lambda c: phase_dist(c.value))
    print("T_U nächster Kandidat: δ=%s (T=%s, %s)"
          % (mp.nstr(phase_dist(best.value), 3), mp.nstr(best.value, 6),
             best.refs[0][0] if best.refs else "?"))


if __name__ == "__main__":
    main()
