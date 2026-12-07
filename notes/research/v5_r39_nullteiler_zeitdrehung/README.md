# v5-r39: Die Drehung durch die Zeit aus Nullteiler-Vierteldrehungen (Punkte 57–58, H527)

Runde ohne eigene Rechnung. Festgehalten werden zwei Erkundungen (Punkte 57 und 58, PR #846 und #848) und ein Test mit Vorab-Notiz vor der Rechnung (H527, Vorab 7e783bf, k759, PR #850 gemergt 334260c) in der Erkundung „Frames im flachen Vier-Sektoren-Bild“ (Punkt 59 in `Aufbau_Erkundung.md` ist der Eintrag zu H527). Register v5.9.0, v5.10.0 und v5.11.0 (v5-r28) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich). Rundentext: `rounds/v5_r39_round.tex` (Label `sec:v5-r39-zero-divisor-time-rotation`, Teile v5-r39.1 bis v5-r39.3).

Ordner: `notes/research/erkundung_flache_frames_sonden_2026_12_06/omega_fenster/` (Punkt 57), `frequenzformel/` (Punkt 58), `nullteiler_drehung_zeit_h527/` (k759).

| Teil | Punkt / Test | Inhalt | Urteil |
|---|---|---|---|
| r39.1 | Punkt 57 | ω X_k im OP5-Sonden-Lauf von ω = −1 bis +1 (k = 9–15, 287 Läufe): S enthält die Kopplung e₀ → e_k schon mit +1/√15; ω > 0 verstärkt sie und verkürzt (Median t₀ 2,40 → 1,72 bei ω = 1), ω < 0 schwächt und verlängert (Median 3,6 bei −0,5, 3,9–4,4 bei −1, für k = 12, 14 bei −0,65…−0,7 bis 7,0–7,2); kein Lauf bis t = 20 positiv; Nullstellen springen um ≈ π | Erkundung (numerisch) |
| r39.2 | Punkt 58 | det(A − x) = (x² + 1)⁶ [(x² + 1 + ω/√15)² + ω² x²] für A = S/√15 + ω X_k, alle k = 9–15, über den invarianten Raum span{e₀, e_k, s e₀, s e_k} mit a = 1/√15; ν± = ±ω/2 + √(1 + ω/√15 + ω²/4); Wolfram bestätigt das volle Polynom; Stufen der t₀ ≈ π vom Takt der zwölf übrigen Richtungen; bei ω = −1 Extra-Häufungen bei 4,55 und 5,95 offen | Erkundung (exakt) |
| r39.3 | H527 / Punkt 59 (k759) | Vierteldrehungen der 84 Nullteiler Q = exp((π/2) L(ẑ)), exp((π/2) R(ẑ)), ẑ = (e_i ± e_j)/√2; Kern 4-dim. bleibt fest; L(ẑ) hat Frequenzen 0 (4), 1 (8), √2 (4), Q unendliche Ordnung; für jedes k = 9–15 exakt W_k = Q_L(ẑ₁)Q_L(ẑ₂)Q_L(ẑ₃)·Q_R(ẑ₃)Q_R(ẑ₂)Q_R(ẑ₁), Länge 6, kürzer nicht; W_k² = H_S = L_k R_k | trägt |

Kern:
- Die Drehung durch die Zeit, deren Quadrat die Zeitumkehr des Umlaufs mit Seitenwechsel ist, ist ein Wort aus sechs Nullteiler-Vierteldrehungen (links dreimal, rechts dreimal rückwärts); sie lässt 14 Richtungen fest und dreht e₀ in e_k. Die Vierteldrehungen der Einheiten können sie nicht bilden (Punkt 55).
- Marcs Regel „Zeitumkehr erlaubt, wenn per Drehung aufhebbar“ (Punkt 7) hat damit einen exakten Träger in den Nullteilern. Gesetzt bleibt die Wahl der Erzeuger. Folgen für den OP5-Lauf nicht geprüft (W_k ist diskret, die stetige Fassung verkürzte den Lauf).
- Abweichungen von der Vorab-Notiz offen gesagt: Erwartung L³ = −L falsch (drei Frequenzen), Wortsuche bis Länge 6 statt 8, Basis-Vorzeichen strukturell statt drei Läufen. Nachträglich: L(ẑ), R(ẑ) vertauschen; der Links-Teil allein bewegt alle 16 Richtungen.

Guards unverändert; OP1–OP5, C5, C6/T2 offen (OP5 nicht geschlossen, kein Wert für Λ). Register v5.11.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt. Nächste Runde: v5-r40.
