# H425 · Legt die Zeitordnung aus S6 das Klammerungs-Bit fest? Ergebnis

04.12.2026. Vorab-Notiz `Vorab_H425.md` (Commit 26fa4019, vor der Rechnung). Rechnung `k655_zeitordnung_h425.py` → `k655_out.txt` (alle 1344
(N)-Fälle). Gegenprobe Wolfram symbolisch `k655b_gegenprobe.wl` → `k655b_out.txt` (kanonischer Fall). Python und Wolfram stimmen überein.

**Urteil: trägt teilweise** (nach Vorab-Regel). Die Zeit ordnet die Generationen. Für c > 0 ergibt die Kette „Start bei der schwersten,
dann im Umlaufsinn der Zeit“ genau das Wort (U₀U₁)U₂ der Klasse „links“, mit K = ⅔ im Fenster nur bei π/12. Für c < 0 kehrt sich der Umlaufsinn
um. Das Wort (U₀U₂)U₁ liegt dann außerhalb beider Klassen und trifft im Fenster keinen Baum. Das Bit ist damit in das Vorzeichen von c
gewandert. Dazu kommt eine Lesart der Zeitpunkte (Ankunft gegen Fluss). **Seed-Liste: Zahl gleich** (7 Zahlen, 2 Bits, 9 Setzungen).

## Befunde
1. **Umlaufsinn (T1).** Unter exp(t·c·G) gilt dθ/dt = −c/2. Bezüglich I = sign(c)·R(e₈) ist c·G·U = −½·I·U, also für beide Vorzeichen
   positive Frequenz, wie in H404. Am festen Bezugswinkel kommen die Felder bei c > 0 in der Reihenfolge U₀ → U₁ → U₂ an, bei c < 0 in der
   Reihenfolge U₀ → U₂ → U₁. Das gilt in allen 1344 Fällen.
2. **Kette (T2).**
   - c > 0: ((U₀U₁)U₂) mit Kernwinkel 60° − δ, also cos² = (cos δ + √3 sin δ)²/4. Im Fenster gilt K = ⅔ genau bei δ = π/12.
   - c < 0: ((U₀U₂)U₁) mit Kernwinkel 120° − δ, also cos² = (cos δ − √3 sin δ)²/4. Im Fenster gibt es keine Lösung.
   - Wirken die späteren Generationen von links statt von rechts, ergeben sich dieselben Kernwinkel. Die Wirkungsseite spielt keine Rolle,
     nur der Umlaufsinn.
3. **Zeitgeordnetes Produkt (T3, blind).** Das Ergebnis hängt an der Lesart der Uhrzeiten t_k:
   - Mit „Ankunft am Bezugswinkel“ entsteht dasselbe Wort wie in T2.
   - Mit „Fluss vom Bezug zum Feld“ kehrt sich die Reihenfolge um: c > 0 gibt dann (U₀U₂)U₁.
   - Der Bezugswinkel legt außerdem den Anfang fest. Den Start bei U₀ gibt nur die Massenordnung.
   - Bei U_ref,k = u(2πk/3, n_k) sind alle t_k gleich, und die Zeitordnung ist leer.
4. **Fundstellen (T4).** Keine Regel „Zeitordnung von Produkten“ oder „Zeit wirkt von rechts“ im Bestand. I = R(e₈) steht als Einheit in H325,
   H343, H345 und H404, nicht als Regel für Produkte.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zwei Werkzeuge):**
  - dθ/dt = −c/2.
  - Der Umlaufsinn hängt an sign(c).
  - Kette und Kernwinkel für beide Vorzeichen.
  - Die Wirkungsseite ist ohne Einfluss.
- **Gesetzt geblieben:** Das Bit aus H422 ist jetzt gleichbedeutend mit sign(c) zusammen mit der Lesart „Ankunft“. In S6 ist sign(c) bisher frei:
  Die Einheit I dreht mit, und H404 nennt c > 0 als Konvention des Bestands. Hier wird das Vorzeichen zum ersten Mal sichtbar. Unter der
  Kopien-Lesart der Masse trennt es π/12 (c > 0) von „kein Baum“ (c < 0).
- **Nachträglich:** Der Bestand rechnet durchgehend mit c > 0 (H325, H404: I = +R(e₈) bei c > 0). Mit dieser Konvention und der Lesart
  „Ankunft“ gilt: K = ⅔, Massenordnung und Zeitrichtung zusammen ergeben den Im-Baum π/12. Das ist kein Beweis, weil c > 0 im Bestand als
  Konvention geführt wird und nicht als Folge.

## Antwort auf die Frage
Teilweise. Die Zeitrichtung ordnet die drei Generationen tatsächlich. Läuft die Zeit wie im Bestand (c > 0), dann ergibt „von der schwersten aus,
der Zeit nach“ genau das Wort mit π/12. Läuft sie andersherum, trifft das Wort keinen Baum. Das offene Bit ist also jetzt das Vorzeichen der
Zeit, genauer das Vorzeichen von c zusammen mit der Lesart der Uhrzeiten.

## Seed-Liste
Zahl gleich. Kein Eintrag fällt weg. In S3 vermerkt: Klammerungs-Bit ⇔ sign(c) mit Lesart „Ankunft“ (H425). In S6 vermerkt: sign(c) wird
unter der Kopien-Lesart der Masse sichtbar (H425).
