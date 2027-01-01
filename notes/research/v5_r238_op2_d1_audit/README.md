# Runde v5-r238 — OP2 D1-Audit (H724, k999)

- **Test:** H724 (k999, k999b), Ordner `../op2_d1_audit_h724/`; Vorab-Notiz Commit `85f885cdb2aa60be6acadfd0b0279e1ca38e6fd6` (vor der Rechnung gepusht), `blind: no`.
- **Befund:** **trägt (als Audit)** — A1–A3, B1–B3 und C1–C4 erfüllen die vorab festen Kriterien. Sektorerhalt und Anticommutation sind bei einer Graduierung zu trennen; die alte D1–D4/T1–T4-Closure-Kette ist nicht tragfähig. **Keine physikalische Herleitung, kein OP2-Schluss.**
- **Nativ korrigiert:** `D₋:H₋→H₋` sektorerhaltend und `[D₋,J|H₋]=0`; `D₋²=A L₀²A−K`, `K=A L₀ C L₀ A`, auf H₋ `|k|²I₁₄−K`; Versatz ½ statt β_sym. Ungerader Anteil von L₀: 7/32; D2-Residuen <1e-10; Rang K=2 bei Richtungsanteil und 0 bei reinem e₈; Ladung H₋=½.
- **Kontrollen:** Hauptskript 21/21 Zitate, 9/9 Matrixzeilen, Wiederholungslauf byteidentisch; unabhängige rekursive Cayley–Dickson-Gegenprobe 93/93 PASS; 12/12 QAM-Vergleiche agree. Wolfram Engine `not_activated`; keine Aktivierung oder Secret-Änderung.
- **QAM:** finaler Post-Commit-Stand `continue`, Receipt `4fe3b459ac1b31df`, Record `4B8DAD17`; Akte unter `../op2_d1_audit_h724/qam/`; verify ok, `vorab_before_computation: true`. Rechenartefakte Commit `b95601fa`, Test-README/QAM Commit `f49722ee`.
- **Tex:** `rounds/v5_r238_round.tex`; in `sources/research/parts/v5-research-layers.tex` als Abschnitt `sec:v5-r238-op2-d1-audit` aufgenommen.
- **Frame:** neue Matrixzeile **OP2-Graduierung/Kompression**, Status **offen**, samt JSON-Eintrag; reine Hilbertraum-Algebra, keine Frame-Übersetzung und kein Datenvergleich.
- **Korrekturvorschlag:** append-only im Layer; historische v470-Dateien und alte Runden unverändert. Eine Änderung des aktiven Haupttexts ist eine separate Autorenentscheidung.
- **Guard:** Seed-Liste 6/1/8, Register v5.16.0 und CT-001/CT-002 unverändert; OP1–OP5, C5, C6/T2 offen; H102 weiter widerlegt/eingefroren (H694); nichts veröffentlicht; menschliches Gegenlesen steht aus. Nächste freie Nummern: **H725, k1000, v5-r239**.
