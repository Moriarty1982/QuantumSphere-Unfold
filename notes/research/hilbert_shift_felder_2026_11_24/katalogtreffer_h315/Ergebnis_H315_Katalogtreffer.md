# Ergebnis H315 (k539): Der Katalogtreffer aus H314 ist ein Zufallstreffer an einem einzigen Punkt

**Datum:** 2026-11-30. **Vorab:** `Vorab_H315_Katalogtreffer.md` (Commit 67229a8, vor der Rechnung).
**Urteil: widerlegt** (K1 und K2 nicht erfüllt, wie vorab erwartet). **K1 war im Ausgang nicht blind;** blind waren die Schnittpunkte,
die genauen Verhältnisse und die Zufallsquote. Der Treffer c = (1/γ_L − ½)·(p₁ − ½) wird nicht weitergeführt. OP1 bleibt offen, das
Register bleibt beim Zählpostulat.

## Werkzeuge und Prüfungen
- `k539_test_h315.py` → `k539_out.txt` (Python, mpmath mit 35 Stellen, Summen bis k = 300). Keine Warnungen.
- `k539b_gegenprobe.wl` → `k539b_out.txt` (Wolfram Language, 30 Stellen, Summen bis k = 250). Alle Zahlen stimmen auf die gezeigten
  Stellen. Warnungen `FindRoot::precw` und `Symbol::undefined2` sind in der Ausgabedatei festgehalten; sie betreffen kein Ergebnis.
- Qiskit und HDL-Vergleich nicht einschlägig.
- Grenzen: drei vorab gewählte Wege durch die Casimir-Fläche; Katalog und Schwelle aus H314; Zielbereich r_Z/4 bis 4·r_Z.

## Befund

**A Begleitet c die Gegenwelle? (K1 nicht erfüllt, 1 von 6 Punkten.)**

| Prüfpunkt | r | c | c/r − 1 |
|---|---|---|---|
| Weg 1, λ = 0,99 | +0,007873 | 0,001741 | −78 % |
| Weg 1, λ = 1,01 | −0,004306 | 0,001826 | −142 % |
| Weg 2, ν = 0,99 | +0,006617 | 0,001750 | −74 % |
| Weg 2, ν = 1,01 | −0,003017 | 0,001817 | −160 % |
| Weg 3, K = 10 | +0,006707 | 0,001749 | −74 % |
| Weg 3, K = 20 | +0,001810 | 0,001783 | −1,5 % |

Rückt man die Fläche um ein Prozent vom Casimir-Wert weg, ändert sich die Gegenwelle um das Drei- bis Vierfache und wechselt das
Vorzeichen, während c fast stehen bleibt. Am Casimir-Punkt hat r die Steigung −0,609 (Weg 1) bzw. −0,482 (Weg 2), c die Steigung +0,0042
bzw. +0,0034; das Verhältnis ist auf beiden Wegen −0,0070. Die beiden Größen schneiden sich bei λ = 1,0000277 bzw. ν = 1,0000350, also
knapp neben dem Casimir-Punkt, und liegen nur in einem Streifen der Breite 0,00012 bzw. 0,00015 innerhalb von 2 %. K = 20 passt nur
deshalb, weil die Summe dort schon fast ausgelaufen ist (ab K = 30 bleibt die Abweichung bei −0,94 %).

**B Zufallsquote (K2 nicht erfüllt).** Von 2000 Zielen zwischen r_Z/4 und 4·r_Z haben 186 mindestens einen Katalogtreffer mit derselben
Schwelle: p = 0,093. In diesem Bereich liegen 16 der 114 Katalogwerte. Ein Treffer dieser Güte ist bei einem beliebigen Ziel in etwa
jedem elften Fall zu erwarten.

**C Genauigkeit (nur Bericht).** c/r_Z = 0,990570984583. Damit das Produkt stimmte, müsste der zweite Faktor 0,049629 statt
p₁ − ½ = 0,049161 sein oder der erste 0,036625 statt 1/γ_L − ½ = 0,036279. Diese Zahlen wurden nicht weiter abgeglichen.

## Urteil nach den festen Kriterien
- K1 (c begleitet r an allen sechs Punkten): nicht erfüllt (nur K = 20).
- K2 (p ≤ 0,01): nicht erfüllt (p = 0,093).
- **Widerlegt.** Der Treffer ist eine zufällige Begegnung zweier Kurven an einem Punkt: r läuft dort steil durch den Wert, den c fast
  unverändert hält. Die Erwartung der Vorab-Notiz traf zu, bis auf den Schnittpunkt, der blind war.

## Was das heißt
- Für „Zählpostulat = Wand mit kleiner Gegenwelle“ gibt es weiterhin keine Herleitung. Das formale „trägt teilweise“ aus H314 beruhte
  allein auf diesem Treffer und hat damit keinen Inhalt.
- Der eigentliche Sachverhalt ist die steile Kurve r(λ): Die Gegenwelle ist als Rest zweier großer Beiträge so empfindlich, dass ein
  Prozent in der Fläche ihr Vorzeichen dreht. Eine kleine Zahl dieser Art hat keine eigene Bedeutung.
- Offen bleibt nur die bekannte Nähe (H271): Warum der Abzug, bei dem die Regel des Bestands exakt ½ ln 3 gibt, mit λ₀ = 1,002954 so
  nah an der Casimir-Fläche liegt. Auf Weg 2 ist es ν₀ = 1,003737; die Nähe hängt also schwach vom Weg ab.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| r und c an den sechs Punkten, Schnittpunkte, Steigungen, Streifenbreite; Quote p = 0,093 | **hergeleitet** (zwei Werkzeuge) |
| die drei Wege, Prüfpunkte, Schwellen 2 % und p ≤ 0,01, Zielbereich | **gesetzt** (Vorab) |
| Katalog und Schwelle | aus H314 übernommen |
| ν₀ = 1,003737 (Nullstelle von r auf Weg 2) | Nebenergebnis, **nachträglich** ohne Gewicht |

## Festschreibung (unverändert, kein Nachjustieren)
Zählpostulat β = 0,5494056, m_W = 80,3615 GeV (Register). Lorentz-Lesart β = ½ ln 3, m_W = 80,3572 GeV (Alternativlesart).

## Folge
Register bleibt beim Zählpostulat. OP1 bleibt offen. Keine Companion-Runde aus diesem Thread. Die Bilanz H311 bis H314 (in der
Ergebnis-Notiz zu H314) gilt unverändert; von ihrer Weggabel ist Punkt 2 damit erledigt. Es bleiben: Strang anhalten (Empfehlung) oder
die Nähe λ₀ ≈ 1 angehen.

## Vergeben
H315, k539, k539b. Nächste freie Nummern: H316, k540 (vor Vergabe gegen `main` und offene Zweige prüfen).
