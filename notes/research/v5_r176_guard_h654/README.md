# v5-r176: Guard von H654 klären (H661, k936)

- **Runde:** `rounds/v5_r176_round.tex`, Label `sec:v5-r176-guard-h654`, angehängt an `sources/research/parts/v5-research-layers.tex`; JSON-Eintrag `layer-v5-r176-guard-h654`.
- **Test:** H661 / k936 in `notes/research/h654_guard_h661/` (Vorab fe60e1aa + Nachträge 1–4, Skript, k936_out.txt, k936_daten.json, Ergebnis, vergleich.json, QAM-Akte `qam/` — MMA continue, Quittung 4250296a622e9f45).
- **Befund:** Der Wolfram-FAIL `s0_J_xm04` aus H654 (v5-r171) ist ein Interpolations-Artefakt (Endpunkt-Methode: Python vs Wolfram 1,4e-10 rel.; gegen den interpolierten Block 3 genau der alte FAIL 1,225e-6). s=+1-Ausnahme aus Satz 4 beidseitig numerisch belegt (DS 1 beidseitig, DS 2 positiv, DS 3 negativ; Wolfram-Vergleich ≤ 4,4e-7). Die „falschen Vorzeichen für x>0" aus k929 reproduzieren sich nicht. H654s Urteil bleibt „nicht entschieden nach Wortlaut" (append-only).
- **Buchführung:** Seed-Liste gleich (6/1/8), Register v5.16.0 unverändert, OP1–OP5 offen (OP5 offen). Keine Veröffentlichung. Nächste freie Nummern: H662, k937, v5-r177.
