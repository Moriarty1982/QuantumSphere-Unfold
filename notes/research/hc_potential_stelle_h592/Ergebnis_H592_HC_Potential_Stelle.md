# Ergebnis H592 (k865): Das HC-Potential gibt Rang 1, aber keinen Deckel

**14.12.2026. Vorab-Notiz `Vorab_H592_HC_Potential_Stelle.md` (Commit a1d00432, vor der Rechnung; Teil a exakt und nicht blind, Teil b blind,
Teil c Wortlaut-Prüfung, Teil d Bericht). Skript `k865_test_h592.py`, Ausgabe `k865_out.txt` (40 PASS, 0 FAIL; die Kriteriumszeilen H592a und H592b
stehen getrennt). Zwei fehlerhafte Läufe sind behalten: `k865_out_lauf1_fehlerhaft.txt` (Fehler im Prüfcode) und `k865_out_lauf2_fehlerhaft.txt`
(ein vorab falsch formulierter Check b19, der Indefinitheit am Ω = 0-Block verlangte). Gegenprobe `k865b_gegenprobe.wl`, Ausgabe `k865b_out.txt`
(Wolfram, lief). Belege zu Teil c: `k865_belege_teil_c.md`.**

**Urteil: widerlegt.** H592a erfüllt (exakt, nicht blind); H592b nicht erfüllt (blind); H592c nicht erfüllt; H592d (Bericht). Für OP1 negativ.

## Befunde
**Teil a (exakt, nicht blind).** Mit a = b = f/√2 + δ ist V₂ = 2ηf²(Re δb − Re δa)² am Lichtpunkt: Rang 1 mit betragsgleichen Gewichten (1, −1), die
Phasenmoden Im δa, Im δb fehlen in V₂ (frei). Hesse-Eigenwert 8ηf² (einmal) und 0 (dreimal), wie H159/k297. Präzisierung der Normierung, kein Widerspruch
zu H159: 8ηf² ist das Massenquadrat für kinetisch ½(∂φ)² je reeller Komponente; bei L = |∂ψ|² (Faktor 1) ist das Massenquadrat der Formmode 4ηf².

**Teil b (blind, nicht erfüllt).** Beide Kreisanteile haben positives kinetisches Vorzeichen: ψ = e^{iωt}(a + b·j) mit Linksmultiplikation dreht beide Anteile
gleichsinnig, |∂ψ|² = |∂a|² + |∂b|² (die Antilinearität von j wirkt nur bei Rechtsmultiplikation). Zulässige Hintergründe: nur ω² = k₀², also (0,0) und die
masselosen Wellen ω = ±k₀; die ruhende Drehung (ω ≠ 0, k₀ = 0) ist keine Lösung (Restkraft √2·f·ω² in Re da und Re db).
- *Statisch (Fall I):* D = [[k² + g, −g], [−g, k² + g]] mit g = 2ηf², symmetrisch, u² = g² > 0; Frequenzquadrate k² und k² + 2g (der k771-Fall aus H562 Teil d, kein
  Deckel). det M = 16(Ω² − k²)³(Ω² − k² − 2g).
- *Masselose Welle (Fälle II und III):* det M = 16 p q [p q − g(p + q)] (zerlegt: d₊ = (δa + δb)/√2 frei, d₋ massiv); die Kubik hat für g > 0 die strikt positive
  Diskriminante 16[2g³ + g²k² + 12g²ω² + 40gk²ω² + 24gω⁴ + 16ω²(k² − ω²)²], also drei verschiedene reelle Wurzeln, keine komplexen Frequenzen. Im Raster (8000
  Punkte) kein Punkt mit komplexem Ω; kleinster Abstand zweier Wurzeln 2,2·10⁻⁵ (nur Skalierung).
- *Jordan-Blöcke:* nur an zwei Sonderstellen, beide treffen das Kriterium nicht. (i) k = 0: ein 2×2-Block bei Ω = 0, vollständig im V₂-gekoppelten Sektor d₋;
  die Energieform E − ωQ auf dem Jordan-Raum ist nur positiv semidefinit ([[0,0],[0,2 + 4ω²/g]]), also kein Paar entgegengesetzten Vorzeichens (bei Ω = 0 ist
  die Krein-Signatur nicht definiert). (ii) k = ±ω: ein Block entgegengesetzten Krein-Vorzeichens (Energieform [[0, 4ω³],[4ω³, −4ω²]]), der aber ganz im V₂-freien
  Sektor d₊ liegt und auch bei g = 0 besteht (Drift des freien Feldes: bei g = 0 sogar Blöcke [2,2,1,1]).
- *Moden negativer Energie:* im mitdrehenden Rahmen (E − ωQ) gibt es sie (Raster: 4864 von 8000 Punkten mit mindestens einer Mode negativer E_rot; im Laborrahmen
  H₂ ≥ 0 für jede Mode), sie laufen aber nie in einen von V₂ gekoppelten Jordan-Block.
- *Kontrolle:* derselbe Rechenweg (L → M(Ω) → Zustandsraum → Jordan → Krein) reproduziert H562: T-Mode negativ gibt für symbolische k, m zwei 2×2-Jordan-Blöcke
  (Ω = ±k), u² = 0, Krein-Paar (+2, −2); beide positiv gibt u² = m⁴ und keinen Block.

**Teil c (Wortlaut des Bestands, nicht erfüllt).** Keine Stelle des Bestands ordnet die Fluktuationen der Vorstufe a und des Anhangs b den Moden q_M, q_T zu
oder gibt dem Anhang ein negatives Energie-Vorzeichen. M und T erscheinen in k297/H159 als Zustände μ und 1/μ (nicht als die zwei Anteile), in Konvention F
als Bild von M unter z ↦ iz; k293 führt die Energie des Anhangs positiv. Das negative Vorzeichen der T-Mode stammt aus H77 Lesart B (Kinetik s_T = −1) und ist in
H559/H560 ausdrücklich als gesetzt geführt. Fundstellen: `k865_belege_teil_c.md` (19 ausgewertete Zeilen).

**Teil d (Bericht).** Am M-Zustand (μ = β_sym² = 0,301846558) ist der Gradient ≠ 0 (V = 0,6939·ηf⁴), die Hesse hat Rang 4 und ist indefinit
(Eigenwerte in Einheiten ηf²: 11,022; 3,332; −3,022; −3,332). Der M-Zustand ist mit μ₀ = 1 keine Lösung; Fluktuationen und Jordan-Struktur sind dort nicht
definiert (bestätigt das Offene aus H159).

## Lesart
- **Hergeleitet (exakt):** Teil a, die Spektren der drei Fälle (Determinanten, Diskriminante), die Jordan-Struktur (Wolfram stimmt in Determinanten und
  Jordan-Zahlen überein).
- **Gesetzt:** quadratische Strafe als Form des HC-Potentials (k297), μ₀ = 1 aus S1, Lagrangedichte ohne Eichfelder.
- **Verschoben, nicht gesenkt:** Das HC-Potential liefert den Rang 1 mit gleichen Gewichten (aus S1 und der gesetzten Potentialform), aber nicht den Deckel. Für
  u² = 0 fehlt das entgegengesetzte Energie-Vorzeichen der zwei gekoppelten Moden, und das steht im Bestand nur als gesetzte Lesart der T-Mode (H77 Lesart B).
  „Rang 1“ aus H562 wandert von „gesetzt“ zu „aus dem HC-Potential, falls das Wörterbuch (a, b) ↔ (q_M, q_T) samt Vorzeichen gesetzt wird“.
- **Nichts rückwärts bestimmt.** Die Erwartung der Vorab-Notiz (a erfüllt, b nicht, c nicht) ist eingetroffen.
- **Möglicher Folgetest (nur als Möglichkeit):** ob die Moden negativer Energie im mitdrehenden Rahmen (E − ωQ) die T-Mode der Stelle sind, d. h. ob H77
  Lesart B das mitdrehende Bild ist.

## Bilanz
- **Seed-Liste:** Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); kein Eintrag berührt. Die quadratische Form des HC-Potentials ist selbst gesetzt (k297) und steht
  nicht in der Seed-Liste. Register v5.13.0 unverändert.
- **Restannahmen der Wandkette** unverändert (u² = 0 bleibt gesetzt). **H543** offen. OP1 bis OP5 offen. Artikel nicht nachgezogen.
- Nächste freie Nummern voraussichtlich H593, k866 (vor Vergabe gegen main und offene Zweige prüfen).

## Kontrollen und Grenzen
Krein-Vorzeichen an den Kubikwurzeln nur numerisch (Raster), exakt nur an den rationalen Wurzeln. Keine numerische Zeitentwicklung der HC-Blöcke (Jordan-Form
exakt; für die H562-Kontrolle explizite Lösung q(t) = e^{ikt}(v₀ + t·v₁)). Wolfram deckt Determinanten und Jordan-Zahlen, nicht die Krein-Vorzeichen; einige
Eigenwertzeilen der Wolfram-Ausgabe sind nicht sicher lesbar (dort vermerkt). Nur zweite Ordnung. Teil c: H296/H297, k292, k293 und H159 nicht vollständig im
Wortlaut gelesen (siehe Belegdatei, Abschnitt „Nicht gefunden“); eine vollständige Lektüre könnte weitere Treffer liefern.

## Werkzeuge
Hauptrechnung Python/sympy exakt (numpy für das Raster), Gegenprobe Wolfram Language. Qiskit nicht geeignet (klassische Feldfluktuationen), kein HDL/MMA-Vergleich.
Modelle: Hypothese, Vorab-Notiz, Urteil Claude Fable 5.2; Rechnung k865, Gegenprobe, Notizen, Rundentext, Einbau Claude Sonnet (Subagent); Denktiefe nicht dokumentiert.
