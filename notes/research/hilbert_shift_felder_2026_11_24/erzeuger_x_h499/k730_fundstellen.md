# k730 (H499): Fundstellen und Fehlläufe

Suche (grep in `notes`, `wiki`, `sources`; Begriffe „Tensorteil“, „Quadrupol“, „{n̂·L“, „Kehrwerte der Massenlücken“, „Massenlücke“, „Massenluecke“). Ergebnis: **Kein Fund beantwortet die Frage von H499.**

| Datei:Zeile | Kurzbefund | Bezug |
|---|---|---|
| `bit_spiegel_h272/Ergebnis_H272_Bit_Spiegel.md:19` | δe = −Δg·B + i·ḡ·(B × n̂), Δg = +0,720, ḡ = −1,148 („Kehrwerte der Massenlücken“) | Einzige Stelle mit dem Begriff außerhalb der Vorab-Notiz; erste Ordnung des Elektron-Vektors, kein X |
| `delta_h166/Ergebnis_H166_Phase_der_Nebendiagonale.md:38` (und README Z. 8, `Ergebnis_H166` Z. 57/64) | W = c₀ + D·L_n² + B·L_n; Quadrupol D = Spin-2-Teil, Dipol B = Spin-1-Teil, tan δ = −√3 B/D | Dieselbe Spin-1-Zerlegung für **C**, nicht für X; liefert nur die Sprache, nicht die Antwort |
| `ladung_dipol_h445/k675*` | „Tensorteil“ von j^i (Gordon-Zerlegung, Spinor-Strom) | anderer Zusammenhang (Spinorfeld), kein Bezug zu X |
| `op3_correction_term_2026_11_16/*` | Dipol-/Quadrupol-Generatoren J±² in der Zeitentwicklung | anderer Zusammenhang |
| `strom_massenterm_h498/Ergebnis_H498.md:18, 30` | 28,1 % in G_anti, 71,9 % in G_sym; Stromanteil gibt s23 = ½, δ_CP = 90° | Ausgangspunkt (in K0, K1, K5 reproduziert) |
| `strom_massenterm_h498/k729*` | X, M_D, Mischung | Skript wiederverwendet |

Kein Abbruch nötig: nichts davon beantwortet, ob X ein Bestandsobjekt oder ad(C₀)⁻¹P ist.

## Fehlläufe und Korrekturen im Lauf
1. Erstlauf: ZeroDivisionError in der δ-Tabelle (β = 0 bei δ = π/2, also α/β undefiniert); Ausgabe mit nan abgesichert.
2. Zweiter Lauf: NameError (`u3` statt `u3_` im K3-Abschnitt); Abschnitt neu geschrieben.
3. Erste Fassung der „kleinsten Ω“-Suche (SLSQP mit Gleichungsnebenbedingung) fand für „Register“ keine Lösung; ersetzt durch Strafen-Fortsetzung (Kosten |ω|² + t², t = Drehwinkel). Laufzeit danach rund 2,7 Minuten.
4. Die sympy-Vereinfachung von q^T L_n'² q lieferte zuerst eine unvereinfachte Wurzelform; ersetzt durch Polynomrest modulo |n'|² = 1 (Ergebnis 0).
5. Bei δ = π (λ₊ = λ₋) ist X nicht eindeutig; der Vergleich „Rest vs direkt“ in der Tabelle zeigt dort 2,5·10⁻² (entarteter Fall, kein Fehler der Formel).
6. Wolfram: Evaluator-Warnungen `Symbol::undefined2`, `General::messages` (nur Namensmeldungen); Ausgabe von Hand übertragen.
