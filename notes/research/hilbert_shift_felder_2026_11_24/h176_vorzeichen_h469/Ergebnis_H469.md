# Ergebnis H469 · Folgt das Vorzeichen von sin δ_CP in der Ein-Feld-Zeile H176 ohne S9 aus dem Bestand?

Datum 05.12.2026. Vorab-Notiz `Vorab_H469.md` (Kriterien und Urteilsregel unverändert). Rechnung `k699_h176_h469.py` (Python, Ausgabe `k699_out.txt`), Gegenprobe `k699b_gegenprobe.wl` (Wolfram, exakt, Ausgabe `k699b_out.txt`). **Kein Urteil festgelegt; Urteilsvorschlag unten.** Seed-Liste, Wiki, Übergabe nicht geändert.

Werkzeugwahl: Python für Basisvergleich, Massenfit und PMNS (Importe `k525_modell`, S8 aus k658/k659 wie in k698); Wolfram für die exakte Rechnung zu K1 (Koordinaten, Rest, Winkel in Bogenmaß-Exaktheit, Spiegelrelationen). Qiskit nicht eingesetzt (keine Quantenschaltung). Grenzen: Die Gegenprobe prüft nur die Richtungsgeometrie (K1) und die Spiegelrelationen, nicht die PMNS-Zahlen; die Herleitung von (s, sign δ_e) = (−1, −1) aus der Kette (k658) ist als Bestand übernommen.

## Befunde

### A (K1): Richtung gegen die Ebene des vollen Modells

Gemeinsame Basis: Frobenius-Skalarprodukt auf G_anti (i · reell antisymmetrisch, 3-dim). E1, E2 orthonormal (Ebene des vollen Modells, H261); K1, K2 orthogonal mit Norm² 2. u = (K1+K2)/√2 hat Norm² 2.

| Größe | Wert (Wolfram exakt / Python) |
|---|---|
| Koordinaten von u in (E1, E2) | (1, −√(2/3)) |
| Anteil außerhalb der Ebene, \|res\|²/\|u\|² | **1/6** (Winkel zur Ebene 24,0948°) |
| Richtung des Rests | rein die zyklische Richtung n = i(A01 + A02 + A12), ⟂ E1, E2 |
| Richtungswinkel der Projektion | a₁₇₆ = −arctan √(2/3) = **−39,2315°**, unabhängig von x |
| Z01 | a = −30° − φ/2 = −31,1338° |
| Differenz | −8,098° bei φ; **−9,232° im Limes φ → 0** |
| kleinster Rest der Einheitsrichtungen zu den sechs Stellungen (3 Kopien × ±, Z01) | **0,43870502774** (K1 verlangt < 1e-12) |

Die Richtung (K₁+K₂)/√2 entspricht keiner Lage a des vollen Modells, weder einer Kopie noch der Gegenrichtung noch Z11 (a = −30° + φ/2; Rest 0,4517). Die Abweichung geht nicht mit x → 0 gegen null (Winkel in der Ebene −9,23° bleibt, der Anteil außerhalb 1/6 bleibt). Die Ein-Feld-Form ist damit keine Stellung des vollen Modells, auch nicht in führender Ordnung der Richtung.

### B: Abbildung der Parameter und PMNS-Vergleich

Stärke: Ein-Feld tan x · \|u\| = 0,06337 (in der Ebene tan x √(5/3) = 0,05785); voll κ(φ) = 0,06463, κ(x_H176) = 0,07312 (H261: 2√(2/3) x = 0,07313). Das Verhältnis Ein-Feld (Ebene)/voll ist 0,791 bei x_H176 und 0,895 bei φ; es gibt keine Zuordnung x ↦ κ, die beide gleichmacht. x_H176 = 0,04478 liegt 5,7σ neben φ = 0,039577 (H176, Grenzen); eine Identifikation x = φ gilt nicht.

PMNS (Basis sd = +1; Spiegelung ändert \|U\|, J nicht):

| Stellung | s12 | s13 | s23 | sin δ | max\|ΔU\| gegen H176 |
|---|---|---|---|---|---|
| H176 Ein-Feld (x = 0,04478) | 0,30185 | 0,02229 | 0,49537 | +0,97708 | 0 |
| Projektion in die Ebene (a₁₇₆, κ_p) | 0,30185 | 0,02229 | 0,49537 | +0,97708 | 7,8e-16 |
| Voll Z01 bei x = 0,04478 | 0,29997 | 0,02511 | 0,49336 | +0,97737 | 9,1e-3 |
| Voll Z01 nativ (φ, Registerzeile) | 0,30405 | 0,02180 | 0,49449 | +0,97989 | 2,9e-3 |

Zwei Folgerungen: (i) Die Komponente außerhalb der Ebene (zyklische Richtung) ändert die PMNS-Größen nicht (Rest 8e-16, Massenfit absorbiert sie). Die Ein-Feld-Form ist physikalisch gleich der Stellung (a = −39,23°, κ_p) der Ebene; K1 ist also auch für diese wirksame Richtung verletzt (−9,2° Abstand zu Z01, nicht eine Kopie). (ii) Die Abweichung H176 gegen Voll Z01 bei gleichem x ist von erster Ordnung in x (max\|ΔU\| = 9,1e-3, 4,6e-3, 2,3e-3 bei x, x/2, x/4); sie hat dieselbe Größe wie die Abweichung zwischen der H176-Zeile und der Register-Zeile full model (Δ sin²θ₁₂ = −0,0022 gegen +0,0019; Δ sin²θ₁₃ +0,0005 gegen −0,0028; Δ\|sin δ\| −0,0028 gegen −0,0003).

### C: Vorzeichen von x unter B4 (t = 0), S6, S8 ohne S9

- (s, sd) = (−1, −1) ist exakt die komplexe Konjugation von (+1, +1) (P imaginär antisymmetrisch, Nhat reell): gleiche \|U\|, sin δ → −sin δ. Das gilt für die H176-Form wie für Z01.
- Die Winkel passen nur zu den Paaren mit Produkt s·sd = +1; (+1, −1), (−1, +1) geben sin²θ₁₂ ≈ 0,344 (anderer Zweig).
- **Das Produkt s·sd = +1 liefert der Winkelfit (Daten, Wahl κ = +tan x unter 16 Fällen in k373) und die Kette zusammen; der Absolutwert sd = −1 (also sin δ < 0) kommt nur aus der S8-Ablesung der Kette.** Die Abbildung (A) existiert nicht, sie kann ihn also nicht mitbringen.
- Die S8-Werte entstehen aus den Feldern der Kette (`fields_from(D15, NC[0])`, `sigma_of`, `phase_rel`, k658), die zu Z01 gehören. Für die Ein-Feld-Form gibt es keine solche Feldkonfiguration (Richtung außerhalb der Ebene). **Die Übertragung der S8-Ablesung auf die Ein-Feld-Form muss daher neu gesetzt werden; sie wird nicht hergeleitet. Das ist der Kern von K2.**
- Bedingt auf diese Übertragung: sin δ = −0,97708, δ = 257,709°, cos δ = −0,2129. Die Registerzahl „≈ 282°“ (= 360° − 77,7°) ist der Quadrant cos δ > 0; das Modell hat cos δ < 0 (Befund wie in H468).
- Die relative Zuordnung +tan x ↔ Z01 ist nur näherungsweise: die nächste Stellung ist die mit s = +1 (Rest 0,439), die Gegenrichtung hat 1,951.

### D: Gegenvorzeichen

- Spiegel R (0 ↔ 2): R K1 R = −K1, R K2 R = +K2 (Wolfram exakt), R Nhat(s_b) R = Nhat(−s_b), R C(ρ,d) R = C(ρ,−d). Der B2-Partner −R P R von +tan x · u ist tan x · (K1−K2)/√2 mit s_b = −1; gleiche Winkel (2e-16), sin δ → −sin δ (in F: −0,97708).
- tan x → −tan x bei festem sd und x → −x geben andere Winkel (sin²θ₁₂ = 0,344 bzw. 0,351, sin²θ₁₃ = 0,013 bzw. 0,0014). Ein Gegenvorzeichen von x ist deshalb kein Partner, sondern ein anderer Zweig. Das Gegenvorzeichen von sin δ bei gleichen Winkeln ist nur B2-Partner oder −G (= die S8-Wahl selbst).
- Für Z01 ist der Partner unter S6, S8, H263 nicht erreichbar (H449); für die H176-Form ist das nicht neu hergeleitet.

## Kriterien

- **K1: nicht erfüllt.** Es gibt keine Abbildung Ein-Feld-Form → Stellung des vollen Modells; Rest der Einheitsrichtungen 0,4387 (Wolfram exakt), in der Ebene allein −8,10° (−9,23° bei φ → 0), der Anteil 1/6 liegt außerhalb der Ebene. Weder exakt noch in führender Ordnung (Abstand bleibt bei x → 0).
- **K2: nicht erfüllt.** Das Vorzeichen von sin δ folgt nur mit der Übertragung der S8-Ablesung (−1, −1) als neue Lesart; die Abbildung bringt das Vorzeichen nicht mit. Das Produkt s·sd = +1 stammt aus dem Winkelfit.
- **K3: bedingt.** Mit der Übertragung ist sin δ = −0,977 < 0 (δ = 257,71°); ohne sie bleibt es offen (±, komplex konjugierte Zweige).
- **K4 (Kontrolle, zählt nicht): in der Größenordnung ja, in der Ordnung nein.** Die Abweichung der PMNS-Größen H176 gegen Voll Z01 (bis 9e-3 in \|U\|, 2–3e-3 in den Quadratwinkeln) hat dieselbe Größe wie H176 gegen Register-Zeile full model; sie ist aber von erster Ordnung in x, nicht höherer.

## Urteil

**widerlegt** (Vorab-Notiz vor der Rechnung; teilweise nicht blind). Der Urteilsvorschlag wird übernommen. K1 verletzt: Die Störrichtung (K₁+K₂)/√2 der Ein-Feld-Form liegt zu 1/6 ihrer Norm² außerhalb der Ebene des vollen Modells (zyklische Richtung), ihre Projektion hat a = −arctan√(2/3) = −39,23° und gehört nicht zur H263-Familie (−30° − x/2 + 120°k); kleinster Rest zu den sechs Stellungen 0,4387 (Wolfram exakt). Die Abweichung der PMNS-Größen ist erster Ordnung in x. K2 verletzt: (s, sign δ_e) = (−1, −1) ist die komplexe Konjugation von (+1, +1); das Produkt kommt aus dem Fit (Wahl κ = +tan x unter 16 Fällen in k373), der Absolutwert und damit sin δ < 0 nur aus der S8-Ablesung der Kette, die für die Ein-Feld-Form keine Feldkonfiguration hat. K3 nur mit dieser Übertragung (sin δ = −0,97708, δ = 257,71°; die Registerzahl „≈ 282°“ liegt im falschen Quadranten).
Folge: Die Ein-Feld-Zeile H176 ist kein Stand des vollen Modells, sondern ein nachträglich gewählter Fit-Kandidat (k373); ihr Vorzeichen ist ohne S9 offen. Die maßgebliche Zeile „δ_CP, full model“ trägt das Vorzeichen ohne S9 (H468). Vermerk für die nächste Runde: Ein-Feld-Zeile durch das volle Modell abgelöst; Quadrant „≈ 282°“ berichtigen (257,71°).
Hergeleitet: Abbildung und Rest der Richtungen, Konjugationsbeziehung. Gesetzt: Wahl κ = +tan x (k373, Fit). Nachträglich: Ebenen-Äquivalenz a = −39,23°, κ_p = 0,0578 (nur numerisch).
Seed-Liste **gleich** (6 Zahlen, 1 Bit, 9 Setzungen); ob S9 mit dem Vermerk fällt, entscheidet der Autor.

## Urteilsvorschlag

**Widerlegt** nach der Urteilsregel (K1 und K2 verletzt): keine Abbildung der Ein-Feld-Form auf eine Stellung des vollen Modells, das Vorzeichen von sin δ_CP der Zeile H176 bleibt ohne Übertragung der S8-Ablesung offen. S9 bleibt bis zur Entscheidung des Autors; Vermerk für die nächste Runde: „Ein-Feld-Zeile durch das volle Modell abgelöst“ (die Zeile H176 ist weder Stellung noch Grenzfall des vollen Modells; die Registerzeile full model trägt das Vorzeichen ohne S9, siehe H468). Entscheidung beim Autor.

## Hergeleitet / gesetzt / nachträglich

- **Hergeleitet:** Koordinaten von u in der Ebene (1, −√(2/3)), Anteil 1/6 außerhalb (zyklische Richtung), a₁₇₆ = −arctan √(2/3), Abstand zu Z01 (exakt); (−1, −1) = komplexe Konjugation von (+1, +1); Spiegelrelationen des B2-Partners; Unabhängigkeit der PMNS-Größen von der Komponente außerhalb der Ebene (numerisch 1e-15, nicht bewiesen).
- **Gesetzt / angepasst:** Richtung (K₁+K₂)/√2, Stärke tan x, x = 0,04478 (H176, k373; nachträglich nach 16 Fällen gewählt); S8-Ablesung (−1, −1) (Bestand der Kette, hier übertragen).
- **Nachträglich gefunden:** a₁₇₆ ≠ Z01 und der Anteil 1/6; die Registerzahl „≈ 282°“ ist 360° − 77,7° (siehe H468).
- Nicht blind: H261 entstand aus der Ein-Feld-Form, daher erwartete Zuordnung; sie trägt nicht.

## Seed-Liste-Bilanz

Bleibt 6 Zahlen, 1 Bit, 9 Setzungen (S9 nicht gesenkt). Kein Eintrag fällt weg; keine Änderung an `Seed_Liste.md`.

## Auffälligkeiten

1. Die Ein-Feld-Störung hat einen Anteil 1/6 in der zyklischen Richtung, der in H261 nicht vorkommt; er ändert das PMNS-Ergebnis nicht (Massenfit absorbiert ihn), ist aber der Grund, warum die Zuordnung nicht exakt ist.
2. Die wirksame Ein-Feld-Richtung a = −39,23° (= −arctan √(2/3)) ist nicht Teil der H263-Familie (−30° − x/2 + 120°k, ±180°).
3. Der B2-Partner kehrt in Konvention F (sd = +1) das Vorzeichen auf −0,977, in der Kette (sd = −1) auf +0,977 um.
