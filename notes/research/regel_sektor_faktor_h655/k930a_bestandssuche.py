"""k930a, Teil A zu Test H655: Bestandssuche nach einer Regel Sektor zu Faktor, Haelfte oder Klasse auf Stufe 5.

Aufruf (aus diesem Ordner): python3 -B k930a_bestandssuche.py > k930a_out.txt
Suchbegriffe und Orte wie in der Vorab-Notiz (Teil A), fest. Treffer = Zeile, die einen Sektor-Begriff und einen
Partner-Begriff enthaelt (Gross-/Kleinschreibung egal). Der eigene Ordner und die Ordner H649 (Vorgaenger, bekannt) werden
mitgezaehlt, aber markiert. Die Einordnung (i)/(ii)/(iii) steht in der Ergebnis-Notiz.
"""
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
ORTE = ["notes", "wiki", "sources/research/parts", "formal"]
ENDUNGEN = {".md", ".tex", ".txt", ".lean", ".py", ".wl"}
SEKTOR = [r"sektor", r"sector"]
PARTNER = ["faktor", "factor", "hälfte", "haelfte", "half", "komponente", "component", "stufe 5", "hs(5)", "level 5",
           "e₁₆", "e_16", "e_{16}", "verdopplung", "doubling", "zeile", "spalte", "row", "column"]
ZWEIT_SEKTOR = ["re-sektor", "im-sektor", "neutral", "geladen"]
ZWEIT_PARTNER = ["hs(", "stufe"]
EIGEN = {"regel_sektor_faktor_h655", "turm_gegen_b4_h649", "v5_r166_turm_gegen_b4"}

zaehl = {p: 0 for p in PARTNER}
zaehl2 = {p: 0 for p in ZWEIT_PARTNER}
treffer = []
dateien = 0
for ort in ORTE:
    for d in sorted((REPO / ort).rglob("*")):
        if not d.is_file() or d.suffix not in ENDUNGEN:
            continue
        if "/llm/Uebergabe" in str(d):
            continue
        dateien += 1
        try:
            zeilen = d.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            continue
        for nr, z in enumerate(zeilen, 1):
            zl = z.lower()
            if any(s in zl for s in SEKTOR):
                ps = [p for p in PARTNER if p in zl]
                for p in ps:
                    zaehl[p] += 1
                if ps:
                    treffer.append((str(d.relative_to(REPO)), nr, "A1", ps, z.strip()))
            if any(s in zl for s in ZWEIT_SEKTOR):
                ps = [p for p in ZWEIT_PARTNER if p in zl]
                for p in ps:
                    zaehl2[p] += 1
                if ps and re.search(r"hs\(\s*[4-9]|stufe\s*[4-9]|level\s*[4-9]", zl):
                    treffer.append((str(d.relative_to(REPO)), nr, "A2", ps, z.strip()))

print(f"# k930a, H655 Teil A: {dateien} Dateien in {', '.join(ORTE)}")
print("# A1: Zeilen mit Sektor-Begriff und Partner-Begriff, je Partner")
for p in PARTNER:
    print(f"a1_{p} = {zaehl[p]}")
print("# A2: Zeilen mit Re-/Im-Sektor/neutral/geladen und HS(/Stufe (gezaehlt), Treffer nur mit Stufe >= 4")
for p in ZWEIT_PARTNER:
    print(f"a2_{p} = {zaehl2[p]}")
eigen = [t for t in treffer if any(e in t[0] for e in EIGEN)]
fremd = [t for t in treffer if not any(e in t[0] for e in EIGEN)]
print(f"a_treffer_gesamt = {len(treffer)}")
print(f"a_treffer_eigene_und_h649 = {len(eigen)}")
print(f"a_treffer_zu_sichten = {len(fremd)}")
# Engere Auswahl: Treffer, die zugleich auf den Turm der Kopien zielen (Kopie/copy/O_v/Turm/tower/Gitter)
TURM = ["kopie", "copy", "copies", "turm", "tower", "gitter", "grid", "tensorfaktor", "tensor factor", "a₅", "a_5", "32"]
eng = [t for t in fremd if any(w in t[4].lower() for w in TURM)]
print(f"a_treffer_eng_turm = {len(eng)}")
print("# --- engere Auswahl (Datei:Zeile [Teil] Partner :: Text, gekuerzt)")
for f, nr, teil, ps, z in eng:
    print(f"{f}:{nr} [{teil}] {','.join(ps)} :: {z[:260]}")
print("# --- alle zu sichtenden Treffer (Datei:Zeile [Teil] Partner)")
for f, nr, teil, ps, z in fremd:
    print(f"{f}:{nr} [{teil}] {','.join(ps)}")
