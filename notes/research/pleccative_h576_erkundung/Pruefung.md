# Prüfung der Erkundung vom 14.12.2026

Geprüft am 14.12.2026 von einem zweiten Modell (Claude Opus 5.5, Claude Code Desktop) auf dem Stand
2121d914 des Zweigs `rechnen/pleccative-h576-erkundung`. Die Erkundung selbst entstand mit Codex
(Modell laut Sitzungsprotokoll `gpt-6.2-sol`, Denktiefe nicht dokumentiert), Commits als Moriarty1982.

## Reproduktion

- Alle 18 Skripte mit gespeicherter Ausgabe (`check.py` → `output.txt`, sonst `name.py` → `name_out.txt`)
  liefern bei erneutem Lauf byte-gleiche Ausgaben (Zeilenenden ignoriert). Python 3.12, NumPy, SciPy,
  SymPy, mpmath, Qiskit 2.6.2.
- Die Skripte brauchen die Nachbarordner `../kompensator_neu_h570/` und `../marken_kopien_h576/` und
  müssen aus diesem Ordner gestartet werden (Import von `check.py`, `angles.py`).
- `diagonal.py`, `odd.py`, `polar.py` laufen ohne Fehler, haben aber keine gespeicherte Ausgabe.
- `Phase.lean` und `Diagonal.lean` laufen mit `lean +leanprover/lean4:v4.35.0` (Toolchain aus
  `formal/lean-toolchain`) mit Exit 0, ohne `sorry`. Sie prüfen nur die ganzzahligen Modulo-3-Schritte
  (`omega`, `decide`), nicht die Sedenion-Produkte selbst; diese prüft `check.py` numerisch und exakt.

## Einordnung

- Hergeleitet (exakt, nachträglich, nicht blind): die Phasenformel θ ≡ rπ/3 − 6mδ für alle Klammerungen
  reiner Kernwörter in Lage N, r als Restklasse in (π)/(π²) über ℤ[ω]; erklärt die Marken aus H576.
- Rückwärts bestimmt: die Zahl 98 (aus `Transport.md`); der Vergleich φ gegen 98·Ω (Rest +0,0283 %) ist
  keine Vorhersage.
- Gesetzt bzw. negativ: Wandtakt, Eigenzeit, Dilatation und Sonden wählen weder 98 noch eine Uhr aus;
  Kopplungen, Winkel und der Parameter a sind vorgegeben.
- Keine H-, k- oder Rundennummer vergeben, keine Kollision. Seed-Liste gleich (6 Zahlen, 1 Bit,
  8 Setzungen), Z2 gesetzt, OP1 offen, Register v5.13.0 unverändert. Keine Companion-Runde.
