# Bilanz der Setzungen H263–H265 (Vorzeichenbit der θ₁₂-Störung)

**Datum:** 2026-11-29. Anlass: H263 und H265 beide „trägt teilweise“ zur selben offenen Voraussetzung (Vorzeichenbit), Regel aus AGENTS.md.

| Runde | Urteil | gesetzt | hergeleitet | wohin die offene Wahl wanderte |
|---|---|---|---|---|
| H263/k480 | trägt teilweise | Wörterbuch „Kopie k ↔ Kante gegenüber Ort k“ (aus H173 + H255), globales Vorzeichen | nur gleichförmige Vorzeichen umlauffrei ⇒ genau Z01 | Zuordnung erledigt; Bit = globales Vorzeichen des Wörterbuchs |
| H264/k481 | Erkundung | „Kopie = Generation“, j_ab ↔ ±[u_a, u_b] | Kommutator zweier Kopien in der dritten ⇒ Wörterbuch und relative Vorzeichen | Bit = Multiplikationsrichtung L/R |
| H265/k482 | trägt teilweise | N̂ (H173), Knotenkopie (H255) | Kopie = Generation aus beiden; N̂-Restwahl ≡ s_b mit δ_CP-Spiegel; Kernphase Ladungssektor −3δ_e (wie L(e₈)) | Bit = i ↔ ±e₈ = L/R, eine Wahl |

## Prüffragen
- **Ist das Ziel eine gesetzte Eingabe?** Nein: Das Bit unterscheidet −31° (Daten) von +149° (θ₁₃ −22σ); die Daten entscheiden scharf.
- **Entsteht die Frage nur in einer gewählten Zerlegung?** Teilweise ja. Das Bit entsteht erst, wenn Flavor-Matrizen (mit i) und Oktonion-Produkte (mit e₈)
  getrennt beschrieben werden. In einer gemeinsamen Beschreibung wäre es die Frage, ob die Flavor-Matrizen von links oder von rechts wirken. Diese Frage ist nicht
  physikalisch leer: Auf dem Kern sind L(e₈) und R(e₈) gleich, auf den Richtungen nicht (H247: reine Richtungsdrehung (L − R)/2).
- **Stillschweigende Weggabel:** In H263–H265 wurde stillschweigend die Matrix-Konvention „Zeile = linker Faktor“ benutzt (E_ab ↔ u_a u_b). Sie ist die
  natürliche Konvention für Matrixprodukte; das wird in H266 offen als Setzung geführt und geprüft.

## Folgerung
Vor H266 ist klar: Ein neues Prinzip für das Bit muss sagen, ob Flavor-Ströme auf den Richtungen mit derselben Hand wirken wie die Masse (Kern), oder mit der
anderen. H266 prüft die zweite Möglichkeit (Händigkeitsregel) gegen die erste.
