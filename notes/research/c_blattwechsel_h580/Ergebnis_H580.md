# H580 (k853) · Ist die Zeitumkehr C auf der Wand der Blattwechsel oder die Umkehr des Drehsinns? Ergebnis

11.12.2026. Vorab `Vorab_H580.md` (Commit 9ab512c3, vor der Rechnung, unverändert). Hauptrechnung k853 (Python, numpy für das Raster,
sympy exakt; `k853_test_h580.py` → `k853_out.txt`, 10 PASS, 0 FAIL), Gegenprobe k853b (Wolfram exakt über den Evaluator,
`k853b_gegenprobe.wl` → `k853b_out.txt`, W1 bis W9 stimmen überein). Hypothese, Kriterium, Rechnung und Urteil: Claude Fable 5.2.
Qiskit nicht eingesetzt (keine neue Schaltung; das Pfadmodell aus k788/k826 wird nur zitiert). Freier Arbeitsspeicher vor dem Lauf 15 GB.
Der erste Lauf meldete bei H580a ein FAIL; Ursache war ein Rundungsvergleich der Winkel (360,0 gegen 0,0) im Skript, nicht die Rechnung.
Er liegt als `k853_out_lauf1_fehlerhaft.txt` bei. Teil a und b waren nicht blind, Teil c blind.

**Urteil nach Vorab-Regel: nur umbenannt** (a erfüllt, b und c nicht erfüllt). „C ist der Blattwechsel“ gegen „C kehrt den Drehsinn um“
ist die Wahl des Wörterbuchs in neuen Worten. Seed-Liste: **gleich** (6 Zahlen, 1 Bit, 8 Setzungen); das Bit H540 bleibt.

## Aufbau
Reeller Teil des Rasters aus H577, neu gerechnet: 48 × 48 × 8 = 18 432 Zuordnungen, davon 96 mit Rang 4 und Kern-Rang 2
(Spiegel 48, Dreh 16, singulär 32, wie in H577). Wand u(s, θ) = s·i + cos θ·j + sin θ·k. Spiegeleinheit des Wörterbuchs
j_χ = D(e₈)·D(1)⁻¹, dritte Einheit k_χ = j_{χ+π/2}.

## Teil a · Zwei Arten, beide tauschen 45° und 135° (exakt, nicht blind; erfüllt)
- In allen 48 reellen Spiegel-Wörterbüchern ist die Spiegeleinheit rein (kein i-Anteil, χ ∈ {0°, 90°} mod 180°), und das
  Gegenstück von C kehrt sie um. Es ist Ad(i) (**Art M**) oder Ad(k_χ) (**Art U**), nie Ad(j_χ) (die lässt j_χ fest).
- Ruhestellen (Wolfram: genau vier): Strahl 45° bei θ = χ + s·90°, Strahl 135° bei θ = χ − s·90°. Das ist H567 mit beiden Drehsinnen.
- **Art M:** u(s, θ) ↦ u(s, θ + π). C ist die Monodromie aus H551: der Drehsinn bleibt, die zwei Ruhestellen eines Rings werden
  getauscht, der Strahl wechselt von 45° zu 135°.
- **Art U:** u(s, θ) ↦ u(−s, 2χ + π − θ). An den Ruhestellen ist k_χ die örtliche Spiegelrichtung; C lässt die Stelle fest, kehrt
  den Drehsinn um (im Sinn von H557, Ad(örtliche Spiegeleinheit)) und wechselt den Strahl von 45° zu 135°.
- Allgemeiner (Wolfram W8, W9): jede Konjugation mit x = p·i + q·k_χ kehrt j_χ um; das Bild von i hat den Koeffizienten
  (p² + q²)/(p² − q²). Die Wandfamilie geht nur bei q = 0 (Art M) oder p = 0 (Art U) in sich über. Es gibt also unter den inneren
  Automorphismen genau diese zwei Arten.
- In beiden Arten gilt: Vorzeichen des Kern-Strahls = s × Lage (Viertel- oder Dreiviertelzelle). C kehrt den Strahl und genau eines
  der zwei anderen Vorzeichen um.

## Teil b · Der reelle Spiegel-Typ enthält beide Arten (nicht blind; nicht erfüllt)
| C ↦ | χ mod 180° | Art | Wirkung an den Ruhestellen | Zuordnungen |
|---|---|---|---|---|
| Ad(i) | 0° | M | s fest, θ + 180° | 16 |
| Ad(i) | 90° | M | s fest, θ + 180° | 16 |
| Ad(j) | 90° | U | s kehrt um, θ fest | 8 |
| Ad(k) | 0° | U | s kehrt um, θ fest | 8 |

32 Zuordnungen der Art M, 16 der Art U. Die Klassen K26 und K27 aus H577 sind dieselbe Art (j und k vertauscht).

## Teil c · Keine Bestandsaussage wählt die Art (blind; nicht erfüllt)
- **c1 (Strang):** Die Worte aus L8, R8, C bis Länge 4 geben bis auf Vorzeichen 8 Operatoren. Als einfache Links- oder
  Rechtsmultiplikation erscheinen in beiden Arten nur J_B = L8·C und X = R8·C (Quadrat +1, mit einer Spiegeleinheit, nicht mit der
  Einheit von C). Kein Bestandsoperator ist in Art M die Zustandswirkung d(±π) = ∓i der Monodromie (Quadrat −1), keiner in Art U
  die Multiplikation mit k_χ. Beide Arten haben 16 Treffer derselben Form.
- **c2 (Fluss):** Das Wand-Gegenstück des Flusses e^{tG} existiert in allen 48 Wörterbüchern (Rest ≤ 3,3·10⁻¹⁴), hat die Frequenzen
  ½, ½, 3/2, 3/2 und ist in keiner Art die Kräuselung: es bildet die Wandfamilie nicht auf sich ab, transportiert die Linkswirkung
  von u nicht in eine Linkswirkung und ist kein Ad_d(θ). Das bestätigt H550 (kein Wörterbuch Ring-Geometrie ↔ Algebra-Fluss) auch
  für die Wörterbücher aus H577.
- c1 und c2 zeichnen keine Art aus. Teil d entfällt.

## Was das für das Bit H540 heißt
- Liest man C als Blattwechsel (Art M), berührt die Zeitumkehr den Drehsinn nicht. H540 ist dann kein Bit der Zeitrichtung.
- Liest man C als Art U, kehrt die Zeitumkehr den Drehsinn und das Vorzeichen des Kern-Strahls zugleich um. Dann sind H540 und das
  Vorzeichen in Z2 (45° gegen 135°, H386) über die Lage der Ruhestelle gekoppelt: Strahl = s × Lage. Den Wert von s gibt das nicht,
  weil die Lage (χ + 90° oder χ − 90°) im Bestand nicht festliegt (H567c).
- Der Bestand wählt die Art nicht. Auf der Ebene der Operatoren (H546c) kehren C und J_B die Drehfamilie um; das entscheidet nicht
  über das Wörterbuch der Zustände.

## Hergeleitet / gesetzt / umbenannt / nachträglich
| Aussage | Status |
|---|---|
| C auf der Wand ist Ad(i) oder Ad(k_χ); Wirkung auf (s, θ, Strahl); nur diese zwei Arten erhalten die Wandfamilie | hergeleitet (exakt, zwei Werkzeuge) |
| Strahl-Vorzeichen = s × Lage der Ruhestelle | hergeleitet (exakt; H567 mit beiden s) |
| Art M oder Art U | **gesetzt** (Wahl des Wörterbuchs) |
| „C als Blattwechsel“ | umbenannt: Art M des Wörterbuchs |
| Raster, reelle D, Spiegel-Typ, Wandfamilie | gesetzt wie in H577 |
| nichts | rückwärts bestimmt; nichts nachträglich |

## Grenzen
- Nur der reelle Spiegel-Typ des Rasters aus H577 (48 Zuordnungen); die komplexen Klassen und der Dreh-Typ (kein W′) sind nicht geprüft.
- Antilineare Gegenstücke und Anti-Automorphismen (Transposition, ψ̄) als Bild von C stehen im Raster (κ-Anteile), kommen bei Rang 4 und
  Kern-Rang 2 aber nicht vor; außerhalb des Rasters ist nichts ausgeschlossen.
- c1 nur Worte bis Länge 4 aus L8, R8, C (das ist die ganze erzeugte Gruppe bis auf Vorzeichen, 8 Elemente); G, ψ und Kopien-Operatoren
  sind nicht in der Wortliste. c2 numerisch (ein t, sechs Wandpunkte), nicht in Wolfram nachgerechnet.
- Frames: Rechnung in der Algebra an der Wand zu M, keine Frame-Abbildung, kein Messwert.

## Folgen
- **Seed-Liste:** Zahl gleich, Zeile ergänzt. Bit H540, Z2 und die Spiegel-Lesart bleiben gesetzt. Register v5.13.0 unverändert,
  OP1 bis OP3 offen, Restannahmen der Wandkette unverändert.
- **Möglicher Folgetest (Entscheidung des Autors):** die Lage der Ruhestelle. Gäbe der Bestand die Lage (Viertel- oder
  Dreiviertelzelle hinter der Kern-Achse) her, wären in Art U das Vorzeichen in Z2 und H540 ein einziges Bit.
