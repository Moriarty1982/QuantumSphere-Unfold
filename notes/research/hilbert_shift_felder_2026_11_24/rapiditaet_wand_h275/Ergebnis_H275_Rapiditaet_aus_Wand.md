# Ergebnis H275 (k492): Die Wand macht die Rapidität additiv, aber nicht zu unserer Messgröße

**Datum:** 2026-11-29. **Vorab:** `Vorab_H275_Rapiditaet_aus_Wand.md` (Commit 18d612f, Nachtrag db94761; beide vor dem ersten Lauf).
**Urteil: trägt teilweise** (nach den festen Kriterien: K1 erfüllt, K4 für genau eine Zahl, K2 nur mit neuer Setzung, K3 erfüllt mit Vorbehalt).
**Überwiegend nicht blind** (Erkundung mit festem Urteilskriterium); blind waren die Zahlen der Wandrechnung (Teil B), die Zufallsphasen (Teil D)
und der Abgleich des Turms mit dem Bestand (Teil E). OP1 bleibt offen. Weder ½ ln 3 noch das Zählpostulat ist durch den Mechanismus hergeleitet.

## Werkzeuge und Prüfungen
- `k492_test_h275.py` → `k492_out.txt` (Python: mpmath 30 Stellen, numpy, scipy DOP853 für die Wandgleichung).
- `k492b_gegenprobe.wl` → `k492b_out.txt` (Wolfram Language, unabhängig: symbolische Nullreste für A1–A3, PolyLog-Form und NIntegrate für A4,
  NDSolve für Teil B, Zahlen für C und E). Alle gemeinsamen Zahlen stimmen auf die ausgegebenen Stellen überein. Warnungen des Wolfram-Laufs
  (Symbol::undefined2, NSum::precw, Infinity::indet) stehen in der Ausgabedatei; sie ändern keinen Wert.
- Kontrollen: Eckart-Form gegen ODE ≤ 9,5·10⁻¹⁴ (Schranke 10⁻⁸); Flusserhaltung ≤ 5,6·10⁻¹² (Schranke 10⁻⁹); Additivitätsreste ≤ 4,4·10⁻¹⁵.
- Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung, kein RUN_TAPE, kein endlicher Suchablauf).
- Grenzen: ebene Wand, ein reelles Sondenfeld, konstante Reflexionsamplituden im Casimir-Teil; m_W PDG 2026 wie k358/k488.

## Frage
Marc, 29.11.2026: Lässt sich aus der Wechselwirkung von innerem und äußerem Feld erklären, warum die Rapidität der übergeordneten Stufe bei uns als
Geschwindigkeit gilt (H271: β_sym ≈ artanh ½ = ½ ln 3)?

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A1 Wandprofil | Die BPS-Gleichung des Kinks aus k449, φ′ = (1−φ²)/w, ist die Boost-Gleichung dβ/dη = 1−β². Verschieben längs der Wand ist Einstein-Addition (Wolfram: Rest 0). Tiefe in der Wand = Rapidität, Feldwert = Geschwindigkeit. | K1 | erfüllt |
| A2 Durchgang | Eine verlustfreie Stufe k₁ → k₂ ist exakt ein Boost in SU(1,1) mit η = ½ ln(k₁/k₂), r = tanh η. Zwei Stufen ohne Zwischenphase: η addiert sich (Rest 0). | K1 | erfüllt |
| A4 Casimir-Spalt | E/E_ideal = Li₄(r₁r₂)/ζ(4); bei r₁r₂ = −1 exakt −7/8 (k449). Die Energie hängt nur vom **Produkt** ab: gleiche Rapiditätssumme ln 3 gibt 0,2348; 0,1696; 0,0769, gleiches Produkt ¼ gibt immer 0,2348. | K1 | nicht erfüllt (Casimir kennt keine Rapidität) |
| A3 Bestand | Aus γ_L = (1+x)/(1−x) folgt 1/γ_L = tanh(−ln β) (Rest 0). Der Bestand enthält also schon eine zweite Rapidität η_b = −ln β = 0,598918 zur „Geschwindigkeit“ b = 1/γ_L = tan θ_W. Mit ε = artanh β gilt sinh 2ε · sinh η_b = 1 (Form der Kramers–Wannier-Dualität). | – | hergeleitet (Identität) |
| B Wand 3 : 1 | Scharfe Wand: \|r\| = ½. Glatte Wand: \|r\| → 0 und Amplitudenverhältnis → 1/√3. Dazwischen exakt die Eckart-Form (sechs Breiten, Rest ≤ 10⁻¹³). | Kontrolle | bestanden |
| C Kandidaten | Von elf vorab festen Zahlen liegt neben dem Zählpostulat nur ½ ln 3 im Korridor (C3; C8 in eigener Flusseinheit ist dieselbe Zahl). | K4 | erfüllt für genau eine Zahl |
| D Phasen | Mit zufälligen Zwischenphasen ist artanh\|r\| immer kleiner als die Summe (N = 2: Mittel 0,359; N = 8: Mittel 0,178 statt 0,5493). Nur bei Phase 0 (Anschluss) gilt die Summe exakt. | Grenze | Additivität braucht Phasenanschluss |
| E Turm | v ↦ artanh v ab ½: 0,5; 0,5493; 0,6174; 0,7208; 0,9092; dann 1,52. Kein neuer Treffer in der Bestandsliste (nur der bekannte: 0,5493 gegen β_sym und p₁). | – | kein Befund |

### Die Kandidaten (Teil C)

| Nr. | Größe an einer Wand 3 : 1 | β | z (m_W) | im 2σ-Korridor |
|---|---|---|---|---|
| C1 | Reflexionsamplitude r = ½ | 0,5 | −275 | nein |
| C2 | glatte Amplitude e^(−η) = 1/√3 (die Regel des Bestands, k395/k396) | 0,57735 | +152 | nein |
| C3 | η = ½ ln 3 (Tiefe in Wandbreiten, Anschluss 1 in der Mitte) | 0,549306 | −0,68 | **ja** (nicht blind, H271) |
| C4 | Tiefe in Compton-Einheiten 1/m: ln 3 | 1,0986 | – | nein |
| C5 | Gegenrichtung tanh ½ | 0,46212 | −487 | nein |
| C6 | Wechselschleife β = e^(−β) (Ω) | 0,56714 | +97 | nein |
| C7 | Sinus-Gordon-Wand (eigene Einheit; Anschluss-Normierung) | 0,88137; 0,56110 | +1272; +64 | nein |
| C8 | φ⁶-Wand (eigene Einheit; Anschluss-Normierung) | 0,549306; 0,19421 | −0,68; −1722 | ja (gleiche Zahl wie C3); nein |
| C9 | Zählpostulat (Vergleich) | 0,5494056 | −0,13 | ja |

## Urteil nach den festen Kriterien
- **K1 (Additivität): erfüllt** in zwei von drei Bildern (Wandprofil, Durchgang). Der Casimir-Spalt mit dem Verhältnis −7/8 trägt nichts bei.
  Die Additivität gilt nur bei Phasenanschluss (Teil D); das ist dieselbe Annahme wie die „stetige Phase“ in k449.
- **K2 (Richtung): nur mit neuer Setzung.** β_sym hat im Modell die Rolle eines Amplitudenverhältnisses der zwei Ports (x = β², γ_L = (1+x)/(1−x)).
  Eine Wand bietet als Amplitudenverhältnis nur r = ½ oder e^(−η) = 1/√3 an, beide weit außerhalb. Linear gleich η ist allein die **Tiefe in der
  Wand** (gleichwertig der Logarithmus des Amplitudenverhältnisses). Damit β_sym diese Tiefe ist, braucht es eine neue Identifikation:
  „Der Feldwert der inneren Stufe ist die Lage in der Wand der äußeren Stufe, gemessen in Wandbreiten, mit Anschluss erster Ordnung in der Wandmitte.“
  Physikalisch ist das das Lagefeld (Nullmode) einer Wand, also üblich; im Bestand (k449, k452, k253, H45) steht es nicht.
- **K3 (Eingabe ½): erfüllt mit Vorbehalt.** Verhältnis-artig im Bestand ist b = 1/γ = ½ im glatten Fall (k395). Die Regel des Bestands macht aus
  genau diesem ½ aber β = e^(−η) = 1/√3 (C2), nicht ½ ln 3. Der Spektralversatz ½ aus H270 ist additiv und gäbe typgerecht tanh ½ (C5, −487σ).
  Die Ladungen 3/2 : ½ (H270) geben r = ½ und η = ½ ln 3; das ist **nachträglich** gefunden.
- **K4 (Zahl): erfüllt für genau eine Zahl**, ½ ln 3. Der typgerechte Mechanismus (Amplitudenverhältnis) gibt nur Zahlen außerhalb.
- **Zählpostulat:** vom Mechanismus nicht erreicht (Zählsumme bei γ(½ ln 3) = 4,7·10⁻⁴; Abstand 9,95·10⁻⁵ > 10⁻⁶).
- **trägt teilweise.** Erfolg für ½ ln 3 hätte K1–K4 ohne neue Setzung verlangt; das ist nicht erreicht.

## Was die Rechnung zeigt
1. **Marcs Vermutung trifft zur Hälfte.** Die Kopplung innen/außen macht die Rapidität zur natürlichen additiven Größe: längs der Wand (Tiefe) und
   über gestapelte Wände (Summe). Der einzelne Messwert an einer Wand ist tanh davon. Das ist hergeleitet.
2. **Die Richtung folgt nicht.** Dass wir die additive Größe selbst als β_sym ablesen, verlangt die Setzung „innerer Feldwert = Lage in der äußeren
   Wand“. Sie ist benennbar und physikalisch gewöhnlich, aber neu.
3. **Der glatte Fall des Bestands ist genau eine Wand 3 : 1.** b = ½ und β = 1/√3 (k395/k396) sind Reflexion der scharfen und Amplitude der glatten
   Wand mit demselben η = ½ ln 3. H271 liest stattdessen η selbst. In der Sprache des Bestands lautet die Lorentz-Lesart also: β_sym = η_b des
   glatten Falls, statt β = e^(−η_b). Das sind zwei verschiedene Regeln für dieselbe Wand; die Daten liegen bei der zweiten (η), nicht bei der des Bestands.
4. **Die Zahl hängt an der Wandform und an der Einheit.** Die φ⁴-Wand aus k449 gibt ½ ln 3 nur in Wandbreiten (in Compton-Längen ln 3). Eine
   Sinus-Gordon-Wand gäbe 0,881 oder 0,561, beides außerhalb. Der Wert setzt also V = λ(φ²−1)² und die Einheit voraus.
5. **Turm ohne Gewicht.** Ab ½ bleiben fünf Werte unter 1; ab 0,52 sind es vier, ab 0,45 sechs. Die Zahl fünf ist nicht robust.
6. **Trefferdichte.** ln(1+√2) trifft m_W/m_Z auf 1,0σ (relativ 1,1·10⁻⁴) ohne jede Begründung. Treffer dieser Güte sind billig; die Nähe von
   ½ ln 3 allein bleibt deshalb kein Beleg (wie in H271: p = 3,5–23 %).

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| BPS-Fluss der φ⁴-Wand = Boost-Fluss; Stufe = Boost in SU(1,1); Rapiditäten addieren sich bei Phasenanschluss | **hergeleitet** (exakt, zwei Werkzeuge) |
| Casimir-Energie hängt vom Produkt r₁r₂ ab, nicht von der Rapiditätssumme | **hergeleitet** |
| 1/γ_L = tanh(−ln β); sinh 2ε · sinh η_b = 1 | **hergeleitet** (Identität im Bestand) |
| Wand als φ⁴-Kink, jede Stufe eine Wand, Phasenanschluss | **gesetzt** (k449, k452; unverändert) |
| „Innerer Feldwert = Lage in der äußeren Wand, in Wandbreiten, Anschluss 1 in der Mitte“ | **gesetzt, neu** (würde K2 schließen) |
| Eingabe ½ als Verhältnis an der Wand (b = ½ glatt; oder 3/2 : ½) | b = ½ aus dem Bestand; 3/2 : ½ ⇒ r = ½ **nachträglich** |
| ½ ln 3 im Korridor | **nachträglich** (seit H271 bekannt, nicht blind) |
| Glatter Fall = Wand 3 : 1 mit r = ½ und Amplitude 1/√3 | **nachträglich** bemerkt (vor der Rechnung, in Kenntnis des Ziels) |
| ln(1+√2) ≈ m_W/m_Z | Zufallskontrolle, keine Lesart |

## Festschreibung (unverändert gegenüber H271, kein Nachjustieren)
- Zählpostulat: β = 0,5494056, m_W = 80,3615 GeV, e^(2β) = 3,000597.
- Lorentz-Lesart: β = ½ ln 3 = 0,5493061, m_W = 80,3572 GeV, e^(2β) = 3 exakt.
- Das Register v5.7.0 bleibt beim Zählpostulat (Folge „trägt teilweise“ laut Vorab-Notiz). Die Lorentz-Lesart bleibt Alternativlesart.
  Beide trennt eine m_W-Messung mit 1–2 MeV Gesamtunsicherheit.

## Offen
- Ob die Setzung aus K2 aus der Feldregel ψ′ = u w ψ (k253) oder aus der Feldgleichung der Kopien folgt (das Lagefeld einer Wand als innere Stufe).
  Das wäre ein eigener Test mit neuer Vorab-Notiz; hier nicht gerechnet.
- Warum die Wand die φ⁴-Form haben sollte (einzige Form, deren BPS-Fluss eine Möbius-Gruppe des Feldintervalls ist; als Auswahlgrund nicht geprüft).
- Grund für die Casimir-Fläche im Zählpostulat: unverändert offen. OP1 offen.

## Vergeben
H275, k492, k492b. H274/k491 gehören dem Parallel-Thread (Eindeutigkeit von J). Nächste freie Nummern: H276, k493 (vor Vergabe gegen `origin/main`
und offene Zweige prüfen).
