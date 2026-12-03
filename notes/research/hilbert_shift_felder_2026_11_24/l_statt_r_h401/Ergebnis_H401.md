# H401 · Muss die hermitesche Ablesung von G der Hand der Feldgleichung folgen (L statt R), und welche Bestandswahl ist L/R? Ergebnis

03.12.2026. Die Vorab-Notiz `Vorab_H401.md` (23008a3) wurde vor der Rechnung committet.

Rechnungen:
- Python: `k629_test_h401.py` → `k629_out.txt`. Die Tabelle D steht am Ende.
- Wolfram exakt über den MCP-Evaluator: `k629b_gegenprobe.wl` → `k629b_out.txt`.
  - Abgedeckt sind die Spektren für L, R und den Polarteil, die Prüfgleichung in Lage N sowie die Konjugationen C, K, J_B und X_T.
  - Rückgabewert Null.
  - Warnungen: nur `Symbol::undefined2` und `General::messages`.
- Python und Wolfram stimmen überein. Kein Qiskit.

## Urteil: trägt teilweise (mit Gegenbefund)

Die Hypothese, das ℂ-lineare Wörterbuch (S8, H295) erzwinge L, **trifft nicht zu**. L/L und R/R sind beide ℂ-linear und geben dasselbe σ = ℓ (Lage N +1, Lage G −1). Antilinear sind nur die gemischten Paare L/R und R/L, die σ kippen. S8 legt also „dasselbe J für Phase und Algebra“ fest, aber nicht L gegen R.

Den Ausschlag geben zwei Bestandsregeln, und sie zeigen in **entgegengesetzte** Richtungen:
- **Für L spricht die Hand der Feldgleichung** (H267 T1, H288 G = −L(e₈)(½ + J)).
  - D_θ ist mit L gebaut.
  - Es gilt S(t) L(e_i) S(−t) = L(u_t e_i), für R gilt das nicht.
  - J = L ist also die Hand von D_θ (S5).
- **Für R spricht die Zeit-Einheit von G** (H345, Abschnitt „Hand von G“).
  - Die gemeinsame Uhr von G auf Kern und Richtungen ist R(e₈).
  - Die Ablesung bezüglich dieser Uhr ist R(e₈) · G = ½(3, 1, 1, 1): lauter positive Frequenzen, passend zu S6 („Fluss von G = Zeit“) und S7 (positive Frequenz).
  - Die L-Ablesung, die W braucht, hat auf den drei Generationsrichtungen **negative** Frequenz bezüglich dieser Uhr.

Nach dem Vorab-Kriterium ist das „trägt teilweise“: L ist durch eine Bestandsregel bevorzugt, R ist unter einer anderen ebenso verträglich. Der Gegenbefund ist dabei ernst zu nehmen. Die Bestandsregel, die einer Energieablesung am nächsten kommt (Zeit-Einheit, positive Frequenz), wählt R und damit **nicht** das W-Spektrum. Das W-Spektrum verlangt, G mit seiner Hand statt mit seiner Uhr abzulesen.

## A · Komplexe Strukturen auf S (Kern ⊕ drei Generationsebenen; Lagen N und G gleich)
| J | J² = −1, [J, G] = 0 | Spektrum J · G | Spur | Typ |
|---|---|---|---|---|
| L(e₈) | ja | ½(3, −1, −1, −1) | 0 | W |
| R(e₈) | ja | ½(3, 1, 1, 1) | +3 | gleichsinnig |
| ℂ-Struktur aus H290 (e_k → e_{k+8}) | ja, gleich R(e₈) | ½(3, 1, 1, 1) | +3 | gleichsinnig |
| ℂ-lineares i (H295) | ja | = L bei L/L, = R bei R/R | – | nicht entschieden |
| −2G (H293) | nein (auf dem Kern −9) | ½(9, 1, 1, 1) | – | – |
| Polarteil G/\|G\| | ja | ±½(3, 1, 1, 1) | – | gleichsinnig |
| Polarteil von aL + bR | ja | vier Vorzeichenwahlen; (+, +) und (−, −) Verhältnis −3, gemischt +3 | – | – |

Je Ebene gemischt (L auf der einen, R auf der anderen) entsteht nie der W-Typ. Nachträglich: Die ℂ ⊕ ℂ⁷-Sprache aus H290 ist **rechtshändig** (Jc = R(e₈)).

## B · Wörterbücher und Lesarten
- **Prüfgleichung:** Rest² = cos² 6δ und σλ = ±2 sin 6δ gelten für alle Paare (Python an δ = π/12, 0,2, 0,37; Wolfram symbolisch).
- **σ bei δ = π/12:**

  | Paar Phase/Algebra | Lage N | Lage G | ℂ-linear |
  |---|---|---|---|
  | L/L | +1 | −1 | ja |
  | R/R | +1 | −1 | ja |
  | L/R, R/L | −1 | +1 | nein |

- **Lesarten H267:** J = L gibt Kern : Richtung = −3 (Lesart A, gleiche Hand). J = R gibt +3 (Lesart B). L/R in H400 ist also genau die offene Wahl A/B aus H267.

## C · Zeitumkehrungen und Z2
- **Die Ablesungen bleiben fest:** C (diag(1⁸, −1⁸), Automorphismus), die volle Konjugation K, J_B und T1 = X_T = S(π/3)·C (H322) lassen L · G und R · G jeweils fest. Keine dieser Operationen tauscht sie, und die Spektren sind verschieden. Die Vorab-Formel C L(x) C = R(x̄) gilt nur für K, und K kehrt G nicht um.
- **Kein Bezug zu Z2:** Auf dem Kern gilt L = R. Der Tausch L ↔ R berührt den Kern nicht und wirkt nur auf den Richtungen. Er ist also **nicht** Z2 (J_B gegen C, 45° gegen 0° auf dem Kern).
- **Kein Bezug zu SÂ:** σ hängt nicht an L/R (B).
- **Bezug zu S5:** Die Hand von D_θ ist L, und das ist der Inhalt von S5. Dass die *Ablesung* dieser Hand folgt, ist eine eigene Aussage, die über S5 hinausgeht.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:**
  - S8 (ℂ-linear) wählt nicht zwischen L und R.
  - L/R ist die Lesart A/B aus H267, nicht Z2 und nicht SÂ.
  - Keine Zeitumkehr des Bestands tauscht L · G und R · G.
  - Die Hand von D_θ ist L.
  - Die Uhr von G ist R (H345, hier bestätigt), und die Ablesung mit der Uhr gibt nur positive Frequenzen.
- **Gesetzt:** Die W-Setzung lautet jetzt „G wird mit seiner Hand (L) statt mit seiner Uhr (R) abgelesen“, gleichbedeutend mit Lesart A aus H267 für die hermitesche Form.
- **Nachträglich:**
  - Die drei −1-Moden von W sind bezüglich der Uhr von G negative Frequenzen.
  - Liest man W mit der Uhr, ist es ½(3, 1, 1, 1), und der Eigenanteil bleibt stehen. Der Abzug des Eigenanteils und die positive Frequenz (S7) schließen sich in dieser Lesart gegenseitig aus.

## Seed-Liste
Die Zahl bleibt gleich (7 Zahlen, 2 Bits, 11 Setzungen). Kein Eintrag fällt weg. Die W-Setzung „L statt R“ ist auf die offene Wahl A/B aus H267 zurückgeführt; diese hat keinen eigenen Eintrag. Neu benannt ist eine Spannung zu S6/S7: Die W-Ablesung läuft gegen die Uhr von G.

## Bilanz (Strang W, H393–H401; Regel „zweimal teilweise in Folge“: H400, H401)
| Test | Urteil | Wohin die Wahl ging |
|---|---|---|
| H393 | widerlegt | C ↔ S bleibt |
| H394–H397 | trägt teilweise | dim Ψ_⊥ = 2 → Ψ_⊥ = Kern, J_B → N = 4, Eigenanteil → D4 → S₄ |
| H398, H399 | widerlegt | Ψ_⊥ = Kern ohne Turm-Gegenstück; D4 → S₄ ohne Bestandsoperation |
| H400 | trägt teilweise | Eigenanteil = Spurfreiheit; W-Spektrum = 2g · L(e₈)G → L statt R |
| H401 | trägt teilweise | L statt R = Lesart A (H267), gegen die Uhr von G (H345) |

- **Ist das Ziel selbst gesetzt?** Ja, (3g, −g) aus H379/H380.
- **Entsteht die Frage nur in einer Zerlegung?** Teilweise. In der Vier-Moden-Lesart ist es „S₄ + Spurfreiheit“, in der G-Lesart „Hand statt Uhr + Basis + Zuordnung“.
- Die offene Wahl ist neunmal gewandert und dabei nicht kleiner geworden. Mit H401 steht sie zusätzlich in Spannung zu S7.

## Grenzen
- Lage G nur in Python.
- C ist auf 16 Dimensionen geprüft (C16 wie k623), nicht als 32-dim. Sedenion-Konjugation.
- Die Vorzeichenkonvention von Jc ist gewählt. Mit umgekehrtem Vorzeichen wäre es −R(e₈).
- Ob ℓ in den Daten dieselbe Größe ist wie in H295, ist nicht gesondert geprüft.

## Weggabel (für den Autor)
(a) **Strang W anhalten** und H393–H401 mit Bilanz als Runde v5-r11 einbauen. Das ist die Empfehlung: Neun Tests, die Wahl wandert nur, und die letzte Lesart steht gegen S7.
(b) Die Zuordnung des Kerns prüfen (Kern ⊕ drei Generationen gegen Sondenpaar + Kerndublett). Weniger empfohlen, weil auch eine passende Zuordnung die Spannung zur Uhr von G nicht löst.
