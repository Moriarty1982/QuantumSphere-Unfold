# H644 (k919): Morenos Satz, der Automorphismen-Satz und der Sorten-Satz in Lean

Der Test fragt, ob Lean die bisher nur von Modell-Instanzen gelesenen Beweise der drei Sätze aus H640, H641 und H642 für alle Stufen prüft. Wahl des Autors vom 23.12.2026 auf der Karte nach H643. Ergebnis: Alle 48 vorab festgeschriebenen Aussagen sind mit unverändertem Wortlaut unter `formal/QSFormal/Turmsaetze/` bewiesen (5280 Zeilen, nur Lean-Kern); CI-Lauf lean grün.

**Urteil:** Trägt nach Wortlaut der Vorab-Regel (a, b, c, d und e erfüllt); teilweise blind (blind: partial), kein Mensch hat Aussagen oder Beweise geprüft, Seed-Liste gleich. Lean prüft die Beweise, nicht ob die 48 Aussagen die Sätze treffen. Die Sätze sind bekannt (Moreno 2004, Brown 1967, Eakin und Sathaye 1990).

## Dateien

- `Vorab_H644_Drei_Saetze_in_Lean.md`: Vorab-Notiz mit Kriterien a bis f und der Liste „von vornherein nicht in Lean“ (Commit c3636f0).
- `Ergebnis_H644_Drei_Saetze_in_Lean.md`: Ergebnis-Notiz.
- `geruest/`: die 48 Zielaussagen mit `sorry` und die Definitionen (`Basis.lean`).
- `proben_vor_vorab/`: Stichproben an kleinen Stufen vor der Vorab-Notiz.
- `gegenlesen/`: zwei Leser (Modell-Instanzen), Aussagen gegen die Sätze gelesen.
- `beweis_auftrag/`: Regeln und Prüfskript für die Beweis-Instanzen.
- `k919_aussagen_vergleich.py`, `k919_aussagen_vergleich_out.txt`: Wortlautvergleich gegen das Gerüst.
- `k919_axiome_out.txt`, `k919_axiome_pruefung_out.txt`: Axiome der 48 Aussagen.
- `k919_lean_eval.lean`, `k919_lean_out.txt`: `#eval` zu den Definitionen des Blocks S.
- `k919b_referenz.py`, `k919b_out.txt`: Vergleichswerte aus H640 (keine neue Rechnung).
- `vergleich.json`: Wertevergleich (6 Paare).
- `k919_bild.py`, `k919_abdeckung.png`: Bild und sein Skript.

Der Rundentext steht in `../v5_r161_drei_saetze_lean/rounds/v5_r161_round.tex` (Runde v5-r161, Label `sec:v5-r161-three-tower-theorems-lean`).

## Wiederholen

```
cd formal && lake build
cd .. && python3 notes/research/drei_saetze_lean_h644/k919_aussagen_vergleich.py
python3 notes/research/drei_saetze_lean_h644/k919_bild.py
```

Werkzeuge: Lean 4.35.0 (Kern, kein Mathlib). Wolfram und Qiskit nicht eingesetzt (Beweis für alle Stufen). Modelle: `llm/Modell-Einsatz.md`.
