# v5-r41: Das Nullteiler-Wort als Takt im OP5-Lauf und die Symmetrie der Zeitmatrix (H529, Punkte 64–66)

Runde ohne eigene Rechnung. Festgehalten werden der Test H529 (mit Vorab-Notiz, trägt teilweise) und zwei Erkundungen ohne Vorab-Notiz (Punkte 65 und 66) in der Erkundung „Frames im flachen Vier-Sektoren-Bild“ (`notes/research/erkundung_flache_frames_sonden_2026_12_06/Aufbau_Erkundung.md`), alle am 07.12.2026. H529 trägt Punkt 64. Register v5.9.0, v5.10.0 und v5.11.0 (v5-r28) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich). Rundentext: `rounds/v5_r41_round.tex` (Label `sec:v5-r41-zero-divisor-clock-symmetry`, Teile v5-r41.1 bis v5-r41.3).

Ordner (unter `notes/research/erkundung_flache_frames_sonden_2026_12_06/`): `takt_wk_op5_h529/` (H529, Punkt 64 und Punkt 65; Vorab-Notiz, Ergebnis-Notiz, k761 bis k761e), `takt_regel/` (Punkt 66).

| Teil | Punkt | Inhalt | Urteil |
|---|---|---|---|
| r41.1 | H529 / 64 | W_k als diskreter Takt (Δ = π/2 gesetzt) im OP5-Sonden-Lauf (Klasse B, e₈, 122 Treffer): Median t₀ 2,40 → 4,07–4,26 (k = 13: 6,76), K1 erfüllt; kein Lauf bis t = 8 positiv, K2 nicht erfüllt. Vergleiche: Doppeltakt H_S 3,55, L(e₈) 2,07, Δ = π ohne Wirkung. Nachträglich: ein einzelner früher Takt hält J in 11–14 % bis 8, die Folge nicht | trägt teilweise |
| r41.2 | 65 | Zwei Stufen der t₀ (≈ 2–4,5 und ≈ 6,5–7,2); Regel S[e_k, e_B] = −1 und A ≠ e_(k−8): 315 von 317 oben; k = 13 ist ein Stichprobeneffekt (55 statt 39–47 Treffer mit erfüllter Regel) | Erkundung (numerisch, Regel nachträglich gefunden) |
| r41.3 | 66 | S hat 21 Automorphismen (7:3 in GL(3,2)), die τ und e₀, e₈ festlassen; Stabilisator von e_k ist ℤ₃, Bahnen = Vorzeichen-Klassen; 9 Klassen-Fälle, k fällt heraus, 379 obere Läufe exakt nachgebildet; Auswahl der Klasse nur numerisch, keine geschlossene Formel | Erkundung (Symmetrie exakt, Auswahl numerisch) |

Kern:
- **Hergeleitet (exakt):** die 21 Automorphismen von S und der Stabilisator ℤ₃ (Python und Wolfram), damit die Klassen-Zerlegung und der Wegfall von k. **Numerisch:** die Median-Verlängerung, die zwei Stufen, die Regel S[e_k, e_B], die Auswahl der Klasse. **Nachträglich gefunden:** die Wirkung des einzelnen frühen Takts, die Regel in Punkt 65, die Erklärung von k = 13. **Gesetzt:** der Taktabstand Δ = π/2 (OP5-Zeit ohne Skala, kein Grund im Bestand), die Wahl der Erzeuger der Nullteiler.
- Das Wort W_k wirkt als Takt in die richtige Richtung (länger positiver Zeitpfeil), anders als die stetige Drehung (H526) und L(e₈), hält J aber nicht bis zum Fensterrand; ob ein Takt nach einer Regel den Pfeil hält, ist nicht geprüft.

Guards unverändert; OP1–OP5, C5, C6/T2 offen (OP5 nicht geschlossen, kein Wert für Λ). Register v5.11.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt. Nächste Runde: v5-r42; nächste freie Nummern ab H530, k762.
