# H575 (k848): Lage der Kern-Achse, Wörterbuch Kern → Wand aus G, C und J_B

Stand 11.12.2026. Anschluss an H479, H567 und H573. Urteil: **nur umbenannt** (a erfüllt, b und c nicht erfüllt); dazu kein Wörterbuch vom Rang 2, das G, C und J_B zugleich trägt. Teil a exakt und im Kern nicht blind, Teil b und c blind.

| Datei | Inhalt |
|---|---|
| `Vorab_H575_Kern_Achse_Woerterbuch.md` | Vorab-Notiz mit Kriterien und Urteilsregel, vor der Rechnung committet (ace0f438) |
| `k848_test_h575.py`, `k848_out.txt` | Rechnung (Python/sympy exakt), 54 PASS, 0 FAIL |
| `k848_out_lauf1_fehlerhaft.txt` | erster Lauf (52 PASS) mit zwei leeren Prüfungen, danach korrigiert; bleibt liegen |
| `k848b_gegenprobe.wl`, `k848b_out.txt` | Gegenprobe in Wolfram (alle Dimensionen, 12 Kombinationen, J1, H575c(2)) |
| `Ergebnis_H575_Kern_Achse_Woerterbuch.md` | Ergebnis, Lesart, Bilanz |

Kern: E_G (λ = ±i) hat komplexe Dimension 2 und enthält DW (α = β), E_C (κ linear) hat Dimension 4 und trennt D1 und DW nicht, J1 verlangt S² = 1 (D1, D3, D(χ), nicht D2 und DW). Von 968 Kombinationen sind 956 der Nullraum; die 12 übrigen (C_w ∈ {L(j), R(j)} antilinear, J_w ∈ {Ad(i), Ad(k), κ}) sind DW mit verdrehter Phase ohne W′ und keine Bestands-Gegenstücke. Mit den Bestands-Gegenstücken: E_G + E_C = Gerade α·DW, mit J1 oder J2 nur D = 0; D1 hat E_C und J1, nicht E_G. Kein Rang-2-D mit E_G und W′; für D1, D3, D(χ) verflicht kein a·L(x) + b·R(x) die Gleichung D∘G_K = Oh∘D (jede Lösung braucht S² = −1, dann nie W′). Die Wahl D1 gegen DW ist die Wahl J_B gegen G auf der Wand, C trennt nicht. Nachträglich (kein Befund der Vorab-Regel): C und J_B antikommutieren auf dem Kern, die Wand-Gegenstücke vertauschen. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert, Restannahmen der Wandkette unverändert, OP1 bis OP3 offen. Nächste freie Nummern voraussichtlich H576, k849.
