# H561 (k830): Wandprofil in der Feldgleichung D_θ

Stand 11.12.2026. OP1, Anschluss an H554, H556, H558, H560 und H543. Urteil: **trägt teilweise nach dem Wortlaut der Vorab-Regel** (a und b erfüllt, c nicht).
Teil a im Kern nicht blind, Teile b und c blind.

| Datei | Inhalt |
|---|---|
| `Vorab_H561_Wandprofil_in_der_Feldgleichung.md` | Vorab-Notiz mit Kriterien, vor der Rechnung committet (f6d36f4b) |
| `k830_test_h561.py`, `k830_out.txt` | Rechnung (Python) |
| `k830_out_lauf1_fehlerhaft.txt`, `k830_out_lauf2_fehlerhaft.txt` | zwei fehlerhafte erste Läufe (Wurzelsuche ohne Gebietsgrenzen; gerundete Wurzel), aufbewahrt, Kriterien unverändert |
| `k830b_gegenprobe_kurz.wl`, `k830b_out.txt` | Gegenprobe in Wolfram (2×2-Bild, P1, Rampe, c1, c2) |
| `k830b_gegenprobe.wl` | lange Fassung (Sedenionen-Teil), nicht ausgeführt |
| `Ergebnis_H561_Wandprofil_in_der_Feldgleichung.md` | Ergebnis, Lesart, Bilanz |

Kern: Auf dem Unterraum U hängt M nicht vom Profil ab, M(ρ) = (ω + iΘ′/2)·J_m + (κ/2)·I_w; das Tiefenprofil ist ein ortsabhängiger Imaginärteil der
Frequenz in der Wandalgebra (H561a). Wand-Bedingungen (Zweigwechsel, Rang 1) haben für P2 bis P4 Lösungen mit Δ ≢ 0, aber Kodimension 2 (H561b; Berichtigung
zur Benennung von W1: Lesart A leer, Lesart B trägt). Bei ω = 1, κ² ∈ {5, 8}, K_ρ = 2 erfüllt keine Tiefe eine Bedingung (H561c nicht erfüllt); die Rampe hat ihre
Lösungen bei K_ρ = ±0,2138 bzw. ±0,8128. Die Wandkette ist auch mit Profil kein Lösungstyp von D_θ. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen),
Register v5.13.0 unverändert, OP1 und H543 offen. Nächste freie Nummern: H562, k831.
