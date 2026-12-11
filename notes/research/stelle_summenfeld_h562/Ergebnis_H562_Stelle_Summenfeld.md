# Ergebnis H562 (k831): Ein Potential am Summenfeld macht den Deckel der Stelle zur Identität, η bleibt offen

**11.12.2026. Vorab-Notiz `Vorab_H562_Stelle_Summenfeld.md` (Commits 4ef6c4e1 und 21486386, beide vor der Rechnung; Teil a exakt und nicht blind,
Teil b Wortlaut-Prüfung, Teil c blind bis auf sechs genannte Handwerte). Skript `k831_test_h562.py`, Ausgabe `k831_out.txt` (30 PASS, 0 FAIL; die
Kriteriumszeile H562c steht getrennt). Der erste Lauf (4 FAIL aus Vergleichsfehlern im Prüfcode) ist als `k831_out_lauf1_fehlerhaft.txt` behalten.
Gegenprobe `k831b_gegenprobe.wl`, Ausgabe `k831b_out.txt` (Wolfram, Teil a und sechs Fälle aus c, stimmt überein). Belege zu Teil b: `k831_belege_teil_b.md`.**

**Urteil: trägt teilweise** (H562a erfüllt; H562b teilweise: gleiche Gewichte stehen im Bestand, Rang 1 nicht; H562c nicht erfüllt). Für η negativ.

## Befunde
**Teil a (exakt, zwei Werkzeuge).** Haben M- und T-Bild gleiches k und gleiche Masse m und wirkt der Massenterm als **ein** Potential
½m²(a q_M + b q_T)², dann ist D = k² + m²[(a² − b²)/2 + ((a² + b²)/2)·j + ab·i] und u² = m⁴(a² − b²)²/4 ≥ 0. Die Resonanz-Instabilität
aus H74 (u² < 0) kommt nicht vor; die Frequenzquadrate sind k² und k² + m²(a² − b²). Bei |a| = |b| liegt die Stelle für jedes k und m genau auf dem Deckel:
ε = ±m² = Δ/2, Rang 1, Jordan-Block (D − k² nilpotent, ≠ 0), ω_w = k. Die Masse fällt aus der Frequenz, das Paar läuft wie eine masselose Mode; das
passt zu „u² = 0 ist der Lichtkegel“ (H318, H558). Das Wachstum am Deckel ist linear (t·e^{ikt}). Getrennte Potentiale (H77 wörtlich) geben ε = 0.
In Φ = q_M + i q_T spürt nur die 45°-Quadratur Re(e^{−iπ/4}Φ) die Masse. Zur Übersetzung: ω_M²/ω_T² = (k² + m²)/(k² − m²) = cosh² 2η, also
x = k²/m² = (1 + β⁴)/(2β²) und ε/ω_T² = 1/(x − 1) = ½ sinh² 2η. Am Kettenpunkt β₄ = 0,549417509 ist x = 1,807329, k/m = 1,344369, ε/ω_T² = 1,238652 (wie H560).

**Teil b (Wortlaut des Bestands).** (i) Gleiche Gewichte stehen im Bestand, unabhängig von der Stelle: H77 Lesart B führt dasselbe m in
ω² = k² ± m², dazu S1 (Frame-Gleichberechtigung). (ii) Rang 1, „ein gemeinsames Feld“, steht nirgends: H77 führt zwei getrennte Bilder (ε = 0), H74 führt ε als
freie Größe. Die 45°-Stellen des Bestands (H380 Kern, k778 B±, H297 Port) betreffen andere Objekte, kein Potential. Also teilweise.

**Teil c (blind).** Die Gleichungen k·L = 2πn + s·τ₀ mit den fünf Längen, U1 und U2, beiden Vorzeichen und n = 0…12 (260 Gleichungen) haben 189 Lösungen im
Bereich der Rechnung. Im Fenster (0,54907; 0,54978) liegt keine. Zufallserwartung 0,14 (global) bzw. 0,16 (lokal). Die nächsten Lösungen sind Ring U1 s=+ n=7
mit β = 0,547516 und Meridian U1 s=+ n=4 mit β = 0,547102, beide außerhalb und kein Befund. Alle sechs Handwerte der Vorab-Notiz sind reproduziert.

**Bericht (Teil d).** Im k771-Fall (beide kinetischen Vorzeichen positiv, gleiches Potential) ist D symmetrisch, u² > 0, kein Deckel; ω₂²/ω₁² = 1 + 2/x = 2,1066 bei β₄.
Am Deckel ist K_St = 4ε/Δ = 2.

## Lesart
- **Hergeleitet (exakt):** die Sätze aus Teil a.
- **Verschoben, nicht gesenkt:** Vorher „Deckel (braucht Dämpfung) + freies ε“; jetzt „ein Potential am Summenfeld (gesetzt) ⇒ Deckel als Identität, ohne Dämpfung“
  + freies k/m. Die Zahl der fehlenden Zahlen bleibt eins: ε wandert zu k/m, und die Kette liefert k/m nicht (c).
- **Neu gesetzt:** gemeinsames k und gemeinsame Masse m für beide Bilder (in der Stelle bisher Auslesefrequenzen), Rang 1 des Potentials.
- **Für die Wand der Kette:** nichts Neues (u² = 0 bleibt dort Restannahme); gewonnen ist ein zweiter Satz für u² = 0, der ohne Relaxation auskommt.
- **Nachträglich (kein Befund, nicht gerechnet):** Das einzige Potential des Bestands, das aus der Frame-Gleichberechtigung folgt, ist das HC-Potential
  η(B − μ₀²A)² mit μ₀ = 1 (`wiki/Forschungsstand.md`, Beleg 14). Es hat dieselbe Form: Quadrat einer Kombination mit gleichen Gewichten. Es gilt für die HC-Kreisanteile A, B,
  nicht für q_M, q_T. Ob ein Wörterbuch (A, B) ↔ (M-Bild, T-Bild) den Rang 1 aus dem Bestand liefert, ist ein möglicher Folgetest.

## Bilanz
- **Seed-Liste:** Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); `Seed_Liste.md` nicht geändert. Register v5.13.0 unverändert.
- **Restannahmen der Wandkette** unverändert. **H543** offen: (C) und (T_U) nur nebeneinandergestellt, nicht getroffen. OP1 bis OP5 offen.
- **Offene Kandidaten:** das HC-Potential als Träger von Rang 1; ein Grund für k/m; V8 und V10 (Experiment).
- Nächste freie Nummern: H563, k832, Runde v5-r82 (H561 und H562 in keiner Runde), Punkt 132.

## Kontrollen und Grenzen
Frame und Versatz wie in der Vorab-Notiz (Tachyon-Abbildung z ↦ iz, nicht Zeitumkehr; ω_M/ω_T = cosh 2η gesetzt). Teil b ist eine Wortlaut-Prüfung an den vorab genannten
Stellen; der Ordner `op_stelle_aufbau_2026_12_09/` wurde für k776/k778 nicht einzeln durchsucht (die Aussage stammt aus der README von v5_r48). Die Lösungszahl in c
hängt am Bereich β ∈ (0,05; 0,99). Wolfram deckt Teil a und sechs Fälle aus c ab; die übrigen Lösungen von c sind nur in Python gerechnet.
