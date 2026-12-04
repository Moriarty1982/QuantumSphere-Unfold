# H415 (k643): S10 gegen S2, faire gegen stromerhaltende Zählkette

Frage (Vorab_H415.md, Commit 81ddadc): Sind S10 (Strom c·z bleibt beim Spalten im Mittel erhalten) und S2 (Zählregel) verträglich, und folgt eine aus der anderen?

Stand 04.12.2026: **Urteil widerlegt** (siehe `Ergebnis_H415.md`). S10 und S2 nur bei m = 0 verträglich; beide bleiben.

## Dateien
- `Vorab_H415.md`: festgeschriebene Vorab-Notiz (nicht geändert).
- `k643_katalog.md`: Teil B (blind): Stärke m je Stufe, Verwendung von S10 und S2, Festlegung der Lesarten K4, „Nicht gelesen“.
- `k643_test_h415.py` → `k643_out.txt`: Teile A, K1–K4, D (Python: sympy exakt, mpmath, numpy).
- `k643b_gegenprobe.wl` → `k643b_out.txt`: unabhängige Wolfram-Gegenprobe (exakt; Ausgabe über `WolframLanguageEvaluator`, da `wolframscript` lokal fehlt).
- `k643c_qiskit.py` → `k643c_out.txt`: K1 als Schaltung (Ry mit zustandsabhängigem Winkel über UCRY, k = 1…6, m = 0, β_sym, m_M).

## Grenzen
- K4 (iii) und (ii) sind meine Operationalisierung (siehe Katalog). (iii) fällt mit K1 zusammen.
- K3 Summenscan nur s ∈ (0,01; 3] und Kmax = 200000 Terme je Summe; Drift-Scan s ∈ (0,001; 6] auf 2000 Zufallszuständen.
- Qiskit prüft die Kettenform (Verlaufswahrscheinlichkeiten), nicht die Zählung.
- Die Python-Ausgabe zählt bei K2 numerisch 3 Gitterpunkte m > 0 mit |Summe − 1| < 10⁻⁹; das sind Punkte mit m ≲ 3·10⁻⁵ (Summe − 1 = 4m²/(1 − m²)), kein zweites Nullstellenpaar.
