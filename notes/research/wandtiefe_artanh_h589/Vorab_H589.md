# Vorab H589 (k862) — Wandtiefe ½ ln 3 = artanh(1/2): dieselbe 2 wie die Kern-Dimension?

**Status:** Vorab-Notiz VOR der Rechnung (AGENTS.md-Regel). Runde v5-r97, Strang OP1 (Restannahme der Wandkette: Tiefe ½ ln 3 mit u²=0). Nummern H589/k862 gegen main (eb4a56aa) und offene Branches geprüft: frei.

## Frage
Die Wandkette setzt die Tiefe ½ ln 3 (mit u²=0). Exakt gilt ½ ln 3 = artanh(1/2). Ist die 1/2 in artanh(1/2) dieselbe 2 wie die Dimension des Kerns V = span{e0,e8} (dim = 2) bzw. das Gewicht 2 der Zählregel (H474: zwei harmonische Moden des 2-dim Kerns, S6 wählt eine, J_B gibt die zweite — Gewicht 2 hergeleitet)?

## Testkriterien (vorher festgelegt)
1. (a) Exakt: artanh(1/2) − ½ ln 3 = 0 (sympy).
2. (b) Bestand: dim V = 2 (span{e0,e8}); H474 leitete das Gewicht 2 her. Prüfen, ob die Wandtiefe als artanh(1/dim V) gelesen werden kann und ob diese Lesart im Bestand einen Anker hat (Kern-Dimension 2, Gewicht 2, Kopien-Zahl 3 aus H477 gehört nicht hierher).
3. (c) Konsequenz für β_sym: tanh(Tiefe) = 1/2 ≠ β_sym = 0,5494056410; β_sym liegt im Intervall [½ ln 3, β_S = 0,549417509080936] (H584/H585). Prüfen, ob ε = artanh(β_sym) = 0,6175295 eine entsprechende Stock-Lesart hat (z. B. ε − ½ ln 3 = 0,0682234 — kein weiterer Anker erwartet).
4. Urteil: trägt / trägt teilweise / widerlegt — exakt, nicht blind. Die Tiefe als artanh(1/2) wäre damit an die Kern-Dimension 2 gekoppelt; β_sym selbst bleibt gesetzt.

## Erwartung
(a) und (b) erwartet erfüllt (½ ln 3 = artanh(1/2) exakt; dim V = 2). (c) erwartet: β_sym ist nicht tanh der Tiefe; die Kopplung Tiefe↔Kern-2 ist eine Lesart, keine Herleitung von β_sym — OP1 bleibt offen, aber die Restannahme „Tiefe ½ ln 3" bekommt einen strukturellen Anker.
