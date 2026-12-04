# H423 · Legt der Bestand die vierte Richtung auf die Leptonachse e₇? Ergebnis

04.12.2026. Vorab-Notiz `Vorab_H423.md` (Commit f9e6537b, vor der Rechnung). Rechnung `k653_e7_h423.py` → `k653_out.txt` (alle 1344
(N)-Fälle, alle 336 (G)-Fälle). Gegenprobe Wolfram exakt `k653b_gegenprobe.wl` → `k653b_out.txt` (n₃ = e₇ und n₃ = −e₃). Python und
Wolfram stimmen überein. T1 war auf Papier erwartet (teilweise nicht blind), die (G)-Seite und T2 waren blind.

**Urteil: trägt teilweise** (nach Vorab-Regel). Die Forderung „gleiche Ladung für die ganze Bahn der Generationen“ ([Q_*, τ] = 0) wählt in
Lage (N) genau n₃ = ±e₇. Sie steht aber nicht als Regel im Bestand, und sie lässt auch Fälle in Lage (G) zu. S4 folgt also nicht.
**Seed-Liste: Zahl gleich** (7 Zahlen, 2 Bits, 9 Setzungen). Die Forderung wird nicht als neue Setzung aufgenommen.

## Befunde
1. **(c1) in (N) (T1).**
   - [Q_*, g] = [Q_*, τ] = 0, ebenso mit Q^R_{e₈}, gilt in genau den 192 Fällen mit n₃ = ±e₇ (96 mit +e₇, 96 mit −e₇).
   - In den anderen 1152 Fällen ist jede Norm √(5/3) = 1,2910.
   - Es gilt [Q_*, ψ] = 0, also [Q_*, τ] = ψ[Q_*, g]. Die Bedingung ist genau g e₇ = e₇.
   - Q^L und Q^R wählen dieselbe Menge (c3).
2. **(c1) in (G) (T1, blind).** In (G) gibt es kein n₃.
   - Bei den 192 Geraden ohne e₇ gibt es ein g der Ordnung 3 mit g e₇ = e₇. Dort ist [Q_*, τ] = 0 erfüllbar.
   - Bei den 144 Geraden mit e₇ gibt es das nicht (Norm 1,2910).
   - Abdeckung: der Sonderfall g e₇ = e₇ vollständig konstruiert, sonst eine Stichprobe von 1896 g aus der k517-Familie (keines kommutiert).
3. **(c2) (T2, blind).** „Alle Felder U_k und alle Kantenströme auf q ∈ {⅓, ⅔}“ wählt dieselben Fälle wie (c1).
   - In (N) sind es genau die 192 Fälle mit n₃ = ±e₇.
   - In (G) sind es genau die 192 Geraden ohne e₇.
   - Sonst liegt eines der Objekte auf q = 0 oder 1.
4. **Fundstellen (T3).** Keine Stelle führt (c1) oder (c2) als Regel.
   - r65.3 (`v4100-post-release-layers.tex`, Z. 8718 f.) lässt die Ladungsachse als Setzung zwischen ψ-fest (e₈) und kopientreu (e₇).
   - H408 schließt Kopientreue unter Ladungserhaltung aus. Das ist eine andere Forderung: Kopientreue meint eine Kopie, (c1) meint die Bahn.
   - H179 (Vorab) nennt „Eichladungen generationsblind“ als Erwartung aus der Standardphysik.
   - H140 stellt als Befund fest, dass es keine Ladung gibt, die alle drei Kopien zugleich erhält.
5. **R₄ bei n₃ = ±e₇ (T4, Bericht).**
   - b₁ + i b₂ ist rein q = 1, b₁ − i b₂ rein q = 0 (unter Q^R umgekehrt).
   - Die Frequenz unter G ist ½, [Q, G] = 0 auf R₄.
   - Der Kern trägt dieselben Ladungen mit Frequenz 3/2.
   - Der vierte Bereich ist dann ein Leptonpaar (geladen und neutral) mit der Uhr der Generationen. Eine Deutung gegen H409 ist nicht gemacht.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zwei Werkzeuge):**
  - In (N) gilt [Q_*, τ] = 0 ⇔ g e₇ = e₇ ⇔ n₃ = ±e₇ ⇔ alle Felder und Ströme farbig (q ∈ {⅓, ⅔}).
  - In (G) gilt dasselbe genau für Geraden ohne e₇.
- **Gesetzt geblieben:** S4. Die Forderung „generationsblinde Ladung“ wäre neu. Sie ist mit beiden Lagen verträglich und legt in jeder Lage
  nur die Ausrichtung gegen e₇ fest. Diese Ausrichtung steht nicht als Eintrag in der Seed-Liste, also gibt es dort keine Änderung.
- **Nachträglich:**
  - Die physikalisch erwartete generationsblinde Ladung ist im Feldbild eine echte Einschränkung. Sie legt die Generationen in den Farbraum
    span{e₁, …, e₆} und macht den vierten Bereich (in (N)) zum Leptonpaar.
  - Das passt zur Wahl e₇ als Leptonachse beim Bau von Q_* (r65). Es erklärt aber nicht, warum diese Achse gewählt ist.

## Antwort auf die Frage
Ja, im folgenden Sinn: Verlangt man, dass alle drei Generationen dieselbe Ladung sehen, dann liegt die vierte Richtung genau auf der
Leptonachse e₇. Der vierte Bereich trägt dann ein geladenes und ein neutrales Lepton, im Takt der Generationen. Diese Forderung steht aber
noch nicht als Regel im Bestand. Sie unterscheidet auch nicht zwischen den Lagen: In Lage (G) geht dasselbe mit einer Geraden ohne e₇.
Deshalb fällt S4 nicht.

## Seed-Liste
Zahl gleich. Kein Eintrag fällt weg.

## Bilanz der Setzungen H418–H423 (Regel nach zwei „trägt teilweise“ in Folge)

| Test | gesetzt | hergeleitet | wohin die offene Wahl gewandert ist |
|---|---|---|---|
| H418 | S4 | vierte Richtung = Etikett der Lage | S4 umbenannt |
| H419 | — | Lage und δ-Vorzeichen getrennte Bits | keine Wanderung |
| H420 | S3, S4, Z2 | R₄ trägt genau die Dreierprodukte | Beobachtung: 45° am Baum |
| H421 | Startgeneration | τ dreht R₄, symmetriefest nur H293-Menge | Wahl der Startgeneration |
| H422 | Klammerungs-Bit | Massenordnung wählt den Start | ein Bit (Klammerung) |
| H423 | generationsblinde Ladung (neu, nicht aufgenommen) | ⇔ n₃ = ±e₇ bzw. Gerade ohne e₇ | Ausrichtung gegen e₇, beide Lagen |

- **Ist das Ziel gesetzt?** Ja, teilweise. Z2 (K = ⅔) ist selbst gesetzt. Die Brücke koppelt den Im-Baum an Z2, erzeugt aber keine der
  beiden Größen.
- **Entsteht die Frage nur in einer Zerlegung?** Ja. Die Startgeneration gibt es nur in der Orts-Zerlegung der Bahn (H263). Im Operator C
  (Fourier-Zerlegung) gibt es sie nicht.
- **Stillschweigende Weggabel:** Es gibt zwei Lesarten der Masse, Ort gegen Mode. Nur die Ortslesart wählt eine Generation. Das ist dem Autor
  vorzulegen.
- **Empfehlung:** Strang „vierter Bereich“ anhalten. Alternativ als nächsten Test fragen, ob der Bestand das Klammerungs-Bit aus H422
  festlegt, z. B. über die Händigkeit von G (H267, linkshändig).
