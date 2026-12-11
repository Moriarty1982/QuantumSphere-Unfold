# Ergebnis H566 (k835): Kopien-ℤ₃ als zahme Trägheit zum Weil–Deligne-Paar aus H564

**11.12.2026. Urteil: widerlegt** (nach der Urteilsregel der Vorab-Notiz, Commit 966dbfc6: Kriterium b nicht erfüllt).
Modell: Claude Opus 5.5 (Cloud-Thread, Claude Code), Denktiefe nicht dokumentiert.

## Frage
H564 gab ein Weil–Deligne-Paar F = 1 + wJ, N = A X C mit q = (1+w)/(1−w) (w = ½ → q = 3). Kann die Kopien-Drehung ψ (Ordnung 3,
H241/H300/H391) die Rolle der zahmen Trägheit σ spielen (F σ F⁻¹ = σ^q, σ N σ⁻¹ = N) und damit q auf eine Restklasse und ein Gewicht festlegen?

## Rechnung
Python/numpy (k835_test_h566.py → k835_out.txt, 4 PASS, 0 FAIL), Gegenprobe exakt in Wolfram (k835b_gegenprobe.wl → k835b_out.txt), identisch.

- **a (Bericht, teils nicht blind).** Alle fünf Kandidaten h vertauschen mit J. h = 1 und J_L fixieren ψ (q ≡ 1 mod 3), J_B, C16 und X
  invertieren ψ (q ≡ 2 mod 3). F = 1 + wJ selbst vertauscht mit ψ.
- **b (Kriterium).** J-ungerade N (Voraussetzung für die Skalierung durch F): Dimension 56. Davon mit ψ vertauschend: **Dimension 0**,
  mit jedem h ebenfalls 0. **Nicht erfüllt.**
- **c** entfällt. Bericht: q(½) = 3 ≡ 0 mod 3 verträgt ohnehin keine Trägheit der Ordnung 3; q(⅔) = 5 ≡ 2 mod 3 bräuchte ein
  invertierendes h, findet aber kein gemeinsames N.
- Bericht (locker): der Kommutant von ψ hat Dimension 102 und ist ganz J-gerade, wird also von F nicht skaliert (q = 1).

## Grund (strukturell, nachträglich als Satz formuliert)
Ein J-ungerades N bildet den Kern span{1, e₈} auf die 14 Richtungen ab und umgekehrt. ψ wirkt auf dem Kern trivial und hat auf den Richtungen
keinen Fixvektor (Rang(ψ − 1) = 14). Vertauscht N mit ψ, so ist N ein Verkettungsoperator zwischen der trivialen Darstellung und einer ohne
triviale Komponente, also N = 0 (Schur). Die Monodromie des HC lebt genau zwischen Kern und Richtungen, die Kopien-ℤ₃ nur in den Richtungen:
beide schließen sich aus.

## Hergeleitet / gesetzt / nachträglich
- Hergeleitet (exakt, zwei Werkzeuge): Restklassen der fünf h, Dimension 0 in b, Kommutant 102 ganz J-gerade.
- Gesetzt (Lesart des Tests): ψ als Trägheit, F = h(1 + wJ) als Frobenius. Beide fallen mit dem Urteil weg.
- Nachträglich: die Schur-Begründung oben (die Vorab-Notiz nannte sie als Vermutung).

## Folgen
- Der Weg „Kopien legen q fest“ ist zu. Eine Trägheit, die zu N passt, müsste auf dem Kern **und** auf den Richtungen dieselbe Eigenphase
  haben (z. B. eine Phase, die Kern und Richtungen gemeinsam dreht); ψ ist das nicht.
- Seed-Liste **gleich** (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert, OP1 und H543 offen. Noch in keiner Companion-Runde.
