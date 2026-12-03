# H411 (k639) · Folgt „geladenes Lepton im Kern“ aus Massenwand, Ruhe-Rate oder Koide-/Sektorablesung?

Stand 03.12.2026: **Urteil widerlegt** (`Ergebnis_H411.md`). Kein Kandidat (Massenwand, Ruhe-Rate, Koide-/Sektorablesung) wählt „geladenes Lepton im Kern“; CT-003 bleibt wie nach H410. Vorab-Notiz: `Vorab_H411.md`.

Dateien:
- `Ergebnis_H411.md`: Urteil, Berichtigung zu H410, Bilanz H409–H411, Weggabel.
- `Vorab_H411.md`: Hypothese, Kriterium (vor der Rechnung).
- `k639_katalog.md`: Teil B (Katalog: Ladungsbedingungen an Wandzustände, Sektor ↔ Ein-Teilchen-Zustand, Massenordnung als Eingabe; mit Grenzen der Suche).
- `k639_test_h411.py` → `k639_out.txt`: Python (numpy, scipy); Teile A, C-K1, C-K2, C-K3 (a, b), Tabelle D (Rohdaten). Bausteine aus `../vorzeichenbit_s6_h410/k638_test_h410.py` und `../spin_lift_kreis_h247/k464_test_h247.py`.
- `k639b_gegenprobe.wl` → `k639b_out.txt`: Wolfram, exakt, für A, C-K1 (Ladungen, JR-Ladungen) und C-K3(b); sign(c) = ±1 (zwei Läufe, `SC` vor dem Lauf setzen).

Aufruf (aus diesem Ordner): `python3 k639_test_h411.py > k639_out.txt`. Wolfram: Datei mit gesetztem `SC = 1` bzw. `SC = -1` im Evaluator ausführen.
Hinweis: „W+/W−“ = Q^L_{±e₈} bei festem sign(c); die physikalische Wahl („e⁺ im Kern“/„ν im Kern“) hängt von sign(c) ab (c > 0: W+ = e⁺ im Kern; c < 0: W− = e⁺ im Kern). Qiskit nicht eingesetzt.
