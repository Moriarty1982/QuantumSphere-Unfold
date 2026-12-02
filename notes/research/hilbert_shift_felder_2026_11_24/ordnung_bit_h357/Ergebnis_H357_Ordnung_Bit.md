# Ergebnis H357 (k585): Die Ordnung der Neutrinomassen ist keine eigene Wahl

Stand 02.12.2026. Vorab-Notiz `Vorab_H357_Ordnung_Bit.md` (Commit bee0dc7, vor der Rechnung). Skript `k585_test_h357.py` (ein Lauf),
Gegenprobe `k585b_gegenprobe.wl`. Wörterbuch: Register-Modell k525. Register unverändert.

**Urteil: trägt.** K1, K2 und K3 sind erfüllt. **Seed-Liste: B3 (Ordnung) fällt weg, 3 → 2 Bits.** Zugleich trage ich eine Setzung nach,
die in der ersten Fassung der Liste fehlte (S11, N̂ reell, H173); sie ist nicht neu, sondern war nicht mitgezählt.
Stand danach: 7 Zahlen, 2 Bits, 11 strukturelle Setzungen.

## Ergebnis

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A Spektrum | Bei K = ⅔ ist die Ordnung auf 88,5 % des Kreises normal. Invertiert ist sie nur in drei Fenstern von je 13,75° um 60°, 180°, 300° (Grenzen 53,1244° und 66,8756°). Alle Punkte π/6 ± φ und π/12 ± φ sind normal. Die nächste Grenze liegt 10,2 φ vom Re-Baum und 16,8 φ vom Im-Baum. Für K zwischen ⅓ und 1 wechselt die Ordnung am Punkt π/6 − φ nie. | K1: vier Punkte normal, Grenze ≥ 3 φ | erfüllt |
| B Zuordnung | Das charakteristische Polynom von N̂ ist exakt ∏(x − r_k); die Eigenwerte sind die Brannen-Wurzeln (Python-Rest 9·10⁻¹⁶, Wolfram symbolisch null), für beide s_b. Die Spalte gehört also fest zu ihrer Masse. | K2: Rest < 10⁻¹² | erfüllt |
| C physikalisch | Am Registerpunkt und in allen 8 Kombinationen, die θ₁₂ und θ₁₃ exakt treffen, sitzt der kleinste Elektron-Anteil (0,022) bei der größten Masse, und das enge Paar ist das leichte. | K3: 9 von 9 | erfüllt |

## Warum es trägt

Invertiert hieße: zwei fast gleiche schwere Massen. In der Brannen-Form gibt es das nur nahe δ = 60° (zwei gleiche Wurzeln), weit weg
von beiden Bäumen. Wer die Bäume π/6 und π/12 mit einem Versatz der Größe φ setzt (S3) und K = ⅔ (Z2), hat die normale Ordnung
schon mitgesetzt; das Vorzeichen des Versatzes und sogar ein Tausch der Sektoren ändern daran nichts. Die Zuordnung der Mischungsspalten
zu den Massen ist durch den Bau von N̂ fest.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet:** normale Ordnung aus Z2 (K), Z3 (φ, nur die Größenordnung) und S3 (Bäume mit Versatz); Zuordnung Spalte ↔ Masse aus dem Bau von N̂.
- **Gesetzt (geht ein):** S3, Z2, und dass N̂ reell aus den Wurzeln gebaut wird (H173). Letzteres stand nicht in der Seed-Liste und wird als S11 nachgetragen.
- **Nicht blind:** die Ordnung am Punkt π/6 − φ (H227). Blind waren die Grenzen δ*, die Punkte π/6 + φ und π/12 ± φ, die Unabhängigkeit von K und Teil B, C.
- **Nachträglich:** Ein reelles N̂ (b² ≥ 0) gibt es nur für δ innerhalb von 30° um 0°, 120°, 240° (die Hälfte des Kreises). Die invertierten
  Fenster liegen ganz außerhalb; dort hat N̂ gar keine reelle Form. Der Re-Baum π/6 liegt genau auf dem Rand (b = 0), π/6 + φ schon
  außerhalb: das ist die bekannte Zweigwahl aus H245 (π/6 − φ folgt aus „N̂ reell“).

## Prüfungen und Grenzen

Python und Wolfram stimmen überein (Grenzen auf alle angegebenen Stellen, Polynom-Identität exakt). Teil C ist nur in Python gerechnet;
die Mischungsrechnung dahinter ist in k574b unabhängig bestätigt. Die Messung hat die Ordnung noch nicht entschieden; der Test sagt, dass
das Modell keine Wahl hat. Eine gemessene invertierte Ordnung würde also nicht ein Bit umlegen, sondern S3 oder die Brannen-Form treffen.
Qiskit nicht geeignet (keine Schaltung).

## Seed-Liste

Gesunken: B3 gestrichen. Nachgetragen (Buchführung, keine neue Setzung): S11 „N̂ reell aus den Wurzeln (H173)“; zu prüfen bleibt, ob S11
mit S4 (Lage ⇔ SÂ) zusammenfällt. Netto: 20 → 20 Einträge, davon einer echt weniger und einer ehrlicher gezählt.

## Nächster Schritt (mit dem Autor vereinbart)

Gewichte des HC (S10) aus der Feldgleichung, mit den Ergebnissen von H356 (glatte Zählregel = faire HC-Kette).
