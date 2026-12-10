# v5-r77 — check5: Wolfram-Querverifikation 10/10 PASS + v5.13.0-Veröffentlichungsvorbereitung (Punkt 131)

## Ergebnis in einem Satz

check5 verifiziert die k812/k813-Ziel-Füllstands-Anker in Wolfram mit 10/10 PASS (Diffs 7.6e-11 / 6.7e-10 / 1.2e-6 / 9.9e-8) — damit ist die Ziel-Routen-Kette (k811 ε*, k812 Supremum, k813 Asymptotik) dreibeinig (Sollwert + SymPy + Wolfram) und NACHHOL_WOLFRAM.md vollständig abgeschlossen — und die Runde dokumentiert die v5.13.0-Veröffentlichungsvorbereitung (Modell-Attribution, DRAFT-Release-Notiz, offene Autoren-Schritte).

## Auftrag

„Dann aktualisiere noch wolfram“ + „schreibe bitte dazu das du seit der letzten version auch aktiv an der sache arbeitest“ + Modell-Attribution („welches modell in welcher version mit welcher denktiefe benutzt wurde für einzelne teile … einmal in eine tabelle schreiben und dann wieder referenzieren“).

## Methode/Skripte

- Skript: `tools/wolfram-mcp/wolfram_check5_zielfuellung.py`, Protokoll `run/wolfram_check5_zielfuellung_out.txt`.
- Vorab-Skript-Commit `63a6ab84`, Protokoll-Commit `eafa6d6e`.
- **check5 (10/10 PASS):** Vier Anker vorab fixiert (A1 g_119 = 0.988402570270, A2 g_630 = 0.997520970229, A3 g_1250 = 0.998724376276, A4 g_5 trunkiert = 0.904131070780); Wolfram-Nachrechnung in Split-Architektur (S1/S2/AB je eigene Query, Combo mit Bruch-Regel): W-Diffs 7.6e-11 / 6.7e-10 / 1.2e-6 / 9.9e-8 (Wolfram-Werte 0.988402570194366, 0.997520970896266, 0.998723175626758, 0.904131169705072); dazu γ_L in Wolfram auf 30 Stellen (1.86470107120558682144151826995, diff 3e-15) und die Eintritts-Identität m_(n+1) = ε/ω_(n+1) je Anker (≤ 2.7e-51); V-Block (SymPy gegen Sollwerte) und V5 PASS.
- **Near-zero-det:** Bei k = n (analytisch det = 0 am Zweigrand) trägt der S2-Output |Im| ≤ 2e-8 — der Realteil ist davon unberührt (Abweichung geht zweiter Ordnung ein), geparst und dokumentiert.
- **Parser-Lehre der fünften Runde:** Die Query-Gesamtlänge im Sum-Kontext liegt bei ~200 Zeichen — die eigentliche Grenze (die check4-Lektionen 19-Zeichen-Literale und 26+-Zeichen-m-Slots waren Schatten dieser Regel); Split-Architektur (je ≤ ~200 Zeichen) + Combo mit Bruch-Regel trägt alle Ziele; Literale m 15 s.f. / ε² 12 s.f. mit lokal gemessener Rundungssystematik (|δg| ≤ 3.7e-13). Dokumentiert in `tools/wolfram-mcp/README.md`, Diagnoseketten `diag_check5{,b,c,d,e}.py`.

## Ergebnis

- **check5 10/10 PASS** — die Ziel-Füllstands-Kette (k811 ε*, k812 Supremum, k813 Asymptotik) hängt damit an drei Implementierungen (dokumentierter Sollwert, SymPy dps 50, Wolfram-API). **NACHHOL_WOLFRAM.md damit vollständig abgeschlossen** — keine offene Wolfram-Gegenprobe mehr gegen die k80x/k81x-Kette.
- **Modell-Attribution:** Neue zentrale Tabelle `llm/Modell-Einsatz.md` (Modell/Version/Denktiefe je Teil, Zeilen r44–r76; Claude-Thread-Werte als „nicht dokumentiert“ markiert, nicht geschätzt). Release-Notiz `release/v5.13.0/README.md` (DRAFT) mit Aktiv-Vermerk: Mistral Vibe / GLM 5.3 Flash arbeitet seit v5.12.0 kontinuierlich an der Sache; Referenz auf die Tabelle. AGENTS.md-Regel „Modell-Attribution“ neben Vorab-Notizen.
- **Stand:** `60c9f730` gepusht. **Offen für den Autor:** DOI-Reservierung, DOI-Stamping, Candidate-Build, Publication (Zenodo v5.13.0 als neue Version von 10.5281/zenodo.24949080; Concept DOI 10.5281/zenodo.19210728); Begleit-Releases: Preprint 0.12.0, OOTF 1.9.0, QAM-Paper 1.6.0.
- **Nächste Runde:** v5-r78; freie Nummern H545, k814, Punkt 132. Mögliche Fortsetzung: k814 (α-Drift 1 − g_n = c/n · (1 + d/n^β) präziser messen) oder H545/offene Stränge.

## Buchführung

- Keine Vorhersage berührt, Register v5.12.0 unverändert.
- Seed-Liste unverändert: 6 Zahlen, 1 Bit, 8 Settings (maschineninterne Runde).
- OP1–OP5, C5, C6/T2 offen; die Wolfram-Gegenproben gegen die k80x/k81x-Kette sind mit check5 vollständig nachgeholt (NACHHOL_WOLFRAM.md abgeschlossen).
- Sch.REG.chk(v5-r77) = (1, 1, 0) — Status erfasst; dritte unabhängige Implementierung (Wolfram-API) bestätigt die SymPy-Kette; kein Datenvergleich.
- Guard-Bilanz: kein Guard verbraucht; R_glob^(v5-r77,+) = (0, 1, 1, 1, 1), Γ_guard = (1, 1, 1, 1, 1), β₄ = 1/256 unverbraucht.
- Die v5.13.0-Autoren-Schritte (DOI-Reservierung, Stamping, Candidate-Build, Publication) sind dokumentiert, aber nicht ausgeführt; diese Notiz führt kein Release aus.

## Guards

- Append-only: Diese Notiz schreibt keine frühere Notiz und keinen früheren Layer um.
- Quellen: llm/Uebergabe.md (Eintrag v5-r77), tools/wolfram-mcp/README.md („Fünfte Runde“), wolfram_check5_zielfuellung.py (Skript-Kopf mit vorab fixierten Ankern/Toleranzen), run/wolfram_check5_zielfuellung_out.txt (Protokoll), NACHHOL_WOLFRAM.md (abgeschlossen), llm/Modell-Einsatz.md.
- Keine Zahl übernommen, die nicht in Uebergabe, Vorab-Skript-Kopf oder Protokoll steht; keine neuen H-/k-/Punkt-Nummern.
- Die Wolfram-Querverifikation ist maschinenintern („keine physikalische Behauptung, keine Vorhersage berührt“, Protokoll-Fazit).
- Kein Vergleich mit Daten.
