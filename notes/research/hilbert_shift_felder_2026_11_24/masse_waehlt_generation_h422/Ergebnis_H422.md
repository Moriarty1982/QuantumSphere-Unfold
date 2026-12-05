# H422 · Zeichnet die Masse eine Generation aus und wählt damit das 45°-Dreierprodukt? Ergebnis

04.12.2026. Vorab-Notiz `Vorab_H422.md` (Commit f9e6537b, vor der Rechnung). Rechnung `k652_masse_generation_h422.py` → `k652_out.txt`
(alle 1344 (N)-Fälle, Kontrolle (G)). Gegenprobe Wolfram symbolisch `k652b_gegenprobe.wl` → `k652b_out.txt`. Python und Wolfram stimmen
überein. T2 war auf Papier vorhergesagt (nicht blind), T3 blind.

**Urteil: trägt teilweise** (nach Vorab-Regel). Die Massenordnung der Kopien legt die Startgeneration fest: U₀ ist im Fenster (0°, 60°) die
schwerste. In diesem Fenster trägt das massengeordnete Wort (U₀U₁)U₂, gleich dem Konjugat von U₂(U₁U₀), den Kernwinkel 45° genau bei δ = 15°.
Es bleibt aber ein Bit: welche der zwei Klammerungen zur Ordnung gehört. Die andere Klammerung trifft 45° bei δ = 45°. Der Operator C selbst
ist τ-symmetrisch und wählt keinen Ort. **Seed-Liste: Zahl gleich** (7 Zahlen, 2 Bits, 9 Setzungen).

## Befunde
1. **C und τ (T1).** [C, τ] = 0 exakt auf ganz 𝕊 und in allen 1344 Fällen, denn C ist ein Polynom in τ. Die Eigenzustände sind
   Fourier-Moden mit Gewicht genau ⅓ je Ort. Der leichteste ist der reelle g-feste Vektor (1,1,1)/√3. Die τ-Eigenwerte sind 1, ω, ω̄,
   das Spektrum bei δ* ist 0,0404 / 0,5802 / 2,3794. C zeichnet also keine Generation als Ort aus.
2. **Massengeordnete Wörter (T2).** Kernwinkel von n₃·W, exakt in δ (Wolfram):
   - (U₀U₁)U₂ und U₂(U₁U₀): cos² = (2 − cos 2δ + √3 sin 2δ)/4, also 45° bei 15°, 47,27° bei δ* und 30° bei 30°. Die beiden Wörter sind ein
     Objekt: (U₀U₁)U₂ = −Konjugat von U₂(U₁U₀), in allen Fällen exakt.
   - (U₂U₁)U₀ und U₀(U₁U₂): cos² = cos² δ, also 45° nur bei δ = 45°.
   - Assoziatoren in Massenordnung: cos² = sin²(δ − 30°), im Fenster nie 45°.
   - In (G) geben alle vier Wörter ohne Assoziator cos² = ½ bei 15°.
3. **Eigenmoden-Produkte (T3, blind).** Dreierprodukte aus Feldern der Eigenzustände von C liegen teils ganz in R₄. Ihre Phase hängt aber
   exakt von den freien Phasen der Eigenvektoren ab, dArg = α_τ + α_μ − α_e. Sie ist keine Bestandsgröße. Zwei Wörter verschwinden bei der
   Wahl α = 0.
4. **Fenster (T4).** Die Ordnung m₀ > m₁ > m₂ gilt auf (0°, 60°). Am Rand liegt m₁ = m₂ bei 0° und m₀ = m₁ bei 60°. Dort ist der Kernwinkel des
   Trefferworts 60° bzw. 0°. Außerhalb wechselt die Ordnung, und die Treffer wandern mit (δ = 15° + 30°n, wie in H293).

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zwei Werkzeuge):**
  - C vertauscht mit τ.
  - Die Kopienmassen ordnen die Orte; im Fenster ist U₀ die schwerste.
  - Die Kernwinkelformeln aller sechs Wörter.
  - Die Identität Wort = −Konjugat des gespiegelten Worts.
  - Im Fenster gibt das Trefferwort K = ⅔ nur bei δ = π/12.
- **Gesetzt geblieben:** ein Klammerungs-Bit. Gemeint ist, ob zur absteigenden Ordnung die Linksklammerung gehört (Treffer bei π/12) oder die
  Rechtsklammerung (Treffer bei π/4). Der Bestand legt es nicht fest. Die Linksklammerung von n₃ := (n₀n₁)n₂ (H418) ist eine
  Definitionskonvention, keine Regel für Wörter. Mit diesem Bit ist „K = ⅔ ⇔ Im-Baum π/12“ im Fenster eine Aussage. Ohne es bleiben zwei
  Kandidaten, 15° und 45°. Der Im-Baumwert ist damit auf ein Bit verkleinert, aber nicht hergeleitet.
- **Nachträglich:** Die Kopien-Lesart der Masse (H247, H263) wählt Orte, der Operator C dagegen nicht. Zwei Lesarten derselben Masse
  unterscheiden sich hier. Das stand vorher nicht so da.

## Antwort auf die Frage
Ja, die Masse zeichnet eine Generation aus, aber nur in der Lesart „Kopie k trägt die Masse ihrer Phase“, nicht über den Operator C. Mit der
Massenordnung bleibt von der Wahl aus H421 nur ein Bit übrig: die Klammerung. Wählt man links, dann folgt aus K = ⅔ genau der Baum π/12.
Dieses Bit gibt der Bestand nicht her.

## Seed-Liste
Zahl gleich. Kein Eintrag fällt weg. In S3 vermerkt: Im-Baumwert ⇔ K = ⅔ + Massenordnung + Klammerungs-Bit (H422).
