# H421 · Wählt der Bestand das Dreierprodukt, das am Baum π/12 den Kernwinkel 45° trägt? Ergebnis

04.12.2026. Vorab-Notiz `Vorab_H421.md` (Commit 13fb728b, vor der Rechnung). Rechnung `k651_bruecke_h421.py` → `k651_out.txt`
(alle 1344 (N)-Fälle, Kontrolle (G)); Gegenprobe Wolfram symbolisch `k651b_gegenprobe.wl` → `k651b_out.txt` (kanonischer Fall e₁, e₂, e₄).
Python und Wolfram stimmen überein. Teilweise nicht blind (Einzelwort-Phasen aus H420 bekannt, siehe Vorab-Analyse).

**Urteil: trägt teilweise** (nach Vorab-Regel). Die Brücke ist exakt: Das Definitionswort (U₀U₁)U₂ ergibt nach dem Wandprodukt mit n₃ am
Im-Baum δ = π/12 den Kernwinkel 45° (cos² = ½, also K = ⅔), in allen 1344 Fällen und auch in Lage (G). Sie gilt aber nur für eine Wahl der
Startgeneration. Die Bahn-Symmetrie τ der Generationen dreht den vierten Bereich um 120°. Jede symmetriefeste Bildung verschwindet, und die
symmetriefeste Fassung der Bedingung gibt nur die schon bekannte H293-Menge δ = π/12 + nπ/6 wieder. **Seed-Liste: Zahl gleich**
(7 Zahlen, 2 Bits, 9 Setzungen).

## Befunde
1. **Symmetrien auf R₄ (T1).**
   - τ = ψ∘g ist ein Automorphismus mit τ³ = 1 und τU_k = U_{k+1}. Es bildet R₄ = span{n₃, n₃e₈} auf sich ab und dreht dort um genau 120°,
     in allen 1344 Fällen (Wolfram: Matrix ((−½, −√3/2), (√3/2, −½))). Der τ-feste Raum in R₄ hat die Dimension 0.
   - Die Konjugation e₈ → −e₈ spiegelt R₄ (Phase a − δ → −(a − δ)).
   - Umkehr der Reihenfolge (n₀, n₂, n₁) bei −δ: gleiche a, Phase a + δ.
   - Die Uhr exp(tG) dreht R₄ gleichförmig. Sie ist kein Automorphismus (Kontrolle).
2. **Regeln R1–R5 (T2).**
   - R1 (U₀U₁)U₂: Betrag 1, Phase 240° − δ, Gerade 45° (mod 90°) bei δ = 15°, 105°. Am Re-Baum 30° liegt die Gerade bei 30°, nicht bei 45°.
   - R2 A[U₀,U₁,U₂]: Phase 300° − δ, Gerade 45° nur bei δ = 75°, 165°, also nicht am Baum.
   - R3 und R4: Jede τ-Bahnsumme jedes der 18 Wörter ist 0 (≤ 4,4·10⁻¹⁶). Ebenso alle symmetrischen und antisymmetrischen Summen über die
     6 Reihenfolgen, links, rechts und Assoziator. Grund: τ verschiebt a um 120°, die a liegen gleichverteilt auf dem 60°-Gitter.
   - R5: Keine Fundstelle zeichnet U₀ als Generation aus. Es gibt nur Nummerierungen:
     - H250: Nabe = Kopie 0, „nicht kanonisch“, gesetzt.
     - H263: Kopie k = Generation k.
     - Eine Koide-Notiz nennt die Elektronmode k = 0.
3. **Vereinigung über die Bahn (T3).** Die δ, bei denen irgendein Wort einer τ-Bahn die Gerade 45° trägt, sind genau 15° + 30°n, also
   cos 6δ = 0, die Menge aus H293. Das gilt in allen Fällen und für jedes der 18 Wörter. Ein Einzelwort trifft nur jedes dritte Element.
4. **Transport in den Kern (T4).** n₃·W und W·n₃ liegen ganz im Kern (Betrag 1, Rest 0).
   - Für W = R1 und W = (U₁U₀)U₂ ist der Kernwinkel bei δ = 15° ±45° bzw. ±135°, also cos² = ½ (K = ⅔). L oder R ist ohne Einfluss.
   - Bei 15° − φ ist cos² = 0,4605. Die Brücke sitzt also am Baum, nicht am gemessenen δ. Das passt zu S3, wo Baum und Versatz getrennt sind.
   - R2 gibt bei 15° nur cos² = 0,067.
   - Lage (G): R1 gibt cos² = ½ bei 15° (passt zu H295 T5: Kernphase 3δ).
   - Unter τ geht der Kernwinkel von n₃·W in 45° ± 120° über (n₃ bleibt fest, W dreht). Die Bedingung wandert damit auf die anderen Elemente
     der H293-Menge.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zwei Werkzeuge):**
  - τ dreht R₄ um 120°, und es gibt keinen τ-festen Anteil.
  - Alle Bahn- und Permutationssummen sind 0.
  - Für das Definitionswort gilt: Kernwinkel von n₃·(U₀U₁)U₂ = 60° − δ (mod 180°). Daher gilt K = ⅔ genau bei δ ≡ 15° (mod 90°).
  - Die symmetriefeste Fassung ist die H293-Menge.
- **Gesetzt geblieben:** Die Wahl der Startgeneration. Sie steckt in der Reihenfolge von n₃ := (n₀n₁)n₂ gegen das Wort, also darin, welches
  Feld die Phase −δ trägt. Der Bestand trifft sie nicht (R5). Sie ist gleichwertig mit der Wahl des Baums unter den Elementen der H293-Menge,
  also eine Umbenennung des Im-Baumwerts in S3. S3 und Z2 bleiben getrennte Einträge.
- **Nachträglich:** keine neuen Kandidaten. Die Beobachtung (i) aus H420 ist damit geklärt: Sie ist die H293-Menge, gelesen mit einer
  festen Startgeneration.

## Antwort auf die Frage
Die Brücke „Dreierprodukt am Baum π/12 trägt den Kernwinkel 45°“ ist exakt und überträgt sich sauber in den Kern. Der Bestand wählt aber das
Wort nicht aus. Die drei Generationen sind gleichberechtigt (τ), und alles, was diese Gleichberechtigung respektiert, ist im vierten Bereich
null. Welche Generation den Anfang macht, ist dieselbe Wahl wie der Baum selbst. Deshalb sinkt kein Eintrag.

## Seed-Liste
Zahl gleich. Kein Eintrag fällt weg.

## Weggabel für Marc
1. Strang „vierter Bereich“ anhalten (Empfehlung). H418–H421 zeigen: R₄ ist Ort der Dreierprodukte, aber ohne Auswahl im Bestand.
2. Nach einem Grund suchen, der eine Generation auszeichnet (die Masse bricht τ). Gibt es aus dem Massen-Operator C (H300) eine
   ausgezeichnete Kopie, die mit U₀ zusammenfällt? Das wäre ein neuer Test mit Vorab-Notiz.
3. Beobachtung (ii) aus H420 (n₃ = e₇, Ladungen 0 und 1) prüfen.
