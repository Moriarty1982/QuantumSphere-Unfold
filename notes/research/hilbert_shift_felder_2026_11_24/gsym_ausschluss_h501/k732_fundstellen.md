# k732 Fundstellen und Fehlläufe (Test H501)

Suche (grep über notes, wiki, sources/research/parts, Stichworte „symmetrische Kopplung“, „G_sym … ausgeschlossen/Kopplung“, „Kantenbeträge“):
- `kopien_freiheitsgrad_h258/Vorab_H258_Kopien_Freiheitsgrad.md:1`: Titel „symmetrische Kopplung an die Kantenströme“ (gemeint: äquivariante Kopplung in die Ströme; keine Ausschlussaussage).
- `bit_spiegel_h272/Ergebnis_H272_Bit_Spiegel.md:49`, `Vorab_…:49`, `k489_test_h272.py:2,163`, `k489_out.txt:52`: Kantenbeträge r_k als Umschreibung C + P = Ω[1 + H(r,Φ)]Ω† (keine Kopplungsaussage).
- `erzeuger_x_h499/Vorab_H499.md:20`, `k730_*`: dasselbe zitiert. `strom_massenterm_h498/k729_fundstellen.md:18`: dasselbe.
- `predictions/Ergebnis_H127_Ladungsbrechung_Spin.md:36`: „symmetrische Kopplung über L_Y ohne Paarung“ als Kandidat in anderem Zusammenhang (Ladungsbrechung), kein Ausschluss.
- `additive_kopplung_h500/Ergebnis_H500.md` (Ergebnis, Befund 3/4): Dimension 3, „nur Ströme“ nicht durch Symmetrie erzwungen; H246/H253/H264 gesetzt bzw. widerlegt.
- Vorwissen gelesen: H293 (`lage_generationen_h293/Ergebnis…`, Prüfgleichung [σX_e,σX_f] = λ·c·σ·(2G)X_g, λ = 2 bei δ = π/12 + nπ/6), H295 (Zeile 46), H455 (C), H497 D4, H499 (X = α b·L + β{n·L, b·L}).
- Ergebnis: Kein Fund beantwortet die Frage; nicht abgebrochen.

Fehlläufe und Korrekturen:
- Erster K1-Lauf in der Basis (L_anti, EX1, EX2) gab drei Linien (Strom + zwei symmetrische); die Vorab-Erwartung (genau zwei, c = 0) trifft nicht zu: die zweite symmetrische Linie ist a = b = 0, c ≠ 0 (|−⟩⟨+|, L₋²-artig). Danach kanonische Basis S, T, C.
- Erste Überlapp-Ausgabe (K1) zeigte cos = 0, weil b = B × n̂ gegen P um 90° gedreht ist; korrigiert auf Koeffizientenmatrix-Vergleich (Rest 0 mit Drehung).
- K2: Übersetzung (A) ohne Singlet-Anhang ist strukturell unlösbar (ΣP_k = 0), auch für L_anti; (B) mit Singlet-Anhang m·U~ enthält eine zusätzliche freie Wahl m.
- Wolfram: ein Aufruf; Ausgabe von Hand verkürzt in `k732b_out.txt`; Evaluator-Warnung Symbol::undefined2 (harmlos). Wolfram-Basis ist die Nullraumbasis von Mathematica, Vergleich nur nach Zahl und Art der Lösungen.
- Python: Lauf 3,6 s, keine Fehlerausgabe (`k732_err.txt` leer). Toter Code in K2 (zwei Hilfsschleifen) vor dem Lauf entfernt.
