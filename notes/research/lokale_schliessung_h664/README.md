# H664 (k939): Lokale Schließung für OP5 — Ausnahmelösungen isoliert?

H659 Punkt 4/5: Bleibt J > 0, wenn man eine bekannte Ausnahmelösung (Satz 4 transversal bzw. Satz 7 tangential bei
D_T > 0) lokal um δ stört? Gegenleser-Vermutung: min J ~ δ^{2/q}. Autor-Wahl vom 26.12.2026 („lokale Schließung für OP5
untersuchen“).

**Urteil (26.12.2026):** nicht entschieden nach Wortlaut (a und b erfüllt, c nicht in Toleranz); in der Sache **trägt
die lokale Schließung**: min J > 0 für alle 36 Fälle (beide Familien, alle s, δ = 0.3…1e-3). γ_fit ≈ 0.8–1,2 statt
2/q — das Tal unterhalb τ=1e-4 ist wegen σ→0 nicht auflösbar (dokumentiert). mpmath 30 Stellen konsistent (rel 6e-10).
OP5 bleibt offen (globales Maß der Ausnahmen), Seed-Liste gleich (6/1/8), Register v5.16.0 unverändert.

## Dateien

- `Vorab_H664_Lokale_Schliessung.md`: Vorab (c4854eff) + Nachtrag (8dcdc59e).
- `Ergebnis_H664_Lokale_Schliessung.md`: Ergebnis-Notiz.
- `k939_lokale_schliessung.py`, `k939_out.txt`, `k939_daten.json`: Rechnung.
- `k939b_out.txt`: mpmath-Kontrolle.
- `vergleich.json`: numpy vs mpmath (1 Paar, PASS).
- `qam/`: QAM-Akte (htest_record, H664).

Der Rundentext steht in `../v5_r179_lokale_schliessung_h664/rounds/v5_r179_round.tex` (Runde v5-r179). Modelle: `llm/Modell-Einsatz.md`.
