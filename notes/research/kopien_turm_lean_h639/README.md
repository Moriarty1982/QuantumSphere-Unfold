# H639 (k914): Der Satz zur Zählung der Kopien, für alle Stufen in Lean geprüft

Der Test prüft, ob Lean die Teile 1 bis 6 des Satzes aus H638 zur Zählung der Kopien im Cayley–Dickson-Turm für alle Stufen n ≥ 4 beweist, sodass nur der Schritt über G₂ (Teil 7) außerhalb bleibt. Wahl des Autors vom 23.12.2026 auf der Karte nach H638.

**Urteil:** Trägt nach Wortlaut der Vorab-Regel (a, b, c und d erfüllt; c erst über die Regel für gefundene Lücken, mit 17 nach der Vorab-Notiz ergänzten Aussagen); teilweise blind, Seed-Liste gleich.

## Dateien

- `Vorab_H639_Kopien_Turm_Lean.md`: Vorab-Notiz mit Kriterien a bis d (Commit adfb7a1).
- `Nachtrag_Vorab_H639_Zusatzaussagen.md`: Nachtrag zu den 17 Zusatzaussagen aus dem ersten Gegenlesen (Commit 18a2177, vor ihren Beweisen; vier Folgerungen waren da schon bewiesen).
- `Ergebnis_H639_Kopien_Turm_Lean.md`: Ergebnis-Notiz (Commit 0b0bbe2; die Angaben zu Bild, QAM-Akte und Modellen sind mit der Buchführung der Runde ergänzt).
- `geruest/`: die festgeschriebenen Lean-Dateien mit den 84 Zielaussagen und `Grund.lean`.
- `ergaenzung_geruest/`: das Gerüst der 17 Zusatzaussagen.
- `gegenlesen/`: die Berichte der zwei unabhängigen Leser mit ihren Lean-Prüfdateien und Ausgaben.
- `beweis_auftrag/`: Auftrag an die Beweis-Agenten, Beweisskizzen und die Proben aus der Zeit vor der Vorab-Notiz.
- `k914_aussagen_vergleich.py`, `k914_aussagen_vergleich_out.txt`: Wortlautvergleich der Aussagen mit den Gerüsten und seine Ausgabe.
- `k914_aussagen_pruefung.lean`: erzeugte Lean-Prüfdatei (101 Zeilen `example`).
- `k914_axiome.lean`, `k914_axiome_out.txt`, `k914_axiome_pruefung_out.txt`: erzeugte Axiom-Datei, ihre Ausgabe und deren Prüfung.
- `k914_lean_eval.lean`, `k914_lean_out.txt`: Auswertung der Definitionen mit `#eval` und ihre Ausgabe.
- `k914_nachrechnung.py`, `k914_out.txt`: Nachrechnung in Python und ihre Ausgabe.
- `k914b_gegenprobe.wl`, `k914b_out.txt`: Wolfram-Gegenprobe und ihre Ausgabe.
- `vergleich.json`: Wertevergleich (60 Paare: Python gegen Wolfram und gegen Lean).
- `lean_lokal_out.txt`, `lean_ci_out.txt`: Lean-Bau lokal und Auszug aus dem CI-Lauf `lean`.
- `k914_bild.py`, `k914_abdeckung.png`: Bild (was vor und nach H639 in Lean geprüft ist, Zahl der Aussagen je Teil) und sein Skript.
- `qam/`: QAM-Akte `H639.qam`, `H639_mml.json` und MMA-Quittung `H639_quittung.json` (Status `continue`). Die Akte erfasst von den Notizen nur die Vorab- und die Ergebnis-Notiz, den Nachtrag und die Bilddatei nicht.

Die Lean-Beweise liegen unter `formal/QSFormal/Kopienturm/` (eingebunden über `formal/QSFormal.lean`). Der Rundentext steht in `../v5_r156_kopien_turm_lean/rounds/v5_r156_round.tex`.

## Wiederholen (vom Repo-Stamm aus)

```
python notes/research/kopien_turm_lean_h639/k914_aussagen_vergleich.py
python notes/research/kopien_turm_lean_h639/k914_nachrechnung.py
python notes/research/kopien_turm_lean_h639/k914_bild.py
python -m qam.tools.htest_record verify notes/research/kopien_turm_lean_h639 --test H639
```

Der erste Befehl vergleicht nur den Wortlaut und schreibt nichts. Die Beweise und Axiome prüfen der Lean-Bau und der CI-Lauf `lean` (Schritt „H639, wording and axioms of the pre-registered statements“ in `.github/workflows/lean-build.yml`). Der zweite Befehl läuft etwa anderthalb Minuten und überschreibt `k914_out.txt`; die Zeitangaben darin können dann abweichen, und der Hash in der QAM-Akte passt nicht mehr (die Datei danach mit `git checkout` zurücksetzen). Der dritte Befehl zeichnet das Bild neu.

Werkzeuge: Lean 4.35.0 (nur Kern) als Hauptwerkzeug, Python und Wolfram Language über MCP für die Nachrechnung. Qiskit nicht eingesetzt (kein Schaltkreis).
