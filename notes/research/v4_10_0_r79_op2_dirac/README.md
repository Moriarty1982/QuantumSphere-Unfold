# v4.10.0-r79: Selbstadjungierter Dirac-Operator auf dem J-antisymmetrischen Sektor aus der Feldgleichung der Kopien (H270, k487)

Berichtsrunde ohne neue Rechnung (29.11.2026). Hält H270/k487 fest (Vorab-Notiz Commit f1763ae, vor der Rechnung). **Erkundung mit festgeschriebenen
Kriterien, Urteil: trägt teilweise.** OP2 bleibt offen; OP1 unverändert. Die Schlussformeln nennen keine externe Vermutung; die alte Schließung von (T1)/(T2)
wird nur als „eingeführte Spektraleingabe, seit v4.8.0-r04 keine Beweisquelle“ benannt (wie r72).

| Teil | Inhalt | Urteil |
|---|---|---|
| r79.1 | P0–P2: Γ_μ Clifford, reell antisymmetrisch ⇒ L₀ selbstadjungiert (Fourier, H¹); J = −L(e₈)R(e₈): +1 auf Kern span{1, e₈}, −1 auf 14 Richtungen; Rang C = 2, A = 14 | trägt (nicht blind) |
| r79.2 | P3: ungerader Anteil 7/32, [J, L₀] ≠ 0; Einschränkungsroute gibt es nativ nicht | trägt (vorab abgeschätzt) |
| r79.3 | P4: D₋ = A L₀ A hermitesch, D₋² = \|k\|² − K, K = A L₀ C L₀ A, Rang K = 2; Spektrum (x − k₈)(x + k₈)(x² − \|k\|²)⁶; D₋(θ₂) = S D₋(θ₁) Sᵀ | trägt (vorab abgeschätzt) |
| r79.4 | P5: Versatz auf H₋ = ½ (S(2π) = −1); kein Kandidat innerhalb 1 % von β_sym (nächster √(1/3), 5,09 %) | ohne Treffer, wie erwartet |
| r79.5 | Lesart: (T1), (T2) nativ in Kompressionsform; (D2) mit expliziter Rang-2-Korrektur; (D3) trägt nicht; (D4) nur als Verträglichkeit mit S(θ). Elementare Bemerkung dieser Runde: Wortlaut „D₋J = −JD₋“ und Glosse „erhält den Sektor“ in (D1) passen für eine Graduierung J nicht zusammen; die Kompression erfüllt die Glosse und vertauscht mit J | — |
| r79.6 | Offen: Eindeutigkeit von J (nur Vorzeichen und J im Kommutanten von G geprüft); Kompression gegen Schur-Komplement A L₀ A + A L₀ C (λ − C L₀ C)⁻¹ C L₀ A; Versatz ½ statt β_sym (= Rest von OP1); Lesart „Kern = J-symmetrischer Sektor“ gesetzt | offen |

Das J dieser Runde ist die Involution von OP2, nicht der Frame-Tausch J aus r63.7 und weder Dual-Abbildung z ↦ iz noch Zeitumkehr z ↦ z̄.

Quellen: `notes/research/hilbert_shift_felder_2026_11_24/op2_dirac_nativ_h270/` (Vorab, Ergebnis, `k487_test_h270.py` → `k487_out.txt`,
`k487b_gegenprobe.wl` → `k487b_out.txt`). Rundentext: `rounds/v4100_r79_round.tex` (noch nicht an `sources/research/parts/v4100-post-release-layers.tex`
angehängt; das macht der Hauptagent). Werkzeuge: Python und Wolfram (exakt); kein Qiskit, kein HDL/MMA-Vergleich. Guards unverändert, OP1–OP5, C5, C6/T2 offen.
