# Ergebnis H576 (k849): Die Marken 0°, 60°, 120° der Kernwörter sind keine Bahn der Kopien-ℤ₃

11.12.2026. Vorab `Vorab_H576.md` (Commit aaccd413, vor der Rechnung). Python `k849_test_h576.py` → `k849_out.txt`, Wolfram
`k849b_gegenprobe.wl` → `k849b_out.txt`, Nachtrag `k849c_nachtrag.py` → `k849c_out.txt`. Anschluss: H570, k841, k842, H571.
Modell: Claude Fable 5.2.

**Urteil: widerlegt** (nach Vorab-Regel: (a), (b) und (c) nicht erfüllt). Teil A war nicht blind (Erwartung in der Vorab-Notiz), Teil B und C blind.

## Befunde
1. **(a) nicht erfüllt.** Keine Kopien-Operation verschiebt die Klassen. Zyklische Umbenennung k ↦ k + 1, ψ, e^{(2π/3)G} und τ = ψ∘g auf
   den Buchstaben lassen alle 414 Wörter in ihrer Klasse (366 bei 0°, je 24 bei 60° und 120°; von 0° nach 60°/120°: 0). Nur die Spiegelung
   der Kopien k ↦ −k tauscht 60° und 120°. Am Baum und am gemessenen δ gleich.
2. **(b) nicht erfüllt, mit klarem Bild (blind).** Mit frei verstimmten Phasen α_k trägt jedes Wort genau eine ganzzahlige Form, nie
   mehrdeutig: 366 Wörter die Form 0 und je 8 Wörter eine der sechs Formen ±2(α_a − α_b). Die sechs Formen sind die drei Kanten des
   Kopien-Dreiecks mit zwei Umlaufsinnen. Am symmetrischen Punkt fallen die **drei Kanten gleichen Umlaufsinns auf dieselbe Marke**:
   2(α_0 − α_1), 2(α_1 − α_2), 2(α_2 − α_0) liegen alle bei 120°, die Gegenrichtungen alle bei 60°. Die Marken sind also
   „neutral, Umlaufsinn, Gegensinn“, das heißt die Differenz a − b (mod 3), und nicht drei Kopien. Eine mit den Kopien verträgliche,
   umkehrbare Zuordnung Kopie ↔ Marke gibt es nicht: die Kopien-Drehung verschiebt die Kopien und lässt jede Marke fest.
   Wolfram bestätigt die Zählung (366 + 6 × 8) und exakt den Kernwinkel des Worts 012012: Kern = (cos 2(α_0 − α_2), −sin 2(α_0 − α_2)).
3. **(c) nicht erfüllt (blind).** Die Kanten-Regel (Bein k trägt die Marke der Kante gegenüber k) setzt alle drei Beine auf dieselbe Marke.
   Mit der besten gemeinsamen Phase schließen 366 von 414 Wörtern (3 von 3 Feldern), genau wie ohne Biegung. Die freie Zuordnung
   (0°, 60°, 120°) schließt 414 von 414; sie bleibt eine Wahl.
4. **Weitere Grade (blind):** Grad 8 (links- und rechtsgenormt) hat dieselben sieben Formen (2466 + 6 × 136), keine neue Marke.
   Ungerade Grade 3, 5, 7 haben in (N) kein reines Kernwort.
5. **Alle Klammerungen des Grads 6 (blind): eine vierte Form.** Neben 6534 Wörtern bei 0 und je 144 je Kante treten je 144 Wörter mit
   der Form ±2(α_0 + α_1 + α_2) auf (Ladung ±6, die Sechser-Summe aus H291, in H295 als „6δ ab Grad 6“ genannt). Ihre Marke ist ∓6δ:
   am Baum 90°, am gemessenen δ 76,394° und 103,606° (90° ∓ 6φ). In der 414er-Menge aus H570 (nur links- und rechtsgenormt) fehlen sie.

## Nachtrag k849c (nachträglich, ohne Vorab, kein Befund im Sinn des Tests)
Mit allen Klammerungen (Grad 2, 4, 6) gibt es 7794 reine Kernwörter. Die drei Beine aus k842 (Kernachsen 0°, 60°, 120°) schließen 7506.
Es fehlen die 288 Wörter der Sechser-Form. Am Baum genügt ein viertes Bein bei 90° (7794 von 7794), am gemessenen δ braucht es zwei
weitere (76,394° und 103,606°). **Präzisierung zu k842 und H571:** „414 von 414“ gilt für die links- und rechtsgenormten Wörter; für alle
Klammerungen decken drei Beine den Wort-Kreis der Lage (N) nicht ganz, und die fehlende Marke trägt φ (Ladung 6). Die Urteile bleiben.

## Was das für den Kompensator heißt
- Der 60°-Schritt aus H571 ist kein Kopienschritt, auf den Marken abgelesen. Auf den Marken wirkt die Kopien-ℤ₃ trivial; ein Schritt, der
  die Felder zyklisch weiterreicht und zugleich die Marke um 60° versetzt, kann deshalb aus Kopien-Operationen nicht entstehen. Das ist
  derselbe Befund wie „Kernladung c ≢ 0 (mod 3) steht nicht im Bestand“ (H571), jetzt von der Wortseite her begründet.
- Drei Beine und drei Marken haben beide die Zahl drei, aber aus verschiedenen Gründen: Beine zählen Kopien, Marken zählen Differenzen
  von Kopien. Darum ist die Zuordnung Bein ↔ Marke frei (k842: alle sechs schließen).
- Die Folgefrage „Kernachse folgt 2(α_a − α_b)“ aus H571 ist damit in der naheliegenden Form (Kante gegenüber k) beantwortet: Die Regel
  ist wohldefiniert, gibt aber am symmetrischen Punkt eine einzige Marke und schließt nichts zusätzlich.

## Hergeleitet, gesetzt, nachträglich
- Hergeleitet (exakt bzw. numerisch auf 10⁻⁸, zwei Werkzeuge): Formen der Kernwörter, Zählungen, Wirkung der Kopien-Operationen auf die
  Klassen, Zusammenfallen der Kanten am symmetrischen Punkt.
- Gesetzt bleiben: Bauart „drei Beine, einseitiger Abschluss, Bieger K“ (k842), der Schritt der Kernachse in (N) und die Zuordnung
  Bein ↔ Marke, die gemeinsame Phase 3δ (am gemessenen δ rückwärts bestimmt).
- Nachträglich: k849c (vierte Marke bei allen Klammerungen).
- Grenzen: Grad ≤ 8; alle Klammerungen nur bis Grad 6; Formen-Suche mit |n| ≤ 6; verstimmt wurden nur die Phasen, nicht die Richtungen.

## Seed-Liste
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag berührt. Z2 und OP3 offen. Register v5.13.0 unverändert.

## Mögliche Folgetests (Entscheidung des Autors)
- D2 aus der Messungs-Lesart des HC (r70, H359): der einzige offene Test, der Z2 selbst senken könnte.
- Die Sechser-Wörter (Ladung 6, Marke ∓6δ): Sie sind die einzigen Kernwörter der Lage (N), die φ sehen. Lässt sich aus ihrem Abschluss
  eine Bedingung an δ gewinnen (am Baum fallen beide auf 90°), oder ist das wieder nur „Rest = cos 6δ“ aus H293?
