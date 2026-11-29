# Ergebnis H280 (k497): Was passiert, wenn die Spiegelwand gekräuselt ist?

Stand 29.11.2026. Vorab-Notiz: `Vorab_H280_Gekraeuselte_Spiegelwand.md` (Commit 48bda9c, vor der Rechnung). Teilweise **nicht blind**: M1 und
die Richtung in M3 standen vor der Rechnung auf Papier fest; blind waren M2, M4 und alle Zahlen.

## Urteil
**Trägt teilweise** (K1 und K2 erfüllt, K3 nicht).

Es kommt auf die Art der Kräuselung an. Eine Kräuselung mit Drehsinn (die Spiegelrichtung dreht sich gleichmäßig weiter) wirkt wie eine
Verdrehung und kann u² = 0 herstellen. Eine Kräuselung ohne Drehsinn (hin und her, zufällig, oder quer zur Wand) schwächt den Spiegel nur und
führt von der Lesart weg. Nichts im Bestand legt die Drehrate fest.

## Befund
**1. Gleichmäßig gedrehter Spiegel (M1, exakt).** Für θ = K s ist ψ(s) = e^{−K s i/2} · exp(s (j + (K/2) i)). Im mitgeführten Rahmen ist der
Erzeuger konstant, u_eff = j + (K/2) i, mit u_eff² = 1 − K²/4.
- Die Kräuselung der Rate K wirkt wie eine Verdrehung der Stärke K/2. Das ist „zwei Spiegel geben eine Verdrehung“ (H276) als stetige Fassung.
- K < 2: tanh (Spiegel überwiegt). K > 2: tan (Verdrehung überwiegt). **K = 2: u_eff² = 0, Verhältnis = Tiefe exakt**, bei Tiefe ½ ln 3 also 0,549306.
- Bei K = 2 dreht sich die Spiegelrichtung über die Wandtiefe ½ ln 3 um ln 3 rad = 62,9°; eine volle Drehung braucht 5,72 Wandtiefen.
- Die W-Masse lässt K ∈ [1,99579; 2,00862], also 0,64 % Breite. Das Zählpostulat entspräche K = 2,00180 (Umrechnung, keine Herleitung).

**2. Sinusförmige Kräuselung (M2, blind).** Für θ = ε sin(K s) ist auf der ganzen Karte (1140 Punkte) u_eff² ≥ 0; es gibt keinen Bereich mit
Verdrehung. u_eff² berührt null nur an einzelnen Amplituden (für schnelle Kräuselung bei den Nullstellen von J₀, zuerst ε = 2,405; bei K = 2 bei
ε = 2,678). Dort ist die Monodromie die Einheit: Die Wand wirkt dann gar nicht, das ist kein linearer Fluss. Die direkte Lesart der Tiefe ½ ln 3
sinkt mit der Amplitude unter ½ (0,482 bei ε = 0,5; 0,429 bei ε = 1; 0,244 bei ε = 2, je K = 2). Für schnelle Kräuselung ist der effektive
Spiegel J₀(ε)-fach schwächer.

**3. Kräuselung quer zur Wand (M3).** Schwankt die Tiefe über die Fläche mit Streuung σ, so sinkt die Spiegel-Lesart: ⟨tanh⟩ = ½ − (3/8) σ² + …
(0,4963 bei σ = 0,1). Die Verdrehungs-Lesart steigt (0,6208 bei σ = 0,1). Die lineare Lesart bleibt. Beide äußeren Lesarten entfernen sich vom Korridor.

**4. Zufällige Rauigkeit längs der Tiefe (M4, nur Python).** Der Fluss bleibt exponentiell mit kleinerer Rate (Ljapunow-Exponent 0,97; 0,69;
0,22; 0,11; 0,014 für D = 0,1; 1; 4; 10; 100, für großes D etwa 1/D). Eine raue Spiegelwand bleibt ein Spiegel, nur schwächer.

**5. Kandidaten für K aus dem Bestand (Liste vorab fest, fünf Einträge).**

| K | Herkunft | u_eff² | Lesart der Tiefe ½ ln 3 | im Korridor |
|---|---|---|---|---|
| ½ | G auf den Richtungen | 0,9375 | 0,50277 | nein |
| 1 | Rechtsgewicht von G | 0,75 | 0,51131 | nein |
| 3/2 | G auf dem Kern | 0,4375 | 0,52635 | nein |
| 2 | Spinor-Verdopplung | 0 | 0,549306 | ja |
| 3 | Verhältnis 3 : 1 | −1,25 | 0,63066 | nein |

K = 2 trifft, zählt aber nach der Typfestlegung der Vorab-Notiz nicht als Herleitung: Im Bestand ist die Drehrate der Spiegelrichtung nicht an
die Spiegelstärke gebunden. K = 2 heißt „Verdrehung so stark wie der Spiegel“ und ist die Setzung aus H276 in anderer Gestalt.

## Was das für die Fragen des Koordinators heißt
- Koppelt die Kräuselung Hin- und Rückweg? Ja, aber nur eine Kräuselung mit Drehsinn erzeugt die Verdrehung, die u² = 0 braucht.
- u² → 0 als Mittelwert? Nein. Mittelung (M2, M3, M4) schwächt den Spiegel; wo u_eff² null wird, verschwindet die Wirkung ganz.
- Eigene Skala? Bei K = 2 ist die Ganghöhe der Kräuselung π in Einheiten der Spiegelstärke, also 5,72 Wandtiefen. Ein Bezug zu OP5 oder zu Massen
  ist nicht gerechnet; als Frage notiert.
- Verschiebt sie ½ Richtung β_sym? Nur die Kräuselung mit Drehsinn (von ½ bei K = 0 stetig bis ½ ln 3 bei K = 2). Alle anderen schieben nach unten.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** M1 exakt (Python und Wolfram symbolisch); Befunde zu M2 (Stichproben in beiden Werkzeugen, Karte nur Python), M3, M4 (nur Python).
- **Gesetzt:** das Modell „Spiegelrichtung hängt von der Lage ab“ in der Zwei-Wand-Algebra; Lesart im mitgeführten Rahmen; Tiefe ½ ln 3; für
  den Treffer die Drehrate K = 2.
- **Nachträglich:** nichts Neues; die Nähe von ½ ln 3 zum Korridor stammt aus H271.
- **Berichtigung während der Auswertung:** Der erste Lauf las in Teil B die Tiefe mit tanh(q p)/q; das gilt nur bei Hinweg-Rate 1 und gab für
  M2 falsche Lesarten (einmal scheinbar im Korridor). Ersetzt durch die direkte Lesart aus ψ(p₀); abgelegt ist nur der berichtigte Lauf.

## Look-elsewhere
Fünf feste Kandidaten für K, einer trifft, und der ist die bekannte Setzung. M2, M3 und M4 haben freie Parameter (ε, K, σ, D); keiner führt in
den Korridor, außer man stellt in M1 die Drehrate auf 0,64 % genau ein. Das ist einstellbar, keine Vorhersage.

## Folge (wie vorab festgelegt)
- Register bleibt beim Zählpostulat. OP1 bleibt offen. Keine Companion-Runde aus diesem Thread.
- Kurztext: ein Satz (`../null_fluss_h276/Kurzfassung_fuer_Artikel.md`, „Ergänzung H280“).
- Offene Frage in neuer Gestalt: Was bindet die Drehrate der Spiegelrichtung an die Spiegelstärke (K = 2)? Dazu als Frage, nicht gerechnet:
  Die Ganghöhe wäre eine Länge der Wand selbst (Bezug zu OP5/Massen ungeprüft).

## Werkzeuge und Grenzen
Python (numpy, scipy, mpmath): Monodromie, Karte, Mittelungen, Zufallsweg. Wolfram Language: M1 symbolisch, M2-Stichproben mit NDSolve, M3.
Qiskit und HDL nicht einschlägig. Grenzen: Zwei-Wand-Algebra; Kräuselung nur als Lage-Abhängigkeit der Spiegelrichtung; M4 mit einer Realisierung
je D (statistischer Fehler etwa 1 bis 2 %).
