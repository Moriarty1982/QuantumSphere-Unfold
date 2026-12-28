---
test: H687
blind: partial
not_blind: ["Issue #12-Formulierung (Nullregister L_unr, B_HC/MM, R_HS4, D_HS5) lag vor", "Fundstellen in release/v4.1.0 + audits/v4.8.0 lagen vor", "v5-r177–r181 OP5-Sperre (Maß-null-Ausnahmen) lag vor", "Autor „dann mach beide“"]
---

# Ergebnis H687: OP5-Nullregister-Audit — die vier Null-Annahmen sind deklarierte Scope-Lock-Annahmen, keine Register-Zeilen und keine nachgewiesenen Nullwerte

**27.12.2026. Vorab-Notiz `Vorab_H687_OP5_Nullregister.md` (Commit 696ed974, vor der Rechnung). Audit-Skript `k962_op5_nullregister.py`, Ausgabe `k962_out.txt` + `k962_daten.json`; unabhängige Gegenprobe `k962b_gegenprobe.py` (anderer Scan-Pfad: pathlib rglob + JSON-Walk), `k962b_out.txt`; `vergleich.json` 12/12 in Toleranz. Status: Audit nach Wortlaut — Urteil: **trägt** (Audit beantwortet die Dokumentationsfrage aus Issue #12: Nullregister sind deklarierte Annahmen, keine Register-Zeilen, keine nachgewiesenen Nullwerte; OP5 bleibt offen, lokal geschlossen nur in der deklarierten Grammatik; Guard-Regel unverändert).**

## Kontrollen

- K0: v4.8.0-Quelle enthält alle vier Key-Tokens (unr/HS4/HS5/HC-MM) im Scope-Lock. PASS.
- Gegenprobe: 12/12 in Toleranz.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H687a Register | 0 Vorkommen aller vier Keys in register_v5_16_0.json | Bericht | Nullregister sind **keine Register-Zeilen** |
| H687b Belege | L_unr: 12 Fundstellen (alle release/audits); B_HC/MM: 10; R_HS4: 9; D_HS5: 9 — **alle deklariert**, 0 nachgewiesene Nullwerte in notes/ | Bericht | Annahmen, keine Beweise |
| H687c Erweiterungen | global/all-readout jenseits der Grammatik; Nullwerte als Beweise; H96 Paarstabilität; Review-Pflicht | Bericht | offen |
| K0 | v4.8.0-Scope-Lock | PASS | erfüllt |

## Lesart

Die lokale OP5-Closure ruht auf vier explizit deklarierten Null-Annahmen (L_unr = 0, B_HC/MM = 0, R_HS4 = 0, D_HS5 = 0) im veröffentlichten Scope-Lock — sie sind nirgends als Register-Zeilen und nirgends als gerechnete Nullwerte belegt. Das ist genau die vom Issue #12 verlangte Trennung: Annahmen ≠ nachgewiesene Nullwerte. OP5 bleibt offen (lokal geschlossen in der deklarierten photon-frame HC-halo/Dixon-Grammatik); Guard-Regel: kein OP als „geschlossen“ dargestellt. Seed-Liste gleich (6/1/8); Register v5.16.0 unverändert.
