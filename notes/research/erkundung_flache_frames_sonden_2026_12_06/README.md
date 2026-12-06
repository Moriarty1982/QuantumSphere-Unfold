# Erkundung: Frames im flachen Vier-Sektoren-Bild (06.12.2026)

**Erkundung ohne Hypothesennummer** (Marcs Idee, schrittweise aufgebaut). Kein Test mit Entscheidungskriterium, keine Vorab-Notiz,
kein Urteil; Register, Seed-Liste und offene Probleme unverändert. Nur Zählungen und Grafiken; die Bezüge zum Bestand sind Lesarten.

- `Aufbau_Erkundung.md`: der Aufbau Punkt für Punkt (1–16) mit Marcs Setzungen und den Einordnungen.
- Grafiken `*.png` in der Reihenfolge des Aufbaus: `vier_sektoren`, `zwei_dreiecke`, `spiegelachse`, `licht_45_grad`, `acht_oktanten(_e_b)`,
  `sechzehn_sonden`, `sonden_gamma`, `sonden_wandern`, `acht_sonden`, `zwei_vierer`, `klein_vernetzung`, `hart_verschraenkt`,
  `matrizen_16x16`, `extrempunkte_wege`, `sechzehn_wege`, `schale_umlenkung`.
- Skripte `k_*.py` (Python, matplotlib/numpy) mit Ausgaben `k_*_out.txt`. Aufruf `python k_xxx.py [Ausgabeordner]`, Standard ist der Ordner des Skripts.
  Zählungen: `k_netz` (Symmetrie-Aufteilungen), `k_kanten` (6 Kantenarten der 28 Paare), `k_16wege` (120 Wege nach gekreuzten Grenzen),
  `k_nullteiler` (84 Nullteiler-Diagonalen, 336 Paare, 14 Einheiten), `k_viertel`/`k_viertel2` (zwei Vierteldrehungen L(e_i)L(e_j)).

Werkzeugwahl: einfache Zählungen und Matrixprodukte in numpy (exakt ganzzahlig bzw. mit Toleranz 1e-8 geprüft); Wolfram/Qiskit nicht nötig,
da keine symbolische Herleitung und keine Schaltung. Grenzen: die Lage der Sonden (16,22° neben den Halbachsen) ist gewählt; γ hängt an der Lesart
(v = t oder v = sin 2a); die Zuordnung zum OP5-Routenproblem (Atlas-Schicht v4.7.0) und zu den Sedenion-Nullteilern ist ungeprüft.
- `Zusammenfassung_Punkte_21_38.md`: Zusammenfassung der Punkte 21–38.
