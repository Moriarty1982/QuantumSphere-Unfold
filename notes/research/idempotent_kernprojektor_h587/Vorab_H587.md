# Vorab H587 (k860) — Primitiver Idempotent (arXiv:1904.03186) vs. Kernprojektor (H475/H476)

**Status:** Vorab-Notiz VOR der Rechnung (AGENTS.md-Regel). Runde v5-r95. Nummern H587/k860 gegen main (eac45273) und offene Branches geprüft: frei.

## Frage (Folgetest 2 aus der Erkundung sedenion_abgleich_externe_paper_2026_12_12)
Ist der primitive Idempotent, den arXiv:1904.03186 in C⊗S wählt, um C⊗S in drei C⊗O-Unteralgebren zu spalten, strukturell derselbe Mechanismus wie unser Kernprojektor P = (1+J)/2 (Seite (1+J)/2 des Lichtrands, H475/H476)?

## Testkriterien (vorher festgelegt)
1. (a) In den reellen Sedenionen: alle w mit w² = +1 außer w = ±e0 (damit p = (1+w)/2 idempotent, nicht trivial) — numerisch/analytisch. Erwartung: nur w = ±e0 (da rein imaginäre Elemente Quadrat −|w|² haben und gemischte a+v mit v≠0 nicht verschwindenden Imaginärteil 2av liefern). Falls nur trivial: kein nichttrivialer reeller Idempotent der Form (1+w)/2.
2. (b) In C⊗S (komplexe Sedenionen, modelliert als Paare): f = (1 + i·u)/2 mit u²=−1 (z. B. u = e_a) — f² = f prüfen; Linkswirkung L_f: Bild-Dimension und ob C⊗S = drei C⊗O-Komponenten bzgl. f.
3. (c) Unser Kernprojektor P = (1+J_B)/2 auf V = span{e0,e8} (J_B|_V = σ_x): Rang, Bild, Eigenwerte — und Vergleich: spaltet P den Bestand in Kopien/Kern chinois wie f die drei Unteralgebren?
4. (d) Urteilskriterium: derselbe Mechanismus (Projektion auf Kern/Ausgangszustand ↔ Idempotent-Spaltung) / verschieden / nur formal — exakt, nicht blind.

## Erwartung
Wegen H583 (äußeres i kein Algebra-Element; G e1 = −(e1 e8)/2 ≠ 0) ist der Idempotent f = (1+i·u)/2 in C⊗S in unserem reellen Bestand nicht als Algebra-Element verfügbar — die Spaltung in drei Unteralgebren ist dort eine C⊗S-Konstruktion, bei uns eine Projektion auf dem Kern V. Test klärt, ob die Struktur trotzdem dieselbe ist.
