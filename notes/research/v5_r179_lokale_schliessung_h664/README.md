# v5-r179: Lokale Schließung für OP5 (H664, k939) — Ausnahmelösungen isoliert

- **Runde:** `rounds/v5_r179_round.tex`, Label `sec:v5-r179-local-closure`, angehängt an `sources/research/parts/v5-research-layers.tex`; JSON-Eintrag `layer-v5-r179-local-closure`.
- **Test:** H664 / k939 in `notes/research/lokale_schliessung_h664/` (Vorab c4854eff + Nachtrag 8dcdc59e, k939_lokale_schliessung.py, k939_out.txt, k939_daten.json, k939b_out.txt mpmath, vergleich.json, Ergebnis, README, QAM-Akte `qam/`).
- **Befund:** min J > 0 für alle 36 Fälle (Satz-4- und Satz-7-Familie, alle s, δ = 0.3…1e-3) — die Ausnahmen sind **isoliert**, lokal Maß null. γ_fit ≈ 0.8–1,2 statt 2/q (Tal unterhalb τ=1e-4 wegen σ→0 nicht auflösbar, dokumentiert). mpmath 30 Stellen konsistent (rel 6e-10). Urteil: nicht entschieden nach Wortlaut (a, b erfüllt, c offen); in der Sache trägt die lokale Schließung. OP5 bleibt offen (globales Maß). Seed-Liste gleich (6/1/8), Register v5.16.0 unverändert.
- **Buchführung:** Nächste freie Nummern: H665, k940, v5-r180.
