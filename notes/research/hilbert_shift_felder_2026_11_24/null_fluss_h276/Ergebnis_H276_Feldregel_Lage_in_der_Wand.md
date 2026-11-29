# Ergebnis H276 (k493): Die Feldregel kennt einen Fluss, in dem das Verhältnis gleich der Tiefe ist; dass er für uns gilt, bleibt gesetzt

**Datum:** 2026-11-29. **Vorab:** `Vorab_H276_Feldregel_Lage_in_der_Wand.md` (Commit b119f60, vor der Rechnung).
**Urteil: trägt teilweise** (K1 und K2 erfüllt, K3 nur mit Setzung). **Überwiegend nicht blind**; blind waren die Klassifikation über alle
Wandmuster (Teil C) und die Zahlen des Fensters (Teil D). OP1 bleibt offen. Weder ½ ln 3 noch das Zählpostulat ist hergeleitet.

## Werkzeuge und Prüfungen
- `k493_test_h276.py` → `k493_out.txt` (Python: numpy, scipy `expm`, mpmath 30 Stellen).
- `k493b_gegenprobe.wl` → `k493b_out.txt` (Wolfram Language, exakt: Wandprodukt symbolisch, `MatrixExp`, Quadrate u² in freien Koeffizienten,
  Klassifikation, Fenster). Alle gemeinsamen Aussagen und Zahlen stimmen. Warnungen (Power::infy, Infinity::indet, NSum::precw) stehen in der
  Ausgabedatei; sie ändern keinen Wert.
- Kontrollen: Reste ≤ 2·10⁻¹³ (Schranke 10⁻¹²); Assoziator der 2-Wand-Algebren ≤ 5·10⁻¹⁵; L_u² = u² für alle Muster bis drei Wände (symbolisch wahr).
- Qiskit und HDL-Vergleich nicht einschlägig.
- Grenzen: nur das Wandprodukt aus k452 mit Vorzeichen g = ±1 je Wand, bis drei Wände; Feldregel mit Linksmultiplikation, Startwert ψ₀ = 1.

## Frage
H275 brauchte die Setzung „innerer Feldwert = Lage in der äußeren Wand, in Wandbreiten, Anschluss 1 in der Mitte“. Folgt sie aus der Feldregel
ψ′ = u w ψ (k253) an den Wänden des Turms (k449, k452)?

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A eine Wand | Spiegelwand (j² = +1): ψ = cosh s + j sinh s, also j-Anteil zu 1-Anteil = tanh s; Anteile an e∓ = (1 ∓ j)/2 im Verhältnis e^(−2s). Verdrehung (i² = −1): tan s. Der Basiswechsel (1, j) ↔ (e₊, e₋) ist exakt x = (1−b)/(1+b). | K1 | erfüllt |
| A Frame-Leiter | Mit Portgewichten 1 : x, x = e^(−2η): P bei η = 0, M bei η_b = −ln β_sym = 0,598918 (b = tanh η_b = 1/γ_L = 0,536279), R bei η → ∞, T bei −η_b (j ↦ −j). γ_L = coth η_b. | K1 | erfüllt |
| B Null-Einheit | Zwei Wände, davon mindestens ein Spiegel: Es gibt Einheiten mit u² = 0 (z. B. Spiegel + Verdrehung, e₁ + e₂). Dann ist exp(u s) = 1 + u s exakt, und das Komponentenverhältnis ist **gleich s** (Wolfram: exp·1 = {1, s, s, 0}). | K2 | erfüllt |
| C Klassifikation | Eine Wand: kein Null-Kegel. Zwei Wände: Signatur (2, 1) für (+,+), (+,−), (−,+), Null-Kegel der Dimension 2; (−,−) = ℍ ohne. Drei Wände: Signatur (4, 3) für alle sieben Muster mit mindestens einem Spiegel, Null-Kegel der Dimension 6; (−,−,−) = 𝕆 ohne. L_u² = u² gilt überall, die Regel schließt also. | K2 | erfüllt; blind |
| C Nebenbefund | Zwei Spiegelwände geben eine Verdrehung: e₁² = e₂² = +1, aber (e₁e₂)² = −1. | – | vorab vermutet, bestätigt |
| D Familie | u = c_m j + c_t i mit q² = c_m² − c_t²: Verhältnis ρ(p) = tanh(q p)/q, Steigung 1 bei p = 0 für jedes q, Reihe p − p³q²/3. Bei p = ½ ln 3 liegt ρ im 2σ-Korridor für q² ∈ [−0,00864; +0,00420]. Das Zählpostulat entspräche q² = −0,00180. | – | blind in den Zahlen |
| E Lesarten | Dieselbe Tiefe p = ½ ln 3: Spiegel ½ (außerhalb), **Null 0,549306 (im Korridor)**, Verdrehung 0,612151 (außerhalb). Umgekehrt für β_sym: tanh β_sym = 0,500075. Keine Bestandsgröße von M (1/γ_L, p₁, arctan β_sym, x) liegt im Korridor der Spiegel-Lesart [0,499826; 0,500358]. | K3 (ii) | nicht erfüllt |

## Urteil nach den festen Kriterien
- **K1 erfüllt.** Die Regel an der Spiegelwand gibt tanh und e^(−2s) und reproduziert das Wörterbuch x = (1−b)/(1+b) samt Frame-Leiter (Rest ≤ 2·10⁻¹³,
  symbolisch 0).
- **K2 erfüllt.** Der Turm enthält einen exakt linearen Fluss: die Null-Einheit. Sie braucht mindestens zwei Wände, davon mindestens eine
  Spiegelwand. Der reine Divisionsturm (alle g = −1) hat keine.
- **K3 nur mit Setzung.** (i) Der Bestand zeichnet nicht aus, dass an der Wand zu M Spiegel und Verdrehung gleich stark sind. P (1 : 1) ist der
  Punkt η = 0 des Spiegelflusses, nicht die Bedingung u² = 0; die Rechnung weist beides nicht als dieselbe Bedingung aus. (ii) Es gibt keine
  unabhängig als ½ definierte Bestandsgröße von M im Korridor von tanh β.
- **Zählpostulat:** von der Regel nicht geliefert (es entspräche q² = −0,0018, einem Wert ohne Auszeichnung).
- **trägt teilweise.**

## Was die Rechnung zeigt
1. **Die Setzung aus H275 ist als Fall der Feldregel benennbar.** „Lage linear, Anschluss 1 in der Mitte“ ist genau der Fluss mit u² = 0. Die
   Familie ρ = tanh(q p)/q hat für jedes q den Anschluss 1; linear ist sie nur bei q = 0. Zwischen Spiegel (tanh p < p) und Verdrehung
   (tan p > p) liegt die Null-Lesart genau dazwischen. „Rapidität als Geschwindigkeit gelesen“ heißt in der Regel: Spiegel und Verdrehung
   gleich stark (parabolischer Fluss).
2. **Die verbleibende Setzung in schärfster Form:** An der Wand, über die M erreicht wird, gilt u² = 0, und dieselbe Tiefe hat in der reinen
   Spiegel-Lesart das Verhältnis ½. Gleichwertig: tanh β_sym = ½. Die Daten verlangen dafür |q²| unter etwa 0,5 %, also Gleichheit der beiden
   Stärken auf besser als ein Prozent. Das ist eine Feinabstimmung, solange kein Grund für u² = 0 bekannt ist.
3. **Das Wörterbuch des Bestands folgt aus der Spiegelwand.** Die in k395 gesetzte Rückführregel x = (1−b)/(1+b) ist der Wechsel zwischen den
   Basen (1, j) und (e₊, e₋) der split-komplexen Stufe. Voraussetzung ist die Lesart, dass die Einheit des Kompensators (σ_x in r70, C = ½(1 + σ_x))
   die Spiegeleinheit j der Wand ist. Dann sind die Frames P, M, R, T Punkte eines Flusses mit der Rapidität η_b = −ln β.
4. **Drei lineare Parameter für denselben Frame M:** η_b = −ln β = 0,5989 (Spiegel, von P), α = arctan β = 0,5024 (Verdrehung, von R),
   ε = artanh β = 0,6175 (Schub, von R; Maske H45). Nur die Null-Lesart hätte β selbst als Parameter.
5. **Zwei Spiegel geben eine Verdrehung.** Das berührt die offene Frage aus k452 („woher die Verdrehung kommt“): Schon zwei stabile Spiegelwände
   enthalten eine Einheit mit Quadrat −1. Den Divisionsturm gibt das nicht (die Algebra bleibt split, mit Nullteilern), aber die Verdrehung muss
   nicht eigens gesetzt werden, sobald zwei Spiegelwände da sind.
6. **Der Divisionsturm allein kann die Lorentz-Lesart nicht tragen.** Ohne Spiegelwand gibt es weder tanh noch den linearen Fluss, nur tan.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| Regel an Spiegel-/Verdrehungswand: tanh, tan, e^(−2s); u² skalar, L_u² = u² bis drei Wände | **hergeleitet** (exakt, zwei Werkzeuge) |
| Null-Einheit u² = 0 ⇒ Verhältnis = Tiefe; Existenz genau bei ≥ 2 Wänden mit ≥ 1 Spiegel | **hergeleitet** |
| (e₁e₂)² = −1 für zwei Spiegelwände | **hergeleitet** (vorab vermutet) |
| x = (1−b)/(1+b) als Basiswechsel; Frame-Leiter mit η_b = −ln β | **hergeleitet** unter der Lesart σ_x = j |
| Kompensator-Einheit σ_x = Spiegeleinheit j der Wand | **gesetzt** (Lesart, neu ausgesprochen) |
| An der Wand zu M gilt u² = 0 (Spiegel und Verdrehung gleich stark) | **gesetzt** (kein Grund im Bestand) |
| Spiegel-Lesart derselben Tiefe = ½ | **gesetzt** (keine Bestandsgröße; Eingabe ½ wie in H271/H275) |
| ½ ln 3 im Korridor | **nachträglich** (seit H271 bekannt) |
| Fenster q² ∈ [−0,0086; +0,0042]; Zählpostulat bei q² = −0,0018 | gerechnet; kein Abgleich mit φ (vorab ausgeschlossen) |

## Festschreibung (unverändert)
Zählpostulat β = 0,5494056, m_W = 80,3615 GeV (Register v5.7.0). Lorentz-Lesart β = ½ ln 3, m_W = 80,3572 GeV (Alternativlesart). In der
Sprache dieses Tests: q² = −0,0018 gegen q² = 0.

## Offen
- Ein Grund für u² = 0 an der Wand zu M (Spiegel und Verdrehung gleich stark). Kandidat ohne Rechnung: eine Erhaltungs- oder
  Stabilitätsbedingung an der Wand; das wäre ein eigener Test.
- Ein Grund für die Eingabe ½ in der Spiegel-Lesart.
- Ob die Lesart σ_x = j mit der Sektorregel und Konvention F verträglich ist (r70 nennt zwei Achsen der Scheibe; hier nur die HC-Achse benutzt).
- OP1 offen; Grund für die Casimir-Fläche unverändert offen.

## Vergeben
H276, k493, k493b. Nächste freie Nummern: H277, k494 (vor Vergabe gegen `origin/main` und offene Zweige prüfen).
