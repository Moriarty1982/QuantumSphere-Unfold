# Vorab H596 (k869): Gibt der Frame-Tausch J_B der T-Mode ein negatives Energie-Vorzeichen?

Stand 14.12.2026, vor der Rechnung festgeschrieben. Auftrag des Autors (Karte „Grund für T-Vorzeichen“, über den Koordinator),
Lücke aus H592/H594 zu OP1. Modell: Claude Opus 5.5 (Claude-Code-Cloud-Thread).

## Gegenstand

Die Stelle aus H559/H562 braucht eine T-Mode mit Energie entgegengesetzt zur M-Mode (Deckel u² = 0 nur dann). Im Bestand steht das
Vorzeichen als H77 Lesart B (X ↦ −X, Potential bleibt), begründet durch Verträglichkeit mit r07.2, r20.2, H71, r81 (Kinetik s_T = −1)
und F3 (Phase (−1)^k einer Umrechnung vom Gewicht k, aus γ ↦ −γ unter J_B, x ↦ 1/x, r22). H592 und H594 haben zwei Wege ohne
Erfolg geprüft (HC-Potential, mitdrehender Rahmen). H596 prüft den naheliegenden Bestandsgrund selbst: **den Frame-Tausch J_B**.

## Hypothese H596

Das negative Energie-Vorzeichen der T-Mode folgt aus J_B (Frame-Tausch, S1) über die Feld-Lesart der Frames (H296/H297:
Feldtensor = Erzeuger der Wandalgebra, T ist das magnetisch dominierte Bild von M), ohne weitere Wahl.

## Erwartung vor der Rechnung (von Hand, nicht blind)

J_B wirkt auf das Dublett (E, B) als Dualitätsdrehung um 90°. Sie kehrt die Invariante s = E² − B² (= 4u² der Wandalgebra) und damit
die Lagrangedichte ½(E² − B²) um (das ist r81, L_T = −L_M), lässt aber die Energiedichte ½(E² + B²) fest. Das Vorzeichen der
**Wirkung** folgt also aus J_B, das der **Energie** eines Feldzustands nicht. Negative Energie entsteht erst, wenn T als **eigener
Freiheitsgrad** mit der Wirkung L_T geführt wird (H78 „Variante 1“), nicht als zweite Lesart desselben Feldes (H78/H79 „Variante 2“,
dort keine T-Quanten). Ich erwarte: a erfüllt, b nicht, c erfüllt (Lesart B als Wirkung), d nicht (Stelle braucht Variante 1).

## Teile und Kriterien

- **a (Wirkung, exakt):** Unter der Dualitätsdrehung D(θ): (E, B) ↦ (cos θ E + sin θ B, −sin θ E + cos θ B) gilt bei θ = π/2:
  s ↦ −s, E·B ↦ −E·B, u_E = ½(E² + B²) ↦ u_E; in Spinorform f = ½(E + iB)·σ ist J_B: f ↦ −i f (bis auf Konvention), f² ↦ −f².
  Erfüllt, wenn alle Identitäten exakt gelten (sympy und Wolfram).
- **b (Energie eines Zustands):** Für eine Lösung der freien Maxwell-Gleichungen (stehende Welle im Kasten, eine Mode) ist das
  J_B-Bild wieder eine Lösung; ihre Energie (Integral von u_E) ist gleich der des Originals. Dagegen ist die kanonische Energie eines
  Freiheitsgrads mit Wirkung L_T = −L_M gleich −H_M. **Kriterium:** b ist erfüllt (Grund gefunden), wenn eine Bestandsaussage
  festlegt, dass T als eigener Freiheitsgrad mit Wirkung L_T zu führen ist, statt als Zustand desselben Feldes. Geprüft per
  Suche in H69–H83, H296/H297, r22 (F1–F4), H559, H560, H562 (Belege als Tabelle).
- **c (massiv, Lesart B):** Für ein massives Vektorfeld (Proca) ist D(π/2) keine Symmetrie (exakt zu zeigen). Das Bild „J_B nur auf
  die Feldstärke, nicht auf das Potential A“ gibt L_B = +¼F² − ½m²A² (Kinetik gedreht, Masse bleibt): Dispersion ω² = k² − m²
  (tachyonisch, K1 aus H77) und kanonische Energie einer laufenden Mode (k > m) negativ. Erfüllt, wenn beides exakt herauskommt.
  Das zeigt Lesart B als „J_B wirkt auf Ableitungs-Invarianten“, Energie-Vorzeichen wieder nur als Wirkung eines eigenen Freiheitsgrads.
- **d (Stelle in Variante 2):** In der reduzierten Theorie aus H78/H79 (a L_M + b L_T mit L_T Bild desselben Feldes
  = (a − b)·½X − (a + b)·V) gibt es je Impuls nur einen Oszillator; es gibt keine Mode mit entgegengesetzter Krein-Signatur,
  also kein M–T-Paar, keinen Jordan-Block und keinen Deckel. **Kriterium:** d ist erfüllt (Stelle trägt in Variante 2), wenn dort
  ein Paar entgegengesetzter Signatur vorkommt. Erwartet: nicht erfüllt.

## Urteil (Regel vorab)

- b erfüllt: **trägt** (das T-Vorzeichen folgt aus J_B plus Bestandsaussage, H77 Lesart B wird hergeleitet).
- a und c erfüllt, b und d nicht: **nur umbenannt** — das Vorzeichen der T-Mode heißt dann genauer „T als eigener Freiheitsgrad
  mit der J_B-gedrehten Wirkung (Variante 1)“; J_B liefert das Vorzeichen der Wirkung, nicht der Energie.
- a nicht erfüllt: **widerlegt** (Berichtigung zur Feld-Lesart H296).

## Seed-Liste

Das T-Vorzeichen ist keine Zeile der Seed-Liste (gesetzte Lesart hinter u² = 0). Kein Eintrag kann direkt fallen; nur bei „trägt“ würde
eine Voraussetzung von u² = 0 (Restannahme der Wandkette) hergeleitet. Erwartung: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Vorwissen geprüft

- `predictions/Ergebnis_H77_Lesart_Tachyonbild.md` (Lesarten A, B, B′; Wahl B durch Verträglichkeit), Vorab H77 (F3 nach Dimension
  macht jeden Term phasenfrei, eine Lesart muss wählen).
- `predictions/Ergebnis_H78_T_als_zweite_Lesart.md` (Variante 2: keine T-Quanten, a L_M + b L_T = (a − b)½X − (a + b)V),
  `Ergebnis_H79_vollstaendiger_komplexer_Boost.md` (holomorph: Bild −L_M, hermitesch +L_M; „holomorph“ als Entscheidung).
- `predictions/Ergebnis_H69_MT_Paar_flach.md` (s_T = −1 als Eingabe aus F3, Feldinhalt negativer Norm, Zulässigkeit offen).
- r22 (Konvention F, F1–F4) in `v490-post-release-layers.tex`; r81 (k174).
- H296 (Feldtensor = Erzeuger der Wandalgebra, u² = ¼(E² − B²), T magnetisch dominiert), H297 (Achse Konvention).
- H559, H560, H562 (Stelle, T negativ gesetzt), H592, H594 (zwei Wege widerlegt), H412-Katalog k640 (negative Energie im Bestand).
- Kein Bestandstest stellt Variante 2 und die Stelle nebeneinander.

## Frame und Werkzeuge

Rechen-Frame: Feld-Lesart der Frames (R reines E-Feld, M, T magnetisch dominiert, H296), Abbildung M → T = J_B als Dualitätsdrehung;
invariant: Energiedichte und Gleichungen des freien Felds; übersetzt: Wirkungsinvariante s (Vorzeichen). Keine Wick-Rotation, keine
Zeitumkehr (z ↦ z̄). Python/sympy (`k869_test_h596.py`, Ausgabe `k869_out.txt`), Gegenprobe Wolfram (`k869b_gegenprobe.wl`,
`k869b_out.txt`). Qiskit nicht geeignet.
