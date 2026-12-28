# Vorab-Notiz H687: OP5-Nullregister-Audit — L_unr, B_HC/MM, R_HS4, D_HS5: Definitionen und tatsächliche Belege (Issue #12)

**Stand:** 27.12.2026, vor der Rechnung festgelegt. **Teilweise blind** — Autor „dann mach beide“ (OP5 #12, dann C6/T2 #14). Issue #12 verlangt: Grammatik/Readouts/Nullregister exakt referenzieren, Annahmen von nachgewiesenen Nullwerten unterscheiden, offene Erweiterungen listen.

## Vorwissen geprüft

- Issue #12: OP5 nur lokal geschlossen in der deklarierten photon-frame HC-halo/Dixon-Grammatik unter expliziten Nullregister-Annahmen L_unr, B_HC/MM, R_HS4, D_HS5.
- Fundstellen: release/v4.1.0/README.md + FILES_STATUS + FINAL_PDF_AUDIT, audits/v4.8.0/claim_scan_report.md, v4.8.0-Quelle (Scope-Sperre, Zeile ~254 It. Issue). Register v5.16.0 enthält die vier Keys nicht als Zeilen (0 Vorkommen, Vorab-Check).
- v5-r177–r181: OP5-Sperre im Sondenlauf für fast alle Starts (Ausnahmen Maß null, v5-r180).

## Aufbau (Audit-Rechnung, kein Modelllauf)

- K0: die vier Keys kommen im v4.8.0-Scope-Lock vor (Quelle It. Issue #12) und in release/v4.1.0-Dokumenten; die verbotenen Claims (C6/T2 closure etc.) sind dort gelistet.
- **H687a:** Register v5.16.0 scannen: Vorkommen der vier Keys in entries/model_state/dependencies/not_registered — erwartet 0 (sie sind Annahmen, keine Zeilen). Bericht.
- **H687b:** Belege der vier Null-Annahmen: grep über release/, audits/, sources/, notes/ — jede Fundstelle mit Datei:Zeile; unterscheiden: deklarierte Annahme (Scope-Lock) vs. nachgewiesener Nullwert (Rechnung). Bericht, ob einer der vier Keys einen nachgewiesenen Nullwert hat.
- **H687c:** offene Erweiterungen außerhalb der lokalen Grammatik: aus Issue #12 + Wiki OP5-Abschnitt listen.
- Skript `k962_op5_nullregister.py` → `k962_out.txt` + `k962_daten.json`; Gegenprobe `k962b_gegenprobe.py` (unabhängiger grep-Pfad, andere Scanreihenfolge; Wolfram nicht nötig, dokumentiert).

## Folge, vorab festgelegt

- Bericht; OP5 bleibt offen (lokal geschlossen in der deklarierten Grammatik); Guard-Regel unverändert; Seed-Liste/Register unverändert.
