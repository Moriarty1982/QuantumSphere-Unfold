# Vorab-Notiz zum Nachtrag k899c (H624): Können die Werte aus einem anderen Frame kommen?

**Stand:** 22.12.2026, vor der Rechnung des Nachtrags festgelegt. Anlass: Frage des Autors vom 22.12.2026 („hast du da auch bedacht das
die werte aus einem anderen frame kommen könnten?“). Die Ergebnis-Notiz H624 sagt „Eine Übertragung nach M kommt nicht vor und kann das
Urteil nicht ändern“, rechnet das aber nicht vor. Dieser Nachtrag holt den Pflichtschritt „Frame und Versatz“ mit Zahlen nach
(`notes/anleitungen/frame-werkzeug-matrix.md`, Modul `tools/framematrix/`). Keine neue H-Nummer; Skript `k899c_frames.py`, Ausgabe
`k899c_out.txt`, Gegenprobe `k899d_gegenprobe.wl`. Das Urteil von H624 nach Wortlaut seiner Vorab-Notiz bleibt stehen; der Nachtrag hat
ein eigenes Kriterium. Modell: Claude Fable 5.2 (Cloud-Thread).

**Nicht blind (offen gesagt):** Die Verhältnisse bei x = β² stehen schon in `k899_out.txt` (Teil d): H·t = 0,962446, t/R_E = 0,842949
usw.; dort wurde gegen γ_L und 1/γ_L verglichen, kein Fund. Der Überschlag des Koordinators vom 22.12.2026 kennt bereits, dass B3 den
Faktor 1,0390 und B9 den Faktor 1,1863 bräuchte und dass cosh η = 1,1968 davon 0,9 % entfernt liegt. Blind sind die Lösungen x* der
verschobenen Bedingungen und die Vergleiche mit den übertragenen Zielwerten.

## Übersetzungsgrößen (aus der Frame-Werkzeug-Matrix, nichts neu gewählt)

β = β_sym = 0,549405640974529, η = artanh β = 0,6175295, cosh η = 1,1968082 (Zeit, Länge, Rate R ↔ M, belegt als Kinematik),
γ_L = cosh 2η = 1,8646996 (Zeitfaktor nur unter der Lesart Z1; Faktor der Feldenergiedichte u_M/u_R, belegt), e^η = 1,8543
(Doppler längs). Zwischen M und T gibt es auf der Höhenlinie keinen kinematischen Faktor (Matrix Abschnitt 1); T wird deshalb nur
über die Z1-Lesart γ_L erfasst. P ist singulär und entfällt.

## Zwei Arten, wie ein anderer Frame eingehen kann

**F1, der Zielwert ist eine Ablesung in M, die Bilanz gilt im anderen Frame.** Die Bedingungen des Katalogs bleiben, wie sie sind
(alle Größen im mitbewegten System der Kosmologie). Übertragen wird der Materieanteil: Λ ist invariant (T_μν ∝ g_μν), die
Materie-Energiedichte bekommt einen Faktor f, also x/(1 − x) ↦ f · x/(1 − x). Zulässige f: cosh² η (T⁰⁰ von Staub unter einem Schub),
γ_L (Feldenergie des Modells, H296/H521), jeweils in beide Richtungen. Zielwerte im Rechen-Frame damit:
z(f) = β²/(β² + f (1 − β²)) für f ∈ {cosh² η, 1/cosh² η, γ_L, 1/γ_L}. Verglichen werden alle Katalogwerte x* aus k899 (B1–B5, B7–B10)
mit diesen vier Zielen.

**F2, gemischter Vergleich: die zwei Seiten einer Bedingung stammen aus verschiedenen Frames.** Bekommen alle Zeiten und Längen
denselben Faktor, fällt er aus jedem dimensionslosen Verhältnis heraus; das wird als Kontrolle ausgegeben. Bei gemischtem Vergleich
wird die Bedingung „Verhältnis q = 1“ zu „q = c“. Betroffen sind die Bedingungen, die zwei verschiedene Größen gleichsetzen:
B3 q = H·t; B4 q = R_P/R_E; B7 q = √x · H · R_E; B8 q = √x · H · R_P; B9 q = t/R_E; B10 q = √2 · R_E (R_E gegen den
de-Sitter-Radius). Zulässige c: cosh η, γ_L (Z1-Lesart), e^η, jeweils auch der Kehrwert (sechs Werte). Nicht betroffen: B1 (q = 0 ist
eine Aussage über ρ + 3p in einem System), B5 (Lage eines Maximums, ändert sich unter einem festen Faktor nicht), B6 (leer); B2
(ρ_M = ρ_Λ) ist unter F1 erfasst. Die Lösungen x*(B, c) werden mit β² verglichen.

Kombinationen von F1 und F2 (Bedingung und Ziel zugleich verschoben) gehen nicht in das Kriterium ein; sie werden zur Kenntnis
mit ausgegeben und wären „nachträglich“.

## Kriterium

- **N-a (Kontrolle, nicht blind):** Ein gemeinsamer Faktor auf alle Zeiten und Längen ändert kein x*.
- **N-b (teilweise blind):** Mindestens ein Vergleich aus F1 (9 × 4 = 36) oder F2 (6 × 6 = 36) liegt innerhalb der Toleranz von H624,
  |Δx| ≤ 5·10⁻⁴. Zufallserwartung bei 72 Vergleichen und Fensterbreite 10⁻³: etwa 0,07 Treffer. Zusätzlich dieselbe Zählung für
  5000 zufällige Ziele in [0,2; 0,4] (Saat 6241) bei F2 und für 5000 zufällige Faktorsätze bei F1 (f gleichverteilt in [0,5; 2]).
- **N-c:** Eine Bestandsstelle begründet den gemischten Vergleich bzw. die Übertragung, d. h. sie ordnet das mitbewegte System der
  Kosmologie einem Frame zu (R, M oder T) und sagt, welche Größe der Bilanz in welchem Frame abgelesen wird. Geprüft an der
  Frame-Werkzeug-Matrix 2.4, H159, H323, H516, H521, H525, H528.

**Urteil des Nachtrags:** „Übertragung ändert das Urteil nicht“, wenn N-b nicht erfüllt ist. Ist N-b erfüllt, N-c nicht: „rückwärts
bestimmt, Anlass für einen neuen Test mit eigener Vorab-Notiz“; das Urteil von H624 bleibt, bis dieser Test gerechnet ist. Sind N-b und
N-c erfüllt: Berichtigung des Urteils von H624 in einer neuen Runde.

**Erwartung:** N-a erfüllt, N-b nicht erfüllt (nächster bekannter Abstand: B9 mit 1/cosh η, 0,9 % im Faktor), N-c nicht erfüllt
(Zuordnung in der Matrix als offen geführt).

## Seed-Liste

Wie H624: betroffen wäre nur die Prämisse P6 („Epoche heute“); kein gezählter Eintrag kann durch den Nachtrag sinken.
