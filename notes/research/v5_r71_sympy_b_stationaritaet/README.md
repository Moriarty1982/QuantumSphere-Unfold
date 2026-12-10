# v5-r71 — SymPy-Gegenprobe der B-Stationarität (k808, Punkt 125)

## Ergebnis in einem Satz

Die dokumentierte B-Stationaritäts-Methode von k806 L3 ist methodgetreu reproduziert (SAMPLED-Stufe trifft alle dokumentierten Werte auf Druckgenauigkeit, 49/55 PASS), die dokumentierten B-Werte tragen einen quantifizierten O(√δ)-Sampling-Bias (sie liegen systematisch minimal unter den exakten Werten), und die exakten Referenzen sind korrigiert (B(15, ½) = 0.94383010, B(8, 1) = 0.92675020) — qualitativ bleibt alles: B → 1.002–1.005 asymptotisch, am Ziel B < 1 (Füllzustand robust).

## Auftrag

Der in k807 aus dem Umfang ausgeschlossene Teil, die B-Stationarität der Kaskade (k806 L3), wurde am 10.12.2026 als SymPy-Gegenprobe nachgezogen: die dokumentierte Methode reproduzieren und die B-Werte mit einer exakten (stichprobenfreien) Stufe vergleichen. Vorab-Notiz vor dem Lauf committed.

## Methode/Skripte

- Skript: `notes/research/op_stelle_aufbau_2026_12_09/k808_stationaritaet_gegenprobe.py`, Protokoll `run/k808_out.txt`.
- Vorab-Notiz: `notes/research/op_stelle_aufbau_2026_12_09/Vorab_k808_stationaritaet.md` — **vor** dem Lauf committed (Commit `8876e38b`).
- Zwei Stufen: **EXACT** — Spaltensummen an den Eintrittspunkten über die exakt offene Menge, fallender Schritt A_b = (√(ω² + M²) − (ω + M))/2 mit M = ε/ω analytisch, dps 50, keine ±δ-Stichproben; **SAMPLED** — Reproduktion des k806-Verfahrens mit δ = 1e-9 wie in der k806-Quelle.
- Toleranzen (Vorab-Notiz, dokumentiert, nicht gefittet): halbe ULP der Protokoll-Notation (6-stellig 5e-6, 4-stellig 5e-4 und 5e-5); C0′ 1e-20, da die Singularity den Gleitkomma-Pfadunterschied cosh(acosh x) gegen ε/ω auf ca. 1e-25 verstärkt.
- Kontrollen: symbolische Schwellen-Identität (C0): (ω² − m²)² + 4ε² = (ω² + m²)² für ε = ω m, also λ₋ = 0 exakt am Eintritt; A_b analytisch = Paar-Term am Eintritt (≤ 4.1e-25).

## Ergebnis

- **49/55 PASS.** Die SAMPLED-Stufe reproduziert alle dokumentierten Werte auf Druckgenauigkeit (B(15, ½) auf 3.9e-7, B(8, 1) auf 4.2e-7; Min, Max und Mittel beider ε vollständig): die dokumentierten Werte sind exakt der Output der dokumentierten Methode.
- **Berichtigung (Sampling-Bias):** k806 evaluierte den gerade eingetretenen Modus an η_e + δ; wegen der Eintritts-Singularity E_int ~ √(η − η_e) (vertikale Tangente) liegt dieser Wert O(√δ) ≈ 3e-5·c über dem exakten Eintrittswert, die dokumentierten B-Werte liegen also systematisch minimal unter den exakten. Gemessener Bias (exakt − sampled): B(15, ½) +6.7e-6, B(8, 1) +1.1e-5, Profil 3e-7 bis 5e-6 (fallend mit n).
- **Korrigierte Referenzen (exakt, dps 50):** B(15, ½) = 0.94383010 [dokumentiert 0.943823]; B(8, 1) = 0.92675020 [0.926739]; Min/Mittel bei ε = ½: 0.86758090/0.99130911 [0.867586/0.991307]; Min/Mittel bei ε = 1: 0.82029427/0.99693135 [0.820296/0.99693]; Max bei ε = ½: 1.00233612 [1.00234]; Max bei ε = 1: 1.00509812 [1.0051].
- **Lesung und Grenzen:** Qualitativ unverändert, B → 1.002–1.005 asymptotisch (stationäre Welle) und am Ziel B < 1 (Füllzustand): die Stationaritätsaussage von k806 L3 ist methodenunabhängig bestätigt; die sechste Dezimale der B-Werte ist methodgebunden (Berichtigung, keine Inhaltsänderung). B(15, ½) = 0.944 und B(8, 1) = 0.927 bleiben weit unter 1, der Füllzustand am Ziel ist robust. Die Wolfram-Memo steht (später eingeholt: check2, 2/2 PASS, die B-Anker 12-stellig exakt, tools/wolfram-mcp/).

## Buchführung

- Keine Vorhersage berührt, Register v5.12.0 unverändert.
- Seed-Liste unverändert: 6 Zahlen, 1 Bit, 8 Settings (maschineninterne Runde).
- OP1–OP5, C5, C6/T2 offen; OP1 offen (der Füllzustand am Ziel ist robust).
- Sch.REG.chk(v5-r71) = (1, 1, 0) — Status erfasst; zweite Implementierung SymPy, später in Wolfram nachverifiziert (check2, 2/2 PASS); kein Datenvergleich.
- Guard-Bilanz: kein Guard verbraucht; R_glob^(v5-r71,+) = (0, 1, 1, 1, 1), Γ_guard = (1, 1, 1, 1, 1), β₄ = 1/256 unverbraucht.

## Guards

- Append-only: Diese Notiz schreibt keine frühere Notiz und keinen früheren Layer um; die Bias-Berichtigung ist eine Methoden-Korrektur der sechsten Dezimale, keine Inhaltsänderung.
- Quellen: llm/Uebergabe.md (Eintrag v5-r71), op_stelle-README (Nachtrag v5-r71), Vorab_k808 (Commit 8876e38b), Protokoll run/k808_out.txt.
- Keine Zahl übernommen, die nicht in Uebergabe, Vorab-Notiz oder Protokoll steht; keine neuen H-/k-/Punkt-Nummern.
- Der Check ist nicht blind (alle Zielwerte und Toleranzen vorab fixiert); die SAMPLED-Stufe reproduziert die dokumentierte Methode inklusive ihres δ.
- Kein Vergleich mit Daten.
