# H368 · Bindet die Feldgleichung den Tiefenimpuls p₈ an den Radius der Kugel?

**02.12.2026 · Vorab 7a7818b · k596 (Wolfram), k596b (Python) · überwiegend nicht blind · Urteil: trägt teilweise.** Liest man die Tiefe e₈ als Logarithmus des Radius, dann ist der flache Raum aus drei Querrichtungen und Tiefe der Zylinder ℝ × S³. Die Bindung „p₈ ∝ 1/Radius“ kommt damit von selbst. Die Zahl dazu legt die Feldgleichung erster Ordnung aber eindeutig auf w = 3/2 fest, nicht auf 1. Der Kern sieht dann n(n+2) + 9/4 = (n+1)² + 5/4. Den Wert 1 gibt nur die Gleichung zweiter Ordnung (jede Komponente harmonisch, skalares Gewicht). Die Setzung p₈² = 1 aus H367 ist damit umbenannt, nicht hergeleitet.

## Ansatz

Flache H270-Gleichung D = Σ_{μ∈T∪{8}} Γ_μ ∂_μ auf ℝ⁴, Γ_μ = L(e_μ), alle 35 Tripel T ⊂ {1,…,7}. In Zylinderform gilt x̸D = −(E + K) mit dem Euler-Operator E = r∂_r = ∂_τ und dem Spin-Bahn-Operator K = −Σ_{μ<ν} Γ_μΓ_ν L_μν. Gerechnet auf homogenen und harmonischen Polynomen vom Grad n = 1…3 mit der Faser ℂ¹⁶. C = span{1, e₈} ist der Kern, A die 14 Richtungen.

## Befunde (alle 35 Tripel, n = 1…3, Wolfram und Python übereinstimmend)

| Größe | Ergebnis | Lesart |
|---|---|---|
| x̸D | = −(E + K) exakt | Die Tiefe als ln r ist mit der Feldgleichung verträglich; ∂_τ tritt an die Stelle des Tiefenimpulses. |
| K² − 2K | = −Δ_S³ (Casimir), auf Grad n: n(n+2) | Eigenwerte von K: −n (Vielfachheit 8(n+1)(n+2)) und n+2 (8n(n+1)). |
| {x̸, K} | = 3 x̸ | Das Gewicht der Gleichung erster Ordnung ist w* = 3/2, eindeutig. |
| Gewicht aus G | Ansatz w = a + b(−G²), G = −½L(e₈) − R(e₈): einzige Lösung a = 3/2, b = 0 | G kann das Gewicht nicht ersetzen; G vertauscht weder mit K noch mit x̸. |
| C K C | = 0 | Der Kern sieht K nur über den Austausch. |
| C K A K C | = n(n+2) C | Austausch = Laplace, wie H367. |
| C (K − w)² C | = (n(n+2) + w²) C für jedes w | Bei w* = 3/2: (n+1)² + 5/4. Den Wert (n+1)² gibt nur w² = 1. |
| Anteil des Kerns auf den Zweigen K = n+2 / K = −n | n/(2n+2) bzw. (n+2)/(2n+2) | Gewichtetes Mittel der Zweige gibt den Laplace-Wert (wie H367). |
| A (K − 3/2)² A | (n+½)², (n+3/2)² und auf einem Teil der Vielfachheit 2(n+1)² der Wert n(n+2) + ¼ | Die Richtungen tragen die Dirac-Quadrate der Kugel S³ und auf dem Austauschträger Laplace + ¼. |

## Urteil nach Vorab-Kriterien

- Bindung p₈ ∝ 1/Radius: nativ (Zylinderform der flachen Gleichung).
- Zahl w: von der Gleichung erster Ordnung eindeutig auf 3/2 festgelegt, nicht auf 1. Kein Gewicht aus G ändert das.
- w = 1 nur bei Lesart des Kerns als Feld zweiter Ordnung (D² = −Δ, skalares Gewicht (d−2)/2 = 1).

Das ist der Fall „trägt teilweise“ der Vorab-Notiz. Die Erwartung vor der Rechnung (w = 3/2, Kern (n+1)² + 5/4) hat sich bestätigt; blind war, dass sie für alle Tripel gilt, dass G kein Gewicht liefert und wie die Richtungen zerfallen.

**Gesetzt in diesem Test:** Tiefe = ln r (Zylinderbild), vier Dimensionen (drei Querrichtungen plus Tiefe). **Hergeleitet:** w* = 3/2 aus der Gleichung erster Ordnung, Kern (n+1)² + 5/4, Eindeutigkeit gegen Gewichte aus G. **Nachträglich:** Auf dem Kern ist w*² = 9/4 gleich −G², auf dem Austauschträger der Richtungen ist der Zusatz ¼ ebenfalls gleich −G². Auf beiden Teilen steht also n(n+2) − G². Mit dem Versatz 5/4 aus H274 (J = −G² − 5/4, dort Setzung) ergibt sich auf dem Kern J = +1 und damit (n+1)². Das ist eine zweite Umbenennung von p₈² = 1, kein Grund.

## Werkzeuge und Grenzen

Wolfram Language (MCP-Kernel 15.0.1) ist die Hauptrechnung: Cayley-Dickson-Produkt eigenständig, Polynomräume und Operatoren exakt, Spektren numerisch nach N. Python/NumPy prüft unabhängig mit der Tabelle des Repos (`qam/recipes/hs_tower.py`), Identitäten ganzzahlig exakt, Spektren in Gleitkomma. Grad n ≤ 3; die Identitäten sind Clifford-Folgen und gelten für jedes n. Qiskit ist hier nicht geeignet (keine Schaltung). Ein HDL-Guard ist nicht beteiligt. Ausgaben: [Wolfram](k596_out.txt), [Python](k596b_out.txt).

## Seed-Bilanz

**Zahl gleich:** 7 Zahlen, 2 Bits, 11 Setzungen. Kein Eintrag fällt weg. Die Setzung „p₈² = 1“ in S2/C2 ist **umbenannt**, nicht hergeleitet: Sie heißt jetzt entweder „der Kern zählt als Feld zweiter Ordnung (skalares Gewicht 1)“ oder „vom Gewicht 3/2 wird der Versatz 5/4 aus H274 abgezogen“. Die Bindung an den Radius selbst ist hergeleitet. Kein Parameter wurde an β angepasst; Z1 bleibt gesetzt, OP1 offen.

## Weggabel

Der Autor hat für diese Phase Umbenennungen ausdrücklich zugelassen („wir justieren gerade, was was ist“). Mögliche nächste Schritte: (a) prüfen, ob der Versatz 5/4 aus H274 und das Spinor-Gewicht 3/2 dieselbe Herkunft haben (dann wäre J = +1 auf dem Kern ein Grund, keine Umbenennung); (b) prüfen, ob die Zählregel auf dem Kern eine Gleichung zweiter Ordnung verlangt (Kern als skalare Dichte); (c) Strang ruhen lassen. Empfehlung: (a), weil dort beide Zahlen schon im Bestand stehen.

[H367](../querimpuls_kugelgrad_h367/Ergebnis_H367.md) · [H366](../hc_portterm_h366/Ergebnis_H366.md) · [H288](../eingabe_halb_h288/Ergebnis_H288_Eingabe_Halb.md)
