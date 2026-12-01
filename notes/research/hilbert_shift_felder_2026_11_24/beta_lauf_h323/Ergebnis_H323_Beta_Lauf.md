# Ergebnis H323: Ein Lauf von β_sym steht nicht im Bestand; er überlebt die Drift-Grenzen nur, wenn weder α noch die Massen an θ_W hängen

**01.12.2026. Vorab-Notiz `Vorab_H323_Beta_Lauf.md` (Commit 88edc1e, vor der Rechnung; teilweise nicht blind). Skript
`k546_test_h323.py`, Ausgabe `k546_out.txt`; Gegenprobe `k546b_gegenprobe.wl`, Ausgabe `k546b_out.txt`; Nachtrag `k546c_nachtrag.py`.
Status: K1 nicht erfüllt; K2: in den Kopplungen S1 und S3 jeder Lauf mit |x| ≥ 0,01 ausgeschlossen, in S2 nicht gebunden.
Urteil nach Vorab-Regel: trägt teilweise. Register unverändert, OP1 offen.**

Anlass, Autor am 01.12.2026: „wer sagt das es dort anhält? es könnte lediglich unsere aktuelle gemessene geschwindigkeit zu einem
zeitpunkt t!=0 sein.“

## Kontrollen
- Empfindlichkeiten numerisch und geschlossen gleich (sechs Stellen); Wolfram symbolisch, Reste 0.
- m_τ(β_sym) = 1777,134 MeV (Register). Zählpostulat: einzige Nullstelle 0,5494056410.
- x(G1) geschlossen −1,00731, aus Differenz −1,00723.
- Python und Wolfram stimmen in allen ausgegebenen Stellen überein.
- Das Modellalter ist 13,957 Mrd. Jahre statt der 13,8 der Vorab-Notiz (weil Ω_M0 = β² = 0,3018 gesetzt ist). Gerechnet wird mit dem
  Zeitanteil t/t₀; für die Raten je Jahr mit t₀ = 13,8 Mrd. Jahren. Der Unterschied von 1 % ändert kein Urteil.

## Ergebnis
| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K1 Bewegungsgleichung | Der Bestand hat keine Gleichung für β(t) mit Zeit-Zuordnung. Ausweg (b) aus r17.1 ist notiert, nicht gewählt; die archivierten Sätze (`prop:H0-tension`, `prop:saturation`) laufen in die Gegenrichtung; `thm:dark-offset` nennt den Versatz „permanent“ | Gleichung ohne neue Setzung | **nicht erfüllt** |
| A Empfindlichkeiten | d ln X/d ln β: γ_L +1,328; m_W/m_Z +0,297; sin²θ_W −2,063; sin 2θ_W −0,735; Ω_M und sin²θ₁₂ +2; m_τ +0,425; Maske +1,274 | – | blind, keine nahe null |
| B Laufraten heute | G1 x = −1,007; G3 +0,785; G4 +1; G5 −1 (bricht bei z = 0,658, dort β = 1); G2 nur Endpunkte (als Potenzgesetz x = +0,004) | – | – |
| C, S1 (g, v fest; α ∝ sin²θ_W) | Uhren: α̇/α = 1,2 bis 1,5·10⁻¹⁰/Jahr, das 10⁷-Fache der Grenze; Oklo: Δα/α = 0,2 bis 0,36 (10⁶-fach); Quasare 10⁵-fach | > 10-fach | G1, G3, G4, G5 **ausgeschlossen**; G2 im Grenzbereich (8-fach bei der CMB) |
| C, S2 (α, G_F fest) | keine der Grenzen hängt an β | – | **nicht gebunden** (alle Gesetze) |
| C, S3 (α, m_Z fest; v ∝ sin 2θ_W) | Uhren: μ̇/μ = 4 bis 5·10⁻¹¹/Jahr (5·10⁵-fach); Quasare 10⁴- bis 10⁵-fach | > 10-fach | G1, G3, G4, G5 **ausgeschlossen**; G2 verträglich |
| D größte Laufrate | S1: \|x\| < 6,7·10⁻⁸ (Uhren), 3,5·10⁻⁷ (Oklo). S3: \|x\| < 1,9·10⁻⁶ (Uhren). S2: keine Schranke | – | \|x\| ≥ 0,01 liegt in S1 um 1,5·10⁵, in S3 um 5·10³ darüber |
| E innere Verträglichkeit | Zählpostulat und ½ ln 3 enthalten keine Zeit; Ω_M = β² zu allen Epochen verlangt dβ/dt < 0 (r17.1), das erfüllen nur G1 und G5; G3 und G4 gäben bei z = 1 β² = 0,06 gegen Ω_M = 0,78 | – | nur G1 passt zu H96 bei allen Epochen |

## Warum es so ausgeht
1. **Der Weinberg-Winkel hängt steil an β.** Aus cot θ_W = γ_L folgt d ln sin²θ_W/d ln β = −2,06. Ein Lauf auf kosmischer Zeitskala
   (|x| von der Ordnung 1) verschiebt sin²θ_W heute um etwa 10⁻¹⁰ je Jahr. Hängt α daran (S1) oder hängen die Fermionmassen daran (S3),
   liegt das sieben beziehungsweise fünf bis sechs Größenordnungen über den Uhren-Grenzen. Die Grenzen sind aus dem Gedächtnis als
   Größenordnungen angesetzt; bei Abständen von 10⁴ bis 10⁷ hängt das Urteil nicht an ihrem genauen Wert.
2. **Übrig bleibt nur die Kopplung S2**, in der α und G_F fest sind und g genau so mitläuft, dass e = g sin θ_W konstant bleibt. Dann
   ändern sich nur m_W, m_Z und der neutrale Strom, und dafür gibt es aus der Vergangenheit keine Messung. Das ist eine eigene Setzung:
   Der Bestand sagt nur cot θ_W = γ_L und nichts darüber, was beim Lauf fest bleibt.
3. **Der Lauf selbst ist nicht hergeleitet.** Keines der Gesetze G1 bis G5 folgt aus dem Bestand. G3 und G4 brauchen die Zuordnung
   „Tiefe = kosmische Zeit“ (Setzung des Prüfers) und widersprechen H96 schon bei z = 1. G5 läuft bei z = 0,66 in β = 1. G1 ist per
   Bau mit der Expansionsgeschichte verträglich, sagt aber nichts Eigenes vorher: Es liest β aus Ω_M(z) ab.
4. **Ein laufendes β verträgt sich nicht mit dem Zählpostulat als Gleichung.** Dessen Summe hat genau eine Nullstelle und keine Zeit
   (H321). Läuft β, dann gilt das Zählpostulat nur heute, oder seine Eingaben (Gewicht 2, Casimir-Fläche) laufen mit. Dasselbe gilt
   für ½ ln 3. Die Übereinstimmung mit m_W wäre dann ein Zufall des Zeitpunkts: β liegt bei |x| ≈ 1 nur rund 18 Mio. Jahre im
   2σ-Fenster von m_W (0,13 % des Weltalters).

## Nachträglich (nicht im Kriterium, k546c)
- Unter G1 erreicht β bei z = 1,36 den Wert 0,9219, bei dem θ_e = 0 wird und H102 im Registerzweig keine Lösung mehr hat (H319). Die
  Massenformel der geladenen Leptonen gälte dann nur für z < 1,36. G1 steigt bis β = 0,9975 bei z = 11 und fällt danach, weil die
  Strahlung übernimmt (bei der Nukleosynthese β = 0,003).
- Unter G1 wären zur Oklo-Zeit sin²θ_W = 0,162 (heute 0,223), sin²θ₁₂ = 0,398 (heute 0,309) und m_τ = 1910 MeV (heute 1777). Dafür
  kennt der Prüfer keine Grenze aus der Vergangenheit; die Frage ist nicht geprüft.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (blind):** die Empfindlichkeiten des β-Blocks; die Drift je Kopplung; die größten zulässigen Laufraten; dass von den
  fünf Gesetzen nur G1 zu H96 bei allen Epochen passt.
- **Gesetzt (Prüfer):** die Laufgesetze G1 bis G5 samt Zeit-Zuordnung; die drei Kopplungen; die Grenzen als Größenordnungen; flaches
  ΛCDM mit Ω_M0 = β².
- **Nicht blind:** dass S1 und S3 um viele Größenordnungen scheitern (vorab überschlagen); K1 (aus dem Vorwissen bekannt).
- **Nachträglich:** Bruch von H102 unter G1 bei z = 1,36; Werte zur Oklo-Zeit.

## Bilanz der Setzungen (H319 bis H323)
| Test | gesetzt | hergeleitet | wohin die offene Wahl wandert |
|---|---|---|---|
| H319 | Höhenlinie r70, Zählregel | c frame-fest; Grenzfälle β → 0, 1 | Halte-Gesetz für M fehlt |
| H320 | Fortsetzung von J auf 𝕊 | D_θ hat keinen J-ungeraden Erzeuger | kein Halte-Gesetz in D_θ |
| H321 | – (Erkundung) | β als Summe über Spins, ohne Zeit | β ist dort keine Geschwindigkeit, die gehalten werden müsste |
| H323 | Laufgesetze, Kopplungen | Lauf nur in S2 nicht ausgeschlossen | „β läuft“ bräuchte vier neue Setzungen: Bewegungsgleichung, Zeit-Zuordnung, Kopplung S2, Zählpostulat nur heute |

Das Ziel selbst (β_sym = 0,5494 als fester Wert) ist eine gesetzte Eingabe (Zählpostulat). Die Frage „hält es dort an?“ entsteht nur in
der Lesart von β als Geschwindigkeit; im Zählpostulat ist β eine zeitlose Zahl. Die Idee des Autors ist damit weder bewiesen noch
widerlegt: Sie ist möglich, kostet aber vier Setzungen und liefert keine neue Zahl.

## Lesart und Weggabel (Entscheidung beim Autor)
1. **Bei Ausweg (a) bleiben (Empfehlung):** β_sym ist fest, Ω_M = β² gilt nur heute (H96 wie im Register). Nichts ändert sich.
2. **Ausweg (b) als Postulat der Alternativlesart:** β² = Ω_M(z) mit Kopplung S2. Neue Setzungen wie oben; H96 würde von einer
   Vorhersage zu einer Definition, und H102 gälte nur für z < 1,36. Nur mit Freigabe.
3. **Strang anhalten** und die Frage erst wieder aufnehmen, wenn die Feldgleichung eine Zeit-Zuordnung der Tiefe hergibt.

Register `register_v5_8_0.json` unverändert. OP1 bleibt offen.
