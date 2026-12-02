# Ergebnis H359 (k587): Die Gewichte des HC folgen aus einer einzigen Forderung, aber nicht aus der Feldgleichung allein

Stand 02.12.2026. Vorab-Notiz `Vorab_H359_HC_Gewichte.md` (Commit 684eaa7, vor der Rechnung). Skript `k587_test_h359.py`,
Gegenprobe `k587b_gegenprobe.wl`. Register unverändert.

**Urteil: trägt teilweise.** K1 und K3 erfüllt, K2 nicht (so erwartet und vorab gesagt). **Seed-Liste: Zahl der Einträge gleich.**
S10 „Gewichte des HC“ wird schärfer gefasst als S10 „Der Strom c·z bleibt beim Spalten im Mittel erhalten“. Das ist nach der Regel kein
gestrichener Eintrag.

## Ergebnis

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A (nicht blind) | Sind die zwei Ausgänge die Schritte ±σ in der Tiefe (Feldgleichung, H345), dann hat die Forderung „der Strom bleibt im Mittel erhalten“ genau eine Lösung: w± = (1 ± mz)/2 (Rest 2·10⁻¹⁴ auf 1000 Zuständen, symbolisch null). Das Gewicht ist dann von selbst der Anteil an der Norm. Gleichwertig: Ausgang = Zahl mal Schritt mit erhaltener Norm gibt c₊² = c₋² = 1/(2 cosh 2κ). | K1 | erfüllt |
| B (blind) | Die Feldgleichung hat in der Ebene (Zeit, Tiefe) 128 Erhaltungssätze ∂₀⟨g, Mf⟩ + ∂₈⟨g, M′f⟩ = 0 (M antikommutiert mit L(e₈), M′ = −L(e₈)M; 72 symmetrisch, 56 antisymmetrisch). Keine der Dichten vertauscht mit G. Zeitgemittelt sind alle Ströme quer zur Wand unabhängig von der Tiefe und proportional zu a·b (gemischter Term der zwei Drehsinne). Sie sind auf beiden Seiten gleich und geben ½ : ½ für jeden Zustand; kleinster Abstand zur Zielzahl 0,10. | K2 | nicht erfüllt |
| C (blind) | Auf dem ganzen Feld gibt es keine Zahl als Normierung (Eigenwerte 2 cosh cσ und 2 cosh 3cσ). Als Operator ist sie eindeutig, N = (U₊ᵀU₊ + U₋ᵀU₋)^(−1/2), eine Funktion von ½ + T₈, und K± = U(±σ)N ist exakt die Fassung „wie die Tiefe“ aus H345 (Rest 2·10⁻¹⁶). Die Ströme von Kern und Richtungen bleiben einzeln im Mittel erhalten. | K3 | erfüllt |
| D (Bericht) | Der erste Stoß aus dem reellen Feld ist für jede Stärke fair; die Kette mit diesen Gewichten ist das Gemisch aus H345. | – | – |

## Was das heißt

- **Hergeleitet:** Die Funktion (1 ± mz)/2 muss nicht gesetzt werden. Sie folgt aus zwei Dingen: Die Ausgänge sind Schritte in der Tiefe
  (Feldgleichung), und der Strom c·z, den der Fluss exakt erhält (H343), bleibt auch beim Spalten im Mittel erhalten. Die Bornsche Regel
  (Gewicht = Anteil der Norm) ist dann Folge, nicht Annahme. Auf dem ganzen Feld wählt dieselbe Forderung unter den drei Fassungen aus
  H345 eindeutig die Fassung „wie die Tiefe“ (Kern 3μ, Richtungen −μ).
- **Gesetzt (bleibt):** dass der Strom beim Spalten im Mittel erhalten bleibt. Die Feldgleichung liefert das nicht: Ihre eigenen
  Erhaltungssätze quer zur Wand kennen z nicht.
- **Nicht blind:** Teil A (vorab auf Papier). Blind: Teil B und C.
- **Nachträglich:**
  - Die Familie w(η) = cosh(s(η + μ))/(2 cosh sη · cosh sμ) enthält alle Gewichte, bei denen die Reihenfolge der Ausgänge keine Rolle
    spielt; nur s = 1 erhält den Strom (Wolfram A5). s = 0 ist „immer ½“.
  - Die Erhaltungssätze der Feldgleichung selbst geben also gerade den fairen HC (½ : ½ in jedem Schritt), und das ist nach H356 die
    Kette der glatten Zählregel. Die zustandsabhängigen Gewichte (1 ± mz)/2 geben die schiefe Kette, die nach H356 nicht schließt. Das
    ist eine Einordnung, keine Herleitung: Dass man die Ströme aus Teil B als Aufteilung lesen darf, ist meine Lesart.
  - Erster Lauf: In Teil C war die Vergleichszeile mit doppelter Stärke angesetzt (μ = 4κ statt 2κ); berichtigt, sonst nichts geändert.
    Der erste Lauf liegt als `k587_out_lauf1.txt` bei.

## Prüfungen und Grenzen

Python (numpy/scipy) und Wolfram (symbolisch, exakte Nullräume) stimmen in A, in den Dimensionen 128 = 72 + 56 und in den Eigenwerten von
Teil C überein. Die zeitgemittelten Ströme und der Fassungsvergleich sind nur in Python gerechnet. Grenzen: Lösungen, die in x₁…x₇ homogen
sind; Bilinearformen ohne höhere Ableitungen als g = ∂₀f; „im Mittel“ heißt über die zwei Ausgänge gemittelt. Qiskit nicht eingesetzt
(HC als Schaltung in H324 und H356 geprüft).

## Seed-Liste

Zahl gleich (7 Zahlen, 2 Bits, 11 Setzungen). S10 neu gefasst: „Strom c·z bleibt beim Spalten im Mittel erhalten“ statt „Gewichte des
HC“. Gewinn: eine Forderung ohne Funktion und ohne Zahl; die Fassung auf dem ganzen Feld ist keine eigene Wahl mehr.

## Bilanz der Setzungen (H345, H359)

| Test | gesetzt | hergeleitet | wohin die offene Wahl wanderte |
|---|---|---|---|
| H345 | Regel des HC für die Gewichte; c ≠ 0 | HC-Ausgang = Schritt in der Tiefe | zu „woher die Gewichte“ |
| H359 | Stromerhaltung beim Spalten | Gewichte, Bornsche Regel, Fassung auf dem ganzen Feld | zu „warum bleibt der Strom beim Spalten erhalten“ |

Das Ziel ist hier keine gesetzte Zahl, und die Frage entsteht nicht nur in einer gewählten Zerlegung (K2 ist für alle 128
Erhaltungssätze geprüft).

## Weggabel beim Autor

1. Hier anhalten und zum nächsten Eintrag der Liste gehen (Empfehlung): λ und a₀ (Z4, Z5) oder die Frage, ob S11 (N̂ reell) mit S4
   (Lage ⇔ SÂ) zusammenfällt. Letzteres ist klein und könnte einen Eintrag streichen.
2. Den Widerspruch aus dem Nachtrag prüfen: faire Kette (glatte Zählregel, H356) gegen stromerhaltende Kette. Beide zugleich gehen nur
   bei z = 0.
3. Stromerhaltung beim Spalten als Postulat in die nächste Companion-Runde.
