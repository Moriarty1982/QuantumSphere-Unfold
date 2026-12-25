# H659 (k934): Lücken des Satzes zur Sperre mit Kompensator-Kinetik

H654 ließ zwei Lücken: die Ausnahmelösung (J und P verschwinden zugleich) war für s = +1 nicht nach einer sauberen Vorab-Regel numerisch belegt, und es war offen, ob J **nur** auf der Familie aus Satz 4 null erreichen kann. Wahl des Autors vom 25.12.2026 (Karte „OP5: Lücken des Satzes schließen“).

**Urteil (25.12.2026):** widerlegt nach Wortlaut der Vorab-Regel (a nicht erfüllt; b erfüllt; c über den Zweig „Gegenbeispiel“ erfüllt). In der Sache ist **kein Satz widerlegt**: a scheitert an der Numerik für s = +1. Teilweise blind (blind: partial). OP5 bleibt offen, Seed-Liste unverändert.

- **Satz 5:** Bei beschränktem H und Ende in endlicher Zeit gehen J und P mindestens linear gegen null.
- **Satz 6:** Erreicht eine Lösung J = 0 transversal (J ≥ c(T* − t)) und bleibt H beschränkt (für q = 1/3 folgt das), so ist sie nahe T* genau ein Mitglied der Familie aus Satz 4.
- **Satz 7:** Es gibt eine zweite, tangentiale Ausnahmefamilie (j_T = 0, D_T > 0) mit J = a(T − t)^α, α = 4/(q + 2). **Nicht jede Lösung, die J = 0 erreicht, gehört zur Familie aus Satz 4.**

Prüfstand: die Sätze 5 und 6 sind zweifach gegengelesen (Modell-Instanzen, **kein Mensch**). Satz 7 haben beide Gegenleser unabhängig hergeleitet; im Repo steht er nur als Skizze, ihre Skripte liegen nicht im Repo. Satz 6′ („H beschränkt“ entbehrlich) stammt von nur einem Gegenleser. Keine Expansion, kein Wert für Λ.

## Dateien

- `Vorab_H659_Sperre_Luecken.md`: Vorab-Notiz (Commit 1b93d67, vor Rechnung und Gegenlesen).
- `Beweis_H659.md`: Beweis (Commit a9262ed, danach Abschnitt „Nach dem Gegenlesen“).
- `Ergebnis_H659_Sperre_Luecken.md`: Ergebnis-Notiz.
- `k934_sperre_luecken.py`, `k934_out.txt`, `k934_daten.json`: Rechnung.
- `k934b_gegenprobe.wl`, `k934b_out.txt`: Wolfram-Gegenprobe.
- `vergleich.json`: Wertevergleich Python gegen Wolfram.
- `qam/`: QAM-Akte und MMA-Quittung.
- `k934_bild.py`, `k934_bild.png`: Bild und sein Skript.

Der Rundentext steht in `../v5_r174_sperre_luecken/rounds/v5_r174_round.tex` (Runde v5-r174, Label `sec:v5-r174-compensator-barrier-gaps`). Modelle: `llm/Modell-Einsatz.md`.
