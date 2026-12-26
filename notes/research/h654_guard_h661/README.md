# H661 / k936: Guard von H654 klären (OP5)

- **Vorab:** `Vorab_H661_Guard_H654.md` (Commit fe60e1aa, vor der Rechnung; Nachträge 1–4 datiert vor den Läufen).
- **Skript:** `k936_guard_h654.py` (eigener DOP853 mit wall-Check; Modi `all|c|mp`), Ausgabe `k936_out.txt`,
  `k936_daten.json`.
- **Ergebnis:** `Ergebnis_H661_Guard_H654.md` — FAIL `s0_J_xm04` ist Interpolations-Artefakt (Endpunkt-Methode:
  Python vs Wolfram 1,4e-10); s=+1-Vorzeichenfälle nicht reproduziert; Ausnahmelösung s=+1 beidseitig numerisch
  belegt (DS 1) bzw. je eine Seite (DS 2 positiv, DS 3 negativ), Wolfram-Vergleich ≤ 4,4e-7.
- **Vergleich:** `vergleich.json` (k936_out.txt ↔ ../sperre_kinetik_satz_h654/k929b_out.txt).
- **QAM:** `qam/` (htest_record make H661).
- **Runde:** v5-r176 (`../v5_r176_guard_h654/`).
