# Vorab H451 (k681): Folgt die Versatz-Lesart (Kopplung an Δo) aus S3 und der Anteils-Lesart von Z4?

**Datum:** 05.12.2026, vor der Rechnung festgeschrieben. **Auftrag:** Marc, Karte „Erst Versatz gegen Kraft klären“ nach H450.
**Seed-Liste:** Der Test kann B1 senken, und zwar über H450: Folgt die Δo-Lesart, ist K5 aus H450 nachgeholt, und B1 ist eine reine
Doppelzählung zu Z5 (dann 7 Zahlen, 0 Bits, 9 Setzungen nach Entscheidung des Autors). Er kann keine Zahl erhöhen.

## Ausgangslage
H261 kennt drei Kopplungen der θ₁₂-Störung an die Kopien o_k(δ) = cos(δ + 2πk/3), mit δ_Vak = π/6 − x und δ_Baum = π/6:
- **Versatz** (Sehne) Δo = o(δ_Vak) − o(δ_Baum), Lage −30° − x/2.
- **Kraft** F = −∂V/∂δ · ∂o/∂δ am Vakuum mit V = cos 6δ (in H261 gesetzt), Tangente am Vakuum, Lage −30° − x.
- **Knotenkopie** (F3, H255) bzw. Strom-Lesart aus H258: x·∂o/∂δ am Baum, Tangente am Baum, Lage −30°.

In H450 sind alle drei in der Ebene; sie unterscheiden sich nur in der Lage (bis 2,3°) und in dritter Ordnung in der Stärke.

## Hypothese
Die Anteils-Lesart von Z4 (H261: „Ströme sehen den Anteil c_k = (2/3)·o_k“) macht die Störung zu einer **affinen** Funktion der
Kopien-Amplituden des Vakuums. S3 (Bäume mit gemeinsamem Versatz) legt den Baum als ungestörten Bezug fest: bei δ_Vak = δ_Baum keine
Störung. Mit der S₃-Äquivarianz (H258) bleibt dann genau P = λ·L(Δo); Kraft und Knotenkopie sind keine affinen Funktionen von o(δ_Vak)
und brauchen je eine weitere Eingabe (V = cos 6δ bzw. Ableitung an einem festen Punkt).

## Vorwissen geprüft
- H255 (Knotenkopie F3), H258 (`kopien_freiheitsgrad_h258`: Kopplung P = λ·L(o − o_Baum) als Hypothese, C5: ganzes o zerstört den Massenfit;
  Vorschlag „Kopplung an den Noether-Strom des Kopienkreises“), H261 (`staerke_anteil_h261`: Versatz/Kraft/Knotenkopie, V = cos 6δ nur für Kraft
  gesetzt; Anteils-Lesart gesetzt), H263, H450 (`ebene_b1_h450`: K5 verfehlt), Seed-Liste (Z4, Z5, S3).
- **Nicht blind:** K1 und K2 sind weitgehend analytisch (Fourier-Gehalt, Schur). **Blind/neu:** K4 (Baum-Abweichung bei Kopplung ans ganze o,
  exakt bei x = 0) und die Prüfung, ob Kraft oder Knotenkopie unter einer Lesart doch affin in o sind.

## Rechnung
- `k681_versatz_kraft_h451.py` → `k681_out.txt` (k475/k478/k525-Maschinerie importiert); `k681b_gegenprobe.wl` → `k681b_out.txt` (Wolfram, exakt).
- **A:** Ist F(δ) bzw. N(δ) = (π/6 − δ)·∂o/∂δ|_Baum als Funktion von δ in der Form M·o(δ) + b darstellbar (M 3×3, b fest)? Fourier-Zerlegung
  über δ ∈ [0, 2π) bzw. kleinste Quadrate über ein Intervall um π/6; exakt in Wolfram (Harmonische ≠ 1 ⇒ nicht affin).
- **B:** Raum der affinen, S₃-äquivarianten P(o) mit P(o_Baum) = 0: Dimension je Zuordnung (erwartet 1, gleich L(Δo)).
- **C:** Kopplung ans ganze o (P = λ·L(o), keine Subtraktion) bei x = 0: weicht der Baum ab (θ₁₂, θ₁₃, θ₂₃, δ_CP gegen TM1 aus S3/S11)?
- **D:** Kontrolle: Versatz Z01 reproduziert H261 V1 (Lage −31,1338°, κ 0,064625).

## Kriterien (vor der Rechnung)
- **K1** Kraft und Knotenkopie sind nicht affin in o(δ_Vak) (exakt: Fourier-Anteil außerhalb der ersten Harmonischen ≠ 0, bzw. Restfehler > 10⁻⁶).
- **K2** Affine äquivariante P mit P(o_Baum) = 0: je Zuordnung eindimensional, gleich L(Δo).
- **K3** Am Text: Anteils-Lesart in Z4/H261 ist linear in o; V = cos 6δ und die Knotenkopie-Regel stehen in keiner Zeile der Seed-Liste.
- **K4** Kopplung ans ganze o verletzt S3 (Baum bei x = 0 nicht TM1; Abweichung > 1σ in einem Winkel oder Massenfit scheitert).

## Urteil (Regel)
- **trägt:** K1–K4 erfüllt. Die Δo-Lesart folgt aus Z4 (Anteils-Lesart) und S3; K5 aus H450 ist nachgeholt; Vorschlag an den Autor: B1 streichen.
- **trägt teilweise:** K2–K4 erfüllt, K1 nicht (Kraft oder Knotenkopie doch affin in o): dann bleibt eine Wahl unter affinen Kopplungen, die benannt wird.
- **widerlegt:** K2 oder K4 nicht erfüllt (affine Kopplungen mit P(o_Baum) = 0 mehrdimensional, oder ganzes o mit S3 verträglich).
- Ist das Ergebnis analytisch vorab klar, sagt die Ergebnis-Notiz das offen (Bereinigung der Buchführung, keine neue Herleitung).
