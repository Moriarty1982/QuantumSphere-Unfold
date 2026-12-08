# Erkundung: Frames im flachen Vier-Sektoren-Bild (Stand 06.12.2026)

Keine Hypothese, keine H-Nummer. Aufbau schrittweise mit Marc; nichts gerechnet oder festgeschrieben.

1. Ebene mit Achsen Port 1 (E) und Port 2 (B), Lesart r69.4/H296: R (t = 0), M (t = β_sym), P (t = 1), T (t = 1/β_sym), t = |B|/|E|.
2. Licht als Linie unter 45° durch den Nullpunkt; vertikale Achse als Spiegelachse; zweite Lichtlinie als Spiegelbild ⇒ 8 Oktanten zu je 45°.
   Achsen = rein E bzw. rein B, Lichtlinien |E| = |B|; welches Paar „rein“ und welches „Licht“ ist, ist Wahl des Dualitätsrahmens (H297).
3. 8 Halbachsen × 2 querverschränkte Sonden = 16 Sonden, je 16,22° neben ihrer Halbachse (gewählt so, dass das Paar an L1+ genau M und T ist).
4. Sonden haben Masse (nie auf der Lichtlinie), γ je Lage: v = t ⇒ 1,045 / 1,197; Lesart r70 v = sin 2a ⇒ 1,185 / γ_L = 1,865.
5. Sonden wandern entlang ihrer Bahnen zum Kern; gegenüberliegende (gleiche Bahn) treffen sich ⇒ 8 Bahnen bei k·45° ± 16,22°.
6. Zerlegung in zwei Vierer: Symmetrie liefert Achsen-Vierer A und Licht-Vierer L mit Klein-Gruppe ⇒ 1 + 3 (Zeit = Summe, Raum = Vorzeichenmuster).
   E/B-Vierer sind keine Symmetrie-Aufteilung (nur 2 + 2). 6 Kantenarten der 28 Paare: `k_kanten_out.txt`.
7. Verschränkung (Marc):
   - hart, immer: die zwei Sonden auf derselben Bahn (Bahnpartner, 8 Paare);
   - zusätzlich: alle 16 untereinander je nach ihrer Lage auf den Bahnen;
   - Lesart (a): Entropie der Lagen, d. h. Sonden liegen zufällig auf ihren Bahnen (kein Gleichschritt);
   - Struktur: 16×16-Kopplungsmatrix K mit 16×16-Aktivierungsmatrix A (hängt an den Lagen). Noch NICHT belegt (`matrizen_16x16.png`).

Offen: wie A von den Lagen abhängt (Frage 2: stärker je näher? Frage 3: welcher Abstand), wie K und A zusammenwirken, Belegung von K.
Danach: OP5-Sonden-Experiment (Vorlage `analysis/OP5_Triadic_Sonde_Field_Equation.md`), dann H-Nummer gegen main und offene Zweige prüfen.
8. Vereinfachung (Marc 17:24): In mindestens einem Frame existiert sicher eine Zwei-Sonden-Verschränkung mit positiv laufender Zeit.
   Abgleich mit OP5 (03.12., `analysis/OP5_Triadic_Sonde_Field_Equation.md`): Dort erzwingen genau zwei *klassische* Dirac-Sonden
   unter FLRW-Symmetrie (X^i = 0) und rein vektorieller Torsion X⁰ = 0, also keine laufende Zeit (X⁰ = t nötig).
   Kollision nur, wenn das Paar als zwei klassische Spinoren gelesen wird. Ausweg-Kandidaten: (i) echte Verschränkung
   (kein Produkt zweier klassischer Spinoren, Bilineare anders), (ii) Beitrag der übrigen 14 Sonden über die Aktivierung A,
   (iii) das Paar ist nicht isotrop (FLRW-Annahme fällt in diesem Frame). Noch nicht geprüft.
9. Folgerung (Marc 17:27, geometrisch, kein Test): Jeder der 8 Oktanten enthält genau zwei Sonden-Startpunkte,
   bei 45°(k−1) + 16,2° (Nachbar der unteren Grenze) und 45°k − 16,2° (Nachbar der oberen Grenze).
   Oktant 1: 16,2° (an E+) und 28,8° (an L1+, = Lage von M); Oktant 2: 61,2° (an L1+, = Lage von T) und 73,8° (an B+); usw.
   Da wir kein Licht sind, liegen wir in einem Oktanten ⇒ dort ein Zwei-Sonden-Paar mit positiv laufender Zeit (Setzung über „wir“).
   Die OP5-Ausschlussrechnung (zwei klassische Sonden) betrifft dieses Paar nur, wenn es klassisch und isotrop gelesen wird.
10. 120 freie Wege der 16 Startpunkte (`k_16wege_out.txt`): nach gekreuzten Grenzen 8 / 32 / 32 / 32 / 16; 0 Grenzen = Oktant-Paare (Punkt 9), 180° = Bahnpartner durch den Kern.
11. OP5-Routenproblem aufs Zentrum gelegt (Lesart, nicht geprüft). Quelle: `sources/research/parts/v470/32_atlas_and_op_promotion.tex`
    (Doppel-ε-Halo, Tunnelpunkte T1–T4, Gate blocked / HC-MM absorbed / atlas routed / residual projected), Stand r27.1/r59:
    lokal geschlossen, offen an Active-Core-Integration und Vollständigkeit. Zuordnung:
    Kollapskern K ↔ Kern (Nullpunkt); ρ_r ↔ Abstand r auf der Bahn; ρ_h (Nähe zum HC-Kegel) ↔ Winkelabstand zur Lichtlinie;
    Halo ↔ kleine Scheibe um den Kern mit Keilen an den Lichtlinien; „Routenexplosion“ ↔ 120 Wege; Durchgang durch K (180°) ↔ durch Halo-Invarianz
    nur über Tunnelpunkt, sonst Umkehrpunkt (Periapsis).
12. Marc 17:40: Durch den Kern läuft nichts. Will eine Sonde „durch“, lenkt der Kern sie ab; den Schwung holt sie per dynamischer Kopplung
    von einer oder mehreren der anderen 15 Sonden, die als erste Schale gleich weit vom Kern liegen; die Schale lenkt hart ab (Swing-by).
    OP5-Bezug angepasst: Halo-Rand ↔ erste Schale; Halo-Invarianz (Umkehrpunkt/Periapsis statt Durchgang durch K) ↔ „nichts läuft durch“;
    Tunnelpunkt ↔ Kopplungsereignis an der Schale (Gate „umgeleitet“ bzw. „HC/MM absorbiert“); „Rest“ ↔ keine passende Schalen-Sonde.
13. Marc 17:45: In 16 Dimensionen findet sich immer eine Kopplung: Drehung über eine Bahn aus ≥ 3 Sonden (je 15 Kopplungen), Austrittsbahnen = Eintrittsbahnen;
    Sonden dürfen sich nicht treffen ⇒ mindestens 16×15 = 240 Nullteiler.
    Abgleich Sedenionen (`k_nullteiler_out.txt`, nachgerechnet): 84 Nullteiler-Diagonalen e_i ± e_j, 42 Assessoren, 336 geordnete Paare x·y = 0 (wie H287),
    beteiligt nur 14 Einheiten; e_0 und e_8 (= Kern span{1, e_8} des Bestands) tragen keine. 336 ≥ 240 passt zu „mindestens“.
    Offen: 16 Sonden vs. 14 nullteilertragende Einheiten; Nullteiler im Bestand sind Scherungen (H287, nilpotent), Drehung mit ruhendem Unterraum (H277 Teil C).
14. Setzung (Marc 17:47, präzisiert 17:48): Zeit verläuft immer und überall positiv, gesehen aus einem passenden Bezugsrahmen.
    Zeitumkehr ist erlaubt, solange eine normale Achsendrehung (Wechsel des Bezugsrahmens) sie wieder positiv macht.
    Lesart: Zeitumkehr zusammen mit einer Spiegelung einer zweiten Achse = Drehung um 180° in dieser Ebene (Determinante +1);
    zulässig sind also orientierungserhaltende Umlenkungen, ausgeschlossen nur eine einzelne, nicht ausgleichbare Spiegelung.
    Vgl. H503 (Viertelphase statt Zeitumkehr). Verschärft Punkt 9 (dort „in mindestens einem Frame“).
15. Marc 17:50: Übergeordnete Zeit immer positiv ⇒ für die lokale Zeitrichtung reicht eine Matrix mit Einträgen −1, 0, +1.
    Einordnung: Aktivierungsmatrix A ∈ {−1, 0, +1}^{16×16}: +1 gleiche lokale Zeitrichtung, −1 umgekehrt, 0 keine Kopplung (bzw. lichtartig).
    Folgerung (Satz über vorzeichenbehaftete Graphen, Harary): Eine Wahl lokaler Richtungen τ_i = ±1 mit A_ij = τ_i τ_j auf allen Kopplungen,
    also eine übergeordnet positive Zeit nach Rahmenwechsel (Punkt 14), gibt es genau dann, wenn jede geschlossene Schleife eine gerade Zahl von −1 trägt.
    Möglicher Füllkandidat (ungeprüft): Vorzeichentafel der Sedenion-Multiplikation e_i e_j = ±e_k.
16. Marc 17:54: zwei Vierteldrehungen hintereinander, Map aller zweielementigen Transformationen L(e_i)·L(e_j) („Potenzmatrix“). Gerechnet (`k_viertel_out.txt`):
    Oktonionen: L(e_i)² = −1 (7×); für i ≠ j (42 Paare) ist L(e_i)L(e_j) nie eine einzelne Vierteldrehung L(e_k) (Nichtassoziativität), aber wieder eine Vierteldrehung im Sinn Quadrat = −1.
    Sedenionen: 15× −1; 126 Paare Quadrat −1; genau 84 Paare (die 42 Assessoren, i ∈ 1..7, j ∈ 9..15, j ≠ i+8, beide Reihenfolgen) haben Quadrat mit Eigenwerten +1 und −1 je zur Hälfte (Spur 0).
    Bezug zu Punkt 15: −1 = Halbdrehung (Zeitumkehr, durch Rahmenwechsel aufhebbar), +1 = Eigenraum der Assessor-Doppeldrehung, 0 = Nullteiler-Produkte. Erst in 16 Dim. treten alle drei Werte auf.
17. Marc 17:57: aus den großen Matrizen eine Zeile und Spalte für die Zeit herauskürzen, um die Dimension frei zu haben. Geprüft (`k_zeit_kuerzen_out.txt`):
    - Doppeldrehungen M = L(e_i)L(e_j), i ≠ j: M e_0 = e_i e_j = ±e_k mit k ≠ 0, die Zeitachse e_0 wird also immer in eine Raumrichtung gedreht;
      eine Zeile/Spalte für e_0 lässt sich bei keiner Doppeldrehung sauber abspalten.
    - 𝕆 (42 Paare) und 126 Paare in 𝕊: keine reelle Achse überhaupt (M² = −1), nichts abspaltbar.
    - Genau die 84 Assessor-Paare in 𝕊 zerfallen: 8 Richtungen mit M = ±1 (4× +1, 4× −1), ohne jeden Zeitanteil, und 8 Richtungen,
      in denen M als Vierteldrehung wirkt und die die Zeit enthalten (Beispiel (1,10): e_0 → −e_11, e_11 → e_0).
      Die „freie Dimension zum Rechnen“ ist damit der 8-dimensionale zeitfreie Teil an den Nullteiler-Paaren.
    - Für die symmetrischen Matrizen K, A geht das Kürzen als Schur-Komplement K' = K_rr − k kᵀ / K_00 (15×15, Wirkung der Zeit bleibt erhalten),
      sofern K_00 ≠ 0; bei ternärem A entstehen dabei Einträge bis ±2. Die gemeinsame Zeitrichtung selbst kürzt sich als Vorzeichenwahl D A D = |A|
      (D = diag(τ)), wenn die Schleifenbedingung aus Punkt 15 gilt.
18. Marc 17:59: die 15×15 auf 8×8 abbilden und mit einer 2×2 verbinden. Geprüft (`k_8x8_2x2_out.txt`):
    - 15 zerfällt nicht als Produkt; mit der Zeit zurück gilt 16 = 8 ⊗ 2 über die Cayley-Dickson-Paare (e_k, e_{k+8}), k = 0..7.
      Der 2×2-Faktor ist die Verdopplung; sein Paar k = 0 ist der Kern span{1, e_8} mit der Zeit e_0.
    - Einzige Vierteldrehung, die rein X ⊗ Y ist: L(e_8) = X ⊗ J mit J = [[0, −1], [1, 0]] (Vierteldrehung im 2×2). Alle anderen L(e_i): genau 2 Summanden.
    - Doppeldrehungen: rein X ⊗ Y genau die 14 Paare L(e_i)L(e_{i+8}) (beide Reihenfolgen); alle übrigen 196, darunter die 84 Assessor-Paare, genau 2 Summanden,
      nie mehr. Jede Doppeldrehung ist also 8×8 ⊗ 2×2 mit höchstens zwei Termen X₁⊗Y₁ + X₂⊗Y₂.
20. Marc 18:40: den OP5-Test, der funktioniert hatte, mit dem Aufbau noch einmal laufen lassen. Gemeint (gewählt): der Drei-Moden-Lauf der Sonden-Koframe
    (`analysis/OP5_Triadic_Sonde_Field_Equation.md`, 03.12.2026): i u̇ = [M + (ρ_vac/t + 1/(κ t³)) C] u, a³ = tr(u†Cu)/t; dort Ausschluss mit zwei Sonden,
    lokales Beispiel mit H(½) = 2/3, ä/a = 4/9. Erkundung, nicht blind. Gerechnet (`k_op5_lauf_out.txt`, κ = 1, ρ_vac = 0):
    - Wörterbuch: das dortige M = σ_y = i·J ist eine Vierteldrehung (Punkt 18), der Selektor C = diag(1, −1, 0)/4 ist eine ternäre Zeitmatrix (Punkt 15).
    - Original reproduziert (1/12, 1/3, 1; 2/3, 4/9). Integration: J > 0 bis t ≈ 1,95, H > 0 nur bis t ≈ 0,89 (begrenzte Expansion, wie im OP5-Text).
    - 7D mit dem Kreuzprodukt (Punkt 19): M = i(e₇ ×) hat Eigenwerte ±1 (je 3) und eine Nullmode e₇; jede Fano-Gerade durch e₇ trägt genau eine Kopie
      des OP5-Laufs (gleiche Zahlen). Mit allen 7 Moden: Zufallssuche über alle 3⁷ ternären Zeitmatrizen, ~1 % der Anfangsdaten erfüllen J, H, ä/a > 0,
      623 von 2187 Zeitmatrizen haben Treffer; τ = 0 nie; M = i(n ×) für beliebige Richtung n gleich (G₂-Bild).
    - 16D (Sedenionen, τ = (+, −) je Cayley-Dickson-Paar, Kernpaar 0): M = i·L(e₈) (Bahnpartner), i·L(e₁) und i·L(Nullteiler (e₁+e₁₀)/√2, 4 Nullmoden)
      geben je lokale Beispiele mit H > 0, ä > 0; Gram u†u bleibt erhalten (10⁻¹⁰); Expansion endet jeweils bei t ≈ 0,7–1,2.
    - Kontrolle: zwei Moden ohne Nullmode ⇒ u unitär, J = tr C = 0, also X⁰ = 0 (Zwei-Sonden-Ausschluss bestätigt).
    - Einordnung: der Lauf trägt im Aufbau unverändert, ist aber eine Einbettung, keine Herleitung. M, C, κ, ρ_vac und Anfangsdaten bleiben gesetzt; keine Zahl,
      keine Einbettung in P_{C_7}; Register und Seed-Liste unverändert, OP5 offen.
21. Marc 18:46: Liste möglicher Kopplungen, danach Werte einsetzen und Matrix reduzieren (ausdrücklich Fitting). Katalog in `Kopplungen_Liste.md`
    (`k_kopplungen_out.txt`): geometrisch 136 / 36 (Z4) / 22 (D4) / 13 (D8) / 5 (gekreuzte Grenzen) freie Stärken, algebraisch B1–B5
    (15 Vierteldrehungen, 210 Doppeldrehungen, 84 Nullteiler mit je 4 Nullmoden, 7D-Kreuzprodukt mit 7 Parametern, 32 Produkte 8 ⊗ 2). Noch nichts angepasst.
22. Marc 18:48 (Karte „Nullteiler + Kreuzprodukt“): Werte eingesetzt, Matrix reduziert. **Angepasst (Fitting)**: Verhältnis r und Zeitmuster τ gewählt, nicht hergeleitet.
    Ansatz M = i[√2·L(z) + r·K(n)], z = (e_i ± e_j)/√2, K(n) = 7D-Kreuzprodukt auf e₁..e₇, C = diag(τ)/4 (`k_fit_nullteiler_out.txt`):
    - Mit n = e_i (ausgerichtet) zerfällt die 16×16-Matrix in der Sondenbasis exakt in vier 4×4-Blöcke; n ≠ e_i gibt nur zwei 8er-Blöcke.
    - Nullmoden von M treten nur bei r = 0 (4 Stück, Kern des Nullteilers) und r = 2 (β/α = √2, 2 Stück) auf (Raster 0..4).
    - Bestes Ergebnis r = 0 (nur Nullteiler): zwei Blöcke mit Spektrum ±1 geben mit τ = (+1, −1, −1, +1) je zwei OP5-Paare (λ = 1), die zwei Blöcke mit
      Spektrum ±√2, 0, 0 liefern mit τ = 0 vier entkoppelte Nullmoden. Ergebnis: 16 = vier exakte Kopien des OP5-Drei-Moden-Laufs (+ Rest), mit genau den
      OP5-Zahlen (J = 1/12, H = 2/3, ä/a = 4/9). Gilt für alle 84 Nullteiler gleich.
    - Mit Kreuzprodukt r = 2: zwei Kopien (6 Paare, 2 Nullmoden); jedes andere r zerstört die Nullmoden (0 Kopien). Das Kreuzprodukt hilft hier nicht.
    - λ = √2-Paare: mit den OP5-Startwerten bremsend (ä/a = −2,97), nicht als Kopie gezählt.
    - Lesart (ungeprüft): der Kern des Nullteilers liefert die dritte, entkoppelte Mode, die der OP5-Lauf von Hand um eine Null erweitern musste.
      Register, Seed-Liste unverändert; OP5 offen.
23. Marc 18:54 (Karte „Ganzes 16er-System laufen lassen“): volles 16×16-System mit M = i·L((e₁ + e₁₀)/√2), Zeitmuster aus Punkt 22 (angepasst), integriert bis t = 8
    (`k_lauf16_out.txt`, Grafik `lauf16.png`):
    - Die vier OP5-2er-Blöcke haben alle λ = 1 und C-Spektrum (−1, +1); der Kern des Nullteilers liegt in den Blöcken 3, 4.
    - Eine Kopie, vier Kopien gleich gewichtet und mit Gewichten 1, 2, 3, 4 geben exakt denselben Lauf wie das Original: H > 0 bis t ≈ 0,89,
      ä > 0 bis t ≈ 0,51, J > 0 bis t ≈ 1,95. Mehr Kopien verlängern die Expansion nicht (gleiche Kopien überlagern sich linear).
    - Zufällige Startwerte (150 Läufe, gefiltert auf J, H, ä > 0 bei t = ½): Expansion endet im Median bei t ≈ 0,95 (max. 1,28), Beschleunigung bei t ≈ 0,55.
      Ohne Nullmoden (Zeitmuster auf allen Blöcken): Median 0,93, max. 1,74; 3 % halten J > 0 bis t = 8.
    - Beobachtung (nachträglich): nach dem Ende des Zweigs (J = 0 bei t ≈ 1,95) wird J später wieder positiv (Fenster t ≈ 3,5–5,1 und 6,6–8);
      die OP5-Gleichung gilt nur auf Intervallen mit J > 0, ein Übergang über J = 0 ist im Bestand nicht beschrieben.
    - Einordnung: der Lauf trägt im vollen System, aber wie im OP5-Original ohne dauerhafte Expansion. Register, Seed-Liste unverändert; OP5 offen.
24. Marc 18:55/18:57: Form mit 16 Löchern → Kummer-Fläche (T⁴/±1, 16 Knoten, Konfiguration 16₆); so konstruieren, dass 6 Punkte mit den 6 Seeds korrespondieren.
    Gerechnet (`k_kummer_out.txt`, Grafik `kummer_16_6.png`):
    - Aus sechs Weierstraß-Punkten einer Kurve vom Geschlecht 2 entstehen die 16 Knoten (leere Menge + 15 Paare {i, j}) und 16 Tropen mit je 6 Knoten;
      jeder Knoten auf 6 Tropen, zwei Tropen teilen 2 Knoten (16₆ bestätigt).
    - Die 16 Sedenion-Einheiten (= 16 Sonden über 8 ⊗ 2) multiplizieren über den Index als a ⊕ b, also wie die 16 Knoten (F₂⁴). Kern e₀ ↔ Knoten 0,
      Bahnpartner (k, k+8) ↔ Translation um den Knoten 8. Das passt strukturell.
    - Aber: auf den 16 Indizes gibt es 28 gleichwertige Kummer-Strukturen (symplektische Formen). Nullteiler (21 Assessor-Ebenen), Fano-Geraden und
      Kern-Paar wählen keine davon aus (jede Form: 9 von 21 Assessor-Ebenen isotrop, 3 von 7 Fano-Geraden; reine lineare Algebra).
    - **Angepasst:** die 6 Seed-Zahlen als Weierstraß-Punkte y² = Π(x − Z_i): Z2 = Z4 = ⅔ fallen zusammen, Doppelwurzel, die Fläche entartet
      (keine 16 getrennten Knoten). Zudem hängt die Fläche nur an 3 Kreuzverhältnissen, und die Einheiten von m_τ und Δm²₃₁ verschieben sie.
      Als reine Beschriftung der 6 Knoten einer Trope ist die Zuordnung möglich, aber ohne Inhalt (jede Trope gleichwertig).
    - Einordnung: 16 Knoten ↔ 16 Sonden strukturell passend, Zuordnung offen bis auf eine Wahl aus 28; Seeds als Punkte so nicht tragfähig.
      Register, Seed-Liste unverändert.
25. Marc 19:00 (Karte „Kummer-Struktur aus dem Bild wählen“): zeichnen die Lagen der 16 Sonden eine der 28 Kummer-Strukturen aus? (`k_kummer_wahl_out.txt`)
    Fest (Punkt 18): Bahnpartner ↔ Index ⊕ 8. Gewählt: Zuordnung der 8 Bahnpaare zu F₂³ und welches Mitglied +8 trägt (bis auf Translation 645 120 Fälle).
    Gefordert: die Symmetrien des Bildes wirken auf den 16 Knoten als Kummer-Automorphismen (affin, Form erhalten).
    - Drehung 45° (D8, Achse ↔ Lichtlinie) wirkt in keiner Zuordnung affin.
    - D4 (Drehung 90°, Spiegel an E-Achse; enthält J_B) wirkt in 32 256 Zuordnungen (5 %) affin; dann bleiben 0, 2 oder 4 der 28 Strukturen erhalten, nie genau eine.
      Nur Drehung 90°: 4 oder 8.
    - Die 2 verbleibenden Strukturen unterscheiden auch die Oktant-Paare (Punkt 9) nicht (0 von 21 504 Fällen).
    - Ergebnis: das Bild engt 28 auf bestenfalls 2 ein; eine Zweier-Wahl bleibt. Register, Seed-Liste unverändert.
26. Marc 19:12 (Karte „Was trennt die 2? prüfen“) und 19:13 („prüfe, ob die zwei Strukturen das sind, was herauskommt, wenn man den HC auf Licht anwendet“).
    Gerechnet (`k_kummer_trennen_out.txt`), über alle 21 504 Zuordnungen mit genau zwei D4-Strukturen:
    - Keine geometrische Abbildung außerhalb D4 wirkt auf den Knoten (Drehung 45°, Spiegel unter 22,5°, Tausch der zwei Sonden je Halbachse,
      Händigkeit ohne Tausch: nie affin); der Bahnpartner (180°) erhält beide.
    - Was sie trennt: das Radikal der Form auf dem Oktonion-Teil {e₀..e₇} (je eine andere Einheit), dazu 12 der 21 Nullteiler-Ebenen
      (in genau einer Struktur isotrop); 8^⊥ (Kern-Paar) ist gleich. Tauschen können sie 8 lineare Abbildungen, die mit D4 vertauschen;
      als Sonden-Permutation z. B. Tausch der zwei Sonden in den Oktanten 1, 2, 5, 6, also keine Bewegung des Bildes.
    - HC auf Licht (H311 Projektor ½(1 ± j), H312 Lichtanteil s = 0, Teilung ½ : ½): in einem Viertel der Zuordnungen sitzen die zwei Radikale genau auf
      der E- und der B-Halbachse, also auf den zwei Hälften, in die der HC das Licht (1 : 1) teilt; in einem weiteren Viertel auf den zwei Lichtlinien L1, L2.
      Die 45°-Drehung (Dualitätsrahmen, H297) bildet diese zwei Klassen exakt aufeinander ab (5376 ↔ 5376). In der Hälfte der Zuordnungen gehören die
      Radikale zu keiner Halbachse.
    - Einordnung: „die zwei Strukturen = die zwei Hälften des HC auf Licht“ ist eine mögliche Lesart, gilt aber nur für die passende Wahl der Zuordnung;
      sie folgt nicht aus dem Bild allein. Register, Seed-Liste unverändert.
27. Marc 19:18 (Karte „Ja, als Regel setzen und weiter“): **Regel gesetzt (Erkundung):** die zwei D4-Kummer-Strukturen sind die E- und die B-Hälfte des HC auf Licht
    (ihre Radikale sitzen auf der E- bzw. B-Halbachse). Gezählt (`k_kummer_regel_out.txt`):
    - Von 645 120 Zuordnungen (Kern-Sonde (0, +) ↦ e₀ fest) erfüllen 5376 die Regel.
    - Bis auf Oktonion-Automorphismen (vorzeichentreue Basis-Permutationen, Index-Wirkung GL(3,2), 168 Elemente, e₈ fest) bleiben 32 Klassen,
      jede Bahn hat die volle Größe 168. Frei sind also noch 32 = 2⁵ Wahlen (5 Bit), unter anderem welches Mitglied eines Bahnpaars die Sedenion-Hälfte (+8) trägt.
    - Mit der Regel ist die Kummer-Struktur zu jeder Zuordnung eindeutig (E-Hälfte); die Zuordnung Sonden ↔ Knoten selbst ist nicht eindeutig.
      Register, Seed-Liste unverändert.
28. Marc 19:21 (Karte „Zeitmatrix als Kriterium“): ternäre Zeitmatrix = Vorzeichentafel der Sedenionen (e_p e_q = ±e_{p⊕q}), gelesen in Umlaufrichtung;
    Kriterium: nach lokalem Rahmenwechsel (Vorzeichen je Sonde, Punkt 14/15) positive Zeit auf allen Oktant-Paaren und Bahnpaaren (`k_kummer_zeit_out.txt`):
    - Oktant-Paare allein oder Bahnpaare allein: immer erfüllbar (alle 5376 Zuordnungen, alle 32 Klassen). Beide zusammen bilden vier Kreise der Länge 4
      (Oktant-Paar, Bahnpaar, Oktant-Paar, Bahnpaar).
    - Ergebnis: in jeder der 5376 Zuordnungen ist das Umlauf-Vorzeichen (+1, −1, −1, −1): der Kreis durch den Kern {e₀, e₈} ist positiv, die drei anderen negativ.
      Das Kriterium wählt also keine Klasse aus, es ist nie ganz erfüllbar.
    - Grund (Tafel allein, unabhängig von der Zuordnung): jeder Umlauf p → q → q⊕8 → p⊕8 → p ist −1, außer er enthält das Kern-Paar (dann +1); 168 bzw. 56 von 224.
    - Lesart (ungeprüft): mit der Sedenion-Tafel als Zeitmatrix lässt sich die Zeitumkehr nur auf dem Kern-Kreis durch Rahmenwechsel aufheben; auf den drei
      anderen Kreisen bleibt eine ungerade Zahl von −1, also nach Punkt 14 eine nicht aufhebbare Zeitumkehr, es sei denn, eine Drehung (nicht nur Vorzeichen) hilft.
      Die 5 Bit aus Punkt 27 bleiben offen. Register, Seed-Liste unverändert.
29. Marc 19:43 (Karte „Drehung statt Vorzeichen prüfen“): jede Kante trägt statt eines Vorzeichens eine Drehung, die die Sonde weiterbewegt
    (Oktant-Paar = Bewegung um d = p⊕q, Bahnpaar = Bewegung um 8; Vierteldrehung L_a bzw. R_a, L_a² = −1). Umlauf-Operator H = X₈X_dX₈X_d (`k_kummer_drehung_out.txt`):
    - Alle Kanten links (oder alle rechts): L₈ antivertauscht mit jedem L_d, also H = −1 auf allen 16 Richtungen, für jeden Kreis, auch den Kern-Kreis.
      Die Drehung macht die vier Kreise gleich, aber alle negativ (halbe Drehung in allen acht Ebenen).
    - Gemischt (Bahnpaar rechts, Oktant links, oder umgekehrt): H = +1 genau auf {e₀, e₈, e_d, e_d⊕8} (Kern-Kreis), −1 auf den 12 übrigen.
      Diese Lesart trifft das Tafel-Vorzeichen aus Punkt 28 in 224 von 224 Fällen: die Vorzeichen-Zeitmatrix ist die gemischte Drehung.
    - Rahmenwechsel je Sonde (beliebige Drehung) ändert H nur per Konjugation; H = −1 ist zentral und bleibt. Kein Rahmen hebt die drei Kreise auf.
    - Zweimal umlaufen gibt in jeder Variante H² = +1 (Lesart, ungeprüft: positive Zeit erst nach doppeltem Umlauf, wie bei Spinoren).
    - Beidseitig x ↦ e_a x e_a ist diagonal (e_p ↦ ±e_p), bewegt also nichts; der Umlauf ist dann trivial +1, das ist wieder nur ein Vorzeichen.
    - Einordnung: Drehung statt Vorzeichen hilft nicht, die drei Kreise positiv zu machen. Sie zeigt aber, woher das Muster kommt: einseitig sind alle
      Kreise gleich (−1), der Kern-Kreis wird erst durch das Mischen von links und rechts besonders. Register, Seed-Liste unverändert.
30. Marc 20:00 (Karte „Doppelumlauf als Spinor deuten“): Umläufe aus Punkt 29 in die Spin-Gruppe gehoben (Kante exp(θX_a), θ: 0 → π/2, Hebung über γ-Matrizen;
    `k_kummer_spinor_out.txt`). Jeder Kreis lebt im 4-dim Raum V = span{e_p, e_q, e_q⊕8, e_p⊕8} (X₈, X_d lassen V fest).
    - Gemischte Kanten (Tafel aus Punkt 28): der Kern-Kreis ist im Vektorbild +1, gehoben aber −1, also eine echte volle Drehung (360°) mit Spinor-Vorzeichen.
      Seine zwei Kanten-Drehungen vertauschen (sie liegen in verschiedenen SU(2)-Faktoren von Spin(4)).
    - Die drei übrigen Kreise (Vektorbild −1): die Kanten antivertauschen (derselbe SU(2)-Faktor), gehoben ergibt der Umlauf ±ω, die Chiralität:
      +1 auf der einen Spinor-Hälfte, −1 auf der anderen. Für Spinoren einer Händigkeit ist die Zeit dort also schon nach einem Umlauf positiv.
    - Einseitige Kanten (nur links oder nur rechts): alle vier Kreise, auch der Kern-Kreis, geben ±ω.
    - Zweimal umlaufen: +1 in jedem Fall, in V und in vollen 16 Dimensionen (Spinor-Raum 256, Stichprobe). Der doppelte Umlauf löscht jedes Vorzeichen.
    - Einordnung: im Spinor-Bild tauschen Kern-Kreis und übrige Kreise die Rollen. Der Kern-Kreis trägt das echte 360°-Vorzeichen, die übrigen trennen nur nach
      Händigkeit. Lesart (ungeprüft): positive Zeit auf allen Kreisen für eine Händigkeit, Anschluss an G linkshändig (H267) offen. Register, Seed-Liste unverändert.
31. Marc 20:03 (Karte „Händigkeit mit G verbinden“): volle 16 Dimensionen, Spinor-Raum 256, Chiralität ω = Produkt aller 16 γ (`k_kummer_hand_out.txt`):
    - Linke Kanten (Vierteldrehungen L_a): alle 224 Umläufe, Kern-Kreis und übrige, heben sich zum selben Element −ω. Positive Zeit also auf allen vier Kreisen
      zugleich für die Spinor-Hälfte ω = −1, negative für ω = +1. Rechte Kanten: alle +ω (die andere Hälfte). Gemischte Kanten (Tafel aus Punkt 28): keine Hälfte.
    - G = −L(e₈)(½ + J) = −½L(e₈) − R(e₈) (H288): Eigenwerte i·(±½ ×7, ±3/2 ×1), also exp(2πG) = −1 im Vektorbild. Die Hebung exp(2πĜ) ist −ω,
      exakt dasselbe Element wie jeder Umlauf mit linken Kanten (224 von 224). Auf ω = −1 hat iĜ ganzzahlige Eigenwerte (volle G-Drehung = +1), auf ω = +1 halbzahlige.
    - Beide sind Hebungen von −1, also von vornherein ±ω; die Aussage ist das gleiche Vorzeichen: ein Umlauf mit linken Kanten ist im Spin-Bild dieselbe
      Drehung wie eine volle Umdrehung des Flusses von G. Die Hälfte, auf der beide +1 sind, ist dieselbe (unabhängig von der γ-Konvention).
    - Einordnung: mit linken Kanten gibt es eine gemeinsame positive Zeit auf allen Kreisen, für genau die Händigkeit, die G auszeichnet. Gesetzt bleibt, dass die
      Kanten links wirken (die Vorzeichentafel aus Punkt 28 ist die gemischte Lesart und hat keine solche Hälfte). Register, Seed-Liste unverändert.
32. Marc 20:07 (Karte „Warum links? prüfen“): gibt das Bild vor, dass die Kanten Linksmultiplikationen sind? (`k_kummer_warum_links_out.txt`)
    - Ja, über G: der Fluss exp(θG) mit G = −½L(e₈) − R(e₈) nimmt die Familie der linken Kanten {L_a} in sich mit ([G, L_a] ∈ span L für alle 15 a; das ist die
      Verflechtung aus H288), die rechten nicht (nur R₈). Verlangt man, dass die Kanten unter dem G-Fluss Kanten bleiben, sind sie links. Gemischte Kanten
      (Tafel aus Punkt 28) bleiben unter keinem der beiden G eine Familie.
    - Spin-Bild (alle 224 Umläufe): linke Kanten = Hebung einer vollen Drehung von G, rechte = von G' = −½R(e₈) − L(e₈) (Spiegelbild), gemischte = weder noch.
    - Spiegel x ↦ x̄ tauscht L_a ↦ −R_a und G ↦ −G'. Die Paarung „Kanten-Seite = Seite von G“ bleibt also unter dem Spiegel erhalten. Unabhängig ist nur noch eine
      Händigkeit, die von G (H267, H288).
    - Auf den 14 Richtungen ist G = ½L(e₈) (R₈ = −L₈ dort), auf dem Kern 3/2-fache Drehung: das bekannte −3 : 1 (H267).
    - Einordnung: „Kanten links“ ist keine eigene Wahl mehr, sondern folgt aus der Händigkeit von G, sobald die Kanten mit dem G-Fluss mitgehen sollen. Diese
      Forderung selbst ist eine Lesart (gesetzt). Die Vorzeichentafel aus Punkt 28 ist damit nicht die zu G passende Zeitmatrix. Register, Seed-Liste unverändert.
33. Marc 20:10 (Karte „Zeitmatrix aus G neu bauen“): Zeitmatrix aus linken Kanten, T_pq mit e_{p⊕q}·e_p = T_pq·e_q (antisymmetrisch, ternär) (`k_kummer_zeit_g_out.txt`):
    - Kriterium aus Punkt 28 (Oktant-Paare + Bahnpaare, Rahmenwechsel): in allen 5376 Zuordnungen sind alle vier Kreise −1 (Vektorbild), im Spinor-Bild alle −ω = volle
      G-Drehung (Punkt 31). Gleich für alle 32 Klassen, keine Auswahl.
    - Volle Matrix auf allen 120 Sonden-Paaren (Schalt-Klasse über 560 Dreiecke in Winkel-Reihenfolge): in der Standard-Basis 256 Schalt-Klassen, 8 je Klasse aus Punkt 27.
      Diese feine Einteilung hängt aber an der Vorzeichen-Konvention der Basis (e_a ↦ ε_a e_a bringt einen Kanten-Faktor ε_{p⊕q}): in zufälligen Konventionen
      1792 oder 5376 Schalt-Klassen. Sie ist also kein Merkmal des Bildes.
    - Konventionsfrei sind nur Umläufe, in denen jede Bewegung p⊕q gerade oft vorkommt, etwa die Vierer-Kreise (d, 8, d, 8); die sind überall gleich.
    - Einordnung: die zu G passende Zeitmatrix ist bis auf Rahmenwechsel und Basis-Konvention für alle Zuordnungen gleich. Sie wählt keine der 32 Klassen,
      die 5 Bit aus Punkt 27 bleiben frei. Register, Seed-Liste unverändert.
34. Marc 20:15 (Karte „Bits als Seiten deuten“): welche Sonden tragen die Sedenion-Hälfte (Index +8)? (`k_kummer_seiten_out.txt`)
    - Von jedem Bahnpaar trägt genau ein Mitglied +8; die 8 Träger bilden das Seiten-Muster. Unter der HC-Regel (Punkt 27) gibt es genau 16 Muster (je 336 Zuordnungen),
      ein affiner Raum der Dimension 4 über F2. Damit sind 4 der 5 freien Bits Seiten-Bits.
    - Jedes Muster hat 2 Sonden auf E, 2 auf B und 4 an den Lichtlinien; jedes ist unter genau einem Spiegel fest (E- oder B-Achse) und wird vom anderen in sein
      Gegenstück (die andere Seite) getauscht. Keine Drehung lässt ein Muster fest.
    - Zwei der 16 Muster sind echte Halbebenen: untere Hälfte (Schnitt längs der E-Achse) und linke Hälfte (Schnitt längs der B-Achse). Die übrigen 14 sind zerstückelt.
    - Das fünfte Bit: jedes Muster gehört zu genau 2 Klassen; die zwei unterscheiden sich in der Lage der Fano-Geraden auf den Halbachsen-Paaren (4 Lagen, je 8 Klassen).
    - Einordnung: die Bits sind fast ganz „Seiten“: welche Hälfte der Ebene die Sedenion-Hälfte trägt. Die geometrisch einfachste Wahl (Halbebene, Schnitt längs E oder B)
      ist möglich, folgt aber aus nichts bisher Gerechnetem. Register, Seed-Liste unverändert.
35. Marc 20:19 (Karte „Halbebene als Regel prüfen“): Regel „Sedenion-Hälfte = Halbebene“ (`k_kummer_halbebene_out.txt`). Im flachen Bild ist die Zeitumkehr
    T: (E, B) ↦ (E, −B) der Spiegel an der E-Achse, die Parität P: (E, B) ↦ (−E, B) der Spiegel an der B-Achse.
    - Jedes der 16 Seiten-Muster wird entweder von T oder von P in sein Gegenstück getauscht (je 8) und vom anderen festgelassen.
    - Halbebene mit Schnitt längs E (Seite = Vorzeichen von B): T tauscht die Hälften. Halbebene mit Schnitt längs B (Seite = Vorzeichen von E): P tauscht sie.
      T bringt die Kern-Sonde (0, +) genau dann auf eine Sonde mit +8, wenn der Schnitt längs E liegt.
    - Lesart: e₈ trägt die Zeit (Punkt 18); passt die Sedenion-Hälfte zur Zeitumkehr (B ist T-ungerade, E T-gerade), ist es der Schnitt längs E.
      „T tauscht die Hälften“ allein lässt 8 von 16 Mustern, zusammen mit „Halbebene“ genau eins.
    - G koppelt nur e_a mit e_{a⊕8} (Bahnpaare) und behandelt alle Muster gleich; G wählt die Seite nicht. Ein OP5-Lauf je Muster ist nicht gemacht.
    - Mit Schnitt längs E bleiben 2 Klassen (je 168 Zuordnungen), getrennt nur durch die Fano-Lage; keine Fano-Gerade liegt ganz auf E/B-Halbachsen.
    - Einordnung: von den 5 Bits aus Punkt 27 bleibt mit den zwei gesetzten Regeln (Halbebene, T tauscht) noch 1 Bit (Fano-Lage). Beide Regeln sind gesetzt,
      nicht hergeleitet. Register, Seed-Liste unverändert.
36. Marc 20:44 (Karte „Fano-Lage deuten“): was trennt die zwei Klassen, die nach Punkt 35 bleiben? (`k_kummer_fano_out.txt`)
    - Keine Händigkeit: die Gegen-Algebra (x·y ↦ y·x) ändert nur Vorzeichen, nicht die Fano-Geraden. G und die linken Kanten sehen beide Lagen gleich
      (alle vier Kreise −1 in beiden).
    - Die Lagen gehen durch den Tausch der zwei Sonden auf allen vier Lichtlinien-Halbachsen (s ↦ −s für k = 1, 3, 5, 7; E/B-Sonden fest) ineinander über:
      336 von 336, HC-Regel und Schnitt längs E bleiben erhalten. Tauscht man nur auf einer Lichtlinie oder nur bei k = 1, verlässt man die Auswahl.
    - Bei k = 1 ist das der Tausch M ↔ T (Paar an L1+). Lesart: das letzte Bit ist der Frame-Tausch J_B (H297, r02.3), gemeinsam auf allen Lichtlinien ausgeführt.
      Unter dem angenommenen Postulat Frame-Gleichberechtigung (Tausch J) sind die zwei Klassen dann gleichwertig: das Bit ist eine Symmetrie, keine Wahl.
    - Einordnung: mit den Regeln aus Punkt 27 und 35 (HC auf Licht, Halbebene längs E, T tauscht die Hälften) ist die Zuordnung bis auf GL(3,2) und den Frame-Tausch
      eindeutig. Dass der Sonden-Tausch auf den Lichtlinien J_B ist, ist Lesart (nicht gerechnet). Register, Seed-Liste unverändert.
37. Marc 20:54 (Karte „Sonden-Tausch = J_B prüfen“): ist der Sonden-Tausch σ_L auf den Lichtlinien aus Punkt 36 der Frame-Tausch J_B? (`k_kummer_jb_out.txt`)
    - Nein. J_B als Operator im Bestand (J_B = L(e₈)·C, H386/H389) bildet jedes e_a auf ±e_{a⊕8} ab, also im Bild die Drehung um 180° (Bahnpaar-Tausch,
      8 Transpositionen). J_B als Frame-Tausch auf (E, B) (σ_x) ist der Spiegel an der Lichtlinie L1 (8 Transpositionen). σ_L hat nur 4 Transpositionen.
      Nur bei k = 1 stimmen σ_L und der Spiegel an L1 überein (M ↔ T); an E, B und L2 nicht.
    - σ_L vertauscht mit beiden und lässt die Beträge von G und J_B fest, ist als Index-Abbildung aber nicht F2-linear (336 von 336) und damit keine Symmetrie
      der Sedenion-Multiplikation. Spiegel an L1 und Drehung 180° verlassen die Auswahl (HC-Regel + Schnitt längs E).
    - Nebenbei: J_B G J_B⁻¹ = −G (J_B kehrt den G-Fluss um).
    - Berichtigung zu Punkt 36: die Lesart „letztes Bit = Frame-Tausch J_B“ trägt nicht. Das Bit bleibt eine echte Wahl (Fano-Lage = Sonden-Reihenfolge auf
      den Lichtlinien), die Frame-Gleichberechtigung deckt es nicht. Register, Seed-Liste unverändert.
38. Marc 20:56 (Karte „OP5-Lauf beide Lagen“): OP5-Drei-Moden-Lauf (Punkt 20/23) im Sonden-Raum für beide Fano-Lagen, gleiche Anfangsdaten in Sonden-Koordinaten;
    Zeitmatrix τ geometrisch: +1 obere Hälfte, −1 untere (Sedenion-Seite), 0 auf dem Kern-Paar (`k_op5_fano_out.txt`).
    - M = i·G oder i·L(e₈): beide Lagen geben exakt denselben Lauf (|J₁ − J₂| = 0, 24 von 24). Grund: G und L(e₈) koppeln nur Bahnpaare, und die sehen die Fano-Lage nicht.
    - M = i·L(z) mit einem Nullteiler aus Sonden gebaut (z = (e_M + e_(5,−))/√2, angepasst gewählt): gleiche Spektren, einzelne Läufe verschieden.
      Statistik (6 Paare × 300 Anfangsdaten): OP5-Kriterien bei t = ½ erfüllt 1,8 % gegen 2,3 %, Dauer J > 0 im Median 2,43 gegen 2,59. Innerhalb der Streuung gleich.
    - Einordnung: die Dynamik bevorzugt keine der zwei Lagen. Mit G als Erzeuger ist das Bit dynamisch unsichtbar; nur ein M, das einzelne Sonden auszeichnet,
      sieht es, und auch dann ohne klare Vorliebe. Das letzte Bit bleibt Wahl. Register, Seed-Liste unverändert, OP5 offen.
39. Marc 21:33/21:36: Braucht es überhaupt ein Austauschteilchen? Idee: der Vermittler ist eine Energieverteilung auf die anderen Sonden, angeregt vom Kern selbst;
    Grenzfall zwei Sonden / zwei Sektoren mitgedacht (`k_kern_verteilung_out.txt`; Sonden-Raum, Zuordnung aus Punkt 35, Start: Anregung auf der Kern-Sonde (0, +) = e₀).
    - Zeitgemittelte Besetzung nach Erzeuger:
      (a) G: bleibt ganz im Kern-Paar (0+, 4+), nichts geht hinaus (G koppelt nur Bahnpaare).
      (b) linke Kanten nur auf Oktant-Paaren und Bahnpaaren: 25 % gehen hinaus, aber nur auf eine Nachbar-Sonde (1−).
      (c) volle Zeitmatrix aus Punkt 33 (alle 120 Paare, linke Kanten): 47 % verlassen den Kern und verteilen sich gleichmäßig auf alle 14 übrigen Sonden (je 1/30).
      (d) Nullteiler L(z): 50 % auf zwei Sonden.
    - Grenzfall zwei Sonden: J = tr(u†Cu) = tr C = 0 für jedes unitäre 2×2-u, keine laufende Zeit (Zwei-Sonden-Ausschluss, OP5). Im OP5-Original kommt J > 0 nur, weil
      eine dritte Mode besetzt ist, die weder M noch C sieht. Die Besetzung weiterer Moden ist also genau das, was den Zwei-Sonden-Ausschluss aufhebt.
    - Klarstellung zu Punkt 22: die 4 Nullmoden der Nullteiler-Kopplung sind der Kern von L(z) (Blöcke e₄…e₇, e₁₂…e₁₅), nicht das Kern-Paar span{e₀, e₈}; L(z)e₀ ≠ 0.
    - Einordnung (Lesart): ein eigenes Austauschteilchen ist im Bild nicht nötig. Mit der vollen Zeitmatrix regt der Kern alle übrigen Sonden gleichmäßig an, und diese
      Verteilung spielt die Rolle der dritten OP5-Mode. Mit G allein bleibt der Kern abgeschlossen; die Verteilung braucht Kopplungen über die Bahnpaare hinaus.
      Nicht gerechnet: ob diese Verteilung im OP5-Lauf selbst J > 0, H > 0, ä > 0 gibt. Register, Seed-Liste unverändert, OP5 offen.
40. Marc 21:38 („spaßeshalber … eine Art Chronotron“): Gibt es im Bild einen kleinsten Zeitschritt (vgl. Caldirolas Chronon)? Leicht gehalten, nur Algebra, keine Skala
    (`k_chronotron_out.txt`).
    - Der Zeitfluss exp(tG), G = −½L(e₈) − R(e₈), dreht den Kern span{e₀, e₈} mit Frequenz 3/2 (Periode 4π/3), die 14 Richtungen mit ½ (Periode 4π).
      Gemeinsam: exp(2πG) = −1, exp(4πG) = +1.
    - Kleinster Schritt, bei dem der Fluss selbst wieder eine Vierteldrehung ist (Quadrat −1, wie jede Kante L_a im Sonden-Graph): t₀ = π, und exakt
      exp(πG) = L(e₈) (weil L₈ und R₈ vertauschen und beide Quadrat −1 haben: exp(−π/2·L₈)·exp(−π·R₈) = (−L₈)(−1)).
      Der Takt der Uhr ist also genau die Multiplikation mit der Zeit-Einheit e₈.
    - Zählen: 1 Takt = L(e₈), 2 Takte = −1, 4 Takte = +1. Spinor-Hebung: 2 Takte −ω (Punkte 30/31), 4 Takte +1. Ein voller Umlauf = 4 Takte in beiden Bildern.
    - Einordnung: hergeleitet sind die Perioden und exp(πG) = L(e₈). Lesart: „Chronotron“ = Takt t₀ = π = ein Sprung längs einer Kante (Vierteldrehung).
      Nicht im Bestand: ein Zwang zu diskreter Zeit (exp(tG) ist für jedes t erklärt) und eine physikalische Länge des Takts (dimensionslose Phase, keine Skala;
      Caldirolas τ₀ = ⅔ e²/(m c³) braucht Ladung und Masse). Register, Seed-Liste unverändert.
41. Marc 21:40 („wenn beides durch ist, wende es bitte auf op5 an“): Kern-Verteilung (Punkt 39) und Takt exp(πG) = L(e₈) (Punkt 40) im OP5-Lauf
    (`k_op5_kern_takt_out.txt`; Sonden-Raum wie Punkt 38, τ = +1 obere Hälfte, −1 Sedenion-Seite, 0 Kern-Paar; Start im Zwei-Sonden-Bild, Spalten auf Sonde A (τ = +1)
    und Sonde B (τ = −1), wahlweise mit Kern-Anteil θ).
    - Spiegelbild: eine Sonde allein läuft für jedes M (G, T, G + T) mit J_i(t) = τ_i·f(t), f für alle 14 Sonden gleich. Zwei Sonden (oben + unten) geben daher
      J ≡ 0 für alle Zeiten, auch mit der vollen Zeitmatrix T. Berichtigung der Lesart aus Punkt 39: die Kern-Verteilung allein hebt den Zwei-Sonden-Ausschluss nicht auf.
    - J > 0 entsteht, wenn der Kern (τ = 0) einen Anteil von der Sonde B übernimmt (J(½) = sin²θ/4). Mit T bleibt J dann bis t = 60 positiv, für alle 49 Paare gleich
      (stabiler Zeitpfeil); mit G allein oder G + T kippt J ins Negative. Bei t = ½ ist aber in allen Fällen H < 0, ä > 0 (J'/J = −0,52, für H > 0 nötig > 2):
      keine Expansion am Start, die OP5-Kriterien sind 0/49 erfüllt.
    - Takt: L(e₈) antivertauscht mit C, also kehrt jeder Takt J exakt um (J_(n+1) = −J_n). Ein fester Zeitpfeil a³ = J/t > 0 passt nur zum Doppeltakt
      exp(2πG) = −1 (Spinor-Lesart „voller Takt = zwei Schritte“). Mit Takt und T dazwischen hängt das Ergebnis am Taktabstand Δ, der in OP5-Zeit frei ist (keine Skala).
    - Einordnung (Erkundung, nicht blind): Kern-Anteil auf der τ = −1-Seite + volle Zeitmatrix gibt einen dauerhaft positiven Zeitpfeil, aber keine Expansion am Start.
      Der Takt ist mit OP5 nur als Doppeltakt verträglich. Register, Seed-Liste unverändert, OP5 offen.
42. Marc 22:49 (Karte „Test mit H-Nummer“): Test H512 mit Vorab-Notiz, Ordner `kern_dritte_mode_h512/` (Vorab 9f8d5e4, k743, Gegenprobe Wolfram). Urteil trägt teilweise:
    - Die Zeitmatrix T aus linken Kanten ist selbst eine Vierteldrehung ((T/√15)² = −1) und kann die gesetzte Kopplung σ_y des OP5-Originals ersetzen; die Kern-Sonde
      übernimmt die dritte Mode. Klasse O (u₁ = cos χ·e_A + e^{iφ} sin χ·e_B, u₂ = e_Kern): 1,14 % der Anfangsdaten mit J, H, ä > 0 bei t = ½; J > 0 im Median bis t = 2,51 (Original 1,95).
    - Die Kopplung des Kerns an alle Sonden verlängert den Lauf nicht: mit entkoppeltem Kern gleicher Anteil, J > 0 im Median bis 2,90.
    - Nachträglich: übernimmt der Kern einen Anteil von der τ = −1-Sonde (Klasse B), gibt es lokale Expansion nur mit gekoppeltem Kern (77 gegen 0), J > 0 bis 1,91.
    - Seed-Liste gleich, Register unverändert, OP5 offen.
43. Marc 23:04 (Karte „Klasse B genauer prüfen (H513)“): Test H513, Ordner `kern_anteil_sonde_h513/` (Vorab 96d6527, k744, Gegenprobe Wolfram). Urteil widerlegt:
    - Übernimmt der Kern einen Anteil von der τ = −1-Sonde (auch mit Kern-Anteil in beiden Spalten), gibt es lokale Expansion nur mit gekoppeltem Kern (70 gegen 0), also ist die
      Energieverteilung vom Kern hier nötig. Aber selten (0,36 %) und J > 0 im Median nur bis t = 1,92 (Original 1,95).
    - Nachträglich: Übernimmt die Kern-Sonde e₈ (Zeit-Einheit) den Anteil statt e₀, bleibt J im Median bis t = 2,41 positiv (135 Treffer). Offene Frage für einen eigenen Test.
44. Marc 23:10 (Karte „e₈ als Kern-Sonde testen (H514)“): Test H514, Ordner `kern_e8_h514/` (Vorab a6bb783, k745, Gegenprobe Wolfram). Urteil trägt teilweise:
    - Mit neuen Ziehungen stabil: Übernimmt e₈ (Zeit-Einheit) den Anteil einer τ = −1-Sonde, bleibt J im Median bis t = 2,40 positiv (Original 1,95, e₀ 1,91); nur mit gekoppeltem Kern.
    - Die Erklärung „e₈-Zeile koppelt im Muster von C (T_{8j} = τ_j)“ trägt nicht: mit getauschten Mustern läuft e₈ noch länger (3,81). Der Takt L(e₈) bildet die e₀-Läufe nicht
      auf die e₈-Läufe ab (L₈ T L₈⁻¹ ≠ ±T). Warum e₈ günstiger ist, bleibt offen.
45. Marc 23:15 (Karte „Grund für e₈ suchen (Erkundung)“): Erkundung ohne Vorab-Notiz, welche Kopplungen von e₈ den OP5-Lauf aus H514 verlängern (`k_e8_zerlegung_out.txt`;
    gleiche Ziehungen wie H514, je Variante von T einzelne Einträge der Kern-Zeilen null gesetzt oder im Vorzeichen gedreht).
    - Kontrolle: Vorzeichen der ganzen e₈-Zeile gedreht (Basiswechsel e₈ → −e₈, bleibt Vierteldrehung) gibt dasselbe (e₈ 2,41, e₀ 1,91).
    - Ohne die direkte Kopplung e₀–e₈ verhalten sich beide Kern-Sonden fast gleich (Median t₀ e₀ 2,08, e₈ 2,12). Der Unterschied zwischen e₀ und e₈ sitzt also vor allem in
      dieser einen Kern-Kern-Kopplung, zusammen mit den Mustern der Kern-Zeilen.
    - Eine gleichförmig koppelnde Kern-Sonde (Muster von e₀) verkürzt die Läufe, eine im τ-Muster koppelnde (Muster von e₈) verlängert sie, egal welche Kern-Sonde den Anteil
      übernimmt: e₀ zur oberen Hälfte aus ⇒ e₀ 2,91, e₈ 3,48; e₀ im τ-Muster ⇒ 2,69 / 2,77; e₈ gleichförmig ⇒ 1,11 / 1,21; e₀ ganz entkoppelt ⇒ e₈ 3,55; e₈ ganz entkoppelt ⇒ e₀ 1,39.
    - Ohne Kopplung einer der beiden Kern-Sonden an die untere Hälfte (τ = −1, dort sitzt die abgebende Sonde) gibt es keinen einzigen Treffer.
    - Einordnung (Lesart, nicht blind): e₈ ist günstiger, weil sie im Muster von C koppelt und die gleichförmig koppelnde e₀ über die direkte Kopplung e₀–e₈ den Lauf bremst.
      Das widerspricht dem Tausch in H514 (K3) nicht ganz eindeutig, weil dort beide Muster zugleich getauscht und die Kopplung e₀–e₈ behalten wurde; das Verhalten ist nicht
      additiv. Alle Varianten außer der Kontrolle sind keine Vierteldrehung mehr, also keine Kopplung aus linken Kanten. Register, Seed-Liste unverändert, OP5 offen.
46. Marc 23:42 (Karte „H515: Kern-Kern-Kopplung testen“): Test H515, Ordner `kern_kopplung_h515/` (Vorab e92094a, k746, Gegenprobe Wolfram). Urteil widerlegt (1 von 3):
    - Dreht man nur die Richtung des Eintrags e₀–e₈, tauschen die Kern-Sonden die Rollen: e₀ läuft bis Median 3,81, e₈ nur 2,01 (K1 erfüllt). Das ist exakt der Muster-Tausch
      aus H514 (P S(−1) P = T_S, Wolfram exakt); H514 K3 hatte Muster und Richtung also nicht getrennt (nachträglich).
    - Mit gleichen Mustern beider Kern-Zeilen trennt die Richtung allein kaum (0,1–0,15, umgekehrtes Vorzeichen; K3 nicht erfüllt). Stärke λ ordnet bis 3/2, dann Abfall
      an der Fenstergrenze t = 8 (K2 nicht erfüllt; bei λ = 3/2 bleibt J für e₈ in der Mehrzahl der Treffer bis t = 8 positiv, keine Vierteldrehung).
    - Lesart: der Vorteil von e₈ ist das Zusammenspiel aus verschiedenen Mustern (e₈ τ, e₀ gleichförmig) und der durch linke Kanten festgelegten Richtung von T[e₀, e₈].
      Seed-Liste gleich, Register unverändert, OP5 offen.
47. Marc 23:53 (Karte „Idee I3 aufgreifen“): Test H516, Ordner `i3_staub_spannung_h516/` (Vorab 6dc5ea3, k747, Gegenprobe Wolfram). Urteil widerlegt:
    - Ablesung w_eff = −1 − 2Ḣ/(3H²) aus a³ = J/t (ρ_vac = 0, linke Kanten): in 411 Treffern nur 2 mit Staub-Abschnitt, keiner mit Staub → Spannung.
    - Die Treffer starten mit Spannung (93,7 % w_eff < −1, Median −27) und laufen dann zu steifer Materie, bis die Expansion endet; im Original ist t = ½ exakt w = −1
      (Ḣ = 0, de-Sitter-Augenblick). Reihenfolge von I3 umgekehrt; dritte gescheiterte Form von I3. Seed-Liste gleich, Register unverändert, OP5 offen.
48. Marc 00:11 (Karte „De-Sitter-Augenblick ansehen“): Erkundung ohne Vorab-Notiz, warum das OP5-Original bei t = ½ exakt w_eff = −1 hat (`k_desitter_out.txt`, Gegenprobe `k_desitter_b.wl`).
    - Familie u₁ = (cos χ, e^{iφ} sin χ, 0), u₂ = e₃ mit Startzeit t₀: 3Ḣ(t₀) = −4 + s sin φ/(c t₀³) − 4 s² cos²φ/c² + 1/t₀² (c = cos 2χ, s = sin 2χ; sympy und Wolfram exakt).
    - Bei t₀ = ½ = 1/(2‖M‖) heben sich −4 und 1/t₀² auf; Ḣ = 0 wird die Kurve tan 2χ = 2 sin φ/cos²φ, und das gewählte Datum (2, −1 + i, 0)/√6 liegt genau darauf.
      Mit denselben Spalten bei anderer Startzeit: 3Ḣ = −(2t₀ − 1)(10t₀² + 5t₀ + 2)/t₀³ ≠ 0.
    - In der Familie bei t₀ = ½ haben 2,6 % der Daten H, ä > 0; davon 92,5 % w < −1, 7,5 % −1 < w < −⅓ (wie im Sonden-Raum, H516: 93,7 %).
    - Einordnung: w = −1 ist die Grenzkurve (Maß null) zwischen „stärker als Λ“ und gewöhnlicher Beschleunigung; das Original liegt durch die Wahl der OP5-Notiz darauf
      (rationale Werte 1/12, 1/3, 1), keine Struktur des Laufs. Register, Seed-Liste unverändert, OP5 offen.

## 49. Kopplung λ = 3/2: Fenster statt Sonderwert (Erkundung, ohne Vorab-Notiz, nicht blind)

Anlass: In H515 blieb mit λ = 3/2 (Eintrag S[e₀,e₈] = −λ) die Kern-Sonde e₈ im Median bis zum Fensterrand t = 8 positiv. Marc wählte per Karte „Kopplung λ = 3/2 ansehen“. Skripte `k_lambda.py` (Ausgabe `k_lambda_out.txt`, Fenster bis t = 60, Klasse B, Saat 514 wie H515) und `k_lambda_b.wl` (Wolfram, Ausgabe `k_lambda_b_out.txt`).

**Spektrum (exakt, Wolfram).** Das charakteristische Polynom von S(λ)/√15 ist (1 + x²)⁶ · (225x⁴ + (435 + 15λ²)x² + (λ + 14)²)² / 225. Zwölf Frequenzen bleiben bei 1; vier (je doppelt) verschieben sich auf ω±² = (29 + λ² ± √((λ − 1)²(λ² + 2λ + 57)))/30, mit ω₊ω₋ = (λ + 14)/15. Nur bei λ = 1 ist S(λ)/√15 eine Vierteldrehung (sonst Rang von S² + 15 gleich 4). Bei λ = 3/2 ist nichts ausgezeichnet: ω₊ = 1,0831, ω₋ = 0,9540, ω₊ω₋ = 31/30; kein rationales Frequenzverhältnis, keine Entartung.

**Feine Abtastung (e₈ als Kern-Sonde, Fenster bis 60).**

| λ | Treffer | Median t₀ | J > 0 bis 8 / 20 / 60 |
|---|---|---|---|
| 1,0 | 122 | 2,44 | 0 / 0 / 0 |
| 1,3 | 114 | 2,63 | 0 / 0 / 0 |
| 1,4 | 114 | 2,78 | 0,20 / 0 / 0 |
| 1,5 | 112 | 10,25 | 0,56 / 0 / 0 |
| 1,6 | 109 | 9,98 | 0,67 / 0 / 0 |
| 1,7 | 109 | 9,88 | 0,57 / 0 / 0 |
| 1,8–2,0 | 107–99 | 6,9–6,75 | 0,39–0,03 / 0 / 0 |
| 2,1–2,4 | 96–93 | 6,7–6,6 | 0 / 0 / 0 |
| 2,5–2,6 | 92–91 | 3,85–3,73 | 0 / 0 / 0 |

Mit e₀ als Kern-Sonde bleibt der Median bei 1,89–1,94 (λ = 1; 1,5; 2), kein Lauf bis 60.

**Befund.**
- λ = 3/2 ist kein Sonderwert, sondern liegt am unteren Rand eines Fensters 1,5 ≲ λ ≲ 1,7, in dem der Median von t₀ auf etwa 10 springt. Die „8,000“ in H515 war der Fensterrand.
- Kein Lauf bleibt bis t = 20 positiv (0 von etwa 100 je λ). J kehrt also auch hier um; Expansion bis t → ∞ bleibt ausgeschlossen.
- Die Mediane springen stufenweise (≈ 2,5 → 10 → 6,7 → 3,8). Das passt zu festen Nullstellen von J, die von den Schwebungen der verschobenen Frequenzen ω± gegen 1 kommen; die Anfangsdaten wählen nur, welche Nullstelle zuerst kommt (Lesart).
- Der Preis: für λ ≠ 1 geht die Vierteldrehung verloren (H512 brauchte (T/√15)² = −1). Ein λ im Fenster wäre ein angepasster Wert ohne Grund im Bestand.

Einordnung: Erkundung, nicht blind (Fenster aus H515 bekannt). Seed-Liste gleich (6/1/8), OP5 offen, kein Wert für Λ.

## 50. Schwebung als Ursache der Nullstellen von J (Erkundung, ohne Vorab-Notiz)

Anlass: Punkt 49 fand stufenweise Mediane von t₀ (≈ 2,4 → 10 → 6,7 → 3,7) und vermutete feste Nullstellen aus der Schwebung der verschobenen Frequenzen ω± gegen 1. Marc wählte per Karte „Schwebung als Ursache prüfen“. Skripte `k_schwebung.py` (Ausgabe `k_schwebung_out.txt`), Nachtrag `k_schwebung_c.py` (Ausgabe `k_schwebung_c_out.txt`), Wolfram `k_schwebung_b.wl` (Ausgabe `k_schwebung_b_out.txt`). Klasse B, Saat 514, Kern-Sonde e₈, Fenster bis 60.

**Exakt (aus dem Polynom von Punkt 49).** ω₊² + ω₋² = (29 + λ²)/15 und ω₊ω₋ = (λ + 14)/15, also ω₊ − ω₋ = |λ − 1|/√15 und ω₊ + ω₋ = √((λ² + 2λ + 57)/15). J hat zwei Bänder: ein langsames (Differenzen ω₊ − 1, 1 − ω₋, ω₊ − ω₋; Perioden bei λ = 3/2: 76, 137, 49) und ein schnelles um 2 (2ω₋, 1 + ω₋, ω₊ + ω₋, 2, 1 + ω₊, 2ω₊; Breite 2|λ − 1|/√15, Schwebung im Band 2π/Breite = π√15/|λ − 1|, bei 3/2 also 24,3).

**Zerlegung.** Ab t₁ = 3 (C/t³ = 0,009) ist die freie Entwicklung unter M allein exakt genug: die erste Nullstelle stimmt in 100 % der Treffer auf 0,1 mit dem vollen Lauf überein (alle λ von 1 bis 2,6).

| λ | Median t₀ | t₀ mod π (6 Klassen) | übersprungene Minima | langsamer Teil L(t₀)/L(t₁) | schnelle Amplitude / L(t₁) |
|---|---|---|---|---|---|
| 1,0 | (< 3) | – | 0 | – | 1,87 |
| 1,5 | 10,23 | [25, 38, 0, 0, 0, 49] | 2 | 1,000 | 0,97 |
| 1,6 | 9,94 | [34, 39, 0, 0, 0, 36] | 1 | 1,000 | 1,05 |
| 2,0 | 6,72 | [71, 20, 0, 0, 0, 8] | 1 | 0,854 | 1,50 |
| 2,4 | 6,55 | [87, 6, 0, 0, 0, 0] | 1 | 0,525 | 1,40 |
| 2,6 | 3,71 | [76, 15, 0, 0, 0, 0] | 0 | 0,913 | 1,37 |

(Bei λ = 1 fallen alle Nullstellen vor t₁; Median 2,41 aus dem vollen Lauf.)

**Befund.**
- Die Vermutung aus Punkt 49 trägt nur halb. Die Nullstellen liegen in festen Lagen der **schnellen** Schwingung (Periode ≈ π, t₀ mod π nur in zwei der sechs Klassen); die Stufen der Mediane sind ganze Perioden π (übersprungene Minima 0, 1, 2).
- Die **langsame** Schwebung von ω± gegen 1 verursacht sie nicht: im Fenster 1,5–1,6 ist der langsame Teil bei t₀ unverändert (L(t₀)/L(t₁) = 1,000), seine Perioden (49–137) sind viel länger als t₀.
- Entscheidend ist das Verhältnis der schnellen Amplitude zum Mittel: bei λ = 1 ist es 1,87 (J fällt sofort), bei λ = 1,5 nur 0,97 (J bleibt knapp positiv, bis die Schwebung **im schnellen Band** die Amplitude über das Mittel hebt). Das Fenster aus Punkt 49 ist also der Bereich, in dem das Band schmal genug und die Startamplitude knapp unter dem Mittel ist.
- Keine neue Zahl: das Band hat die Breite 2|λ − 1|/√15, ohne Auszeichnung von 3/2.

Einordnung: Erkundung, nicht blind (Lesart aus Punkt 49). Seed-Liste gleich (6/1/8), OP5 offen, kein Wert für Λ.

## 51. Nullteiler-Drehung (Test H517)

Marc 00:46 (Karte „Nullteiler-Drehung testen (H517)“): Test H517, Ordner `nullteiler_drehung_h517/` (Vorab 6464edb, k748, Gegenprobe Wolfram). Ergebnis **widerlegt**
(K1 allein): Der Assessor-Graph (42 Nullteiler-Paare auf 14 Einheiten) ist bipartit, unten 1–7 gegen oben 9–15; kein Umlauf über drei Sonden. Von 210 Vierer-Umläufen
mit linken Vierteldrehungen bringen 84 die Startsonde in Eintrittsrichtung zurück, keiner die ganze Bahn: 168 haben auf dem Kreis das Muster (+, −, +, −), 42 sind
überall −1 (wie Punkt 29). Nachträglich: abwechselnd links/rechts kehren auf 18 Kreisen alle vier Sonden zurück. Seed-Liste gleich.

## 52. Gemischte Kanten auf Nullteiler-Kreisen (Erkundung, ohne Vorab-Notiz)

Marc 00:56 (Karte „Gemischte Kanten prüfen“): die 18 Kreise aus H517, auf denen abwechselnd linke und rechte Kanten die ganze Bahn zurückbringen. Skript `k_gemischt.py`
(Ausgabe `k_gemischt_out.txt`), Wolfram `k_gemischt_b.wl` (Ausgabe `k_gemischt_b_out.txt`). Kreise wie in H517 (210 Vierer-Kreise im Assessor-Graph, Start = kleinster
Knoten, also eine untere Einheit 1–7).

**Alle 16 Seitenmuster** (Kante 1–4 links/rechts):

| Muster | Start zurück | ganze Bahn +1 | H auf dem Kreis konstant (±1) |
|---|---|---|---|
| LLLL, RRRR, LLRR, RRLL | 84 | 0 | 42, nur −1 (gemessen für LLLL, LLRR) |
| eine Kante anders (8 Muster, z. B. LLLR) | 126 | 42 | 42 (gemessen für LLLR) |
| LRLR, RLRL, LRRL, RLLR | 84 | 18 | 84 (gemessen für LRLR, LRRL) |

**Befund.**
- Es gibt zwei Sorten von Kreisen (H517): 42 mit nur zwei Kanten-Indizes (k, k′, k, k′) und 168 mit vier. Ist genau eine Kante anders, kehren auf **allen 42** der ersten Sorte alle vier Sonden zurück. Bei zwei rechten Kanten in getrennter Lage (LRLR, LRRL) ist H auf 84 der 168 Kreise der zweiten Sorte auf dem ganzen Kreis gleich; auf 18 davon ist es +1.
- **Die 18 sind Konvention.** Wechselt man die Vorzeichen der Basis (e_k → s_k e_k, wieder eine Sedenion-Tafel), wird H zu (Π s_k über die Kanten) · H. Bei zwei Indizes (k, k′, k, k′) hebt sich das weg, bei vier verschiedenen nicht. Über 200 zufällige Vorzeichen-Muster (Saat 52) bleibt „H konstant“ fest (42 bzw. 84), aber „ganze Bahn +1“ bei LRLR schwankt zwischen 18 und 26. Auch das Fehlen der Einheit e₄ in den 18 Kreisen gehört zur gewählten Tafel. Invariant ist: 84 Kreise, auf denen alle vier Sonden gleich behandelt werden; ob sie richtig oder umgekehrt ankommen, legt die Basis fest (wie die Warnung in Punkt 33).
- **H517 bleibt stehen:** mit lauter linken Kanten ist „ganze Bahn +1“ in allen 200 Konventionen 0. Das Muster (+, −, +, −) hängt nicht an der Basis.
- Bei gemischten Kanten hängt H vom Startknoten ab (Wolfram mit beliebigem Start: 13 bzw. 66 statt 18 bzw. 84). Bei lauter linken Kanten nicht.
- Box-Kites: die 42 Assessoren zerfallen in 7 Box-Kites zu je 6. Jeder der 18 Kreise läuft über Kanten aus vier verschiedenen Box-Kites, jeder Zwei-Index-Kreis über zwei. Kein Kreis mit ganzer Bahn liegt in einem Box-Kite.
- Kern e₀, e₈: auf keinem der 18 Kreise ist H auch dort +1.

Einordnung: Erkundung, nicht blind (Anlass H517). Die gemischte Lesart (Punkt 31 verlassen) gibt eine ganze Rückkehr nur auf den 42 Zwei-Index-Kreisen fest, und zwar genau dann, wenn eine Kante die Seite wechselt; die 18 aus H517 sind keine feste Struktur. Seed-Liste gleich (6/1/8).

## 53. Die 42 Zwei-Index-Kreise (Erkundung, ohne Vorab-Notiz)

Marc 01:41 (Karte „Zwei-Index-Kreise deuten“). Skript `k_zweiindex.py` (Ausgabe `k_zweiindex_out.txt`), Wolfram `k_zweiindex_b.wl` (Ausgabe `k_zweiindex_b_out.txt`).
Gegenstand: die 42 Nullteiler-Kreise aus H517/Punkt 52 mit Kanten (k, k′, k, k′), auf denen ein einzelner Seitenwechsel die ganze Bahn zurückbringt.

**Befund (exakt, alle Fälle, Wolfram gleich).**
- **Jeder Kreis ist eine Nebenklasse.** Die vier Sonden bilden p ⊕ V mit der Untergruppe V = {0, k, k′, m}, m = k ⊕ k′. Jedes V hat genau ein unteres Element m (1–7) und zwei obere (9–15), 8 liegt nicht darin. Es gibt genau 21 solche Untergruppen (jedes m dreimal), alle tragen Kreise, je zwei (die zwei Nebenklassen mit zwei unteren und zwei oberen Sonden).
- **21 Untergruppen ↔ 21 Paare von Box-Kites.** Jeder Kreis läuft über Kanten aus genau zwei der 7 Box-Kites; die Zuordnung V → Box-Kite-Paar ist eindeutig und trifft alle 21 Paare.
- **Lauter linke Kanten:** H = −1 auf allen 16 Richtungen; L_k und L_k′ antivertauschen (wie die Kummer-Kreise in Punkt 29).
- **Genau eine Kante auf der anderen Seite:** H = −1 auf genau zwei Richtungen, beide in V; +1 auf den 14 übrigen. Die zwei sind {e₀, e_k} (k = Index der gewechselten Kante), wenn diese Kante am Start liegt, sonst {e_m, e_{m⊕k}}; allgemein eine Nebenklasse {x, x ⊕ k} von {0, k} in V. Das gilt für alle 8 Muster mit einer abweichenden Kante und hängt nicht an den Basis-Vorzeichen (Punkt 52).
- **Vergleich Punkt 29:** dort (Kanten 8 und d) gab der gemischte Umlauf +1 nur auf dem Kern-Kreis {0, 8, d, d⊕8} und −1 auf den 12 übrigen. Hier ist es umgekehrt: fast alles kehrt zurück, nur ein Paar aus der Untergruppe des Kreises nicht. Den Unterschied macht die 8: liegt der Bahnpaar-Schritt im Kreis, bleibt nur der Kern-Kreis positiv; bei Nullteiler-Kanten (ohne 8) wird nur ein Paar negativ.

Lesart (nicht geprüft): ein Nullteiler-Umlauf mit einem Seitenwechsel ist „fast“ die Drehung mit Austritt = Eintritt aus Marcs Bild (Punkt 13); er kehrt genau ein Richtungspaar um, und wenn der Wechsel am Start liegt, ist eines davon die Zeit e₀. Seed-Liste gleich (6/1/8).

## 54. Seitenwechsel am Start (Test H524)

Marc 02:20 (Karte „Seitenwechsel am Start testen“): Test H524, Ordner `seitenwechsel_start_h524/` (Vorab 1b7fc24, k756, Gegenprobe Wolfram). Ergebnis **widerlegt**.
Der Umlauf mit der ersten Kante rechts ist exakt H_S = L_k R_k = diag(−1 auf e₀, e_k) (nicht blind). In der Gruppe der vier Kanten-Operatoren des Kreises
(⟨L_k, L_k′, R_k, R_k′⟩, Ordnung 64) liegt keine Vierteldrehung in der Ebene (e₀, e_k) (K1: 0/42), und der Halbumlauf L_k′ R_k quadriert nicht zu H_S (K2: 0/42);
gleich in allen 200 Basis-Vorzeichen-Mustern. Nachträglich: in dieser Gruppe hat H_S überhaupt keine Quadratwurzel. Die Zeitumkehr des Umlaufs ist eine Spiegelung
des Paares (e₀, e_k) von beiden Seiten, keine aus den Kanten gebaute Drehung durch die Zeit. Offen: die Gruppe aller 30 Vierteldrehungen (zu groß für den Abschluss).
Seed-Liste gleich (6/1/8).

## 55. Die Gruppe aller Vierteldrehungen (Erkundung, ohne Vorab-Notiz, nach H524)

Marc 02:35 (Karte „Große Gruppe gezielt prüfen“): Liegt die Drehung durch die Zeit W_k (e₀ → e_k, e_k → −e₀, sonst fest) oder eine Quadratwurzel des Umlaufs
H_S = L_k R_k in der Gruppe aller 30 Vierteldrehungen {L_a, R_a}? Skript `k_grossgruppe.py` (Ausgabe `k_grossgruppe_out.txt`), Wolfram `k_grossgruppe_b.wl`
(Ausgabe `k_grossgruppe_b_out.txt`).

**Befund (exakt, Wolfram gleich).**
- Jede Vierteldrehung ist eine vorzeichenbehaftete Verschiebung e_j → ±e_{j⊕a}; die erzeugte Gruppe hat Ordnung 2¹⁹ = 524 288 (16 Verschiebungen × 2¹⁵ Vorzeichenmuster).
- **W_k liegt in keiner Gruppe aus Vierteldrehungen**, denn W_k tauscht nur e₀ und e_k, ist also keine Verschiebung. Jedes Element, das e₀ auf ±e_k bringt, bewegt alle 16 Richtungen (j → j ⊕ k).
- **H_S hat in der ganzen Gruppe keine Quadratwurzel.** Eine Wurzel müsste eine Verschiebung um k mit gleichen Vorzeichen auf den Paaren (j, j⊕k) und entgegengesetzten auf (e₀, e_k) sein (2⁸ = 256 Kandidaten je k); für k = 9 bis 15 liegt keiner davon in der Gruppe. H_S selbst liegt darin.

Einordnung: Die offene Frage aus H524 ist geschlossen, und zwar negativ. Mit Vierteldrehungen allein lässt sich die Zeitumkehr des Umlaufs nicht als Hälfte einer Drehung durch die Zeit schreiben. Marcs Regel „Zeitumkehr erlaubt, wenn per Drehung aufhebbar“ braucht also eine Drehung außerhalb der Kanten-Algebra, etwa eine stetige Drehung in der Ebene (e₀, e_k) (Lesart, nicht geprüft). Seed-Liste gleich (6/1/8).

## 56. Stetige Drehung durch die Zeit im OP5-Lauf (Test H526)

Marc 02:38 (Karte „Stetige Drehung im OP5-Lauf“): Test H526, Ordner `zeitdrehung_op5_h526/` (Vorab d793a89, k758, Gegenprobe Wolfram). Ergebnis **widerlegt**.
Zusatzterm ω X_k (Drehung e₀ → e_k, exp(π X_k) = Zeitumkehr des Umlaufs aus H524) im Lauf mit e₈ als Kern-Sonde (wie H514): bei ω = 1 fällt der Median von t₀ von
2,40 auf 1,72 (alle k = 9–15 gleich), kein Lauf bleibt bis 8 positiv; die Treffer verdoppeln sich etwa. Nachträglich: bei ω = ½ bleiben 3–6 % bis 8 positiv.
Die Drehung durch die Zeit wirkt als zusätzliche Kopplung des Kerns und beschleunigt das Abfließen; sie hebt die Umkehr von J nicht auf. Seed-Liste gleich (6/1/8).

## 57. ω-Fenster der stetigen Drehung (Erkundung, ohne Vorab-Notiz, nach H526)

Marc 03:07 (Karte „ω-Fenster abtasten“): Gibt es eine Stärke ω, bei der die stetige Drehung ω X_k aus H526 den OP5-Sonden-Lauf (Klasse B, e₈ als Kern-Sonde,
Saat 514, 19 600 Ziehungen) über t = 8 trägt? Ordner `omega_fenster/`: `k_omega_fenster.py` (ω = −1 … +1 in Schritten 0,05, k = 9–15, 287 Läufe,
Ausgabe `k_omega_fenster_out.txt`), `k_omega_verteilung.py` (Histogramm der t₀, Fenster bis t = 20), `k_omega_ueberlapp.py` (Überlapp mit S, Frequenzen).
Kontrollen: ω = 0 gibt H514 (122 Treffer, Median 2,40), ω = ½ und 1 geben die Zahlen aus H526.

**Befund (numerisch, Erkundung).**
- **Die Drehrichtung zählt.** S enthält die Kopplung e₀ → e_k selbst schon mit +1/√15; X_k hat dasselbe Vorzeichen. ω > 0 verstärkt sie und verkürzt den Lauf
  (Median 2,40 → 1,72 bei ω = 1, wie H526). ω < 0 schwächt sie und verlängert: Median 2,3–3,1 bei ω = −0,2 … −0,3, 3,6 bei ω = −0,5, 3,9–4,4 bei ω = −1,
  bei ω = −0,65 … −0,7 für k = 12, 14 sogar 7,0–7,2. Alle k verhalten sich gleich (nur k = 12, 14 springen früher auf die nächste Nullstelle).
- **Kein Lauf bleibt bis t = 20 positiv**, bei keinem ω. Höchster Anteil J > 0 bis 8: 10–20 % bei ω ≈ −0,1 und 10–15 % bei ω ≈ −0,5; bei ω ≤ −0,65 und ω ≥ 0,95 null.
- **Nullstellen springen um π.** Die t₀ häufen sich bei ≈ 2, ≈ 3,9 bis 4,5 und ≈ 7,0 (Abstand ≈ π). Negatives ω schiebt den ersten Nulldurchgang von J um ein oder
  zwei Minima der schnellen Schwingung weiter (wie Punkt 50), es hebt ihn nicht auf.
- **Frequenzen.** A(ω) = S/√15 + ω X_k behält 12 Frequenzen 1; das übrige Paar liegt bei ±ω/2 + √(1 + ω/√15 + ω²/4) (an 7 Werten ω auf 4 Stellen,
  numerisch angepasst, nicht symbolisch geprüft). Für ω ≠ 0 ist A keine Vierteldrehung mehr; die Asymmetrie in ω kommt aus dem linearen Glied ω/√15.
- Sprünge der Trefferzahl bei ω ≈ +0,12 (≈ 105 → ≈ 240) und ω ≈ −0,62 (≈ 180 → ≈ 240) markieren, wo das Startkriterium (H > 0, beschleunigt bei t = ½) kippt.

Einordnung: Die Drehung durch die Zeit hebt die Umkehr von J in keiner Stärke und keiner Richtung auf. Die Gegenrichtung (Kopplung e₀–e_k abschwächen) verschiebt
die Nullstelle nur auf spätere Minima der schnellen Schwingung. Das passt zu H514/Punkt 45 (die Kopplung e₀–e₈ bzw. e₀–e_k steuert die Dauer). Seed-Liste gleich (6/1/8).

## 58. Frequenzformel der Drehung durch die Zeit exakt (Erkundung, ohne Vorab-Notiz, nach Punkt 57)

Marc 03:15 (Karte „Frequenzformel exakt herleiten“). Ordner `frequenzformel/`: `k_frequenzformel.py` (Herleitung + Kontrollen, Ausgabe `k_frequenzformel_out.txt`),
`k_frequenzformel_b.wl` (Wolfram, volles 16×16-Polynom, Ausgabe `k_frequenzformel_b_out.txt`), `k_stufen.py` (Häufungen der t₀, Ausgabe `k_stufen_out.txt`), `matrizen.json`.

**Herleitung (exakt).** s = S/√15 ist eine Vierteldrehung (s² = −1), X_k die Drehung e₀ → e_k. Der Raum V = span{e₀, e_k, s e₀, s e_k} ist unter s und X_k invariant;
auf V⊥ ist X_k = 0, dort bleibt s mit Frequenz 1 (12 Richtungen). Mit a = ⟨e_k, s e₀⟩ = 1/√15 (für alle k = 9–15) wirkt A = s + ω X_k auf V als
A e₀ = s e₀ + ω e_k, A e_k = s e_k − ω e₀, A s e₀ = −(1 + aω) e₀, A s e_k = −(1 + aω) e_k. Daraus

  det(A − x) = (x² + 1)⁶ · [(x² + 1 + ω/√15)² + ω² x²],  ν± = ±ω/2 + √(1 + ω/√15 + ω²/4).

Kontrollen: Python für alle k Abweichung < 10⁻¹⁴ (ω ∈ [−2, 2]); Wolfram bestätigt das volle Polynom symbolisch für alle sieben k.
Folgerungen: ν₊ − ν₋ = |ω|, ν₊ ν₋ = 1 + ω/√15, ν₊ + ν₋ = 2√(1 + ω/√15 + ω²/4) (kleinster Wert 2√(14/15) bei ω = −2/√15). Die Asymmetrie in ω kommt allein
aus a = 1/√15, also daraus, dass S die Kopplung e₀ → e_k schon enthält (Punkt 57).

**Stufen der t₀ (numerisch).** Die Häufungen liegen für fast alle ω bei ≈ 1,7–2,1, ≈ 3,7, ≈ 6,8–7,1 und ≈ 10,0; Abstände ≈ π (3,0–3,4). Das ist der Takt π der
zwölf unveränderten Richtungen (Frequenz 1, J quadratisch ⇒ Takt 2), nicht ν±; die Drehung verschiebt nur, welche Stufe getroffen wird. Ausnahme ω = −1:
zusätzliche Häufungen bei ≈ 4,55 und ≈ 5,95 (Abstand ≈ 1,4), aus keiner einfachen Kombination von 1, ν₊, ν₋ erklärt (offen). Bei ω = +0,25 bleiben einzelne Läufe bis ≈ 16,5.

Einordnung: Die Frequenzformel ist exakt und erklärt die Asymmetrie in ω; die Stufen von t₀ kommen vom unveränderten Takt π. Seed-Liste gleich (6/1/8).

## 59. Drehung durch die Zeit aus Nullteilerpaaren (Test H527)

Marc 04:11 (Karte „Drehung aus Nullteilerpaaren (H527)“): Test H527, Ordner `nullteiler_drehung_zeit_h527/` (Vorab 7e783bf, k759, Gegenprobe Wolfram). Ergebnis **trägt**.
Die Vierteldrehung eines Nullteilers Q = exp((π/2) L(ẑ)) lässt den 4-dimensionalen Kern stehen; L(ẑ) hat drei Frequenzen 0, 1, √2 (Vorab-Erwartung „nur 0 und 1“ war falsch),
Q hat unendliche Ordnung. Trotzdem gilt für jedes k = 9 … 15 exakt W_k = Q_L(ẑ₁)Q_L(ẑ₂)Q_L(ẑ₃)·Q_R(ẑ₃)Q_R(ẑ₂)Q_R(ẑ₁): drei Nullteiler-Vierteldrehungen von links,
dieselben rückwärts von rechts, Länge 6 (kürzer nicht). W_k lässt 14 Richtungen stehen (Austritt = Eintritt) und dreht e₀ in e_k; W_k² = H_S = L_k R_k ist die
Zeitumkehr des Umlaufs mit Seitenwechsel aus H524. Nachträglich: L(ẑ), R(ẑ) vertauschen, der Links-Teil allein bewegt alle 16 Richtungen, erst der gespiegelte
Rechts-Teil hebt die √2-Drehungen auf. Marcs Regel aus Punkt 7 hat damit einen exakten Träger in den Nullteilern (nicht in den Vierteldrehungen der Einheiten,
Punkt 55). Seed-Liste gleich (6/1/8).

## 60. Struktur des Wortes für die Drehung durch die Zeit (Erkundung, ohne Vorab-Notiz, nach H527)

Marc 05:57 (Karte „Struktur des Wortes klären“). Ordner `wort_struktur/`: alle gespiegelten Wörter Q_L(a)Q_L(b)Q_L(c)·Q_R(c)Q_R(b)Q_R(a) über 168 Erzeuger
(84 Nullteiler, Q und Q⁻¹; 168³ Tripel), Einordnung der Treffer, Mechanismus der Mitte, Wolfram-Gegenprobe.

**Befund (exakt bzw. vollständig gezählt).**
- **Die Mitte ist schon eine Zeitumkehr.** L(ĉ) + R(ĉ) hat Rang 2 (Frequenz 2 auf der Ebene (e₀, ĉ), sonst 0). Daher ist Q_L(ĉ)Q_R(ĉ) = exp((π/2)(L + R)(ĉ)) genau
  −1 auf der Ebene (e₀, ĉ) und +1 sonst: eine Halbdrehung durch die Zeit in Richtung des Nullteilers, 14 Richtungen fest (alle 84, Wolfram gleich). Die äußeren
  vier Faktoren drehen diese Halbdrehung in die Viertel-Drehung W_k; die √2-Teile heben sich dabei auf.
- **W_k für alle Einheiten außer e₈.** Gespiegelte Wörter geben W_k (oder W_k⁻¹) für jedes k ∈ {1, …, 7, 9, …, 15}: je 768 Wörter für k ≤ 7, je 3072 für k ≥ 9,
  beide Richtungen gleich oft. In die Zeit-Einheit e₈ gibt es keine Viertel-Drehung, nur die Halbdrehung −1 auf (e₀, e₈) (2688 Wörter).
- **Regel der Indizes.** Jeder Nullteiler hat einen Index i ⊕ j ∈ {9, …, 15}. In jedem Treffer nehmen die drei Indizes genau zwei Werte x, y an, und W_k entsteht
  genau für k ∈ {x ⊕ y, x, y}, also für die drei Elemente ≠ 0 der Untergruppe V = {0, x ⊕ y, x, y} aus Punkt 53 (Box-Kite-Paare). Weil x ⊕ y ≤ 7 und die Indizes
  ≥ 9 sind, ist 8 nie dabei: daher kein W₈.
- Jedes Wort nutzt drei verschiedene Assessoren aus genau zwei Box-Kites; die Wahl Q oder Q⁻¹ ist in jeder Stelle frei (alle 8 Muster gleich oft).
- Übrige ganzzahlige Ergebnisse: −1 auf (e₀, e_m) für jedes m (384 je m, 2688 für m = 8) und 211 008 vorzeichenbehaftete Vertauschungen dreier Richtungen, immer mit e₀.

Einordnung: Das Wort ist „Halbdrehung durch die Zeit in Richtung ĉ, von zwei Nullteilerpaaren auf eine Einheit gedreht“. Die Zeit lässt sich in jede Einheit
drehen außer in ihren Kern-Partner e₈. Die zwei Index-Werte jedes Wortes legen eine der 21 Untergruppen V aus Punkt 53 fest. Seed-Liste gleich (6/1/8).

## 61. Warum keine Viertel-Drehung in e₈ (Erkundung, ohne Vorab-Notiz, nach Punkt 60)

Marc 09:59 (Karte „Warum kein W_8?“). Ordner `kein_w8/`: Skript `k_kein_w8.py` (Ausgabe `k_kein_w8_out.txt`), Wolfram-Gegenprobe `k_kein_w8_b.wl` (`_b_out.txt`).

**Befund.**
- **e₀ und e₈ werden exakt gedreht.** Für alle 168 Erzeuger (84 Nullteiler, links und rechts) liegen e₀ und e₈ im Eigenraum der Frequenz 1: Q schickt e₀ → ẑ und
  e₈ → ẑ·e₈ bzw. e₈·ẑ, ohne transzendente √2-Anteile (Wolfram gleich).
- **Die Kern-Ebene bleibt für sich.** Kein Wort bis Länge 5 aus den 336 Nullteiler-Vierteldrehungen (mit Inversen) bringt die Ebene (e₀, e₈) auf eine Ebene (e₀, e_k)
  mit k ≠ 8 (vollständige Suche, Mitte-Treffen über Plücker-Koordinaten). Ein vorhandenes W_k lässt sich so nicht in W₈ umkonjugieren. e₀ → ±e₈ allein ist leicht
  (5 462 016 Wörter der Länge 4), aber dabei bewegen sich die übrigen Richtungen mit.
- **Der Grund: W₈ braucht die Streben.** Die Regel aus Punkt 60 (k ∈ {x ⊕ y, x, y}) bräuchte einen Index i ⊕ j = 8, also ein Paar (e_i, e_{i+8}). Genau diese 14
  Diagonalen (e_i ± e_{i+8})/√2 sind keine Nullteiler (det L = 1, nur Frequenz 1, die „Streben“ der Box-Kites, vgl. Punkt 18: die 14 Cayley-Dickson-Paare).
  Nimmt man sie als Erzeuger dazu, entsteht W₈ in gespiegelten Sechser-Wörtern exakt, und zwar genau mit einer oder drei Streben (je 1344 Wörter für W₈ und
  W₈⁻¹, mit 0 oder 2 Streben keins). Ohne Strebe gibt es nur W₈² = −1 auf (e₀, e₈) (336 Wörter). Beispiel (Wolfram exakt):
  Q_L(e₁+e₉)Q_L(e₂−e₁₁)Q_L(e₂+e₁₁)·Q_R(e₂+e₁₁)Q_R(e₂−e₁₁)Q_R(e₁+e₉) = W₈.
- Offen: ob W₈ aus längeren Nullteiler-Wörtern (ab Länge 6 ohne Spiegelform) doch entsteht. Bis Länge 5 nicht, und das Bild der Kern-Ebene trifft keine
  Koordinaten-Ebene; ein Beweis für alle Längen fehlt.

Einordnung: Die Zeit-Einheit e₀ lässt sich mit Nullteilern in jede Einheit drehen außer in ihren Cayley-Dickson-Partner e₈. Die Kern-Ebene span{e₀, e₈} wird von den
Nullteilern nur als Ganzes umgekehrt (W₈²). Eine Viertel-Drehung in ihr braucht eine ungerade Zahl von Streben, also genau die Paare (e_i, e_{i+8}), die nicht
Null teilen. Lesart: Zeitumkehr im Kern ist mit Nullteilern aufhebbar, eine Viertel-Drehung zwischen e₀ und e₈ nur mit den invertierbaren Streben. Seed-Liste gleich (6/1/8).

## 62. W₈ in allgemeinen Nullteiler-Wörtern bis Länge 8 (Erkundung, ohne Vorab-Notiz, nach Punkt 61)

Marc 13:03 (Karte „Allgemeine Wörter ab Länge 6“). Ordner `w8_lang/`, Skript `k_w8_lang.py` mit Ausgaben je Länge.

**Befund (vollständige Suche, kein Beweis für alle Längen).**
- Kein Wort aus den 336 Nullteiler-Vierteldrehungen Q_L(ẑ)^{±1}, Q_R(ẑ)^{±1} mit Länge ≤ 8 ergibt W₈ oder W₈⁻¹, auch nicht in nicht gespiegelter Form. Gesucht
  per Mitte-Treffen (Hash der 37,9 Mio. Wörter der Länge 3, jeder Kandidat als volle Matrix geprüft; zusammen über 600 Mio. Kandidaten bei Länge 8). Kürzere
  Längen sind über Einschübe g·g⁻¹ enthalten.
- Kontrollen: dieselbe Suche findet bei Länge 6 W₉ und W₁ (H527, Punkt 60), die symmetrie-reduzierte Fassung findet W₉, W₁₀, W₁₁.
- Symmetrie (nachträglich, exakt): 2688 Automorphismen der Sedenionen wirken als vorzeichenbehaftete Permutationen (GL(3,2) auf den unteren drei Index-Bits,
  Bit 3 fest, 16 Vorzeichenmuster). Sie erhalten e₀, schicken e₈ auf ±e₈, verteilen die 336 Erzeuger auf nur 2 Bahnen (alle linken, alle rechten) und die
  112 896 Anfangspaare auf 120 Bahnen. Das macht die Längen 7 und 8 rechenbar; Länge 9 wäre noch einmal etwa 336-mal teurer.

Einordnung: Zusammen mit Punkt 61 (W₈ mit einer oder drei Streben (e_i ± e_{i+8})/√2 exakt, ohne Strebe nur W₈²) spricht alles dafür, dass die Nullteiler allein
keine Viertel-Drehung zwischen e₀ und e₈ erzeugen. Bewiesen ist das nur bis Länge 8; eine Invariante, die es für alle Längen ausschließt, ist nicht gefunden
(lineare Invarianten scheiden aus, weil die Erzeuger so(16) aufspannen; der Ausschluss müsste arithmetisch sein). Seed-Liste gleich (6/1/8).

## 63. W₈ entsteht doch: Wort der Länge 18 aus Nullteiler-Bausteinen (Erkundung, ohne Vorab-Notiz, nach Punkt 62)

Marc 15:29 („mach das, evtl. könntest du versuchen das wie eine Go-Engine zu lösen“). Ordner `w8_baustein/`: `k_w8_baustein.py` (`_out.txt`,
Wörter in `k_w8_baustein_woerter.json`), Wolfram-Gegenprobe `k_w8_baustein_b.wl` (`_b_out.txt`).

**Wege, die nicht tragen.**
- Bahn von e₀: Die Bahn ist unendlich (die √2-Anteile der Vierteldrehungen sind transzendent, e^{iπ/√2} nach Gelfond–Schneider) und enthält ±e₈ schon
  bei Länge 4 (Punkt 61: 5 462 016 Wörter). Sie trennt nichts.
- Arithmetisch: Wegen der Transzendenz gilt jede Wort-Gleichung für jeden Drehwinkel des √2-Teils. Die Spezialisierungen auf Winkel 0 und π ergeben aber
  unendliche Gruppen (Eigenwerte keine Einheitswurzeln), also kein invariantes Gitter, das W₈ ausschließen könnte.

**Was trägt (Go-artig: exakte Teilzüge statt blinder Suche).** Statt Wörter Buchstabe für Buchstabe zu suchen, werden exakte Bausteine kombiniert (wie Joseki):
- Die gespiegelten Sechser-Wörter aus Punkt 60 geben 240 verschiedene ganzzahlige Elemente (vorzeichenbehaftete Permutationen). 28 davon bewegen e₈ auf
  ±e_m (je 2 für jedes m ≠ 0, 8).
- Einer davon, c = Q_L(e₁−e₁₀)Q_L(e₁−e₁₁)Q_L(e₂−e₉)·Q_R(e₂−e₉)Q_R(e₁−e₁₁)Q_R(e₁−e₁₀), wirkt als e₀ → −e₀, e₈ → −e₉, e₉ → −e₈ und lässt alle übrigen
  Richtungen fest. Er bringt die Ebene (e₀, e₉) auf die Kern-Ebene (e₀, e₈). Daher ist **W₈ = c · W₉ · c⁻¹** mit dem Wort für W₉ aus H527, Länge 6 + 6 + 6 = 18,
  exakt (Python bis 1,6·10⁻¹⁴, Wolfram symbolisch). Ebenso für jedes k = 9 … 15 ein Wort der Länge 18 mit W₈ = c_k W_k c_k⁻¹.
- Die kürzeste Länge für W₈ liegt zwischen 9 und 18 (bis 8 keins, Punkt 62).

**Berichtigung zu den Punkten 61 und 62.** Die Befunde dort bleiben richtig: kein gespiegeltes Sechser-Wort gibt W₈, ohne Streben nur W₈², kein Wort bis Länge 5
bringt die Kern-Ebene auf eine Ebene (e₀, e_k), kein Wort bis Länge 8 gibt W₈. Falsch sind die Einordnungen: „Eine Viertel-Drehung zwischen e₀ und e₈ nur mit den
invertierbaren Streben“ (61) und „alles spricht dafür, dass die Nullteiler allein keine Viertel-Drehung zwischen e₀ und e₈ erzeugen“ (62). Die Nullteiler erzeugen
W₈, nur nicht in einem einzelnen gespiegelten Wort, sondern als Konjugat: Der Baustein c vertauscht e₈ mit e₉, und damit ist die Zeit-Einheit e₀ mit
Nullteilern in **jede** Einheit drehbar, auch in e₈. Der Grund für das Fehlen bei kurzen Wörtern ist die Länge, nicht ein Verbot.

Einordnung: Marcs Regel „Zeitumkehr erlaubt, wenn per Drehung aufhebbar“ (Punkt 7, H527) gilt damit für alle 15 Einheiten. Seed-Liste gleich (6/1/8).

## 64. Das Wort W_k als Takt im OP5-Lauf (Test H529)

Marc 16:10 (Karte „W_k als Takt im OP5-Lauf (H-Test)“): Test H529, Ordner `takt_wk_op5_h529/` (Vorab 547c201, k761, Gegenprobe Wolfram). Ergebnis **trägt teilweise**.
- Aufbau wie H514/H526 (Klasse B, e₈ übernimmt den Anteil, 122 Treffer, Median t₀ 2,40). Zwischen den Takten der stetige Lauf mit S/√15, an t = ½ + nπ/2 der Sprung
  u ↦ W_k u. Ein Takt ändert J um (|u_k|² − |u₀|²)/4: W_k kehrt J nicht um (anders als L(e₈) in Punkt 41).
- K1 erfüllt: Median t₀ 4,07–4,26 für k = 9–12, 14, 15 und 6,76 für k = 13. K2 nicht erfüllt: kein Lauf bis t = 8 positiv.
- Vergleiche: Doppeltakt H_S 3,55, L(e₈) 2,07 (kippt am ersten Takt), Δ = π oder 3π/2 ohne Wirkung (erster Takt nach allen Nullstellen); mit e₀ als Kern-Sonde keine Wirkung.
- Nachträglich: ein einzelner Takt vor der ersten Nullstelle hält J in 11–14 % der Treffer bis 8; die regelmäßige Folge drückt das auf 0 %. Δ ist gesetzt (OP5-Zeit ohne Skala).

Einordnung: Das Wort aus Nullteilern wirkt als Takt in die richtige Richtung (länger positiver Zeitpfeil), anders als die stetige Drehung (H526) und L(e₈). Seed-Liste gleich (6/1/8), OP5 offen.

## 65. Warum k = 13 länger läuft (Erkundung, ohne Vorab-Notiz, nach H529)

Marc 17:15 (Karte „Warum k = 13 länger (Erkundung)“). Skript `takt_wk_op5_h529/k761d_k13_regel.py` → `k761d_out.txt`, Gegenprobe Wolfram `k761e_gegenprobe.wl` → `k761e_out.txt`.
- Die t₀ mit Takt W_k fallen in zwei Stufen: ≈ 2–4,5 und ≈ 6,5–7,2, dazwischen nichts (die Stufe ≈ 3,7 aus Punkt 58 wird übersprungen). Der Median springt, sobald mehr als
  die Hälfte oben liegt. k = 13 hat 55 % oben, die anderen k 38–45 %. Der Median 6,76 bei k = 13 ist also ein Schwellen-Effekt, keine eigene Dynamik von e₁₃.
- Für alle k gilt dieselbe Regel, mit S_B = S[e_k, e_B] und S_A = S[e_k, e_A] (Einträge der Zeitmatrix aus linken Kanten zwischen dem Takt-Ziel e_k und den Start-Sonden):
  - S_B = −1 und A ≠ e_(k−8): 315 von 317 Läufen oben (t₀ Median 6,81).
  - S_B = +1, S_A = −1: 64 von 155 oben. S_B = +1, S_A = +1: 0 von 154.
  - B = e_k (der Takt trifft die Sonde selbst) oder A = e_(k−8) (Cayley–Dickson-Partner von e_k, dort S = −1): 0 von 228.
- k = 13 liegt vorn, weil in den 122 Treffern nur 14-mal B = e₁₃ und nur 9-mal A = e₅ vorkommt (bei den anderen 15–21 bzw. 16–22). So erfüllen 55 Treffer die Regel
  (andere k 39–47). Das ist eine Eigenschaft der Stichprobe (Saat 514), nicht von e₁₃.
- Wolfram: Ziehung 716 (A = e₂, B = e₁₀, S[e₁₃, e₁₀] = −1), Takt W₁₃: t₀ = 6,8119028 wie Python, ohne Takt 2,3759.

Einordnung (Erkundung, numerisch, Regel nachträglich gefunden): Ob der Takt W_k einen Lauf in die obere Stufe hebt, entscheidet das Vorzeichen von S zwischen e_k und der
Sonde B, die den Kern-Anteil abgibt. Nicht geklärt: warum der CD-Partner A = e_(k−8) die Wirkung trotz S = −1 sperrt, und ob die Regel aus der Algebra (linke Kanten) folgt.
Seed-Liste gleich (6/1/8), OP5 offen.

## 66. Die Takt-Regel aus der Algebra (Erkundung, ohne Vorab-Notiz)

Marc 17:29 (Karte „Regel aus der Algebra herleiten“). Ordner `takt_regel/` (`k_takt_regel.py`, Gegenprobe Wolfram `k_takt_regel_b.wl`).
- **Symmetrie (exakt):** Die Zeitmatrix S aus linken Kanten hat genau 21 Automorphismen als signierte Permutationen, die τ und das Kern-Paar e₀, e₈ festlassen.
  Python durchsucht alle τ-treuen signierten Permutationen, Wolfram nur die 168 Elemente von GL(3,2) mit Vorzeichen, beide finden 21.
  - Alle 21 sind F₂-linear auf den Indizes. Sie bilden die Gruppe 7:3 (Frobenius-Gruppe in GL(3,2): 6 Elemente der Ordnung 7, 14 der Ordnung 3).
  - Die Gruppe ist transitiv auf e₉ … e₁₅.
  - Der Stabilisator von e_k ist ℤ₃. Er vertauscht mit S, C und W_k.
  - Seine Bahnen sind genau die Vorzeichen-Klassen aus Punkt 65: je drei obere und drei untere Sonden mit S[e_k, ·] = +1 bzw. −1. Allein liegen nur der CD-Partner e_(k−8) und e_k selbst.
- **Folge (exakt bis 3·10⁻¹⁵):**
  - Die Takt-Wirkung einer einzelnen Startspalte ist eine von 6 festen Kurven: oben +, oben −, Partner, unten +, unten −, e_k. Für alle k ist es dieselbe Kurve.
  - Ebenso hängen die Kern-Spalte e₈ und der Kreuzterm nur von der Klasse ab.
  - Damit gilt J(t) = (1 − c²) f + D_A + c² D_B + s² g₈ + 2cs Re(e^{iφ} x_B). Es bleiben 9 Fälle (A, B), k fällt heraus.
  - Aus diesen Kurven allein ergeben sich die 379 Läufe in der oberen Stufe aus H529 exakt wieder.
- **Auswahl (numerisch, aus den Kurven):**
  - Ohne Kern-Anteil (θ = 0) hebt S_A = −1 den Lauf in die obere Stufe (6,78). A = + mit B = − kommt nur bis 4,10, alles andere fällt bei 2,08.
  - Mit dem Kern-Anteil der Treffer (θ ≈ 0,13) kehrt sich die Rolle um. B = − bleibt oben (154/154 mit A = −, 161/163 mit A = +). A = −, B = + hält nur in 64 von 155 Fällen.
  - Partner und e_k bleiben immer unten. Die Partner-Kurve ist die am stärksten negative (Mittel −0,062 gegen −0,04).

Einordnung: Hergeleitet ist, warum nur S[e_k, e_A], S[e_k, e_B] und der CD-Partner zählen: Das ist die ℤ₃-Symmetrie von S um e_k, und sie erklärt auch, warum k selbst keine Rolle spielt. Welche Klasse oben landet, folgt aus dem Zusammenspiel der Spalten-Kurven mit dem Kern-Anteil; eine geschlossene Formel dafür gibt es nicht. Seed-Liste gleich (6/1/8), OP5 offen.
## 67. Wortsuche gebaut, W₈ mit Länge 16 (Erkundung, ohne Vorab-Notiz, nach Punkt 63)

Marc 16:00 („bau sie mal richtig, vielleicht können wir die dann später aufbohren“). Werkzeug `tools/wortsuche/` (Python-Paket, nur numpy, Tests und
Workflow `wortsuche.yml`), Ordner `wortsuche_w8/`: `k_wortsuche_w8.py` (`_out.txt`, Wörter in `_woerter.json`), `k_suche_bis8_out.txt`, Wolfram-Gegenprobe
`k_wortsuche_w8_b.wl` (`_b_out.txt`).

**Die Engine.**
- Exakt ohne Rundung: Mit N = X(e_i) ± X(e_j) hat A = N/√2 die Eigenwerte von A² gleich 0, −1, −2, daher Q = M₀ + c·M_c + s·M_s mit Einträgen in Z[√2]/16,
  c = cos θ, s = sin θ, θ = π/√2. Ein Wort der Länge n ist ein trigonometrisches Polynom vom Grad ≤ n in θ. Weil e^{iθ} transzendent ist (Gelfond–Schneider),
  gilt eine Wort-Gleichung genau dann, wenn sie für jedes θ gilt; geprüft wird an 2n + 1 rationalen Kreispunkten in Python-Ganzzahlen.
- Dieselbe Rechnung modulo p (zwei Primzahlen < 2²⁴ mit √2 ∈ F_p, float64 exakt) für die Suche: Sie verliert keine Treffer, jeder Treffer wird exakt bestätigt.
- 2688 Automorphismen (vorzeichenbehaftete Permutationen), Bahnvertreter der Anfänge, Mitte-Treffen mit Tabelle der Länge 3, Ebenen-Suche h(e_x ∧ e_y) = ±e_X ∧ e_Y,
  Kürzen (frei, Vertauschungen, Guckloch), Bibliothek ganzzahliger Bausteine, Züge (Produkt, Konjugation, Drehungs-Konjugation), Strahlsuche mit
  austauschbarer Bewertung (zum Ausbau), Wolfram-Export, Befehlszeile.
- Kontrollen (Tests): W₉ bei Länge 6 (H527), kein W₈ bis Länge 8 (Punkt 62; jetzt 637 s statt etwa 8 h), 240 Sechser-Bausteine und W₈ = c W₉ c⁻¹ (Punkt 63).

**Befund (exakt).**
- Relationen der Länge 2: außer g g⁻¹ nur Q_L(ẑ)^{±1} Q_R(ẑ)^{±1} = Q_R(ẑ)^{±1} Q_L(ẑ)^{±1} (L(x), R(x) vertauschen, die Sedenionen sind flexibel) und
  Q_L(ẑ)² = Q_R(ẑ)⁻² (die Halbdrehung Q_L Q_R aus Punkt 60 quadriert zu 1).
- Ganzzahlige Bausteine: Wörter der Länge 2 geben 85 verschiedene Vorzeichen-Permutationen (die 84 Halbdrehungen und 1), Länge 3 keine neuen,
  Länge 4 insgesamt 11 510 (vollständig); die gespiegelten Sechser bringen 140 weitere (zusammen 11 650).
- **W₈ hat ein Wort der Länge 16.** Im Wort c·W₉·c⁻¹ aus Punkt 63 endet W₉ mit Q_R(e₁ − e₁₀) und c⁻¹ beginnt mit dessen Inversem; das Paar fällt weg.
  Wolfram symbolisch exakt.
- In der Familie h·u·h⁻¹ (u ein zyklisch gedrehtes Wort der Länge 6 für W_k^{±1}, k ≠ 8, also die Viertel-Drehung in der Ebene r⁻¹(e₀ ∧ e_k); alle 560
  Bahnvertreter, 76 verschiedene Ebenen) braucht der Konjugator mindestens Länge 5 (vollständig bis 5 gesucht): 30 Ebenen haben einen der Länge 5, 46 keinen
  bis Länge 5. Alle 864 880 Kandidaten haben nach dem Kürzen Länge 16. In dieser Familie ist 16 also das Kürzeste; ein zweites, anders gebautes Wort der Länge 16
  ist Wolfram-bestätigt.
- Die kürzeste Länge für W₈ liegt damit zwischen 9 und 16. Kürzer ginge nur mit einem Wort, das nicht von der Form „Konjugator · Drehwort der Länge 6 ·
  Konjugator⁻¹“ ist (z. B. eine Viertel-Drehung in einer schiefen Ebene mit einem Wort kürzer als 6, oder ein ganz anderer Aufbau). Länge 9 vollständig
  wäre mit der Engine etwa 336-mal Länge 8 (ca. 60 h auf einem Kern, über `--von/--bis` auf Actions-Jobs verteilbar).

Einordnung: Werkzeug und Kürzung, kein neuer Strukturbefund über Punkt 63 hinaus. Seed-Liste gleich (6/1/8).

## 68. Der Weg zu e₈ als Tunnelweg (Test H530)

Marc 19:08 UTC („könnte es sein, dass die Natur diese Punkte nur wählt, wenn alle anderen Verbindungen zu sind?“; 19:09 „nach der Veröffentlichung“): Test H530,
Ordner `tunnel_e8_h530/` (Vorab d4cd17e, k762, Gegenprobe Wolfram). Ergebnis **trägt** (nach Vorab-Regel, mit Einschränkungen).
- Aufbau wie H529 (Klasse B, e₈ Kern-Sonde, 122 Treffer, Δ = π/2). An jedem Takt wählt eine gesetzte Regel unter „kein Takt“, den 14 gewöhnlichen Drehungen W_k
  (k ≠ 8, Wortlänge 6) und W₈ (Wortlänge 16) die Option mit dem größten J am nächsten Takt; keine Kosten nach Wortlänge.
- Alle offen: W₈ in 0 % der Läufe gewählt. 7, 11, 13, 14 gesperrt: 11 %, 34 %, 72 %, 100 %; alle gesperrt hält W₈ J im Median 0,98 länger (2,40 → 3,39).
  Gleich mit Nebenregel, Δ = π/4 und mit cosh η bzw. γ_L skalierter Schwelle. T-Lesart: bei Δ = π/2 leer (Lauf endet vor dem ersten Takt), bei Δ = π/4 dasselbe Muster.
- Einschränkungen: W₈ liegt am ersten Takt auf Rang 5–11 von 16 (nie unter den besten vier, immer vor „kein Takt“), ist also ein mittlerer Weg, kein letzter Ausweg.
  Als stetige Kopplung läuft e₈ immer mit (Durchsatz gleich in allen Stufen; bei gesperrten Kanten oben–unten wird e₈ zum Abfluss). WKB-Form nicht vorhanden
  (jede Teildrehung wird gewählt, keine mit S_E fallende Häufigkeit).
- Nachträglich: Die Wahlregel hält mit allen Wegen offen J in 59 % bis t = 8 (fester Takt H529: 0 %). Die Teildrehung R₈(α) allein hält J bei α ≈ π/4 (5π/32–9π/32) in
  61–71 % bis 8, bei α = π/2 nie.

Einordnung: Die Tunnel-Lesart trägt in der Takt-Form als Reihenfolge der Wege, nicht als WKB-Gesetz. Wahlregel und Δ gesetzt. Seed-Liste gleich (6/1/8), OP5 offen.

## 69. Teildrehung um 45° im Kern-Paar (Erkundung, ohne Vorab-Notiz, nach H530)

Marc 21:38 UTC (Karte „45°-Teildrehung erkunden“). Ordner `teildrehung_45/` (`k_teildrehung45.py`, `k_teildrehung45_c.py`, Gegenprobe Wolfram `k_teildrehung45_b.wl`).
- **Exakt (Python und Wolfram):** Das Kern-Paar zerfällt unter 45° in zwei Kanäle. d₊ = (e₈ − e₀)/√2 koppelt in S nur an die obere Hälfte (je √2, unten 0),
  d₋ = (e₈ + e₀)/√2 nur an die untere (je −√2, oben 0). Grund: Zeile e₀ ist gleichförmig −1, Zeile e₈ hat das τ-Muster (H514). Die Teildrehung R₈(π/4) bildet
  e₈ auf d₊ und e₀ auf d₋ ab, dreht das Kern-Paar also genau in diese Kanäle.
- **Ein einzelner Takt** R₈(α) bei t = ½ + π/2, danach nichts: J bleibt bis t = 8 positiv im Fenster α = 0,14π … 0,33π (Anteil ≥ halbes Maximum), am meisten bei
  α = 0,20π (72 %). Der beste Winkel je Lauf liegt im Median bei 0,24π (≈ 43°). Bei α ≤ 0,10π und α ≥ 0,40π hält kein Lauf bis 8 (α = π/2 = W₈: Median 3,39).
- **Die Kanal-Lage am Takt erklärt das Fenster nicht allein:** Der Winkel, der den Kern ganz in den oberen Kanal dreht, liegt im Median bei 0,10π (Korrelation mit dem besten
  Winkel 0,52), und der Anteil im unteren Kanal ist bei Erfolg kaum kleiner (0,46 gegen 0,50). Die Wirkung hängt also an Phasen mit den Sonden, nicht nur am Gewicht.
- **Takt an jedem Takt** (R₈(α) wiederholt, Δ = π/2): kein Lauf bis 8 für irgendein α; Fenster verschoben (Median 6,7 bei α ≈ 0,17–0,19π). Wiederholen hebt den Effekt auf
  (wie die Takt-Folge in H529).
- **Start schon im Kanal** (Kern-Anteil auf d₊, d₋, e₀, e₈ statt nur e₈, ohne Takt): d₊ gibt keinen einzigen Treffer der Start-Kriterien, d₋ 74 (Median 1,96),
  e₀ 66 (1,91), e₈ 122 (2,40). Der obere Kanal hilft also nur als späte Drehung, nicht als Startlage.
- **T-Lesart** (Δ = π/4, fester Takt): R₈(−π/4) verlängert (Median 4,04), R₈(π/4) nicht (1,92); der Kanal wechselt mit der Besetzungsumkehr die Seite, wie erwartet.

Einordnung (Erkundung): Exakt ist nur die Kanal-Zerlegung des Kern-Paars unter 45° (d₊ oben, d₋ unten), sie ist die 45°-Lage des Kerns aus H290/H380 in der Sprache der
Zeitmatrix S. Dass gerade ein einzelner Takt um ≈ 40° den Pfeil hält, ist numerisch und nicht hergeleitet; Takt-Zeitpunkt, Δ und Anzahl der Takte sind gesetzt. Seed-Liste gleich (6/1/8), OP5 offen.

## 70. Warum der Kern-Anteil die Rolle von S_A und S_B tauscht (Erkundung, ohne Vorab-Notiz, nach Runde v5-r41)

Marc 21:48 (Karte „Warum kippt der Kern-Anteil?“). Ordner `kern_kipp/` (`k_kern_kipp.py`, Gegenprobe Wolfram `k_kern_kipp_b.wl`).
- **Zerlegung (numerisch):** J lässt sich nach dem Kern-Anteil θ ordnen: J = J₀ + J₁ + J₂. J₀ = D_A + D_B ist frei von θ. J₁ = 2cs Re(e^{iφ} x_B) ist linear in θ, der Kreuzterm zwischen B-Spalte und e₈-Spalte. J₂ ist quadratisch in θ.
  - Vor dem Takt trägt J₁: die Treffer-Auswahl (J, H, ä > 0 bei t = ½) legt φ so, dass J₁ > 0.
  - Nach dem Takt bleibt J₁ genau bei S_B = −1 positiv (+0,010 bis +0,012). Bei S_B = +1 wird J₁ klein oder negativ.
  - J₀ ist in den Klassen (−1, +1) und (+1, −1) etwa gleich groß (+0,013 bzw. +0,014) und entscheidet daher nicht. J₂ ist klein.
  - Ohne Kern-Anteil (θ = 0) bleibt nur J₀, dann entscheidet S_A (Punkt 66). Mit θ ≈ 0,13 ist J₁ ≈ 0,01 so groß wie J₀, und sein festes Vorzeichen setzt sich durch.
- **Führende Ordnung ohne C/t³ (exakt, Wolfram):**
  - Bis zum ersten Takt dreht der Fluss jede Spalte um ein Viertel (A = S/√15, A² = −1).
  - Darauf wirkt W_k als Spiegelung: Bei S[e_k, e_X] = −1 kippt das Vorzeichen von e₀, bei +1 das von e_k. Für e₈ ist S[e_k, e₈] = +1 für alle k.
  - Der Kreuzterm nach dem Takt (s = Zeit seit dem Takt):
    - ohne Takt (−1 − cos 2s + √15 sin 2s)/120: wechselt das Vorzeichen;
    - S_B = +1: (19 − 49 cos 2s + 17√15 sin 2s)/1800: wechselt das Vorzeichen (Amplitude ≈ 82,1 > 19);
    - S_B = −1: (−79 − 11 cos 2s − 9√15 sin 2s)/1800: nie null (Amplitude √1336 ≈ 36,6 < 79).
  - Geprüft für alle k und B (Abweichung 7·10⁻¹⁷).
- **Takt-Folge (ohne C):** Bei S_B = −1 bleibt das Vorzeichen des Kreuzterms nach Takt 1, 2 und 3 fest und wechselt erst im vierten Intervall, ab t = ½ + 4·π/2 = 6,78. Das ist genau die obere Stufe der t₀ (6,78–6,95). Bei S_B = +1 wechselt es schon im ersten Intervall.

Einordnung: Der Takt mit S_B = −1 wirkt auf die Interferenz zwischen Kern und Sonde wie ein Gleichrichter. Aus einer schwingenden Kopplung wird für drei Takte eine mit festem Vorzeichen. Das erklärt, warum mit Kern-Anteil S_B entscheidet und wo die obere Stufe endet. In führender Ordnung ist das exakt, der volle Lauf mit C bestätigt es nur numerisch. Warum der CD-Partner trotz positivem J₁ sperrt, liegt an J₀; die Partner-Kurve allein fällt früh. Seed-Liste gleich (6/1/8), OP5 offen.

## 71. Die Wahlregel hält den Zeitpfeil (Test H531)

Marc 21:47 UTC (Karte „Wahlregel als Pfeil testen“). Test H531, Ordner `wahlregel_pfeil_h531/` (Vorab 7f2d8c9, k763, Gegenprobe Wolfram). Ergebnis **trägt**.
- Neue Saat 531 (131 Treffer), an jedem Takt wählt die Regel aus H530 unter „kein Takt“ und W₁ … W₁₅ die Option mit dem größten J am nächsten Takt.
- Δ = π/2: 57,3 % der Läufe bleiben bis t = 8 positiv (Zufallswahl 2,4 %, fester Takt H529 0 %); Δ = π/4: 97,7 % (Zufall 1,5 %). Bis t = 16 bleibt derselbe Anteil positiv.
- Nur W₉ … W₁₅ als Optionen: 100 %. T-Lesart (Δ = π/4): 45 % gegen 0,6 %.

Einordnung: Eine kurzsichtige Wahl unter den Drehungen durch die Zeit hält den Pfeil; Regel und Δ sind gesetzt, „die Natur wählt so“ ist Lesart. Seed-Liste gleich (6/1/8), OP5 offen.

## 72. Takt nur bei J = 0 (Test H532)

Marc 22:08 UTC (Karte „Takt nach Regel“; die Karte nannte noch H531, die Nummer war vergeben). Test H532, Ordner `takt_nach_regel_h532/` (k764, Gegenprobe Wolfram). Ergebnis **widerlegt**.
- **Regel:** kein Raster, keine Vorausschau. Der Lauf läuft stetig, und nur wenn J auf null fällt, wird W_k angewandt (festes k je Lauf).
- **Saat 532 (129 Treffer):** bis t = 8 bleiben je k nur 20–28 % positiv, Median t₀ 2,8–3,7. Weder K1 (≥ 30 %) noch K2 (Median ≥ 6) ist erfüllt.
- **Erster Takt:** Er hebt J bei S[e_k, e_B] = −1 immer (387/387), bei +1 nur in 10 % der Fälle (Muster aus Punkt 65/70).
- **Wahl bei J = 0:** Wird das k mit dem größten Sprung gewählt, ohne Vorausschau, bleiben 100 % bis 8, nachträglich auch bis 32. Dafür reichen im Median 5 Takte, danach wird J nicht mehr null. Mit nur einer Hälfte wählbar (k = 9–15 oder 1–7) sind es nur 21–28 %.

Einordnung: Den Pfeil hält die Wahl unter beiden Hälften, nicht das Raster und nicht der Zeitpunkt. Bei Takten an den Nullstellen fällt die gesetzte Taktlänge Δ weg; gesetzt bleibt die Wahlregel. Seed-Liste gleich (6/1/8), OP5 offen.

## 73. Eine lokale Regel mit festem Takt hält den Pfeil nicht (Test H533)

Marc (Karte „Regel ohne Vorausschau suchen“ nach H531). Test H533, Ordner `regel_lokal_h533/` (Vorab f1950b38, k765, Gegenprobe Wolfram). Ergebnis **widerlegt**. (Punkt 72 = H532 im parallelen Thread.)
- Neue Saat 533 (134 Treffer). Hauptregel R1: an jedem Takt die schwerste untere Sonde in den Kern drehen. Δ = π/2 und π/4: 0 % bis t = 8 (Wahlregel mit Vorausschau 56 % bzw. 98 %, Zufall 2 %).
- Exakt: ein Takt W_k ändert J sofort um ±(w_k − w₀)/4. Nebenregeln: größter Sprung von J 37 % (π/2) und 0 % (π/4), größte Steigung 17 % und 0 %.
- Nachträglich: die Vorausschau nimmt oft einen Verlust im Augenblick in Kauf (π/4: 44 % der gewählten Takte senken J sofort).

Einordnung: Gewichte, Sprung und Steigung im Augenblick des Takts sehen die Phase der schnellen Schwingung nicht (Punkt 50). Mit festem Takt braucht die Wahl die Vorausschau; der Auslöser „J = 0“ aus H532 (Punkt 72) ist der lokale Weg. Seed-Liste gleich (6/1/8), OP5 offen.

## 74. Eine helfende Drehung an jeder Nullstelle hält den Pfeil (Test H534)

Marc 22:20 UTC (Karte „Wahl bei J = 0 blind“; die Karte nannte H533, die Nummer war vergeben, Punkt 73 = H533 des Tunnel-Threads). Test H534, Ordner `wahl_bei_null_h534/` (k766, Gegenprobe Wolfram exakt gleich). Ergebnis **trägt**.
- **Regel:** An jeder Nullstelle von J wird das k ∈ {1, …, 15} mit dem größten J nach W_k gewählt. Es gibt kein Raster und keine Vorausschau.
- **Neue Saat 534 (126 Treffer):** Alle Läufe bleiben bis t = 8 und bis 32 positiv. Dafür reichen im Median 5 Takte (höchstens 14), der letzte liegt spätestens bei t = 11,7. Mit nur k = 9–15 sind es 27 %.
- **Nebenbefund:** Eine zufällige helfende Drehung (ΔJ > 0) wirkt genauso (100 %). Es kommt also auf den Zeitpunkt an, nicht auf die Güte der Wahl.
- **Bedingung:** Ein Takt hilft genau dann, wenn τ_k(|u₀|² − |u_k|²) > 0 ist. Mit beiden Hälften wählbar gibt es fast immer eine solche Sonde.

Einordnung: Die Regel „an jeder Nullstelle eine helfende Drehung durch die Zeit“ ist gesetzt. Δ und Vorausschau fallen weg. Warum J nach endlich vielen Takten nicht mehr null wird, ist nachträglich gefunden und ungeprüft. Seed-Liste gleich (6/1/8), OP5 offen.

## 75. Warum J nach endlich vielen Takten hält (Erkundung, ohne Vorab-Notiz, nach H534)

Marc 22:51 UTC (Karte „Warum J nach 5 Takten hält“). Ordner `j_haelt/`.
- **Exakt:** Unter S allein gilt J(t) = a + b cos 2t + c sin 2t. J bleibt für immer positiv genau dann, wenn der Rand m = a − √(b² + c²) > 0 ist.
- **Mittelwert:** a = u† C̄ u mit C̄ = (C − A C A)/2. C̄ vertauscht mit A und hat Spur 0. Die Eigenwerte sind ±√105/60 (je 6-fach) und ±√(105/2)/60 (je 2-fach), Wolfram exakt. Haar-Zufallszustände liegen zu 13 % im Kegel m > 0.
- **Numerisch (Saat 534, Regel aus H534):** Am Start ist m < 0 für alle Läufe, bei t = 32 ist m > 0 für alle. Auf jeden Takt mit m > 0 danach folgt kein weiterer (125/125).
- **Was der Takt tut:** Er hebt m nur in 49 % der Fälle; er macht J positiv und würfelt den Rand neu. C/t³ verschiebt m zwischen den Takten kaum.

Einordnung: Der Pfeil hält von selbst, sobald ein Takt den Zustand in den Kegel m > 0 setzt. Die Regel aus H534 sucht diesen Kegel durch Wiederholen; daraus kommen die etwa 5 Takte. Seed-Liste gleich, OP5 offen.

## 76. Kein Coleman-Bounce im Kern-Paar (Erkundung, ohne Vorab-Notiz, nach Runde v5-r44)

Marc (Karte „Coleman-Bounce rechnen“). Ordner `coleman_bounce/`. Als Erkundung geführt: Die Antwort steht aus der Struktur vor der Rechnung fest.
- **Exakt:** Bei eingefrorenem t gilt unter e^(−Hτ) d⟨H⟩/dτ = −2 Var H ≤ 0; ⟨H⟩ fällt monoton, eine Rückkehr (Bounce) gibt es nur für stationäre Eigenzustände. Der Lauf ist linear und hat kein falsches Vakuum.
- **Kern:** C ist auf dem Kern null; die Kern-Wirkung bleibt auch mit ausintegrierten Sonden eine hermitesche 2×2-Matrix, V auf der Kern-Kugel hat genau ein Minimum. Euklidisch wächst der Anteil von e₈ wie sinh(τ/√15)/√cosh(2τ/√15) gegen 1/√2, kein e^(−B).
- **Λ:** Die Laufzeit hat keine Skala; ablesbar ist nur Λ_eff·t² = 3(Ht)², am de-Sitter-Augenblick 1/3, und der ist Datenwahl (Punkt 48).

Einordnung: Ein Bounce bräuchte eine nichtlineare Rückwirkung (etwa a³ = J/t als Feld mit eigener Gleichung), die nicht im Bestand steht. Λ bleibt Eingabe, Seed-Liste gleich (6/1/8), OP5 offen.

## 77. C/t³ im Kreuzterm: die Stufe bei 6,78 folgt aus der führenden Ordnung (Erkundung, ohne Vorab-Notiz, nach Punkt 75)

Marc 23:23 UTC (Karte „C/t³ im Kreuzterm“). Ordner `kreuzterm_c/`.
- **Erste Ordnung exakt:** Je Intervall gilt u = R(s)(1 + δ) u_a mit δ = −i[C̄ I₀ + B̃ I_c + D̃ I_s]. Dabei ist C̄ der Mittel-Operator aus Punkt 75. I_c und I_s sind geschlossen in Ci/Si (Wolfram).
- **Ab dem ersten Takt:** C/t³ ist an den Takten nur noch 0,03 bis 0,001. Lässt man C weg, verschiebt sich t₀ im Median um 0,003. Mit erster Ordnung sind es 10⁻⁴. Die Zuordnung zur oberen Stufe stimmt zu 99,9 %.
  - Die obere Stufe liegt exakt bei 6,73–6,95, im Median 0,02 nach dem vierten Takt.
- **Vor dem ersten Takt** (C/t³ bis 2) liegt fast die ganze Wirkung von C. Das reine Modell aus Punkt 70 trifft die Zuordnung zu 92 %, mit erster Ordnung zu 98 %.

Einordnung: Die Stufe ist ein Effekt der führenden Ordnung (Gleichrichter aus Punkt 70). C/t³ wählt nur den Zustand, mit dem der Lauf in den ersten Takt geht. Seed-Liste gleich, OP5 offen.

## 78. Warum der Anteil im Kegel nach Takt 6 auf ≈ 80 % springt (Saat 534: 82 %) (Erkundung, ohne Vorab-Notiz, nach Punkt 77)

Marc (Karte „Warum 82 % nach Takt 6“). Ordner `takt6_sprung/`. Frage aus Punkt 75.
- **Echt, kein Stichproben-Effekt:** In sechs Saaten (774 Läufe, Regel aus H534) liegt der Zustand nach Takt 6 in 74–84 % im Kegel m > 0, zusammen 0,80. Takt 3–5: 21 / 21 / 37 %.
- **Schwall in einer Senke von J:** Takt 1 und 2 liegen bei t ≈ 2,41 und 4,00. Takt 3–6 folgen dicht bei t ≈ 4,70 / 4,80 / 4,98 / 5,38 (Abstände 0,14–0,33).
- **m wird aufgebaut:** Takt 1 und 2 senken m immer (r wird tiefer). Takt 3 hebt m in 100 %, Takt 4 in 76 %, Takt 5 in 42 %, Takt 6 in 97 %.
- **Feste Muster:** K = dasselbe k wie Takt 1, O = obere Hälfte, U = andere untere. Häufig sind KKU (164), KKOKOU (128), KKOUO (110), KKUO (90), KKKOOK (71). Die Läufe bis Takt 6 gehören meist zu KKOKOU und KKKOOK, die mit Takt 6 enden.
- **Phase allein reicht nicht:** Bei gleicher Phase (t − ½) mod π ∈ [1,18; 1,57) ist die Rate für Takt 3 86 %, für Takt 4 38 %, für Takt 5 25 %.
- **Gegenprobe:** Wolfram prüft an einem Zustand vor Takt 6 die Wahl des k, J(t) = a + b cos 2t + c sin 2t und m (gleich bis 10⁻¹⁵).

Einordnung: Der Sprung ist das Ende der zwei häufigsten Takt-Muster der Wahlregel, nicht eine Eigenschaft der Zahl 6. Warum die Regel genau diese Muster erzeugt, ist nicht hergeleitet (numerisch). Register v5.12.0 unverändert, Seed-Liste gleich, OP5 offen.

## 79. Eine gezielte Drehung trifft den Kegel m > 0 meist in einem Takt (Test H535)

Marc (Karte „Kegel m > 0 gezielt treffen“ nach Punkt 76). Test H535, Ordner `kegel_gezielt_h535/` (Vorab 42ed3a91, k767, Gegenprobe Wolfram). Ergebnis **trägt teilweise**.
- Saat 535 (146 Treffer). An der ersten Nullstelle von J trifft in 58,9 % mindestens ein W_k den Kegel m > 0 (K1 erfüllt); mit freiem Winkel R_k(α) in 90 %.
- Regel R_m (größtes m nach W_k): 65 % bis t = 32, dann im Median nach 1 Takt (R* aus H534: 100 %, 5 Takte). K2 (≥ 90 %) nicht erfüllt: Findet R_m kein W_k mit m > 0, wählt sie W₈, das J = 0 lässt, und der Lauf endet.
- Nachträglich: Mit der Bedingung J > 0 (größtes m unter helfenden Drehungen) 100 % auf Saat 535 und 534, im Median 1 Takt.

Einordnung: Die fünf Takte aus H534 folgen aus der Regel „größtes J“, nicht aus dem Lauf; wer auf m zielt, braucht meist einen Takt. Regel und Erzeuger bleiben gesetzt. Seed-Liste gleich (6/1/8), OP5 offen.


## 80. Gezielt auf m unter helfenden Drehungen: hält auf frischen Daten in ein bis zwei Takten (Test H536)

Marc (Karte „Regel R_m′ blind prüfen“ nach H535). Test H536, Ordner `rm_strich_blind_h536/` (k768). Die Regel stammt nachträglich aus H535; blind ist nur die Saat.
- Saat 536 (105 Treffer): R_m′ (größtes m unter den W_k mit J > 0 danach) hält J bis t = 32 in 100 %, Median 2 Takte, genau ein Takt 48,6 % (K1, K2 erfüllt, trägt).
- Zufällige helfende Drehung ebenfalls 100 %, aber Median 4 (höchstens 27); R* aus H534 Median 5. Saat 537: 100 %, Median 1, ein Takt 61 %.

Einordnung: Das Ziel m verkürzt den Weg in den Kegel; dass jede helfende Drehung hält, bleibt (H534). Regel gesetzt, Seed-Liste gleich (6/1/8), OP5 offen.

## 81. Muster der Wahlregel: Gewichtsvergleich, Start-Sonde B und Vorzeichen S[A, B] (Erkundung, ohne Vorab-Notiz, nach Punkt 78)

Marc (Karte „Muster der Wahlregel herleiten“). Ordner `wahl_muster/`.
- **Exakt (Wolfram symbolisch):** Am Takt W_k gilt ΔJ = τ_k (w₀ − w_k)/4, w_i = Zeilengewicht.
  - Die Regel aus H534 ist ein Gewichtsvergleich. Ist w₀ > (min w_oben + max w_unten)/2, dreht sie e₀ in die leichteste obere Sonde, sonst holt sie die schwerste untere nach e₀.
  - Das trifft 1839 von 1845 Takten; der Rest sind Gleichstände.
- **Reines S-Modell genügt:** Ab Takt 1 genügen die Drehung exp(A s) und die Gewichtsregel. Sie geben dasselbe Muster in 362 von 377 Läufen (96 %).
- **Takt 1 und 2 = W_B:** Gedreht wird die untere Start-Sonde B (125 von 126). Zweimal W_B ist der Umlauf H_S (−1 auf (e₀, e_B)).
- **Zwei Familien:**
  - S[A, B] = −1: KKOKOU, KKKOOK, KKKOK; K kehrt zurück.
  - S[A, B] = +1: KKU, KKOUO, KKUO; kein K mehr.
- **Kern-Anteil θ:** Innerhalb einer Familie ordnet θ die Muster, z. B. KKU → KKUO → KKOUO bei steigendem θ. Die Läufe bis Takt 6 (Punkt 78) sind vor allem S[A, B] = −1 bei mittlerem θ.

Einordnung: Exakt ist die Wahl als Gewichtsvergleich. Familien und θ-Ordnung sind numerisch gezeigt (774 Läufe, sechs Saaten), ihre Grenzen nicht hergeleitet. Register v5.12.0 unverändert, Seed-Liste gleich, OP5 offen.

## 83. Warum S[A, B] die Familie wählt: Symmetrie, drei Bahnen der Startpaare (Erkundung, ohne Vorab-Notiz, nach Punkt 81)

Marc (Karte „Warum S[A,B] die Familie wählt“). Ordner `familie_sab/`. Punkt 82 gehört dem Tunnel-Thread.
- **Exakt (Wolfram):** Die 21 Symmetrien von S und C (Gruppe 7:3, Punkt 66) bilden jedes W_k auf ein W_k′ ab. Der ganze Lauf ist damit äquivariant; numerisch gilt das in 40 von 42 Läufen, die 2 übrigen sind exakte Gleichstände der Wahl.
- **Drei Bahnen** der 49 Startpaare (A, B):
  - 21 Paare mit S[A, B] = −1;
  - 7 CD-Paare (A ⊕ B = 8) mit S[A, B] = +1;
  - 21 übrige Paare mit S[A, B] = +1.
  Von der Start-Klasse bleibt also nur S[A, B] und „CD-Partner oder nicht“ übrig. Grund: Der Stabilisator von B ist ℤ₃, seine Bahnen sind die Vorzeichen-Klassen von S[B, ·] (Punkt 66).
- **Muster je Bahn (774 Läufe):**
  - S = −1: K kehrt in 91 % zurück (KKOKOU, KKKOOK, KKKOK).
  - CD-Paare: 15 % (KKOUO, KKOUOO).
  - S = +1 übrig: 1 % (KKU, KKUO, KKOUO).
- **Gegenversuch Richtung:** Nur Takt 1 oder nur Takt 2 als W_B⁻¹ heben sich auf statt H_S zu geben; jeder Lauf endet dann nach 2–3 Takten, in beiden Familien gleich. Beide als W_B⁻¹ (= H_S wie vorher) erhalten die Familie −1 (98 %). Ein Umlauf-Vorzeichen allein erklärt die Familien nicht.
- **Ohne C ab t = ½** wird die Trennung schwächer (63 % gegen 24 %).

Einordnung: Exakt ist, dass von der Start-Klasse nur die Bahn zählt und S[A, B] sie (mit „CD-Partner“) benennt. Welche Bahn welches Muster gibt, ist numerisch. Register v5.12.0 unverändert, Seed-Liste gleich, OP5 offen.

## 85. Hin- und Rückdrehung: W_B, dann W_B⁻¹ bringt zwei Bahnen mit dem zweiten Takt in den Kegel (Erkundung, ohne Vorab-Notiz, nach Punkt 83)

Marc (Karte „Hin- und Rückdrehung untersuchen“). Ordner `hin_rueck/`. Die Punkte 82 und 84 gehören dem Tunnel-Thread.
- **Numerisch:** Takt 2 als W_B⁻¹ statt W_B (gleiches k, gleiches ΔJ) setzt den Zustand in 87 % der 377 Läufe schon mit Takt 2 in den Kegel m > 0 (t ≈ 4,03). Die Regel aus H534 braucht dafür im Median 5 Takte.
  - Je Bahn: S[A, B] = −1 154/155, S[A, B] = +1 171/173, CD-Paare 0/49.
  - Das reine S-Modell ab Takt 1 gibt dasselbe.
  - Der Zustand ist nicht der ungestörte (Überlapp 0,48).
- **Exakt (Wolfram):** W_B⁻¹ = W_B·H_S, also W_B x = P + Q und W_B⁻¹ x = Q − P mit P in der Ebene (e₀, e_B).
  - J danach ist gleich.
  - m_ε = a₀ + εX/2 − √((b₀ − εX/2)² + (c₀ + εY)²) mit den Kreuztermen X = 2 Re⟨AP, C AQ⟩ und Y.
- **Warum:** X < 0 in 99–100 % (numerisch, nicht hergeleitet). Mit W_B⁻¹ steigt a um |X|/2.
  - Bahnen S = ±1: |X|/2 ≈ 0,03–0,04 reicht, m > 0 in 100 % (mit W_B 1 %).
  - CD-Paare: Der Ausschlag ist zu groß (0,14 gegen a₀ 0,04).

Einordnung: Bei gleichem ΔJ ist die Richtung des Takts frei und wirkt nur über das Vorzeichen des Kreuzterms X. Das passt zu H536 (Median 2 Takte). Register v5.12.0 unverändert, Seed-Liste gleich, OP5 offen.

## 86. Warum X fast immer negativ ist: die Startphase des Kerns (Erkundung, ohne Vorab-Notiz, nach Punkt 85)

Marc (Karte „Warum X fast immer negativ ist“). Ordner `kreuzterm_x/`. Die Punkte 82 und 84 gehören dem Tunnel-Thread.
- **Exakt (Wolfram):** X = 4 Re⟨P, C̄ Q⟩ mit C̄ = (C − ACA)/2. C̄ vertauscht mit A. Zeile e₀ von 60·C̄: −7 bei e₈, sonst ±½.
- **Numerisch:** Der Hauptbeitrag ist −(7/15)·Re(P₀* Q₈) in der Spalte mit e_B und e₈. Er ist negativ in 99–100 % (Median −0,10).
- **Exakt:** Am Start gilt J′(T₀) = −S[B, 8]·Re(u_B* u₈)/(2√15) mit S[B, 8] = +1 für alle unteren B. Die Startauswahl H > 0 verlangt damit cos φ < 0: Der Kern läuft gegenphasig zur unteren Sonde.
- **Numerisch:** Das Vorzeichen läuft über die ersten zwei Takte durch (Start −, vor Takt 1 +, nach Takt 1 −, vor Takt 2 −, nach Takt 2 +). Start- und X-Vorzeichen stimmen in 99–100 % überein.

Einordnung: X < 0 ist kein Gesetz der Dynamik, sondern die von der Startauswahl gesetzte Phase des Kern-Anteils, übertragen über die Kopplung e₀–e₈. Die Übertragung über zwei Takte ist numerisch, nicht hergeleitet. Register v5.12.0 unverändert, Seed-Liste gleich, OP5 offen.

## 87. Gegenprobe mit gespiegelter Startphase: Hauptterm kehrt um, X nicht (Erkundung, ohne Vorab-Notiz, nach Punkt 86)

Marc (Karte „Gegenprobe mit cos φ > 0“). Ordner `gegenprobe_phase/`. Gleiche 377 Starts, Kern-Anteil gespiegelt (cos φ → −cos φ; zusätzlich φ → φ + π).
- **Start:** Keiner erfüllt H > 0. J fällt vom Start weg, der erste Takt kommt bei t ≈ 1,0 statt 2,42.
- **Numerisch:** Der Hauptterm −(7/15)·Re(P₀* Q₈) wird positiv (72–81 %), aber klein (+0,035 statt −0,10). Der Rest dreht mit und überwiegt. X bleibt in den Bahnen S = ±1 negativ (100 %), nur bei den CD-Paaren positiv (79 %).
- **Mit der Regel aus H534:** Am zweiten Takt wählt sie meist ein anderes k (84 %). Nach zwei Takten liegt der Zustand in 76 % im Kegel (W⁻¹ desselben k 8–19 %). J hält immer bis 32.

Einordnung: Die Startphase legt den Hauptterm fest, nicht allein X. Die Rückdrehung aus Punkt 85 gehört zu den Treffern mit H > 0; ohne diese Auswahl nimmt die Regel einen anderen Weg und trifft den Kegel schon mit dem gewählten Takt. Numerisch, nicht hergeleitet. Register v5.12.0 unverändert, Seed-Liste gleich, OP5 offen.

## 88. Warum der Rest X negativ hält: Spalte 1 und die Takt-Zeiten (Erkundung, ohne Vorab-Notiz, nach Punkt 87)

Marc (Karte „Warum der Rest X negativ hält“). Ordner `rest_x/`.
- **Numerisch:** Bei gespiegelter Phase heben sich in Spalte 2 (Start e_B, e₈) Hauptterm (+0,035) und die übrigen Einträge (−0,03) fast auf. Es entscheidet Spalte 1 (Start e_A): −0,016 / −0,017 für S = ±1 (100 % negativ), +0,007 für CD.
- **Struktur:** Die Spalten laufen getrennt, gekoppelt nur über die Takt-Zeiten. Spalte 1 hängt nur von (A, B), t₁ und s ab, nicht von der Startphase.
- **Numerisch:** Ihr Vorzeichen hängt an den Zeiten. Bei t₁ ≈ 1,0, s ≈ 0,75 (gespiegelt) und t₁ ≈ 2,42, s ≈ 1,59 (Original) ist sie negativ für S = ±1, bei t₁ = 1,0 und s ≥ 1,2 wäre sie positiv.
- **Exakt (Wolfram):** Über gleichverteilte Drehwinkel gemittelt: −227/13500 (S = −1), −193/13500 (CD, S = +1).

Einordnung: X hat zwei Quellen, die Startphase in Spalte 2 und Bahn plus Takt-Zeiten in Spalte 1 (im Mittel leicht negativ). Das negative Vorzeichen bei gespiegelter Phase ist numerisch an die Zeiten gebunden, nicht hergeleitet. Register v5.12.0 unverändert, Seed-Liste gleich, OP5 offen.

## 89. H537: Richtung des zweiten Takts aus Startphase und Bahn (trägt teilweise)

Marc (Karte „Kegel-Regel mit beiden Quellen“). Ordner `kegel_richtung_h537/`, k769, Vorab ba25c93, blind auf Saat 541.
- **Regel R_dir (gesetzt):** Regel aus H534, nur am zweiten Takt W_k⁻¹ statt W_k, wenn der Start Re(u_B* u₈) < 0 hat, kein CD-Paar ist und k gleich bleibt.
- **Urteil trägt teilweise (2 von 3):** K1 knapp verfehlt (74,2 % im Kegel nach Takt 2, Schwelle 75 %), K2 erfüllt (J hält immer bis 32), K3 erfüllt (Richtung bei Treffern S = ±1 105/105, bei gespiegelter Phase 77 %).
- Treffer S = ±1: 96–100 % nach Takt 2 im Kegel (H534-Regel 0 %); CD-Treffer nie; gespiegelte Phase 63–71 % (dort greift R_dir nicht ein).
- Nebenbefund Saat 542: alle drei Kriterien erfüllt (85,7 %). Wolfram-Gegenprobe eines Laufs stimmt.

Einordnung: Die Richtung des zweiten Takts ist aus Startphase und Bahn vorhersagbar. Den Kegel nach zwei Takten verfehlt die Regel nur, wo sie nicht eingreift (CD, gespiegelte Phase). Register v5.12.0 unverändert, Seed-Liste gleich, OP5 offen.

## 82. Warum „größtes m“: Maximin von J, nahe „kleinste Schwingung“ (Erkundung, ohne Vorab-Notiz, nach Runde v5-r45)

Marc (Karte „Warum m: Regel herleiten“). Ordner `warum_m/`.
- Exakt: Unter S allein ist m = a − √(b² + c²) = min_t J(t); „größtes m“ ist die Maximin-Regel (das schlechteste künftige J am größten). Umdeutung, keine Herleitung.
- Numerisch (Saat 536, 199 Takte): Wahl nach m = Wahl nach kleinster Amplitude in 62 % (erster Takt 82 %), nach größtem Zeitmittel a 24 %, nach größtem J 3,5 %. Die Regel „kleinste Amplitude“ hält gleich gut (100 %, Median 2, ein Takt 48,6 %), „größtes a“ hält auch, trifft aber seltener in einem Takt (22,9 %).

Einordnung: Kein Prinzip des Laufs selbst wählt m; zwei gleichwertige Lesarten bleiben gesetzt (Maximin, kleinste Schwingung). Seed-Liste gleich (6/1/8), OP5 offen.

## 84. Rückwirkung a³ = J/t: J erreicht 0 nicht mehr, ohne Takt (Erkundung, ohne Vorab-Notiz, nach Punkt 82)

Marc (Karte „Rückwirkung a³ = J/t rechnen“). Ordner `rueckwirkung_a3/`.
- Ansatz (gesetzt): C/t³ → C t/(λ J), also die Ablesung a³ = λ J/t aus H516 als Gleichung; λ = t₀⁴/J(t₀) (a = t am Start). Nichtlinear, hermitesch.
- Saat 536 (105 Treffer): ohne Rückwirkung J = 0 in allen Läufen (Median 2,43); mit Rückwirkung in keinem bis t = 32, J(32) > J(½) in allen. Wolfram bestätigt einen Treffer bis t = 6.
- λ = 1 (wörtlich) zu steif, nicht ausgewertet. Lesart: die Kopplung ∝ 1/J dreht die Phasen τ = ±1 so schnell, dass J nicht auf 0 fällt (Zeno-artig, nicht bewiesen).

Einordnung: Der Pfeil hält ohne Wahlregel, aber mit einer neuen Setzung (Rückwirkung und λ). Kein Bounce, kein Wert für Λ. Seed-Liste gleich (6/1/8), OP5 offen.

## 90. Rückwirkung a³ = J/t hält auf frischen Daten und bei anderer Normierung (Test H538)

Marc (Karte „Blind testen (H538)“ nach Punkt 84). Test H538, Ordner `rueckwirkung_blind_h538/` (k770, Vorab 93b79e26). Blind: Saat, Zeit bis 64, Normierungen c = ½ und 2.
- Saat 538 (148 Treffer), i u′ = [i S/√15 + C t/(λ J)] u mit λ = c · t₀⁴/J(t₀): J erreicht 10⁻⁶ in keinem Lauf, weder mit c = 1 bis t = 64 noch mit c = ½ oder c = 2 bis t = 32 (K1, K2 erfüllt, trägt). Kein Löser-Abbruch.
- Ohne Rückwirkung J = 0 in allen 148 Läufen (Median t₀ 2,40). Kleinstes J liegt im Median am Start; J am Ende überall darüber. Wolfram bestätigt einen Lauf bis t = 6 auf 6–7 Stellen.
- Nebenbefund: mit einem gemeinsamen λ für alle Läufe nur 81 % gehalten (2 erreichen 0, 26 zu steif); Saat 539 mit c = 1: 100 %.

Einordnung: Mit der Rückwirkung hält der Pfeil ohne Takt und ohne Wahlregel, robust gegen den Faktor 4 in λ, solange λ zum Startwert von J passt. Gesetzt bleiben die Rückwirkung selbst und die Normierung; die Sperre bei J → 0 ist nicht bewiesen. Seed-Liste gleich (6/1/8), OP5 offen.

## 91. Übertragung des Startvorzeichens über zwei Takte (Erkundung, ohne Vorab-Notiz, nach Runde v5-r46)

Marc (Karte „Übertragung über 2 Takte herleiten“). Ordner `uebertragung/`. Punkt 90 und H538/k770 gehören dem Tunnel-Thread.
- **Zerlegung (exakt):** Bei festen Takt-Zeiten ist der Weg linear: X₂ = cos²θ·X_aa + sin²θ·X_bb + 2 sinθ cosθ·Re(e^{iφ}κ) mit a = M e_B, b = M e₈, M = W_B R(s) W_B U(t₁). Gegen direkte Rechnung 1,4·10⁻¹¹ (374 Treffer).
- **Start (exakt, Wolfram):** J′(½) = −cosθ sinθ cosφ/(2√15), J″(½) = −sinθ[cosθ(cosφ + √15 sinφ) + 8 sinθ]/15. Die Startauswahl (J′ > 0, J″ > 0) legt φ in (0,92π, 1,5π), den dritten Quadranten (224/224 auf dem Gitter).
- **Takt-Strecke (numerisch):** An den Trefferzeiten (t₁ ≈ 2,42, s ≈ 1,59) ist X_aa ≈ −0,031 und arg κ ≈ −0,18π, in allen Bahnen gleich und für alle sieben unteren B identisch (Symmetrie). Kreuzterm < 0 für φ ∈ (0,68π, 1,68π); das Fenster enthält den ganzen Auswahlbereich, solange −0,42π ≤ arg κ ≤ 0. Kreuzterm < 0 und X₂ < 0 in 100 %.
- Karte über (t₁, s): bei frühem t₁ ≈ 1 und kurzem s kippen X_aa und arg κ (+0,9π); das ist der gespiegelte Fall aus Punkt 87.
- Wolfram-Gegenprobe (NDSolve, 30 Stellen): X_aa = −0,0310888587, κ = 0,1229133 − 0,0781497i, stimmt.

Einordnung: Die Übertragung hat zwei Teile. Die Startauswahl legt φ exakt in den dritten Quadranten; die Trefferzeiten legen die Takt-Strecke numerisch so, dass jeder zulässige Start X₂ < 0 gibt. Offen: warum t₁ und s so fallen. Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen.

## 92. Lage der Nullstellen t₁ und s (Erkundung, ohne Vorab-Notiz, nach Punkt 91)

Marc (Karte „Lage von t₁ und s herleiten“). Ordner `lage_t1_s/`.
- **t₁ exakt im reinen S-Modell:** Bei θ → 0 trägt nur der Kreuzterm e_B–e₈; (ACA)[B, 8] = 1/60 für alle unteren B ⇒ f(x) = −sin x(√15 cos x + sin x)/30 ⇒ t₁ = ½ + arccos(−¼) = 2,3235 (Wolfram).
- **Mit C:** erste Ordnung in θ J ≈ 2 sinθ cosθ Re(e^{iφ} g(t)), g(t) = ⟨U e_B, C U e₈⟩ gleich für alle B; t₁ hängt dadurch von φ ab (2,24 bei 0,92π bis 2,58 bei 1,5π), trifft den vollen Lauf auf 0,009 im Median.
- **s:** schon das reine S-Modell nach Takt 1 (Punkt 81). Bei θ = 0 im reinen S-Modell vor dem Takt: Bahn S = −1 J ≡ 0, sonst s₀ = 1,318 (exakt). Mit C bis t₁: s₀ hängt nur an t₁ und der Bahn (bei 2,42: 1,67 / 1,59 / 1,49 für S = −1 / CD / S = +1), gegen den Lauf im Median 0,006–0,038.

Einordnung: Startauswahl ⇒ φ ⇒ t₁ ⇒ (mit der Bahn) s. Exakt ist der Kern t₁ = ½ + arccos(−¼); die Verschiebung durch C und der Wert von s sind numerisch, eine geschlossene Form für g(t) fehlt. Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen.

## 93. λ aus dem Lauf bestimmen (Erkundung, ohne Vorab-Notiz, nach H538)

Marc (Karte „λ aus dem Lauf bestimmen“). Ordner `lambda_aus_lauf/`, keine H-/k-Nummer. Rückwirkung i u′ = [i S/√15 + C t/(λ J)] u, λ = c · t₀⁴/J(t₀), Saat 538.
- Exakt (Wolfram): H = (J′/J − 1/t)/3 und w_eff hängen nicht von λ ab; λ ist nur der Maßstab der Kopplung (λ → sλ ⇔ C → C/s). Kopplung stetig bei t₀ ⇔ c = 1 (L1). H stetig bei t₀ ⇔ J′(t₀) = 4J(t₀)/t₀, eine Bedingung an die Daten (J′ hängt nicht von λ ab), erfüllt nur in 2 % der Läufe.
- Numerisch: gehalten für c = ¼ bis 64 (17 von 17 bzw. 16 von 17 bis t = 16); obere Schwelle c* im Median 129 (99–196, 16 Läufe), kaum abhängig von J(½) (Korrelation 0,13); bei c = 512 fallen alle. Unter c = ¼ zu steif zum Rechnen (offen), kein beobachtetes Fallen.
- H538-Nebenbefund neu gelesen: die 81 % mit gemeinsamem λ sind 27 Abbrüche an der Rechenzeit (bis t ≈ 29 ohne J = 0) und zwei Läufe, die mit J(½) ≈ 1,4·10⁻⁶ an der Ereignisschwelle starten. Kein echtes Fallen. λ = 1 (L2) liegt bei c ≈ 0,06 im steifen Bereich.

Einordnung: Der Lauf legt λ nicht fest; L1 ist nur der stetige Anschluss der Kopplung und liegt zwei Zehnerpotenzen unter der oberen Schwelle. Die Schwelle hängt an c, daher muss λ mit 1/J(t₀) gehen. Rückwirkung und c gesetzt, kein Wert für Λ. Seed-Liste gleich (6/1/8), OP5 offen.

## 94. g(t) in erster Ordnung in C (Erkundung, ohne Vorab-Notiz, nach Punkt 92)

Marc (Karte „g(t) in erster Ordnung in C“). Ordner `g_erste_ordnung/`.
- Wechselwirkungsbild: u = R(x)w, w′ = −i m(x)w/t³, m = C̄ + D cos2x + ½E sin2x; Dyson w ≈ 1 − iF − G₂, F = C̄I₀ + DI_c + ½EI_s.
- **Exakt (Wolfram):** g₁ = m_B8 + i[F, m]_B8; Re g₁ = (cos(2t−1) − 1 − √15 sin(2t−1))/120 (reines S), Im g₁ aus drei Kommutator-Einträgen (−1/480, −1/(480√15), 1/(30√15), für alle unteren B gleich) mal I₀, I_c, I_s mit Ci/Si. t₁(φ) aus tan φ = Re g/Im g.
- **Güte:** erste Ordnung t₁ auf 0,015 (Median), bei φ = π nur reines S (2,3235 statt 2,280); mit zweiter Ordnung im Re-Teil 0,0035. t₁ von 2,236 (0,92π) bis 2,583 (1,5π).
- **s:** Die Reihe trägt im Median (zweite Ordnung 0,004–0,048), in den Ausläufern nicht (90 % bis 0,27). In der Bahn S = −1 kommt s ganz aus der zweiten Ordnung.

Einordnung: g ist in erster Ordnung eine geschlossene Formel; φ wirkt nur über Im g. Genau wird t₁ erst mit der zweiten Ordnung (numerisch). Register v5.12.0 unverändert, Seed-Liste gleich (6/1/8), OP5 offen.
