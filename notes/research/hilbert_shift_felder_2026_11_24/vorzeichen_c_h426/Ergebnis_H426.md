# H426 · Legt der Bestand c > 0 fest? Ergebnis

04.12.2026. Vorab: `Vorab_H426.md` (Commit 61e654ad). Rechnung `k656_vorzeichen_c_h426.py` → `k656_out.txt`, Gegenprobe Wolfram
`k656b_gegenprobe.wl` → `k656b_out.txt` (Commit 8fa53f40).

**Urteil: trägt teilweise.** Das Ergebnis der Kette H422–H425 hängt nur am Vorzeichen von δ bezüglich der Zeit-Einheit I = sign(c)·R(e₈),
nicht an sign(c) allein. c > 0 ist damit keine eigene Wahl. Das Bit fällt mit dem Vorzeichen des Im-Baums in S3 zusammen, ist aber nicht
hergeleitet. Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen).

## T1 Vier Welten (alle 1344 (N)-Fälle gleich)
In beiden Fenstern ist U₀ die schwerste Generation. Umlaufsinn wie in H425 T1.

| Welt | Wort | Kernwinkel ψ | cos² | Treffer cos² = ½ |
|---|---|---|---|---|
| c > 0, δ_R ∈ (0°, 60°) | (U₀U₁)U₂ | 60° − δ | (cos δ + √3 sin δ)²/4 | ja, δ_R = +15° |
| c > 0, δ_R ∈ (−60°, 0°) | (U₀U₁)U₂ | 60° − δ | (cos δ + √3 sin δ)²/4 | nein |
| c < 0, δ_R ∈ (0°, 60°) | (U₀U₂)U₁ | 120° − δ | (cos δ − √3 sin δ)²/4 | nein |
| c < 0, δ_R ∈ (−60°, 0°) | (U₀U₂)U₁ | 120° − δ | (cos δ − √3 sin δ)²/4 | ja, δ_R = −15° |

|Kern| = 1, Rest außerhalb des Kerns 0 in allen Welten.

## T2 Lesart bezüglich I
- Mit δ_I = sign(c)·δ_R gibt es den Treffer genau bei δ_I = +15°, in beiden Welten mit sign(δ_I) > 0. Bei sign(δ_I) < 0 gibt es in keiner
  Welt einen Baum. Gleiche sign(δ_I): cos² stimmen auf 8·10⁻¹⁶ überein.
- (c, δ) ↦ (−c, −δ) mit k ↦ −k ist eine Symmetrie der Kette: gleiche Ordnung nach Umbenennung (161 280 Vergleiche), Abweichung cos² 10⁻¹⁵,
  |Kern| 3·10⁻¹⁶, Rest 0; ψ ↦ 180° − ψ (gespiegelt). Das ist die Konjugation aus H419.
- Wolfram bestätigt Formeln, Treffer bei ±15° und Symmetrie symbolisch, nur im kanonischen Fall (e₁, e₂, e₄).

## T3 Was der Bestand über sign(δ_I) sagt (Pfade relativ zu `hilbert_shift_felder_2026_11_24/`)
- `s6_s7_eine_wahl_h404/Ergebnis_H404.md` Z. 19, 55: I = sign(c)·R(e₈); Z. 21: c > 0 als Zweig.
- `delta_cp_vorzeichen_h325/Ergebnis_H325_Delta_CP_Vorzeichen.md` Z. 34–38: G = −I·H, im Spiegelzweig ist −I die positive Einheit, Phase
  bezüglich I gleich −θ/2.
- `zeitrichtung_dtheta_h327/Ergebnis_H327_Zeitrichtung_Feldgleichung.md` Z. 35: positive Frequenz bei c > 0 mit I = R(e₈).
- `lage_delta_ein_bit_h419/Ergebnis_H419.md` Z. 21, 27, 36: (δ, s) ↦ (−δ, −s) ist die Konjugation, das globale δ-Vorzeichen hängt an i.
- `../Seed_Liste.md` B2 (Vorzeichen δ_CP, gesetzt über H325), S3 (Bäume, H425-Zusatz), S6.
Keine Stelle legt sign(δ_I) aus S6 allein fest: S6 bindet δ an I, setzt aber nicht, auf welcher Seite von I der Im-Baum liegt.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** sign(c) fällt heraus. Die Kette sieht nur sign(δ_I), und die Konjugation (c, δ) ↦ (−c, −δ) ist exakt eine Symmetrie.
  Das Klammerungs-Bit aus H422/H425 und das Vorzeichen des Im-Baums bezüglich I sind dasselbe Bit.
- **Neu und genauer als H425:** Mit der Lesart „Ankunft“ (schwerste zuerst, dann der Zeit nach) gibt die Kette nur δ_I = +π/12, nie −π/12.
  Die Kette wählt also das Vorzeichen des Baums bezüglich I, sobald man die Lesart annimmt.
- **Gesetzt bleibt:** die Lesart „Ankunft“ selbst bzw. gleichwertig sign(δ_I) > 0 (Teil von S3). Die Kopien-Lesart der Masse (H422).
- **Nicht blind:** Die Erwartung „nur sign(δ_I) zählt“ stand in der Vorab-Analyse. Offen und durch die Rechnung entschieden war nur, ob die
  Kette bei δ < 0 den Baum −π/12 trifft. Sie trifft ihn nicht.

## Seed-Liste
Gleich (7/2/9). S3 präziser: „Vorzeichen des Im-Baums bezüglich I ⇔ Klammerungs-Bit mit Lesart ‚Ankunft‘ (H426); sign(c) fällt heraus.“
S6 präziser: „sign(c) ist unter der Kette Konvention (H426, Konjugation H419).“

## Offen und mögliche nächste Schritte
- Ob sign(δ_I) des Im-Baums mit dem Vorzeichen von δ_CP (B2) zusammenhängt. Beide sind Vorzeichen einer Phase bezüglich derselben
  Einheit I (H325). Fallen sie zusammen, würde ein Bit wegfallen (Bits 2 → 1), sofern das hergeleitet ist.
- Die Lesart „Ankunft“ begründen (warum die Kette bei der schwersten Generation beginnt und der Zeit folgt).
- H418–H426 sind noch in keiner Companion-Runde (nächste v5-r19).
