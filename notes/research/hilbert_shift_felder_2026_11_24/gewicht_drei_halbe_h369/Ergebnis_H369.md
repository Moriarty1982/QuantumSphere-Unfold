# H369 · Haben der Versatz 5/4 aus H274 und das Spinor-Gewicht 3/2 dieselbe Herkunft?

**02.12.2026 · Vorab d677bbf · k597 (Wolfram), k597b (Python, von einem kleineren Modell ausgeführt) · teilweise nicht blind · Urteil: trägt teilweise.** Eine gemeinsame Herkunft gibt es nicht. Das Spinor-Gewicht der flachen Gleichung ist (d − 1)/2 und hängt von der Zahl d der flachen Richtungen ab. |G| am Kern ist 3/2 unabhängig von d. Beide fallen nur bei d = 4 zusammen, und d = 4 kommt aus der Setzung „Kugel S³ = SU(2) mit drei Querrichtungen“, nicht aus G. Kein Gewicht aus der Algebra ℝ[G] ersetzt die Zahl 3/2.

## Die zwei Zahlen

- **Aus G (exakt):** −G² = 5/4 + J mit J = −L(e₈)R(e₈). Auf dem Kern ist J = +1, also |G| = 1 + ½. Auf den Richtungen ist J = −1, also |G| = 1 − ½. Die 5/4 ist die Summe der Quadrate der Gewichte von R und L im Spin-Lift, die 3/2 ihre Summe.
- **Aus dem Zylinder:** {x̸, K} = (d − 1) x̸ in d flachen Dimensionen, also w* = (d − 1)/2.

## Befunde (Wolfram und Python übereinstimmend)

| Größe | Ergebnis |
|---|---|
| Gewicht c/2 für d = 2…8 | c = d − 1 exakt, für jede geprüfte Teilmenge (Gerade, Nicht-Gerade, alle d). |
| Kern C (K − w*)² C | = (n(n + d − 2) + (d − 1)²/4) C, für alle d. Gleich n(n + d − 2) − G² nur bei d = 4. |
| Austauschträger der Richtungen | Wert n(n + d − 2) + (w* − 1)² für d ≤ 6 bei n = 2. Bei d = 4 gibt das ¼ = −G² auf den Richtungen. Bei d = 7, 8 (n = 1) gilt diese Form nicht. |
| Allgemeines Gewicht W = a + b L(e₈) + c R(e₈) + f L(e₈)R(e₈) bei d = 4 | Einzige Lösung von {x̸, K − W} = 0: a = 3/2, b = c = f = 0, für Gerade und Nicht-Gerade (Rang 4, Nullraum 0). |
| Gleichung (d − 1)/2 = 3/2 | nur d = 4. |

**Lesart.** Auf dem Kern und auf dem Austauschträger stehen bei d = 4 beide Ausdrücke in der Form n(n+2) − G². Das ist aber keine zweite unabhängige Übereinstimmung. Kern (w*)² und Träger (w* − 1)² treffen (1 + ½)² und (1 − ½)² genau dann, wenn w* = 3/2 ist. Es ist eine einzige Bedingung, nämlich d − 1 = 3.

## Urteil nach Vorab-Kriterien

- Nicht-skalares W aus ℝ[G]: nein (eindeutig W = 3/2).
- Gleichheit w* = |G|_Kern für jedes d: nein, nur bei d = 4.
- Bei d = 4 gilt die Form n(n+2) − G² auf Kern und Austauschträger als Operator-Identität. d = 4 ist durch die Kugel S³ gesetzt (H362, H367).

Das ist der Fall „trägt teilweise“ der Vorab-Notiz. Die Hypothese „dieselbe Herkunft“ selbst ist nicht bestätigt: Die Brücke zwischen beiden 3/2 ist genau die Setzung d = 4.

**Gesetzt:** d = 4 (drei Querrichtungen plus Tiefe), Tiefe = ln r (aus H368), Abzug des Versatzes 5/4. **Hergeleitet:** w* = (d − 1)/2 für alle d, Eindeutigkeit gegen ℝ[G], Form der Kompressionen für alle d. **Nachträglich:** Die Form n(n + d − 2) + (w* − 1)² auf dem Austauschträger gilt nur für d ≤ 6 bei n = 2; der Grund dafür ist nicht untersucht.

## Werkzeuge und Grenzen

Wolfram Language (MCP-Kernel 15.0.1) ist die Hauptrechnung mit exakten Polynomräumen in d Variablen, Grad n ≤ 2 (n = 1 bei d ≥ 7), je d eine oder zwei Teilmengen. Die Python-Gegenprobe (NumPy, Tabelle aus `qam/recipes/hs_tower.py`) prüft je d bis zu drei Teilmengen, n = 1 und 2, und das Gewicht aus ℝ[G] per kleinster Quadrate mit Rang. Nach der Regel des Autors vom 2.12.2026 hat ein kleineres Modell die Gegenprobe geschrieben und ausgeführt; Hypothese, Kriterium und Urteil stammen vom starken Modell. Qiskit ist nicht geeignet. Ein HDL-Guard ist nicht beteiligt. Ausgaben: [Wolfram](k597_out.txt), [Python](k597b_out.txt).

## Seed-Bilanz

**Zahl gleich:** 7 Zahlen, 2 Bits, 11 Setzungen. Kein Eintrag fällt weg. Die Setzung p₈² = 1 aus H367/H368 ist ein weiteres Mal **umbenannt**: Sie ist gleichwertig zu „d = 4 und Abzug des Versatzes 5/4“. d = 4 ist schon Teil der Kugel-Setzung in S2 (H362, H367), der Abzug von 5/4 bleibt als Wahl. Z1 bleibt gesetzt, OP1 offen. Kein Parameter wurde an β angepasst.

## Bilanz H367–H369

Seit H367 ist die offene Wahl für (k+1)² so gewandert: p₈² = 1 (H367) → Kern als Feld zweiter Ordnung oder Abzug von 5/4 (H368) → d = 4 und Abzug von 5/4 (H369). Hergeleitet wurde je ein Stück Form (Austausch = Laplace, Bindung an den Radius, Gewicht (d − 1)/2), die Zahl 1 selbst nie. Ziel (k+1)² ist die glatte Fläche aus H365, selbst keine Messgröße.

## Weggabel

(a) Prüfen, ob die Zählregel auf dem Kern eine Gleichung zweiter Ordnung verlangt (Kern als skalare Dichte, skalares Gewicht 1 ohne Abzug). (b) Strang ruhen lassen und H368/H369 als Teil der nächsten Runde v5-r07 festhalten. Empfehlung: (b), weil die Zahl 1 in drei Fassungen jeweils als Wahl stehen geblieben ist; (a) wäre die letzte noch ungeprüfte Fassung.

[H368](../tiefe_radius_h368/Ergebnis_H368.md) · [H274](../j_eindeutig_h274/) · [H367](../querimpuls_kugelgrad_h367/Ergebnis_H367.md)
