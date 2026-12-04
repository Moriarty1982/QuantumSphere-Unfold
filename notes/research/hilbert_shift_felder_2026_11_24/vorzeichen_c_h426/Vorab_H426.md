# H426 · Legt der Bestand c > 0 fest? Vorab

04.12.2026, vor der Rechnung festgeschrieben. Auftrag: Marc wählt auf der Entscheidungskarte „Prüfen, ob der Bestand c > 0 festlegt“ (Weggabel nach
H425). Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H426, k656 (gegen `origin/main`
und alle offenen Zweige geprüft).

## Ausgangslage
- H425: Die Kette „Start bei der schwersten Generation, dann im Umlaufsinn der Zeit“ gibt für c > 0 das Wort (U₀U₁)U₂ mit K = ⅔ genau bei π/12.
  Für c < 0 gibt sie (U₀U₂)U₁ und keinen Baum. Dabei wurde δ festgehalten, in der Ablesung mit R(e₈).
- H404: I = sign(c)·R(e₈). Positive Frequenz gilt für beide Vorzeichen, c > 0 ist Konvention des Bestands.
- H419: (δ, s) ↦ (−δ, −s) ist die komplexe Konjugation, also der Wechsel von i. Das globale Vorzeichen von δ ist an i gebunden und über S6
  festgelegt. Das Vorzeichen der Bäume in S3 bleibt gesetzt.

## Vorab-Analyse (auf Papier, teilweise nicht blind)
- Wechselt c das Vorzeichen, dann wechselt auch I. Liest man δ bezüglich I statt bezüglich R(e₈), also δ_I = sign(c)·δ_R, dann ist H425 bei c < 0
  und festem δ_R die Welt mit δ_I < 0, also das konjugierte Bild.
- Erwartung: Das Ergebnis der Kette hängt nur von sign(δ_I) ab, nicht von sign(c) allein. Dann ist c > 0 keine eigene Wahl. Das Bit aus H422
  ist dann das Vorzeichen des Im-Baums bezüglich I, also ein Teil von S3, der schon gesetzt ist.
- Offen ist, ob bei δ < 0 die Massenordnung (welche Kopie die leichteste ist) und der Umlaufsinn so zusammenpassen, dass die Kette den Baum −π/12
  trifft. Das ist der Teil, den die Rechnung entscheidet.

## Hypothese
Der Bestand legt c > 0 fest, genauer die Kombination, auf die es in der Kette H422–H425 ankommt. Entweder folgt sie aus S6 (H404, H419) ohne
S3 und ohne Daten, oder sie fällt mit einem schon gesetzten Eintrag zusammen und ist damit kein zusätzliches Bit.

## Tests
Rahmen: Bausteine aus `k655_zeitordnung_h425.py`, `k652_masse_generation_h422.py`, `k650_vierter_bereich_h420.py`, Konjugation aus
`k649_lage_delta_h419.py`. Alle 1344 (N)-Fälle.
- **T1 Vier Welten:** sign(c) ∈ {+, −} × δ_R in den Fenstern (0°, 60°) und (−60°, 0°). Je Welt: Massenordnung neu bestimmen, Umlaufsinn aus T1 von
  H425, Kette (Start bei der schwersten, Umlaufsinn, Linksklammerung). Ausgegeben werden das Wort, der Kernwinkel als Formel und die δ mit
  cos² = ½ im jeweiligen Fenster.
- **T2 Lesart bezüglich I:** dieselbe Tabelle mit δ_I = sign(c)·δ_R. Hängt das Ergebnis nur von sign(δ_I) ab? Ist (c, δ_R) ↦ (−c, −δ_R) mit k ↦ −k eine
  Symmetrie der Kette (gleiches Wort bis auf Umbenennung, Treffer gespiegelt)?
- **T3 Fundstellen:** Was legt der Bestand über das Vorzeichen von δ bezüglich I fest (H404, H419, H325, H327, S3, B2)? Nur Zitate Datei:Zeile.
- **Gegenprobe Wolfram:** die vier Welten symbolisch im kanonischen Fall.

## Urteil (vor der Rechnung festgelegt, in dieser Reihenfolge geprüft)
- **trägt:** Das Ergebnis der Kette hängt nur von einer Kombination ab, die S6 mit Fundstelle festlegt, ohne S3 und ohne Daten. Dann ist das
  Klammerungs-Bit aus S6 hergeleitet, und „K = ⅔ + Massenordnung + Zeit ⇒ Im-Baum“ braucht nur noch das Vorzeichen-freie |δ|. Die Zahl der
  Seed-Liste sinkt nicht, S3 wird enger gefasst.
- **trägt teilweise:** Das Ergebnis hängt nur von sign(δ_I) ab, c > 0 ist also keine eigene Wahl. sign(δ_I) ist aber das schon gesetzte
  Vorzeichen des Im-Baums in S3. Das Bit aus H422 ist dann kein zusätzlicher Eintrag, aber auch nicht hergeleitet. Netto 0.
- **widerlegt:** Das Ergebnis hängt bei festem sign(δ_I) noch an sign(c), (c, δ) ↦ (−c, −δ) ist also keine Symmetrie der Kette. Dann ist sign(c)
  unter der Kopien-Lesart der Masse ein eigenes Bit, das der Bestand nicht festlegt. Netto 0, Hinweis auf ein mögliches neues Bit.

## Welcher Eintrag könnte sinken
S3 (Vorzeichen bzw. Wert des Im-Baums, nur enger gefasst); keine Zahl.

## Vorwissen geprüft
H425, H424, H422 (Kette und Bit), H404 (I = sign(c)·R(e₈)), H419 (Konjugation, Vorzeichen δ an i), H325, H327 (positive Frequenz im Zweig), H324
(Zeitrichtung und Hand getrennt), S3, B2.

## Werkzeuge
Python `k656_vorzeichen_c_h426.py` → `k656_out.txt`; Wolfram `k656b_gegenprobe.wl` → `k656b_out.txt`. Qiskit ungeeignet.
