"""k919b (Test H644): Vergleichswerte aus H640 (k915, Python, direkt in der Algebra gerechnet).

Liest die Zahl der Bahnen und die Gruppenordnung für die Stufen 4 bis 6 aus
../kopien_turm_sorten_h640/k915_out.txt und schreibt sie nach k919b_out.txt. Keine neue Rechnung.
Aufruf: python k919b_referenz.py
"""
import pathlib
import re

HIER = pathlib.Path(__file__).resolve().parent
quelle = (HIER.parent / "kopien_turm_sorten_h640" / "k915_out.txt").read_text(encoding="utf-8")
zeilen = []
for n in (4, 5, 6):
    for name, ziel in ((f"bahnen_n{n}", f"sorten_n{n}"), (f"gruppenordnung_n{n}", f"gruppenordnung_n{n}")):
        wert = re.search(rf"(?m)^{name} = (\d+)$", quelle).group(1)
        zeilen.append(f"{ziel} = {wert}")
(HIER / "k919b_out.txt").write_text("\n".join(zeilen) + "\n", encoding="utf-8")
print("\n".join(zeilen))
