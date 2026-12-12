# Ergebnis H586 (k859, k859b) — Kopien je Verdopplung vs. Oktonion-Unteralgebren

**Runde:** v5-r94 · **Branch:** rechnen/h586-oktonion-kopien · **Vorab:** Vorab_H586.md (vor der Rechnung)

## Befund
- **(a) Abgeschlossenheit allein ist kein Kriterium:** für alle 12 Basisrichtungen l ∈ {e4..e15} (l²=−1, antikommutierend mit e1,e2,e3) ist H⊕H·l (H = span{e0,e1,e2,e3}) abgeschlossen; ebenso im Kontinuum (200/200 Zufalls-l erfüllen die Normbedingung x·conj(x)=|x|²·e0). Die „drei" der externen Paper sind also eine **Auswahl**, keine Abzählung.
- **(b) Echte Oktonion-Struktur (Alternativität + Norm, 50 Zufallssamples):** basisnah sind genau l ∈ {e4,…,e11} echte Oktonion-Unteralgebren H⊕H·l; l ∈ {e12,e13,e14,e15} fallen durch (keine Alternativität in H⊕H·l). Eine Stufe tiefer (𝕆, C = span{e0,e1}) sind alle l ∈ {e2..e7} echte Quaternion-Unteralgebren.
- **(c) Struktur der Turm-Tripel:** {e4, e8, e12} schließt untereinander wie Quaternionen: e4·e8 = e12, e8·e4 = −e12, e4·e12 = −e8, e8·e12 = e4 — aber H⊕H·e12 ist **nicht** alternativ. Die drei Kopien aus H477 (0°, 60°, 120°, Bedingung t₂(3t₁²−t₂²)=0 ab ℍ) liegen in einer Ebene bei 120° und entstehen mit dem Ende der gemeinsamen Zeit — beides aus yx≠xy.

## Urteil: trägt teilweise
Die Strukturbrücke existiert: Sowohl unsere „drei Kopien je Verdopplung" (H477) als auch die „drei Oktonion-Unteralgebren mit gemeinsamem Quaternion-Anteil" (arXiv:1904.03186 via primitivem Idempotent in C⊗S; arXiv:2308.14768) sind Dreier-Auswahlen aus derselben Familie, die mit der Nicht-Kommutativität beim Verdopplungsschritt entstehen. Aber die Bijektion ist **basis- bzw. idempotent-abhängig, nicht kanonisch**: Abgeschlossenheit allein liefert ein Kontinuum, die Alternativität schränkt auf 8 basisnahe Unteralgebren ein, und das Dreier {e4,e8,e12} ist selbst kein Oktonion-Tripel. Die Wahl der drei (bzw. die Zuordnung Kopie↔Unteralgebra) verhält sich wie unser relatives S₃-Element B4 (H466) — eine Wahl, kein Befund.

## Konsequenz
Folgetest 1 aus der Erkundung sedenion_abgleich_externe_paper_2026_12_12 ist beantwortet: Brücke ja, kanonische Identität nein. Die externen Paper und unser Modell bekommen die Drei aus derselben Ursache (yx≠xy beim Verdopplungsschritt), wählen sie aber verschieden aus. OP1/OP3 offen; Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen); Register v5.13.0 unverändert. Wolfram-MCP weiterhin down (k855b/k856b offen).

## Dateien
k859_test_h586.py / k859_out.txt (Abgeschlossenheit + Turmstruktur), k859b_test_h586.py / k859b_out.txt (Alternativität/Norm, Kontinuum).
