# Ergebnis H545: D₋ sieht auf der geschlossenen Wand die Schließgleichung, trägt β aber nur als Ringlänge; kein Anschluss für D3

**11.12.2026. Vorab-Notiz `Vorab_H545_Dirac_Operator_auf_der_Wand.md` (Commit baaeec9, vor der Rechnung). Skript `k814_dirac_wand.py`, Ausgabe
`k814_out.txt`; Wolfram-Gegenprobe `k814b_gegenprobe.wl`, Ausgabe `k814b_out.txt`. Urteil: widerlegt nach der Vorab-Regel (H545a erfüllt und nicht
blind, H545b ε bleibt gesetzt, H545c nicht erfüllt, auch nicht in abgewandelter Form).** OP2 und OP1 bleiben offen. Register v5.13.0 unverändert.
Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen).

**Werkzeuge:** Hauptrechnung Python (numpy/scipy, 27 Richtungen, vier Schließpunkte, beide ε); Gegenprobe Wolfram Language über den Wolfram-Dienst
(eigene Sedenion-Implementierung, exakte Rationalarithmetik, charakteristisches Polynom symbolisch in p). Qiskit und HDL-Vergleich nicht einschlägig
(keine Schaltung, kein RUN_TAPE). Freier Arbeitsspeicher vor dem Lauf 15,7 GB. Hypothese, Kriterium und Urteil: Claude Fable 5.2; Ausführung der
Rechnung: Claude Sonnet (Subagent).

## Kontrollen
- V0 bestanden: Clifford-Relationen, J² = 1, Rang A = 14, Rang C = 2, [A, S] = [A, G] = 0, Γ_n(θ) = S(θ)Γ_n(0)S(θ)ᵀ, H(p) hermitesch, alle Reste unter 3·10⁻¹⁵.
- Die Formel H(p) = p·iΓ_n(0) + (K/2){Γ_n(0), G} ist unabhängig bestätigt: direkte Diskretisierung von H_Ring im ψ-Rahmen (Fourier-Galerkin, |m| ≤ 40,
  Γ und ∂Γ direkt aus u_θ), Abweichung 1,1·10⁻¹³ (Schranke 10⁻⁸).
- **Unbrauchbarer erster Lauf, offen gesagt:** Die erste Kollokation (65 Punkte, Fourier-Ableitungsmatrix) hatte einen Aliasing-Fehler der
  Diskretisierung. Ihre Ausgabe wurde beim Neulauf überschrieben; `k814_out_lauf1_fehlerhaft.txt` enthält nur den Vermerk. Kein Kriterium wurde geändert.
- Kontrolle σ = ε·(−1)^k an k = 3, 4, 5, 6 erfüllt (S(−2πk) = (−1)^k auf H₋, Rest unter 5·10⁻¹⁵).
- Wolfram-Abweichung vom Dateistand: im Dienstlauf m = −8…8 statt −40…40; ein erster Aufruf mit falsch langem Hilfsvektor ist verworfen.
- Frame und Versatz: Die Rechnung läuft ganz in Wandeinheiten, es wird nichts nach M übersetzt; die Übersetzung ändert das Urteil nicht.
- β₄ = 0,549417509080936 reproduziert (Wolfram 0,54941750908093610758).

## Ergebnis
| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H545a | Periode P = 2π für alle 27 Richtungen (Rest bei 2π und 4π ≤ 1,6·10⁻¹⁴, bei π 0,88 bis 2,0; kein kleineres P auf dem Raster π/360); Nahtbedingung der Koeffizienten an k = 3…6 erfüllt (≤ 6,4·10⁻¹⁵), mit Fehlbetrag π oder π/2 verletzt (1,9 bzw. 1,2) | P = 2π | **erfüllt** (nicht blind) |
| H545b | (i) Stetigkeit gibt ε = +1; (ii) Halbverschiebung und (iii) Versatz ½ liefern nur S(2π) = −1 und kein ε ohne zusätzliche Wahl | (i) bis (iii) gleich und ohne neue Wahl | **ε bleibt gesetzt** |
| H545c | A{Γ_n(0), G}A = 0 exakt; D₋(p) = p·A·iΓ_n(0)·A; charakteristisches Polynom x²(x − p)⁶(x + p)⁶ (Wolfram, drei Richtungen); wörtlich λ_min = 0 (zwei p-unabhängige Nullmoden); ohne sie λ_min = β (σ = +1) bzw. β/2 (σ = −1); erwartet war 2β₀ − 1 = 0,0988; 20-Formen-Suche ohne Treffer (bester Abstand 0,32) | λ_min = min_m \|mβ − 1\| oder eine der 20 Formen | **nicht erfüllt** |

λ_min ohne Nullmoden: k = 3: 0,378756 (ε = +1), 0,757513 (ε = −1); k = 4: 0,549418, 0,274709; k = 5: 0,215507, 0,431014; k = 6: 0,354596, 0,177298.
Keine Abhängigkeit von der Ringrichtung (Spanne 1,1·10⁻¹⁵).

## Warum es scheitert
Die Erwartung zu c setzte voraus, dass die Drehung des Rahmens im Sektor H₋ als Impulsversatz K·q = 1 wirkt (Ladung q = ½). Das tut sie nicht:
Der Zusatzterm (K/2){Γ_n(0), G} hat auf den 14 Richtungen keinen Anteil, er verbindet nur Kern und Richtungen. D₋ auf dem Ring ist deshalb der
freie Operator mit ±|p|, und die Wand geht nur über die Nahtbedingung ein, also über die erlaubten Impulse p = m·β oder (m + ½)·β. β steht im
Spektrum nur, weil die Ringlänge 2π/β ist (k581 (i)). Das ist eine Eingabe des Aufbaus und keine Aussage des Operators.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zwei Werkzeuge):** P = 2π; die Schließgleichung K·L ≡ τ₀ (mod 2π) ist die Bedingung, dass die Koeffizienten von D₋,Ring über
  die Naht eindeutig sind; kein additives π im Operator; σ = ε·(−1)^k; A{Γ_n, G}A = 0; Spektrum x²(x − p)⁶(x + p)⁶.
- **Gesetzt:** J (H270 S1), die Kompression als Definition von D₋, Ringlänge 2π/β und Rate K = 2 (Wandkette), θ(ℓ) = K·ℓ im Feldraum, der Spin-Lift ε.
- **Nur umbenannt:** Teil a. Die Γ drehen sich als Vektoren mit Periode 2π; dass der Operator die Schließgleichung „sieht“, ist dieselbe Bedingung
  in anderer Schreibweise und zählt nach der Vorab-Notiz ohne c nicht als Fortschritt.
- **Nachträglich (nicht Teil des Urteils, kein Test):** (1) Die Befürchtung „ein Spinor-π zerstört die Schließung“ trifft für den Operator nicht zu;
  das Spinor-Vorzeichen verschiebt nur die Impulse um β/2. Die leere Phasenbilanz aus k792 (φ = π) ist damit eine Aussage über eine andere, additive
  Kopplung und nicht über D₋. (2) Die volle 16×16-Matrix H(p) hat neben ±|p| (je sechsfach) vier einzelne Zweige ±(p + 2) und ±|p − 2|: Der
  Rahmenversatz K = 2 wirkt genau auf die zwei Moden, die mit dem Kern koppeln (die e₈-Moden aus H270). Ein Nulldurchgang bei m·β = 2 kommt am
  Ausgang nicht vor (4β₀ − 2 = 0,1977). Ob dieser Kern-Kanal etwas über β sagt, ist ungeprüft und bräuchte eine eigene Vorab-Notiz. (3) Für σ = +1
  hat D₋,Ring eine Nullmode bei p = 0 zusätzlich zu den zwei p-unabhängigen; für σ = −1 nicht.

## Lesart für OP2
- **D3 bleibt, wie in H270, beim Rest von OP1.** D₋ aus H270 liefert auf der Wand weder β als Spektralwert oder Versatz noch den Abstand β − ½.
  Die Vermutung aus dem Abgleich vom 11.12.2026, D3 sei über die Wandkette neu zu fassen („β als Schließzahl, ½ als Versatz“), ist für diesen
  Operator nicht gedeckt: β kommt nur als Ringlänge herein.
- Verträglich sind D₋ und die Wandkette (Teil a), mehr nicht. OP2 wird durch die Runden v5-r48 bis v5-r59 nicht kleiner.
- Seed-Liste: Zahl der Einträge gleich; kein Eintrag war betroffen.

## Offen
- Der Kern-Kanal ±|p ± 2| der vollen Matrix (nachträglich, Punkt 2) und die Frage, ob ein anderes D₋ (Schur-Komplement statt Kompression, H274) ihn
  auf H₋ sichtbar macht. Nur mit neuer Vorab-Notiz.
- J und die Sondenkopplung von OP2 sind unberührt.
