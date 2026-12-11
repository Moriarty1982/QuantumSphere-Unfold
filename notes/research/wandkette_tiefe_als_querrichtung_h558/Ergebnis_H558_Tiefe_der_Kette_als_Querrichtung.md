# Ergebnis H558 (k827): Die Tiefe der Wandkette als dritte Querrichtung der Feldgleichung, Frequenz ω frei

Stand 11.12.2026. Vorab-Notiz: `Vorab_H558_Tiefe_der_Kette_als_Querrichtung.md` (vor der Rechnung committet). Rechnung
`k827_test_h558.py` (64 von 64 Prüfungen bestanden, erster Lauf ohne Änderung), Gegenprobe `k827b_gegenprobe.wl`, Ausgabe
`k827b_out.txt` (Wolfram, exakt, stimmt überein). Überwiegend nicht blind, wie vorab gesagt.

## Urteil: nur umbenannt (zählt nach der Vorab-Regel als widerlegt)
H558a erfüllt, H558b nicht erfüllt (die reine Skalierung c3 gilt), H558c damit gegenstandslos.

## Ergebnis
**Teil a (blind, erfüllt).** Mit drei Querrichtungen gilt exakt (M² − μ₁)(M² − μ₂) = 0 mit μ₁ = ω² − κ₃²/4 (zwölffach) und
μ₂ = ω² + 3κ₃²/4 (vierfach), κ₃² = K_ρ² + K² + K_perp². Das gilt für das assoziative Tripel (e₁, e₂, e₃) genauso wie für nicht
assoziative (e₁, e₂, e₄), (e₁, e₂, e₅), (e₁, e₃, e₆) und 24 zufällige Tripel; der Assoziator ändert nichts. Auf U (Spur 12, ganz in den
Richtungen, P_U·C = 0) steht wieder die Wandalgebra: M|_U = ω·J_m + (κ₃/2)·I_w. Die Feldgleichung kennt also auch von drei Raten nur
die Quadratsumme.

**Teil b (nicht blind).** Null-Bedingung κ₃ = 2ω. Für die Punkte der Kette: (2, 2, 1) bei ω = 3/2, (2, 2, 2) bei ω = √3; dort sechs
Jordan-Blöcke der Größe 2 (dim ker M = 6, dim ker M² = 12). Exakt: det M bei (2, 2, 1) = (2ω − 3)⁶(2ω + 3)⁶(4ω² + 27)²/65536, bei
(2, 2, 2) = (ω² − 3)⁶(ω² + 9)². Bei ω = 1 haben beide Punkte keinen Kern (det 15015625/65536 und 6400); (2, 0, 0) hat ihn.

**Teil c (blind, nichts gefunden).** c1: Der vierdimensionale Rest hat an den Nullpunkten die Eigenwerte ±2ω (je zweifach), nie 0,
keine zweite Bedingung an ω. c2: P_U, die Anteile auf Kern und Richtungen und die Jordan-Struktur hängen nicht von ω ab, nur von der
Richtung der Raten. c3: M(λω, λK) = λ·M(ω, K) exakt. Damit bestimmt der Aufbau nur das Verhältnis κ₃/ω.

**Teil d (Bericht).** Mit der Wandeinheit (ω = 1) lässt κ₃ = 2 neben K_ρ = 2 keine Ring- und Meridianrate zu. Mit ω = 3/2 wäre der
Spiegel der Wandalgebra 3/2 statt 1, und u_eff² = 9/4 − K_ρ²/4 = 5/4 bei K_ρ = 2: Die Wandalgebra der Kette (nur Tiefenrate) und die
Wandalgebra in D_θ (alle Raten zusammen) sind verschiedene Objekte.

## Lesart
- **Hergeleitet (exakt, zwei Werkzeuge):** In D_θ mit linearem Winkel gehen alle Raten quer zu x₈ nur als Quadratsumme ein, auch bei
  drei Richtungen und unabhängig von der Assoziativität des Tripels.
- **Nur umbenannt:** „Die Kette ist Lösung von D_θ, wenn man die Tiefe als Querrichtung führt und ω freigibt“ ist die
  Dispersionsbeziehung ω = κ₃/2, der Lichtkegel aus H318. Sie gilt für jedes Ratentripel mit passendem ω und wählt nichts aus, weder
  die Meridianrate noch k. ω wäre eine zweite Einheit neben der Wandeinheit; der Bestand hat nur eine (H283, H348).
- **Gesetzt bleibt:** alle Restannahmen der Wandkette (Verzweigungs-Lesart mit Tiefenrate 2, „eine Rate“ bzw. Ringrate 2 und
  Meridianrate, Tiefe ½ ln 3 mit u² = 0, Auswahl k = 4 über das Fenster, Drehsinn H540 über das Fenster, η nicht gebaut), dazu im Test
  θ(x) linear und x₀ = it.
- **Nachträglich (kein Befund, zählt nicht):** ω = 3/2 bei (2, 2, 1) ist dieselbe Zahl wie |G| auf dem Kern (H288). Das ist Arithmetik
  (√9/2), vorab als nicht zählend festgelegt, und der Kern nimmt an U nicht teil.

## Bilanz der Tests H545 bis H558 (Wandkette, 11.12.2026)
Vierzehn Tests: kein „trägt“, viermal „trägt teilweise“ (H546, H548, H551, H556), der Rest widerlegt oder
nur umbenannt. Was sich geändert hat:
- **Geklärt:** „K ∈ ℤ“ ist keine eigene Annahme (H548); die Zustandswirkung der Monodromie ist eindeutig d(±π) (H551); die Zahl 2 der
  Wand ist in Kette und Feldgleichung der Kehrwert des Gewichts ½ von G (H556); die Feldgleichung trägt die Wandalgebra sechsfach auf
  zwölf Richtungen (H556).
- **Nicht gefallen:** keine der Restannahmen. Kein Test hat k = 4, den Drehsinn, die Meridianrate oder „eine Rate“ aus dem Bestand
  begründet. Die Seed-Liste steht unverändert bei 6 Zahlen, 1 Bit, 8 Setzungen.
- **Neu benannt:** Die Wandkette ist mit linearem Winkel kein Lösungstyp der Feldgleichung D_θ (H554, H556, H558). In D_θ zählt nur
  die Quadratsumme der Querraten, die Kette braucht einzelne ganzzahlige Raten und eine Tiefe.
- **Kandidaten:** Die am 11.12. genannten Kandidaten (A, B, C, D und die Lücke aus H556) sind abgearbeitet. Offen ist im Rahmen der
  Feldgleichung nur noch eine Variante, die alle Tests H554 bis H558 gesetzt hatten: der lineare Winkel. Ein Wandprofil (Winkel, der
  über eine endliche Tiefe dreht, statt einer ebenen Welle) ist nicht gerechnet; das wäre eine größere Rechnung mit unsicherem
  Ausgang. Außerhalb der Feldgleichung bleiben η (H543) und die Messvorschriften V8/V10 (Experiment).

## Kontrollen und Grenzen
Frame und Versatz: rahmenfrei in 𝕊, Wandeinheiten, x₀ = it als Lesart aus H318; das Fenster ging in kein Kriterium ein. Grenzen:
θ(x) linear gesetzt, nur Variante V1, Tripel nur in den sieben imaginären Oktonion-Richtungen. Die Wolfram-Gegenprobe lief als gekürzte
Fassung der abgelegten Datei (Minimalpolynom statt charakteristischem Polynom).

## Folgen
- **Seed-Liste:** Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); nicht geändert. OP1 offen. Register v5.13.0 unverändert.
- Die in H556 offen gebliebene Lesart (Tiefe als eigene Querrichtung, ω frei) ist erledigt: kein Anschluss.
- Nächste freie Nummern: H559, k828, Runde v5-r81 (H558 noch in keiner Runde), Punkt 132.
