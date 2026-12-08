# v5-r46: Richtung des Takts und der Kreuzterm X (Punkte 81–89, H537)

Runde ohne eigene Rechnung. Festgehalten werden ein Test mit Vorab-Notiz (H537, trägt teilweise) und acht Erkundungen ohne Vorab-Notiz (Punkte 81 bis 88) in der Erkundung „Frames im flachen Vier-Sektoren-Bild“ (`notes/research/erkundung_flache_frames_sonden_2026_12_06/Aufbau_Erkundung.md`, Punkte 81 bis 89), alle am 08.12.2026. Register v5.9.0, v5.10.0, v5.11.0 und v5.12.0 (v5-r43) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich). Rundentext: `rounds/v5_r46_round.tex` (Label `sec:v5-r46-kick-direction-cross-term`, Teile v5-r46.1 bis v5-r46.9).

Ordner (unter `notes/research/erkundung_flache_frames_sonden_2026_12_06/`): `wahl_muster/` (Punkt 81), `warum_m/` (Punkt 82, Tunnel-Thread), `familie_sab/` (Punkt 83), `rueckwirkung_a3/` (Punkt 84, Tunnel-Thread), `hin_rueck/` (Punkt 85), `kreuzterm_x/` (Punkt 86), `gegenprobe_phase/` (Punkt 87), `rest_x/` (Punkt 88), `kegel_richtung_h537/` (H537, Punkt 89, k769).

| Teil | Punkt | Inhalt | Urteil |
|---|---|---|---|
| r46.1 | 81 | Muster der Wahlregel aus H534: ΔJ = τ_k (w₀ − w_k)/4 exakt (Wolfram), die Regel ist ein Gewichtsvergleich (1839 von 1845 Takten); reines S-Modell ab Takt 1 gibt dasselbe Muster in 96 %; Takt 1 und 2 drehen die Start-Sonde B (zweimal W_B = H_S); zwei Familien nach S[A, B] = ∓1, Kern-Anteil θ ordnet die Muster | Erkundung (exakt für Gewichtsvergleich, Familien numerisch) |
| r46.2 | 82 | „Größtes m“: m = min_t J(t) unter S exakt, also Maximin-Regel (Umdeutung); Wahl nach m = Wahl nach kleinster Amplitude in 62 %, „kleinste Amplitude“ gleich gut; Lauf der Regel nicht hergeleitet | Erkundung (Tunnel-Thread) |
| r46.3 | 83 | 21 Symmetrien (7:3) bilden jedes W_k auf ein W_k′ ab, Lauf äquivariant, drei Bahnen der 49 Startpaare (21 mit S = −1, 7 CD, 21 mit S = +1); K kehrt zurück in 91/15/1 %; Gegenversuch Richtung | Erkundung (exakt: Symmetrie, Bahnen; numerisch: Muster) |
| r46.4 | 84 | Rückwirkung a³ = λJ/t (Setzung, L1): J erreicht 0 in keinem von 105 Läufen bis t = 32, ohne Takt und ohne Wahlregel; Mechanismus (Zeno-artige Sperre) Lesart; kein Bounce, kein Wert für Λ | Erkundung (numerisch, Tunnel-Thread) |
| r46.5 | 85 | Takt 2 als W_B⁻¹: Kegel schon nach Takt 2 in 87 % (R* im Median 5 Takte); W_B⁻¹ = W_B·H_S und m_ε exakt; X < 0 in 99–100 % numerisch; CD-Paare nie | Erkundung (exakt: Zerlegung; numerisch: Anteile) |
| r46.6 | 86 | X = 4 Re⟨P, C̄Q⟩ und Startformel J′(T₀) = −S[B,8] Re(u_B* u₈)/(2√15) exakt; Hauptterm −(7/15) Re(P₀* Q₈) negativ in 99–100 %; Vorzeichen über zwei Takte numerisch | Erkundung |
| r46.7 | 87 | Gegenprobe mit gespiegelter Startphase: Hauptterm kehrt um (klein), X nicht (S = ±1: 100 % negativ); mit R* Kegel nach Takt 2 in 76 %, Median 2 Takte | Erkundung (nachträglich, numerisch) |
| r46.8 | 88 | Rest von X: Spalte 1 (Bahn und Takt-Zeiten) entscheidet bei gespiegelter Phase; Mittel über Drehwinkel −227/13500 (S = −1), −193/13500 exakt; Vorzeichen an die Zeiten gebunden | Erkundung (numerisch, Mittel exakt) |
| r46.9 | H537 / 89 | Regel R_dir (Richtung des zweiten Takts aus Startphase und Bahn), Saat 541 (256 Läufe): K1 knapp verfehlt (74,2 % gegen 75 %), K2 erfüllt (100 %), K3 erfüllt (105/105, 77 %); Saat 542 nachträglich alle drei | trägt teilweise |

Kern:
- **Hergeleitet (exakt):** ΔJ-Formel und Gewichtsvergleich (81), m = min_t J(t) (82), Symmetrien und Bahnen (83), W_B⁻¹ = W_B·H_S, m_ε, X = 4 Re⟨P, C̄Q⟩, Startformel, Mittel −227/13500 (85, 86, 88). **Numerisch:** alle Anteile, Mediane, Familien, Muster, die Übertragung des Vorzeichens über zwei Takte, das Fenster der Takt-Zeiten (81 bis 89). **Nachträglich gefunden:** Punkte 87 und 88, die Regel R_dir (aus den Saaten 534–539 abgelesen, in H537 nur mit frischer Saat 541 geprüft), Saat 542. **Gesetzt:** Wahlregeln, Δ = π/2, Erzeuger W_k, die freie Richtung W_k⁻¹, die Rückwirkung a³ = λJ/t mit λ (L1), Klasse B.
- Die Richtung des zweiten Takts wirkt bei gleichem ΔJ nur über das Vorzeichen des Kreuzterms X; X < 0 ist die von der Startauswahl (H > 0) gesetzte Phase des Kern-Anteils (Spalte 2) plus Bahn und Takt-Zeiten (Spalte 1), kein Gesetz der Dynamik. Mit der Rückwirkung a³ = J/t hält der Pfeil ohne Takt, aber mit einer neuen Setzung. „Die Natur wählt so“ bleibt Lesart; J beschränkt, kein Wert für Λ.
- Punkte 82 und 84 kommen vom Tunnel-Thread (PR #882).

Guards unverändert; OP1–OP5, C5, C6/T2 offen (OP5 nicht geschlossen, kein Wert für Λ). Register v5.12.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt. Nächste Runde: v5-r47; nächste freie Nummern ab H538, k770 (gegen main und offene Zweige prüfen).
