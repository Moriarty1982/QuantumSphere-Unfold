---
test: H661
blind: partial
not_blind: [alte Werte aus k929/k929b liegen vor (FAIL s0_J_xm04, Block 3/5), Daten Saat 654 fest, Nachträge 1-4 in der Vorab-Notiz datiert vor den jeweiligen Läufen]
---
# Ergebnis H661: Guard von H654 geklärt — der Wolfram-FAIL s0_J_xm04 ist ein Interpolations-Artefakt; s=+1-Vorzeichenfälle nicht reproduziert

**Urteil: trägt teilweise** (H661a erfüllt — Guard-Grund ist Interpolations-Artefakt; H661b d1 belegt, d2/d3 bei s = +1 nicht erreichbar; H661c Bericht).

**26.12.2026.** Vorab-Notiz `Vorab_H661_Guard_H654.md` (Commit fe60e1aa, vor der Rechnung; Nachträge 1–4 datiert vor
den jeweiligen Läufen). Skript `k936_guard_h654.py` (eigener DOP853 mit wall-Check; scipy solve_ivp hängt am steifen
s=+1-System, gcc für den k929-C-Integrator fehlt in diesem PATH) → `k936_out.txt`, `k936_daten.json`.
Gegenprobe: Wolfram k929b (Block 3/4/5) gegen k936; mpmath-Referenz dreimal versucht, schlägt fehl (Taylor-Singularität
bei x = 0; als „nicht durchführbar" protokolliert, wie die Wolfram-Streichung vom 12.12.). Autorentscheid 26.12.2026:
„OP5: H654-Guard klären“. Modell: Mistral Vibe (Vibe-Desktop-Sitzung). **Kein Mensch hat geprüft.**

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)
| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H661a, Endpunkt x = −0,4 (s = 0, DS 1) | k936: 3,0901150630073537e-04; Wolfram Block 5: 3,0901150634279895e-04 | rel ≤ 1e-9 | **erfüllt: 1,36e-10** |
| H661a, k929-Python-Vergleich | rel 5,2e-11 | ≤ 1e-9 | erfüllt |
| H661a, FAIL-Reproduktion | k936/Wolfram Block 3 (interpoliert): 1,225e-6 | = alter FAIL 1,23e-6 | bestätigt: Artefakt |
| H661b, s = +1, DS 1, eps = 1e-4 | J(−0,005) = 1,141256e-08, J(−0,01) = 7,869028e-09, J(+0,005) = −1,831834e-08, J(+0,01) = −1,466075e-07 | Vorzeichenwechsel; J ≈ t·x³·s rel < 1e-6 | Vorzeichen ok; Wolfram Block 4: 1,14125685e-08 / 7,86903211e-09 / −1,83183373e-08 / −1,46607533e-07 (rel ≤ 4,4e-7); J-vs-t·x³·s: 2,2e-5 (eps = 1e-3: 9,2e-3 — O(ε)-Startfehler) |
| H661b, s = +1, DS 2 | positiver Ast bis +0,02: J < 0 | Vorzeichen | ok (negativer Ast TimeUp) |
| H661b, s = +1, DS 3 | negativer Ast bis −0,05: J > 0, J-vs-t·x³·s = 1,05e-8 (eps = 1e-4) | Vorzeichen | ok (positiver Ast TimeUp) |
| H661b, d2 (s = +1) | ab xmax = −0,005: rel J ~ 10²–10⁴ | < 1e-3 | **nicht durchführbar** ((S) singulär nahe T; wie in k929 „nicht gerechnet") |
| H661c, alte s=+1-Vorzeichenfälle | alle erreichten x > 0 haben J < 0 (DS 1, DS 2) | Bericht | k929s „falsches Vorzeichen für x > 0" **nicht reproduziert** |

## Warum es trägt / was offen bleibt
- **Guard-Grund von H654 (QAM-Quittung e8199b167fabe550, status guard) geklärt:** der FAIL `s0_J_xm04` (1,23e-6 gegen
  Schwelle 1e-6) entsteht, weil Wolfram Block 3 den Wert bei x = −0,4 per **Interpolation zwischen NDSolve-Schritten**
  auslas; mit x = ±0,4 als **Endpunkt** (Block 5) stimmen Python und Wolfram auf 1,4e-10. Kein mathematischer
  Widerspruch. Die H654-Quittung bleibt dennoch `guard` (der Wertevergleich k929↔k929b enthält den FAIL selbst);
  diese Klärung steht hier und in v5-r176.
- **s = +1 (q = 5/3):** die Ausnahmelösung aus Satz 4 ist jetzt auf beiden Seiten des Vorzeichenwechsels numerisch
  belegt (DS 1 beidseitig, DS 2 positiv, DS 3 negativ; J-Werte gegen Wolfram ≤ 4,4e-7). Reichweite |x| ≤ 0,05
  (steif; wall 60 s). d2 ((S) vorwärts) und d3 (Rest) sind bei xmax = −0,005 nicht aussagekräftig — berichtet.
- Y′(0)-Korrektur (Vorschlag der Gegenleser in H654) numerisch instabil (‖Y₁‖ ≈ 548–1620, Richardson aus
  Mikroläufen); Start bleibt Y₀ wie in k929 (dort gegen Wolfram geprüft).
- **H654s Urteil bleibt „nicht entschieden nach Wortlaut“** (append-only); H661 präzisiert die offenen Punkte.
- OP5 bleibt offen. Seed-Liste unverändert (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert.

## Kontrollen
- Wolfram-MCP-Status 26.12.2026: lokale Engine installiert, **nicht aktiviert** (wolfram_eval → not_activated);
  WA-API erreichbar (2+2 → 4), aber WA-API führt kein NDSolve aus. Wolfram-Gegenprobe daher gegen die vorhandenen
  k929b-Blöcke (25.12., Cloud) verglichen, kein neuer Wolfram-Lauf.
- mpmath-Referenz (dps 30): odefun scheitert an der 1/x-Singularität bei x = 0 (get_series ValueError, auch
  gestückelt) — als nicht durchführbar protokolliert.
- DOP853-Deterministik: zwei unabhängige Läufe lieferten identische Werte.
- Frame: Sonden-Raum des OP5-Vergleichslaufs, t = Eigenzeit X⁰; keine Frame-Übersetzung, kein neues physikalisches
  Werkzeug.

## Folge
Runde v5-r176. H654-Ergebnis-Notiz unverändert (append-only). QAM-Akte H661 via `htest_record make` mit
`vergleich.json` (k936_out.txt ↔ k929b_out.txt, 4 Werte, alle PASS).
