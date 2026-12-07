# v5-r38: Der Umlauf mit Seitenwechsel und Drehungen durch die Zeit (H524, Punkt 55, H526)

Runde ohne eigene Rechnung. Festgehalten werden zwei Tests mit Vorab-Notiz vor der Rechnung (H524 1b7fc24, H526 d793a89) und Punkt 55 der Erkundung „Frames im flachen Vier-Sektoren-Bild“ (Punkte 54 und 56 sind die Einträge zu H524 und H526 in `Aufbau_Erkundung.md`), alle in PR #842 (gemergt ff8b9df). Register v5.9.0, v5.10.0 und v5.11.0 (v5-r28) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich). Rundentext: `rounds/v5_r38_round.tex` (Label `sec:v5-r38-side-switch-time-rotation`, Teile v5-r38.1 bis v5-r38.3).

Ordner: `notes/research/erkundung_flache_frames_sonden_2026_12_06/seitenwechsel_start_h524/` (k756), `zeitdrehung_op5_h526/` (k758), Punkt 55 als `k_grossgruppe.py` / `k_grossgruppe_b.wl` mit Ausgaben.

| Teil | Punkt / Test | Inhalt | Urteil |
|---|---|---|---|
| r38.1 | H524 / Punkt 54 (k756) | Umlauf mit Seitenwechsel am Start = L_k R_k (−1 auf e₀, e_k, nicht blind); in G_c = ⟨L_k, L_k′, R_k, R_k′⟩ (Ordnung 64) keine Vierteldrehung W_k in (e₀, e_k), Halbumlauf² ≠ H_S, keine Quadratwurzel; 200 Basis-Konventionen gleich | widerlegt |
| r38.2 | Punkt 55 (`k_grossgruppe`) | Gruppe aller 30 Vierteldrehungen = vorzeichenbehaftete Verschiebungen, Ordnung 2¹⁹; W_k nie darin (keine Verschiebung), H_S ohne Wurzel (256 Kandidaten je k) | Erkundung (exakt) |
| r38.3 | H526 / Punkt 56 (k758) | stetige Drehung ω X_k im OP5-Sonden-Lauf (e₈-Kern-Sonde): Median t₀ 2,40 → 1,72 bei ω = 1, kein Lauf bis 8 positiv; nachträglich ω = ½ 3–6 % bis 8 | widerlegt |

Kern:
- Die Zeitumkehr des Umlaufs mit Seitenwechsel ist L_k R_k, eine Spiegelung des Paares (e₀, e_k) von beiden Seiten; aus Vierteldrehungen lässt sie sich nicht als Hälfte einer Drehung durch die Zeit schreiben, weder mit den Kanten des Kreises (H524) noch mit allen 30 (Punkt 55).
- Die stetige Drehung durch die Zeit als Zusatzterm hält J im OP5-Lauf nicht positiv, sie verkürzt den Lauf (H526).
- Marcs Regel „Zeitumkehr erlaubt, wenn per Drehung aufhebbar“ (Punkt 7) findet in diesem Strang keinen Träger.

Guards unverändert; OP1–OP5, C5, C6/T2 offen (OP5 nicht geschlossen, kein Wert für Λ). Register v5.11.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt. Nächste Runde: v5-r39.
