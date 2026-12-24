---
test: H647
blind: partial
not_blind: [Aussage a (Sätze 1 bis 3), dass a schließlich fällt (folgt schon aus der Norm, Bestand)]
---
# Ergebnis H647: Unter der Ablesung des Bestands hält die Expansion nicht an; im Mittel wächst a nur mit einer anderen, neu gesetzten Ablesung

**24.12.2026.** Vorab `Vorab_H647_Expansion_Rueckwirkung.md` (Commit 24f9b28, vor der Rechnung). Beweis `Beweis_H647.md`.
Rechnung `k922_expansion_rueckwirkung.py` → `k922_out.txt` (Daten `k922_daten.json`); Wolfram `k922b_gegenprobe.wl` → `k922b_out.txt`; Bild `k922_bild.py` → `k922_expansion.png` (keine neue Rechnung).
Werkzeuge: Python (scipy), Wolfram (symbolisch, NDSolve); Qiskit nicht nötig. Modelle: Hypothese, Beweis, Urteil Claude Fable 5.2; Gegenleser zwei Opus-Instanzen; Rechnung Sonnet.

## Urteil: trägt nach Wortlaut der Vorab-Regel (a, b1, b2, b3, c1 und c2 erfüllt)
Unter der Ablesung des Bestands a³ = λJ/t hält die Expansion nicht an (bewiesen) und endet früh (Zahlen). Im Mittel wachsendes a gibt es in der geprüften Familie nur mit fallendem f, und das ist eine neue Setzung ohne Grund im Bestand. Kein Mensch hat den Beweis geprüft.

- **a erfüllt (nicht blind):** Satz 1 (f = t): e^(−8λ)·t₀/t ≤ a³(t)/a³(t₀) ≤ e^(8λ)·t₀/t; a(t) < a(t₀) für t > t₀e^(8λ); gesamte Expansion höchstens 8λ/3 e-Falten; ein Abschnitt [t₁, t₂] mit H ≥ 0 hat ln(t₂/t₁) ≤ 4λ/t₁; a³·t → λJ_∞ > 0, a fällt genau wie t^(−1/3). Satz 2 (f wachsend): a³·f bleibt im festen Band; f beschränkt ⇒ a zwischen zwei positiven Konstanten. Satz 3 (f fallend): J > 0 für alle Zeiten, a³ ≤ λ/(2f), keine erzwungene Expansion. Zwei Gegenleser (Modell-Instanzen) fanden in den nummerierten Aussagen keinen Fehler; eine Bemerkung und ein Schlusssatz waren zu stark formuliert und sind berichtigt, zwei kleine Lücken geschlossen (`Beweis_H647.md`, Abschnitt „Nach dem Gegenlesen“).
- **b1 erfüllt (blind):** Saat 647, 141 ausgewählte Starts, f = t: die erste Expansion endet in 141 von 141 Läufen, t_E zwischen 0,612 und 1,416 (Median 1,051).
- **b2 erfüllt (blind):** a(64) < a(t₀) in 141 von 141 Läufen (a(64)/a₀ zwischen 0,225 und 0,873).
- **b3 erfüllt (blind):** größte Expansion im Median 0,091 e-Falten (höchstens 0,789).
- **b4 (Messung):** Median von t_E mit Rückwirkung 1,051, ohne 0,941, Verhältnis 1,12. Die Rückwirkung verlängert die erste Expansion nicht nennenswert (Erwartung 1 bis 1,5 getroffen).
- **c1 erfüllt (blind):** a(64) > a(t₀) in 141 von 141 Läufen für q = 1 und für q = 3 (a(64)/a₀ im Median 5,2 bzw. 136; a = t gäbe 128).
- **c2 erfüllt (blind):** q = 3: H wechselt in 141 von 141 Läufen mindestens dreimal das Vorzeichen (Median 74 Wechsel).
- **c3 nach Wortlaut erfüllt, die Abschätzung dahinter ist falsch:** q = 3 auf [32, 64]: Median der Gipfel a³/a₀³ = 4,5·10⁶ (Schwelle über 10⁴), Median der Täler 10^(−6,5·10⁵) (Schwelle unter 10³). Die Vorab-Notiz erwartete Täler von der Ordnung 1. Tatsächlich bricht a in sehr schmalen Abschnitten fast auf null ein (Zeitanteil mit a < a₀ auf [32, 64] im Median 5,7·10⁻⁷, nachträglich gemessen).

## Was das heißt
- **Bestand (f = t):** J steigt nach dem Start um den Faktor 1,7 bis 7,7 (10 bis 90 %, bei t = 64) und bleibt dann stehen; a³ = λJ/t fällt deshalb wie 1/t. Die Expansion der ausgewählten Starts dauert im Median bis t ≈ 1,05 und bringt 0,09 e-Falten. Die Sperre aus H645/H646 hält J von null fern, sie hält aber die Expansion nicht.
- **Berichtigung zu H646, Nachtrag Z1:** dort stand „H → −1/(3t)“. Das ist falsch; es gilt nur im Mittel (Satz 1.6). Ein Gegenleser gab ein Beispiel mit Beweis (ein Qubit), in dem H nicht einmal gegen null geht. H selbst wechselt weiter das Vorzeichen (Median 1213 Wechsel bis t = 64, Zeitanteil mit H > 0 etwa 50 %); nur die Abschnitte mit H ≥ 0 werden relativ immer kürzer. Das Urteil von H646 bleibt.
- **q = 0 (f fest):** a schwankt in einem festen Band (je Lauf im Median zwischen 0,71·a₀ und 1,49·a₀), wie Satz 2 sagt.
- **q = 3:** der Median von ln(a/a₀) folgt der Geraden des Originals a = t (Bild rechts). Dazwischen liegen sehr tiefe, sehr schmale Einbrüche. Grund (nachträglich, aus der Identität d ln J = −(λ/f) dm): bei kleinem f übersetzt schon ein winziger Anstieg von ⟨M₀⟩ in einen riesigen Abfall von ln J. Das ist kein ruhiges Wachstum, sondern eine Folge von Fast-Kollapsen mit sofortiger Umkehr.

- **Ehrliche Einordnung der Schranken (Gegenleser, nachträglich):** im Lauf ist 8λ = 1/(2J₀), und die oberen Schranken aus Satz 1 sind schwächer als die triviale aus der Norm (a³/a³(t₀) ≤ t₀/(2J₀t)). Neu aus der Rückwirkung ist die untere Seite: a³·t bleibt über einer positiven Konstante und läuft gegen λJ_∞. Unbeschränkte Expansion verlangt inf f = 0, auch ohne Monotonie von f.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (bewiesen, nicht blind):** Sätze 1 bis 3. Dass a unter a³ = λJ/t schließlich fällt, folgt schon aus der Norm (J ≤ ½) und stand sinngemäß im Bestand (H516, Punkt 84); neu sind die genaue Rate, die Schranke für die gesamte Expansion und die Einteilung nach f.
- **Gesetzt:** die Rückwirkung, λ = t₀⁴/J₀, jede Ablesung. Die Fälle q = 0, 1, 3 sind neue Setzungen. Die Lesart H = ȧ/a wie bei einem Friedmann-Hintergrund (wie H516).
- **Nachträglich:** Satz 1.4 in der schärferen Form, Satz 1.6, die Bemerkung zu H, der Grund für die Einbrüche, die Zeitanteile mit a < a₀.
- **Mangel der Vorab-Notiz:** c3 prüfte die Abschätzung „Täler von der Ordnung 1“ nur einseitig (Schwelle „unter 10³“) und war deshalb trotz falscher Abschätzung erfüllt.

## Abweichungen und Grenzen aus der Rechnung
- Für q = 1 und 3 scheitert die direkte Integration in t (J/J₀ fällt bis etwa 10⁻¹⁰ und tiefer; eine Probe brach bei t = 2,40 bzw. 32,2 ab, diese Probe ist nicht in den Ausgaben festgehalten). Gerechnet ist mit dσ = (1 + g) dt und s = ln J als eigener Variable; das steht im Skriptkopf. q = −1 in θ wie k921, q = 0 und der Lauf ohne Rückwirkung in t.
- Abtastabstand bei q = 1 bis 0,0031 und bei q = 3 bis 0,0027 (vorgesehen höchstens 0,002). Die Tiefe der Täler ist deshalb eine untere Abschätzung der wahren Tiefe.
- J(64) weicht zwischen rtol 10⁻⁹ und 10⁻¹¹ relativ bis 3,6·10⁻³ (q = 1) und 9,6·10⁻³ (q = 3) ab; alle Entscheidungen der Kriterien sind in 10 von 10 Läufen je Modus gleich. Bei q = −1 stimmt die Zahl der H-Wechsel in 9 von 10 überein.
- Kontrollen: Normdrift höchstens 2,3·10⁻⁷; Identität H646 Punkt 3 an 564 von 564 Punkten je q (bei q = 1, 3 Konsistenz innerhalb desselben Lösers, weil ln J mitintegriert wird); σ-Verfahren gegen direktes t bis t = 1 auf 1,5·10⁻⁹; Saat 646 mit f = t: 0 von 124 Unterschreitungen.
- Wolfram: drei symbolische Reste 0; 51 von 51 Wertepaaren gleich (rel 10⁻⁵ oder abs 10⁻⁸, vorab festgelegt). q = 3 ist jenseits von t = 16 nicht unabhängig geprüft (Zeitgrenze des Werkzeugs), also auch c1, c2, c3 für q = 3 auf [32, 64] nicht. Wolfram nutzt für q = 1, 3 dieselbe Umschreibung in σ und ln J. Die .wl-Datei fasst einzeln ausgeführte Aufrufe zusammen.
- Die Schwellen waren von Hand geschätzt. Dieselben Starts (ausgewählt mit q = −1) dienen für alle q; für q ≥ 0 gibt es keine eigene Startauswahl.

## Was nicht folgt
Kein Wert für Λ. Kein Grund für eine andere Ablesung als a³ = λJ/t. Die Rückwirkung und λ bleiben gesetzt. OP5 bleibt offen.

## Seed-Liste
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag gefallen, keiner dazugekommen (die Fälle q ≥ 0 sind nur geprüft, nicht übernommen).
