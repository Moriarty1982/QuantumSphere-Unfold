# H297 (k514): Achse „elektrisch/magnetisch“ als Konvention, Rolle des Kompensators

Urteil: **trägt teilweise** (nicht blind). Die Konvention des Autors vom 29.11.2026 legt den Dualitätsrahmen fest; der Port der Frames ist
dann ½(1 + T) (Energieanteil von E), der Kompensator ½(1 + J_B) bildet den gemeinsamen Teil von M und T. Kein Wert ändert sich.

| Datei | Inhalt |
|---|---|
| `Vorab_H297_Achse_Konvention.md` | Vorab-Notiz (vor der Rechnung committet) |
| `k514_test_h297.py`, `k514_out.txt` | Hauptrechnung (Python, Qiskit für die Schaltungen aus r28.1) |
| `k514_out_lauf1_fehlerhaft.txt` | erster Lauf mit einer nicht greifenden sympy-Vereinfachung |
| `k514b_gegenprobe.wl`, `k514b_out.txt` | Gegenprobe (Wolfram Language, exakt) |
| `k514c_nachtrag.py`, `k514c_out.txt`, `k514c_out_lauf1_fehlerhaft.txt` | Nachtrag: dritter Weg V3, Forderung des Hauptkorpus an J |
| `k514c_gegenprobe.wl`, `k514c_gegenprobe_out.txt` | Gegenprobe zum Nachtrag |
| `Ergebnis_H297_Achse_Konvention.md` | Ergebnis, Liste der Umdeutungen, Bilanz, Weggabel |

Companion: Runde v4.10.0-r83 (`notes/research/v4_10_0_r83_achse_e_b/`).
