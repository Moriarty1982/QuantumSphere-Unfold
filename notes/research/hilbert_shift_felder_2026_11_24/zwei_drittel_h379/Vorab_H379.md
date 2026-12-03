# H379 · Sind K = ⅔ (Koide, Z2) und λ = ⅔ (Anteil, Z4) dieselbe Aussage? Vorab-Notiz

03.12.2026, vor der Rechnung. Auftrag: Wahl des Autors auf der Karte „H379: λ = ⅔ gleich K = ⅔?“. Rechnung k607.
Seed-Einträge, die der Test senken könnte: **Z2** (K = ⅔) oder **Z4** (λ = ⅔).

## Frage
Die Seed-Liste führt zwei gesetzte Zahlen mit demselben Wert ⅔: K = Σm/(Σ√m)² (Z2, Kern bei 45°, H247) und den Anteil λ der Kopien am Feld
(Z4, H261: straffer Rahmen Σ w_k w_kᵀ = (3/2)·𝟙, u = (2/3)·Σ o_k w_k; gesetzt ist die Anteils-Lesart „Massen sehen o, Ströme c = ⅔ o“).
Haben beide denselben Ursprung, so dass eine Zahl aus der anderen (oder aus einer gemeinsamen Struktur des Bestands) folgt?

## Vorwissen geprüft
- H247 (`spin_lift_kreis_h247/`): Brannen δ = θ/2; Kern bei 45° aus den Daten (K = ⅔), gesetzt.
- H261 (`staerke_anteil_h261/`): Faktor ⅔ aus dem straffen Rahmen der drei Kopien (exakt); gesetzt die Anteils-Lesart; H255: Anteils-Lesart für N̂ scheitert (55σ).
- H290 (`komplexe_sprache_h290/`): (F/√2)³ = −1 für jedes δ genau dann, wenn der Kern bei ±45° steht (Umformulierung von K = ⅔).
- H317, H322 (`zeit_tausch_stoss_h317/`, …): K = ⅔ unter dem Tausch als Lesart fest (T1), kein Grund.
- H347 (`rueckwaerts_seed_h347/`): rückwärts K = 0,66666446 ± 0,00000508 (−0,43σ), λ = 0,7083 ± 0,0561 (+0,74σ).
- Keine frühere Rechnung verbindet beide ⅔ (Suche nach „Rahmen“ und „Koide“ in den Ergebnis-Notizen).

## Ansatz und Teile
Notation: N Kopien w_k (Einheitsvektoren eines straffen Rahmens im ℝ^d, Σ w_k w_kᵀ = (N/d)·𝟙), √m_k = A(1 + r·w_k·û), Kernwinkel θ mit
tan²θ = Normquadrat des Dublettanteils / Normquadrat des Kernanteils.
- **A (exakt):** λ(N, d) aus dem Rahmen und K(N, d, θ) in geschlossener Form; Vergleich in der Ebene (d = 2, ℤ_N-Kopien, N = 3 … 8) und in
  höheren d (Simplex N = d + 1, d = 2 … 5).
- **B (Brücke):** Kandidaten für eine gemeinsame Herkunft: (B1) Dublettanteil der Basisvektoren der Kopien gegen Dublettanteil des √m-Vektors;
  (B2) Äquivalenz „K = λ“ ⇔ Bedingung an θ; (B3) H290-Form (F/√2)³ = −1 gegen die Rahmenkonstante.
- **C (Daten, Bericht):** λ_rück − K_rück gegen 0 (nur Verträglichkeit, keine Herleitung).

## Kriterien (vor der Rechnung)
- **trägt:** Eine Identität des Bestands verknüpft θ mit dem Rahmen so, dass θ = 45° (also K = ⅔) aus dem Rahmen bzw. der Anteils-Lesart folgt,
  oder λ = ⅔ aus K = ⅔, ohne neue Setzung. Dann fällt Z2 oder Z4.
- **trägt teilweise:** K und λ haben eine gemeinsame Struktur (gleicher Wert für alle N in der Ebene bei θ = 45°), aber θ = 45° bleibt gesetzt; Zahl gleich.
- **widerlegt:** Keine gemeinsame Struktur; die Werte stimmen nur bei N = 3, d = 2 überein (Zufall des Zahlenwerts).

## Erwartung (offen: Teil A nicht blind)
Auf Papier: λ = d/N, K = 1/(N cos²θ). Bei θ = 45° ist K = 2/N, also K = λ genau für d = 2, dort für jedes N. „K = λ“ ist dann gleichbedeutend
mit θ = 45° und nicht mehr. Erwartet: **trägt teilweise**, Seed-Zahl gleich. Blind sind die Abzählungen in höheren d und die Brückenkandidaten B1, B3.

## Werkzeuge
Hauptrechnung Wolfram (`k607_zwei_drittel.wl` → `k607_out.txt`), exakt. Gegenprobe Python durch einen unabhängigen Subagenten
(`k607b_gegenprobe.py` → `k607b_out.txt`). Qiskit nicht einschlägig.
