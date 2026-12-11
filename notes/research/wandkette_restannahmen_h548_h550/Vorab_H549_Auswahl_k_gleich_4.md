# Vorab-Notiz H549: Folgt k = 4 ohne das m_W-Fenster?

**Stand:** 11.12.2026, vor der Rechnung festgelegt. **Teilweise nicht blind:** die Zahlen der Leiter β_k = 2/(k + c) sind bekannt
(k = 3: 0,7577; k = 4: 0,5494175), Teil a ist in der Erwartung überschlagen; Kern von u_eff und die Wirkung von d(π) darauf sind vorab im Kopf
gerechnet, die Tabelle in Teil b ist offen. Anlass und Modelle wie H548. Nummern: H549, k818.

## Frage
k = 4 wird bisher vom m_W-Fenster ausgewählt („k-Minimalität auf dem Blatt-Gitter“, k795; nicht blind, Guards H271/H316). Ohne Fenster ist
k = 3 (β = 0,7577) eine Lösung der Schließgleichung. Gibt es eine Bedingung des Bestands, die k = 3 ausschließt und k = 4 zulässt?

## Vorwissen geprüft
- **H354 (iii-b):** „kleinste Lösung im Grundbereich χ ≤ 45° (β ≤ 1/√2)“, begründet mit dem Tausch z₁ ↔ z₂ der Schichten χ und 90° − χ;
  ausdrücklich nach Sicht der Zahl formuliert, kein Befund. k784 G3/G4 übernimmt die Regel.
- **k791 (v5-r55):** β = 1/√2 ist der einzige Punkt, an dem die Hintergrund-Holonomie mit dem Blattwechsel entartet; die Wand ist hintergrundfrei.
- **k781/k782:** auf dem Blatt schließt die Lichtlinie mod π; jedes ganze k (und ungerade n) ist zugelassen. k792: additive Spinor-Phase π gibt
  kein ganzzahliges k. H545: D₋ auf dem Ring verlangt nur K·L ≡ τ₀ (mod 2π), kein additives π.
- **k778, H539:** die Monodromie ist diag(+1, −1) auf B± = (CC ± AA)/√2. **H547:** die Zustandswirkung ist im Bestand nicht eindeutig
  (Konjugation mit k nach k776 P2 gegen Ad_d(π) nach k787 P1).
- **H284, H286, H416, H475, k799–k813:** kein Energie-, Stabilitäts- oder Grundzustandsprinzip wählt; „kleinste Verdrehung“ war ein neues Prinzip.
- **H482:** an einer lichtartigen Wand ruht je Einbahn genau ein Strahl (Nullrichtung).
- Kein Test im Bestand prüft die Schließung des ruhenden Zustands selbst (Vektor statt Spiegelrichtung) längs der Lichtlinie.

## Aufbau (Skript k818, Gegenprobe k818b in Wolfram)
Wandalgebra wie H548; Familien s = ±1 mit u_eff = j + s·i (K = 2), Schließung K·L = 2πk + s·τ₀.
- **a. Grundbereich.** Für k = 3, 4, 5, 6: β_k und das Bild β′ = √(1 − β_k²) unter χ ↦ 90° − χ. Liegt β′ auf der Leiter K·r·w/(k′ + c) mit
  w ≤ 3, k′ ≤ 40, r ∈ {1, ½·ℤ ≥ d_T} (exakt entscheiden über die Irrationalität von c bzw. mit Abstand)? Lässt der Tausch die Daten der Kette
  fest (Verzweigungskreis = Ringkern = Faser über ∞ nach k780, Lichtlinie, Naht-Klasse nach k786)?
- **b. Zustands-Schließung.** Der ruhende Strahl ψ₀ ∈ Kern(u_eff) wird längs der geschlossenen Lichtlinie transportiert: Faktor d(K·L − s·τ₀) = d(2πk)
  aus der Kräuselung, dazu die Monodromie einer Kurve der Klasse 1 um den Verzweigungskreis in beiden Lesarten des Bestands
  (M₁ = k als Blattvertauschung, M₂ = d(π)). Für k = 1…8, s = ±1, M ∈ {M₁, M₂, ohne}: Ist ψ₀ nach einem Umlauf (Basis) und nach zwei Umläufen (Blatt)
  als Vektor, bis auf Vorzeichen, bis auf Phase wieder ψ₀? Dazu: Zerlegung von ψ₀ nach B±.
- **c. Geometrische Schranke.** β = sin χ ≤ 1 schließt k ≤ 2 aus (bekannt, nicht blind).

## Frame und Versatz
Rahmenfreie Wandalgebra und Schließgleichungen; kein Werkzeug mit Frame-Bezug. Das m_W-Fenster geht in kein Kriterium ein; β_4 wird erst im
Nachgang mit dem Fenster verglichen (bekannt: liegt darin).

## Hypothesen und Kriterien
- **H549a (Grundbereich):** erfüllt, wenn der Tausch die Daten der Kette fest lässt (dann ist χ ≤ 45° keine Wahl) und das Bild der k = 3-Lösung
  keine Lösung ist. Erwartung: nicht erfüllt, weil der Tausch den Verzweigungskreis auf die andere, unverzweigte Achse abbildet.
- **H549b (Zustand):** erfüllt, wenn in **beiden** Monodromie-Lesarten M₁ und M₂ die eindeutige Rückkehr des ruhenden Vektors auf der Basis k = 3
  ausschließt und k = 4 zulässt (für s = +1). Teilweise, wenn das nur in einer der zwei Lesarten gilt oder nur für eine der Fassungen
  (Vektor / Strahl), die dann benannt wird. Nicht erfüllt, wenn keine Fassung k = 3 von k = 4 trennt oder wenn k = 4 ausgeschlossen wird.
- **Kontrolle V0:** d(2π) = −1, d(4π) = +1 exakt; u_eff² = 0; β_4 = 0,549417509080936; Kern(u_eff) eindimensional.
- **Urteil:** trägt = a oder b erfüllt (ohne neue Lesart); trägt teilweise = b teilweise; widerlegt = sonst. Was nach einem Ausschluss von k = 3
  an Auswahl bleibt (k = 4 gegen 6, 8, …), wird eigens ausgewiesen und nicht als hergeleitet gezählt.

## Folge, vorab festgelegt
- Trägt: „Minimalität“ schrumpft auf die Wahl der ersten Lösung einer kleineren Leiter; k = 3 ist dann fensterfrei tot.
- Wird k = 4 für s = +1 ausgeschlossen und k = 3 zugelassen, ist das ein Befund gegen die Kette in der Zustands-Lesart; er wird so berichtet.
- Widerlegt: k = 4 bleibt vom Fenster gewählt (rückwärts bestimmt).
- **Seed-Liste:** kein Eintrag kann unmittelbar fallen; OP1 bleibt offen.
