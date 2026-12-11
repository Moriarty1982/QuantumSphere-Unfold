# Ergebnis H571 (k844): Der Kopienschritt mit L8 allein steht nicht im Bestand; die Deckung verlangt eine Kernladung, die kein Vielfaches von 3 ist

11.12.2026. Vorab `Vorab_H571.md` (Commit 6054bc9b, vor der Rechnung). Python `k844_test_h571.py` → `k844_out.txt`, Wolfram exakt
`k844b_gegenprobe.wl` → `k844b_out.txt`. Anschluss: H570, k841, k842. Modell: Claude Fable 5.2.

**Urteil: trägt teilweise** (nach Vorab-Regel: (a) und (c) erfüllt, (b) nicht). In der Sache: Die Zutat „Kopienschritt mit L8 allein“ aus k842
ist **nicht** aus dem Bestand hergeleitet und bleibt gesetzt. Neu und exakt ist, woran sie hängt.

## Befunde
1. **(a) erfüllt, exakt (nicht blind).** T(a, b) = e^{a·L8 + b·R8} vertauscht mit G, dreht den Kern um a + b und verschiebt die Feldphase
   um −(a − b). Mit der Kernladung c = (a + b)/(a − b) liegen die Kernachsen der drei Beine bei k·c·120° (mod 180°). Wörter und Felder der
   Lage (N) schließen zugleich (414 von 414, 3 von 3) genau dann, wenn c·120° ≡ ±60° (mod 180°): für ganzes c bei c ≢ 0 (mod 3), dazu
   c = ½. Geprüft für c = −3 … 6, ½, 3/2 am Baum und am gemessenen δ; die Regel stimmt in allen 24 Fällen. Bei c ≡ 0 (mod 3) bleiben 366 von 414.
2. **Die zwei Kopienschritte des Bestands haben beide c ≡ 0 (mod 3):** der Fluss von G hat c = −3, die Kopien-Drehung ψ hat c = 0.
   L8 allein hat c = +1, R8 allein c = −1. Genau die Schritte des Bestands sind die, die nicht schließen.
3. **(b) nicht erfüllt.** Von 1110 Produkten (Länge ≤ 3) aus ψ, g, τ, e^{(2π/3)G}, C, J_B, X, J_L, L8, R8 vertauschen 60 die drei Felder
   zyklisch; keines dreht den Kern um ±60°. Im Kern kommen nur Drehungen um Vielfache von 90° und Spiegelungen an 0°, 45°, 90°, 135° vor
   (die Gruppe D4 aus H392). Die Textsuche findet keinen einseitigen Kopienschritt; H477 sagt das Gegenteil: mit L(e₈) oder R(e₈) allein
   als Zeit gibt es keine drei Kopien, die Dreizahl braucht die Mischung ½L(e₈) + R(e₈) von G. L8 allein ist kein Automorphismus (Defekt 1,73).
4. **(c) erfüllt (blind).** In der Lage (G) liegen die 546 Kernwörter bei 0° (414) und bei ±3δ (je 66). Die ungebogenen Feld-Beine stehen
   alle bei −3δ und schließen 66 Wörter. Mit Biegungen 0, 3δ, 6δ (ein Bein je Marke) schließen 546 von 546 und 3 von 3, am Baum und am
   gemessenen δ. Ein 60°-Schritt wird dort nicht gebraucht. Mit den L8-allein-Beinen der Lage (N) schließen in (G) nur 414 von 546.
5. **Zusammen:** Beide Lagen brauchen drei Beine mit gleichmäßig versetzten Kernachsen. Der Schritt ist in (G) die Kernphase 3δ
   (Ladung 3 nach H291, trägt φ), in (N) 60° (Ladung 0, sieht φ nicht) plus einmal die gemeinsame Phase 3δ. Welcher Schritt nötig ist, folgt
   aus dem Lage-Bit; der Bestand liefert keinen von beiden als Transport der Beine.

## Hergeleitet, gesetzt, nachträglich
- Hergeleitet (exakt): Wirkung von T(a, b), Regel c·120° ≡ ±60° (mod 180°), Ladungen von G, ψ, L8, R8; Marken der Lage (G).
- Gesetzt bleiben: die Bauart „drei Beine, einseitiger Abschluss, Bieger K“ (k842), der Schritt der Kernachse (60° in (N), 3δ in (G)) und
  die gemeinsame Phase 3δ. Am gemessenen δ ist 3δ rückwärts bestimmt (enthält φ).
- Nachträglich (kein Befund): Die zwei Schritte wären bei 3δ = 60°, also δ = 20°, dieselben; Baum (15°) und Messwert (12,73°) liegen nicht dort.
  R8 allein dreht Kern und Richtungen mit gleicher Phase (c = −1); das ist die Form, die H566 für eine Trägheit verlangte. Nicht geprüft.

## Berichtigungen zur Vorab-Notiz
- Vorzeichen: c(G) = −3, nicht +3 (für die Regel modulo 3 ohne Belang).
- Teil B, Bedingung „vertauscht die Felder zyklisch“: T(a, b) ändert die Richtungen n_k nicht und erfüllt diese Bedingung selbst nie (Kontrolle
  im Lauf: 0). Passend wäre „verschiebt die Feldphase um 120°“. Das Ergebnis hängt nicht daran: Keine Kern-Wirkung der 1110 Produkte ist eine
  Drehung um ±60°.

## Seed-Liste
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag berührt. Z2 und OP3 offen. Register v5.13.0 unverändert.

## Mögliche Folgefragen (Entscheidung des Autors)
- Trägt R8 allein (gleiche Phase auf Kern und Richtungen) als Trägheit im Sinn von H566 (Weil–Deligne-Spur)?
- Lässt sich „Kernachse folgt 2(α_a − α_b)“ (Ladung 0, H291) als Regel für den Kompensator im Bestand begründen?
