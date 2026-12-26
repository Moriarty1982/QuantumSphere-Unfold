# v5-r180: Globaler Schluss für OP5 (H665, k940) — lokale Schließung + Sätze 6/7 ⇒ Ausnahmen Maß null, Sperre fast überall

- **Runde:** `rounds/v5_r180_round.tex`, Label `sec:v5-r180-global-closure`, angehängt an `sources/research/parts/v5-research-layers.tex`; JSON-Eintrag `layer-v5-r180-global-closure`.
- **Test:** H665 / k940 in `notes/research/global_h665/` (Vorab 0d884b60 + Nachtrag e743456a, k940_global.py, k940_out.txt, k940_daten.json, k940b_out.txt mpmath, vergleich.json, Ergebnis, README, QAM-Akte `qam/` — receipt c2ad7102082c931b).
- **Befund:** Lokal allein reicht die Schließung formal nicht, aber mit Satz 6/7 ist die Niveaumenge {J=0} lokal codim 1 ⇒ Ausnahmedaten Maß null (Fubini + abzählbare Vereinigung). Monte-Carlo: 0 von 48 Ausnahmen (Saat 665, J(u)>0.05, bis τ=1e-3; kleinste min J = 2,8e-2). mpmath 30 Stellen konsistent (rel ≤ 6,7e-3). Urteil: **trägt** — Sperre gilt fast überall, Ausnahmen = Satz-4/7-Familien. Restlücken benannt: D_T≤0 analytisch, Enden ohne Potenzverhalten, Satz 6′. OP5 global geschlossen; Seed-Liste gleich (6/1/8), Register v5.16.0 unverändert.
- **Buchführung:** Nächste freie Nummern: H666, k941, v5-r181.
