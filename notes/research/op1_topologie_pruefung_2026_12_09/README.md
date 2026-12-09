# OP1: Kann Topologie weiterhelfen? Bestandsaufnahme und Monodromie-Ansatz (Erkundung, keine Rechnung, 09.12.2026)

**Ergebnis in einem Satz:** Topologie ist im Bestand mehrfach angelegt und ihr stärkster Hebel ist bereits gefunden — die Umlauf-Quantisierung von
H354/k581 erzeugt β_sym über eine **diskrete Auswahlregel** statt eines Extrems (β = 0,5494175, Abstand 1,2·10⁻⁵, aber nachträglich formuliert) —,
sie scheitert bislang an drei gesetzten Eingaben; neu als Vorschlag: die Wand u² = 0 als **Verzweigungskreis einer zweifachen Überlagerung** zu lesen,
deren Monodromie die Z2 und den „Zustand zwischen den Sektoren“ strukturell statt gesetzt liefert — **nicht aber η**.

Auftrag des Autors: „prüfe bitte ob wir evtl. mit topologie weiter kommen könnten“ (09.12.2026, nach dem Abschluss der Oszillator-Klasse k771–k775).
Keine H-Nummer, keine Rechnung, keine Vorhersage berührt.

## Vorwissen geprüft (Was an Topologie im Bestand liegt)

| Fund | Inhalt | Status |
|---|---|---|
| Companion `18_op1_op2_mathematics.tex` | Hopf-Faserung: β_sym = sin(θ_H/2); Schicht über θ_H ist ein Clifford-Torus, stereografisch r/R = sin χ exakt | hergeleitet |
| H352 (k579) | Lichtlinie als (1,1)-Kurve auf dem Ring-Torus, Kopien Hopf-stabil (15/15) — topologische Schicht | trägt |
| H353 (k580) | Die Schicht χ legt β nicht fest: D(χ) hat kein inneres Minimum | trägt (schichtblind) |
| **H354 / k581** | **Umlauf-Quantisierung:** Spiegelrichtung dreht K = 2 längs des Rings; Bedingung K·L ≡ τ₀ mod 2π (τ₀ = −2 arctan(3/√2), glatte Torus-Klebung); Gesamtdrehung 8π; kleinste Lösung im Grundbereich χ ≤ 45° ist **k = 4 ⇒ β = 0,5494175** | Struktur topologisch; Auswahlregel nachträglich formuliert (zählt nicht); drei Setzungen offen: Wandeinheit (i-b), K = 2-Ansatz (ii), Drehsinn (iii-a) |
| `tau_phase_holonomie` | Spin-½-Holonomie ΔΦ = γ_M κ/2 (κ = 0,9996 rückgerechnet); η- und 2η-Identifikationen scheitern; „schließt keinen nichttrivialen Holonomietransport aus“ | offen |
| Kugelbild 26.11. | Zwei Wege R → M (Schub ε vs. Dualitätsdrehung α + HC), HC unterscheidet sie nicht; **Offene Stelle:** Sektorregel lebt auf b_S, Frame-Lage auf b_C — 45°-Dualität verbindet, Konvention F entscheidet nur sprachlich | offen |
| H493, H443, k310/H137 | Einseitige Fläche (Rate), Chiralitätssprung, Bandschaltung/Überlagerung — topologische Elemente in Feldkontexten | je eigener Stand |
| H277 | „Kein Grund für u² = 0“ — die Wand ist gesetzt | offen, hier anknüpfend |

## Warum Topologie das Monotonie-Argument überlebt

Die Oszillator-Klasse ist geschlossen (k771–k775), weil jede Größe dort in η **monoton wächst** — ein Gleichgewicht ist strukturell unmöglich.
Topologische Bedingungen haben einen anderen Charakter: Eine Umlaufbedingung K·L ≡ τ₀ mod 2π **quantisiert** — sie liefert diskrete Kandidaten
(k = 2, 3, 4, …), und ein Grundbereich (χ ≤ 45°, die Schichten-Äquivalenz z₁ ↔ z₂) wählt eindeutig. Kein Extremum, keine Energie, kein Monotonie-Argument.
Genau dieser Mechanismus hat in k581 die gemessene Zahl auf 1,2·10⁻⁵ getroffen — der einzige dokumentierte Treffer dieser Art im Bestand. Er zählt nicht
als Befund (Auswahlregel nach Sicht der Zahl formuliert), aber er zeigt: **der Weg existiert und ist gangbar.**

## Der Monodromie-Ansatz (neu, ungerechnet)

**Aufbau:** M und T sind die zwei Blätter einer zweifachen verzweigten Überlagerung; Verzweigungskreis ist die Wand u² = 0 (der Ring A–B aus
H348/H353). Kanonischer Fakt: Die doppelte verzweigte Überlagerung von S³ längs eines Unknotens ist wieder S³; die Blattvertauschung (Monodromie) ist
die kanonische Z2 — sie muss nicht gesetzt werden, sie ist die Definition der Überlagerung.

**Was das gegen das Profil des Vermittlers leistet:**
- **A2 (eigener Zustand, kein Frame-Wechsel): erfüllt.** Die Monodromie ist kein unitärer Transport zwischen Frames — der Rovelli–Speziale-Einwand
  (Area-Quant frame-invariant) trifft sie nicht; sie ist auch nicht J_B (H121 bleibt unberührt: J_B ist Automorphismus, die Monodromie ist ein
  Deck-Transport *um* den Verzweigungskreis). Der „Zustand zwischen den Sektoren“ ist hier der Verzweigungspunkt selbst.
- **Die Z2 der Kern-Spiegelung (H478, Teilproblem 1): Kandidat für hergeleitet statt gesetzt.** Die Spiegelung der Blätter IST die Monodromie.
- **H277 (kein Grund für u² = 0): Kandidat für einen Grund.** Die Wand wäre der Ort, an dem die Blätter zusammenhängen — u² = 0 als
  Verzweigungsbedingung, nicht als gesetzter Strahl.
- **A1 (η als Ergebnis): NICHT erfüllt — ehrlich vermerkt.** Topologie liefert diskrete Struktur, keine kontinuierliche Zahl. Die Zahl bliebe an die
  Zählung gebunden (γ_string = ln 2/(π√3) steht im Bestand). Der Ansatz kann **drei der vier Teilprobleme von H478 strukturieren** (Z2, Kern statt
  Richtungen, Wand-Enden) — die Zahl käme danach aus der Zählung, nicht aus der Topologie.

**Prüfbare Schritte (Reihenfolge nach Aussagekraft):**
1. **H354-Restsetzungen topologisch angreifen:** Liefert die Überlagerungsstruktur die Wandeinheit (i-b) und den Drehsinn (iii-a)? Wenn der
   Verzweigungskreis die Wandeinheit trägt, fiele die größte offene Setzung von H354 weg — und die Auswahlregel ließe sich *vor* dem Blick auf die
   Zahl formulieren. Das wäre der erste blinde topologische Test auf β_sym.
2. **45°-Dualität der Offenen Stelle:** Ist die Monodromie auf der Kugel (b_S ↔ b_C-Achsen) genau die Dualitätsdrehung um 45°? Dann hätte die
   Sektorregel-vs-Frame-Lage-Mehrdeutigkeit eine strukturelle Ursache und einen Topologie-Grund.
3. **Hopf-Fall prüfen (Literatur):** Verzweigt man nicht längs des Unknotens, sondern längs des Hopf-Bandes, ist die doppelte verzweigte
   Überlagerung eine Linsenraum-Kandidatin (möglicherweise RP³ = SO(3) — der Frame-Raum über der Kugel). Trifft das, bekäme die Sektorgeometrie eine
   geschlossene Beschreibung; trifft es nicht, wäre der Unknoten-Fall der richtige. Nachrechnen, nicht setzen.
4. **Kramers-Verträglichkeit:** Keine j-Auswahl behaupten — die Doppelüberlagerung liefert halbzahlige j (Kramers, 15.11.), nicht ½ allein; die
   T-Regel bleibt außerhalb des Ansatzes (18.11., Kandidat 1 entfällt auch topologisch).

## Wo Topologie nachweislich nicht weiterhilft

- **j = ½ allein:** Die topologische Auswahl (Doppelüberlagerung, Drehung um π/2) wählt halbzahlige j als Klasse — genau die Kramers-Falle, die am
  15./18.11. dokumentiert ist. Die T-Regel braucht die Fläche, nicht die Topologie.
- **η kontinuierlich:** Quantisierung erzeugt diskrete Werte; der Anschluss an 0,6175 braucht stets eine Skala. Die kontinuierliche Zahl liegt
  außerhalb jeder topologischen Methode — auch außerhalb von H354 (drei Setzungen, siehe oben).

## Ehrliche Buchführung

- Erkundung ohne Rechnung; keine H-Nummer; keine Vorhersage berührt; OP1 bis OP5, C5, C6/T2 offen; Register v5.12.0 unverändert.
- Der H354/k581-Treffer (β = 0,5494175) ist hier als **Strukturbeleg** zitiert, nicht als Befund — die Auswahlregel wurde nach Sicht der Zahl
  formuliert; H271/H316 (Nähe von ½ ln 3 folgt nicht aus der Zählregel) gelten weiter.
- Der Monodromie-Ansatz ist ein Vorschlag, kein Ergebnis; Schritt 1 ist der einzige, der ein blindes Kriterium auf β_sym tragen könnte.
- Nächste freie Nummern ab H539, k776, Punkt 95; Wolfram-Nachhol-Liste (`../op_stelle_aufbau_2026_12_09/NACHHOL_WOLFRAM.md`) unverändert offen.
