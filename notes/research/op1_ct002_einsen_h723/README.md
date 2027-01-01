# H723 (k998, k998b) — Die drei Einsen der CT-002-Kopplung, Runde v5-r237

- **Vorab:** `Vorab_H723_CT002_Einsen.md` (Commit 96717faf, vor der Rechnung; Zuschnitt „Die drei Einsen der CT-002-Kopplung“ vom Autor freigegeben).
- **H723a (Drei-Einsen-Abgleich):** trägt teilweise — Q⇒R exakt, aber nur unter dem I1-Guard κ = φ; R↔Sektorformel CT-001-bekannt; C⇒Dichte ½ nur mit zusätzlicher Verteilungsannahme (H722-Punkt); C, Q, R nicht auf eine primitive Eins zurückführbar.
- **H723b (kleinste Anregung):** Negativbefund — T11 (thm:string-lqg-duality) zwei Sektoren ohne Stufenleiter; QAM-Shift (def:qam-hilbert-shift-plan) konservative Reindizierung ohne Inhaltsänderung; keine Stufe φ = 1; CT-001 S5 bestätigt.
- **Rechnung:** `k998_ct002_einsen.py` (sympy exakt + float-Kontrollen), `k998b_gegenprobe.py` (mpmath 50, Fluss/Raumwinkel durch Integration statt Formel); `vergleich998.json` alle Checks OK; `vergleich998_qam.json` (4 Vergleiche) für die QAM-Akte.
- **Urteil:** trägt teilweise. **QAM:** siehe `qam/` (H723, Status continue).
- **Guard:** Seed-Liste 6/1/8, Register v5.16.0 unverändert; OP1–OP5, C5, C6/T2 offen; nichts veröffentlicht.
