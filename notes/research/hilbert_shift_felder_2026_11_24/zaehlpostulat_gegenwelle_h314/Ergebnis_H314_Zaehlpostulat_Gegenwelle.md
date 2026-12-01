# Ergebnis H314 (k538): Das Zählpostulat ist keine hergeleitete kleine Gegenwelle

**Datum:** 2026-11-30. **Vorab:** `Vorab_H314_Zaehlpostulat_Gegenwelle.md` (Commit fc8f799, vor der Rechnung).
**Urteil nach der festen Regel: trägt teilweise** (K1 formal erfüllt, K2 und K3 nicht). **Inhaltlich:** Der eine Treffer ist keine
Gleichheit und hat nach der Kontrolle kein Gewicht; eine Herleitung gibt es nicht. „Zählpostulat = Wand mit kleiner Gegenwelle“ bleibt
eine Umrechnung. **Im Ansatz nicht blind** (K3 und die Lage von u² = ¾ standen vorab fest); blind waren λ₀, das Fenster in λ, die 114
Werte, die Trefferdichte und der genaue Wert von u². OP1 bleibt offen, das Register bleibt beim Zählpostulat.

## Werkzeuge und Prüfungen
- `k538_test_h314.py` → `k538_out.txt` (Python, mpmath mit 40 Stellen). Keine Warnungen.
- `k538b_gegenprobe.wl` → `k538b_out.txt` (Wolfram Language, 30 Stellen, Summen bis k = 250). Alle Zahlen stimmen auf die gezeigten
  Stellen. Warnungen `FindRoot::precw` und `Symbol::undefined2` sind in der Ausgabedatei festgehalten; sie betreffen kein Ergebnis.
  Eine erste Fassung mit NSum lief in die Zeitgrenze.
- Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung, kein endlicher Such- oder Guard-Ablauf).
- Präzisierung der Vorab-Notiz vor der Rechnung (im selben Commit): Teil E rechnet „Casimir bis k ≤ K, darüber glatt“, weil a₁ = 1 in
  beiden Fällen gilt.
- Grenzen: Wandformel aus H277/H285 mit Anschluss A = 1; Katalog aus zwölf Größen der Zählregel in fünf Formen; Familie a_k(λ) als eine
  von vielen möglichen Verbindungen zwischen glatt und Casimir.

## Befund

**A Der Abzug als Parameter (K3 nicht erfüllt).** Mit a_k(λ) = √(((k+1)² − λ)/(4 − λ)) gilt:

| λ | β nach der Regel des Bestands | Gegenwelle r bei Tiefe ½ ln 3 |
|---|---|---|
| 0 (glatt) | 0,577350 | +0,478 |
| 0,5 | 0,564653 | +0,269 |
| 0,9 | 0,552702 | +0,061 |
| 1 (Casimir) | 0,549406 | +0,0018005 |
| 1,1 | 0,545967 | −0,061 |
| 2 | 0,506247 | −0,860 |

Die Gegenwelle wächst nicht mit dem Abzug aus null heraus. Sie läuft von +0,48 durch null nach −0,86 und geht bei λ₀ = 1,002954 durch
null. Die Steigung bei λ = 1 ist −0,609. Das Fenster der W-Masse entspricht λ zwischen 0,98873 und 1,00983. Die Aussage „Casimir gibt fast
genau ½ ln 3“ heißt in dieser Sprache: Der Abzug 1 liegt 0,3 % neben dem Wert, bei dem die Regel des Bestands exakt ½ ln 3 gäbe. Das ist
die bekannte Nähe aus H271 in anderer Form und kein neuer Befund.

**B Katalog (K1 formal erfüllt).** Von 114 Werten liegt einer innerhalb der Schwelle:

| Wert | r | r/r_Z | β | Δβ |
|---|---|---|---|---|
| (1/γ_L − ½)·(p₁ − ½) | 0,00178352 | 0,99057 | 0,5494047026 | −9,4·10⁻⁷ |
| ⟨δa⟩³ | 0,00149914 | 0,833 | 0,549388985 | −1,7·10⁻⁵ |
| (1/γ_L − ½)² | 0,00131619 | 0,731 | 0,549378874 | −2,7·10⁻⁵ |

Der Treffer liegt bei 94 % der Schwelle (Schwelle |Δβ| ≤ 10⁻⁶, das ist 1 % in r). Er ist **keine Gleichheit:** r_Z ist eine exakt
bestimmte Zahl, und das Produkt weicht um 0,94 % ab. Als Herleitung des Zählpostulats scheidet er damit aus; er wäre höchstens eine
dritte Lesart mit eigener Zahl β = 0,5494047, die von der W-Masse nicht vom Zählpostulat zu trennen ist. Für das Produkt (Überschuss des
Portgewichts mal Überschuss des Gewichts von Spin ½) gibt es im Bestand keine Rechnung, die es als Rückweg einer Wand liefert.
25 der 114 Werte liegen im Fenster der W-Masse, weil jede hinreichend kleine Zahl dort landet (wie in H313).

**D Kontrolle der Trefferdichte.** Für die 16 verschobenen Ziele r_Z·2^(m/4) gibt es zusammen einen Treffer (m = −1, ⟨δa⟩³). Die Regel
„höchstens ein Treffer“ ist erfüllt, also gilt K1 formal. Die Kontrolle zeigt aber dieselbe Quote wie das echte Ziel: ein Treffer je
Ziel kommt bei etwa einem von 16 beliebigen Zielen vor. Ein einzelner Treffer am Rand der Schwelle ist damit als Zufall verträglich.

**C Wand mit der Tiefe des Casimir-Pakets (K2 nicht erfüllt).** Bei der Tiefe η_b = artanh(1/γ_L) = 0,598918 geben die neun Werte von u²
die Zahlen 0,5363 (u² = 1, das ist 1/γ_L) über 0,5504 (u² = ¾) bis 0,6825 (u² = −1). Keine liegt im Fenster. β_sym verlangt u² = 0,767443
(Fenster 0,76094 bis 0,77315); ¾ liegt knapp außerhalb, wie vorab überschlagen.

**E Spin für Spin.** Die Gegenwelle stammt nicht von einem einzelnen Spin. Mit Casimir-Flächen nur bis k ≤ K fällt r von 0,478 (K = 1)
über 0,349 (K = 2), 0,145 (K = 4) und 0,0067 (K = 10) auf 0,00181 (K = 20) und 0,0018005 (alle). Der kleine Wert ist der Rest einer
Summe über viele Spins, die das große r = 0,478 der glatten Regel fast genau aufhebt.

## Urteil nach den festen Kriterien
- K1 (Katalogtreffer und Kontrolle): formal erfüllt, mit einem Treffer bei 94 % der Schwelle und derselben Trefferquote in der Kontrolle.
- K2 (Wand mit Casimir-Tiefe): nicht erfüllt.
- K3 (Stetigkeit): nicht erfüllt, wie erwartet.
- **Trägt teilweise** nach der Regel („K1 allein: Kandidat für einen Folgetest, keine Herleitung“). Die Vorab-Erwartung „kein
  Katalogtreffer“ war falsch. Die Schwelle wird nicht nachträglich verschoben; ich empfehle aber, den Kandidaten nicht weiterzuführen,
  weil er r_Z nachweislich nicht gleicht und die Kontrolle ihn als Zufall zulässt.

## Was das heißt
- Die Gegenwelle r_Z des Zählpostulats ist die Umrechnung zweier naher Zahlen, die auf verschiedenen Abbildungen beruhen (H288): Regel des
  Bestands mit Casimir-Fläche und Wand-Lesart mit glatter Fläche. Sie ist keine kleine Störung der Wand.
- Die Frage „warum liegen die beiden Zahlen so nah beieinander“ bleibt als nachträglich gefundene Nähe stehen (H271); weder H313 noch
  H314 geben ihr einen Grund.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| r(λ), λ₀ = 1,002954, Fenster in λ, Steigung; Zahlen der Wand bei Tiefe η_b; u² = 0,767443; Verlauf Spin für Spin | **hergeleitet** (zwei Werkzeuge) |
| Wandformel mit A = 1, Tiefe ½ ln 3 bzw. η_b; Familie a_k(λ); Katalog und Schwelle | **gesetzt** (Vorab) |
| Zählregel mit Casimir-Fläche | **Postulat** (r67), unverändert |
| Treffer (1/γ_L − ½)(p₁ − ½) auf 0,94 % | Katalogtreffer ohne Herleitung, **keine Gleichheit** |
| Nähe von ½ ln 3 und β_sym | **nachträglich** (H271), unverändert |

## Bilanz der Setzungen H311 bis H314

| Runde | Urteil | hergeleitet | gesetzt | wohin die offene Wahl gewandert ist |
|---|---|---|---|---|
| H311 | trägt teilweise | Zwei in K = 2 aus dem HC-Projektor ½(1 + j) | Einseitigkeit | von „K = 2“ zu „einseitig“ |
| H312 | widerlegt | einseitig ⇒ s = 0; HC des Bestands läuft in beide Richtungen, Rückweg : Hinweg = x | s = 0 an der Wand zu M | von „einseitig“ zu „s = 0“ (schwächer, aber ohne Grund) |
| H313 | widerlegt | Rückweg des Bestands gibt 0,52 bis 0,58 | Rückweg der Runde = Rückweg der Wand (trägt nicht) | keine dritte Zahl |
| H314 | trägt teilweise (formal) | r(λ) ohne stetigen Anschluss an null; r_Z als Rest vieler Spins | Wandformel, Katalog | Zählpostulat bleibt Postulat; Gegenwelle = Umrechnung |

- **Ist das Ziel selbst gesetzt?** Ja. ½ ln 3 ist eine nachträglich gefundene Alternativlesart (H271); das Register führt das
  Zählpostulat. Beide liegen im Fenster und sind mit der heutigen W-Masse nicht zu trennen (Δβ = 10⁻⁴, Fensterbreite 7·10⁻⁴).
- **Entsteht die Frage nur in einer gewählten Zerlegung?** Zum Teil. „Hinweg und Rückweg“ ist die Zerlegung der Wandalgebra nach e±
  (H312). Die Größe r_Z gibt es nur, wenn man das Zählpostulat in diese Zerlegung hineinliest.
- **Stand der Kette seit H276:** Die Setzung für die Lesart ½ ln 3 heißt jetzt „s = 0 an der Wand zu M“; sie wurde in H284 bis H296
  fünfmal umbenannt und in H311 bis H314 weder begründet noch durch eine Zahl des Bestands ersetzt.

## Weggabel (für den Autor)
1. **Strang anhalten (Empfehlung).** OP1 bleibt beim Zählpostulat; ½ ln 3 bleibt Alternativlesart mit der Setzung s = 0. Wieder aufnehmen,
   wenn der Bestand einen Grund für s = 0 oder für die Casimir-Fläche hergibt oder eine genauere W-Masse die beiden Zahlen trennt.
2. Den Katalogtreffer als eigene Hypothese prüfen (Vorab mit engerer Schwelle und einer Rechnung, die das Produkt aus der Wand liefern
   müsste). Ich rate ab: keine Gleichheit, Kontrolle lässt Zufall zu.
3. Die Nähe selbst angehen: warum λ₀ = 1,00295 so nah an 1 liegt. Das ist H271 in anderer Form und hat bisher keinen Ansatzpunkt.

## Festschreibung (unverändert, kein Nachjustieren)
Zählpostulat β = 0,5494056, m_W = 80,3615 GeV (Register). Lorentz-Lesart β = ½ ln 3, m_W = 80,3572 GeV (Alternativlesart).

## Folge (wie vorab festgelegt)
Register bleibt beim Zählpostulat. OP1 bleibt offen. Keine Companion-Runde aus diesem Thread.

## Vergeben
H314, k538, k538b. Nächste freie Nummern: H315, k539 (vor Vergabe gegen `main` und offene Zweige prüfen).
