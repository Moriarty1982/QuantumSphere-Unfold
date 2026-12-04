# H420 · Was lebt im vierten Bereich, und legt eine Bedingung dort mehrere Seed-Einträge zusammen fest? Ergebnis

04.12.2026. Vorab-Notiz `Vorab_H420.md` (Commit 3949e1ec, vor der Rechnung). Rechnung `k650_vierter_bereich_h420.py` → `k650_out.txt`
(alle 1344 (N)-Fälle, Kontrolle (G)); Gegenprobe Wolfram symbolisch `k650b_gegenprobe.wl` → `k650b_out.txt` (in der Ablage abgetippt,
Bruchstriche in einer Zeile); Grafik `k650c_grafik.py` → `h420_ergebnis.png`. Python und Wolfram stimmen überein.

**Urteil: trägt teilweise** (nach Vorab-Regel). Der vierte Bereich R₄ = span{n₃, n₃e₈} ist nicht leer: Er trägt genau die Dreierprodukte der
drei Generationen, mit festem Betrag, fester Phasenregel und derselben Uhr wie die Generationen. Keine Bedingung aus dem Bestand legt dort
aber zwei Seed-Einträge zusammen fest. **Seed-Liste: Zahl gleich** (7 Zahlen, 2 Bits, 9 Setzungen).

## Befunde
1. **Inhalt (T1).** Von 208 Wörtern bis Grad 3 in U₀, U₁, U₂ (mit e₈) erreichen genau 18 den Bereich R₄: die 12 Dreierprodukte (alle
   Reihenfolgen und Klammerungen) und die 6 Assoziatoren. Sie liegen **ganz** in R₄ (Rest 0) und haben Betrag 1. Bis Grad 2 ist R₄ leer.
   Phasenregel in allen 1344 Fällen: **Phase = a − δ**, a ∈ {0°, 60°, …, 300°} je Wort fest, unabhängig von Vorzeichen und Reihenfolge der n_k.
   Der Assoziator ist A = (U₀U₁)U₂ − U₀(U₁U₂) = e^{i(−60° − δ)}·n₃ (Wolfram: z = ½(1 − i√3)e^{−iδ}). Die Vorab-Erwartung „±3δ“ war falsch:
   Die Phasen der drei Felder heben sich bis auf ein −δ auf.
2. **Uhr und Ladung (T2).** G wirkt auf R₄ als Drehung mit Frequenz ½, ohne Leck, wie auf jeder Generationsebene (der Kern dreht mit 3/2).
   A dreht unter exp(tG) mit den Generationen mit (G²A = −¼A). Ladung (Q^L_{e₈}, Q^R_{e₈} aus H407): Für n₃ ∈ {e₁ … e₆} (1152 Fälle) trägt R₄
   je ½ auf q = ⅓ und ⅔ wie die Generationen; für n₃ = ±e₇ (192 Fälle) je ½ auf q = 0 und q = 1.
3. **Bedingungen (T3).** (c1) „A ∝ n₃·Kernzustand“ gilt für jedes δ (ψ = −60° − δ), schränkt nichts ein. (c2) |A| ist konstant 1. (c3) A ⟂
   Summenfeld und Summenstrom gilt immer. (c4) A reell: δ = 120°, 300°. (c5) Phase von A = 45°: δ = 75°, 255°. Keine Bedingung trifft den
   Baum π/12 oder π/6; keine steht als Bedingung an R₄ im Bestand (Fundstellen in `k650_out.txt`).
4. **Maß (T4).** |A|² = 1 in Lage (N) für jedes δ, Vorzeichen und Versatz; in Lage (G) liegt A im Kern (e₈) mit |A|² = 4 sin² 3δ
   (1,53 / 2 / 2,47 bei π/12 − φ / π/12 / π/12 + φ). Das Gewicht unterscheidet nur die Lage (wie H418), nicht Versatz oder Vorzeichen.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt):** R₄ trägt genau die Grad-3-Wörter, Betrag 1, Phase a − δ; A = e^{i(−60° − δ)}n₃; gleiche Uhr wie die Generationen;
  in (G) A = 2 sin 3δ·e₈.
- **Gesetzt geblieben:** S3, S4, Z2. Die Kandidaten (c4), (c5) wären neue Setzungen und treffen die Bäume nicht.
- **Nachträglich (nur beobachtet, nicht geprüft, nicht gezählt):**
  (i) Da a in 60°-Schritten liegt, hat **irgendein** Dreierprodukt die Phase 45° genau bei δ ≡ 15° (mod 60°), also am Im-Baum π/12, bei
  15° die Wörter (U₁U₀)U₂, U₂(U₀U₁), A[U₁, U₂, U₀]. „Ein Dreierprodukt trägt den Kernwinkel 45°“ wäre eine gemeinsame Aussage über den Baum
  (S3) und Z2. Sie verlangt die Auswahl eines Wortes (Reihenfolge), die der Bestand nicht trifft; das ist ein Kandidat für einen eigenen,
  blinden Test mit Vorab-Notiz, kein Befund.
  (ii) Liegt n₃ auf e₇, trägt der vierte Bereich die Ladungen 0 und 1 (die der Leptonen), die Generationsrichtungen dagegen ⅓ und ⅔.
  (iii) In Lage (G) landet A im Kern mit Phase 3δ, also 45° am Baum (passt zu H295 T5).

## Antwort auf Marcs Frage
Im vierten Bereich lebt kein eigenes Teilchen, aber er ist nicht leer: Dort sitzt genau das, was alle drei Generationen zusammen bilden
(ihre Dreierprodukte), mit festem Betrag und im Takt der Generationen. Eine Bedingung dort, die den Seed festlegt, gibt der Bestand nicht her.
Am nächsten kommt die nachträgliche Beobachtung (i): Am Baum π/12 trägt ein Dreierprodukt genau den Kernwinkel 45°.

## Seed-Liste
Zahl gleich. Kein Eintrag fällt weg.

## Weggabel für Marc
1. Beobachtung (i) als eigenen Test H421 festschreiben (Empfehlung): Gibt es im Bestand einen Grund für das Wort mit a = 60° (Reihenfolge
   (U₁U₀)U₂ bzw. Assoziator A[U₁, U₂, U₀])? Dann hingen S3 (Baum π/12) und Z2 (45°) zusammen.
2. Beobachtung (ii) prüfen: Ist n₃ = e₇ (Ladungen 0 und 1 im vierten Bereich) durch die Ladungsachse (H408) ausgezeichnet?
3. Strang anhalten.
