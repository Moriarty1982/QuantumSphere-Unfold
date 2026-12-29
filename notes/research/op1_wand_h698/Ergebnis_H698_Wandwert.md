---
test: H698
blind: partial
not_blind: ["H633 (gamma_W = 0,2374758275, Zaehlverletzung 4,7e-4, m_tau(gamma_W) = 1776,997, z = 0,75) lag vor", "H694/H695/H696 lagen vor", "Autor: Kandidat 2 testen"]
---

# Ergebnis H698: gamma_W als Wandwert reproduziert, aber nicht exakt 6 phi und nicht kodiert — Koide (6 phi) bleibt praezisere Massen-Seite

**29.12.2026. Vorab `Vorab_H697_H698_Frame_Wand.md` (Commit 3b04c057, vor der Rechnung). Skript `k973_h698_wand.py` (`k973_out.txt`, `k973_daten.json`); Gegenprobe `k973b_gegenprobe.py` (mpmath 50) (`k973b_out.txt`); `vergleich973.json` 6/6. Status: H698a-c — Urteil: **traegt teilweise** (gamma_W existiert als eigener Wandwert nahe 6 phi, verletzt die Zaehlgleichung um 4,72e-4, m_tau(gamma_W) z = 0,75 vs PDG; |6 phi - gamma_W| = 1,2e-5 kein Treffer bei 5e-8; keine Kodierung). OP1 bleibt offen; Seed-Liste 6/1/8, Register v5.16.0 unverändert.**

## Ergebnis (Tabelle)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K0 | beta via gamma_Z, \|d\| = 3,4e-11 | <= 1e-10 | PASS |
| H698a Zaehlverletzung gamma_W | sum-1 = 4,7248e-4 (H633: 4,7e-4); gamma_Z erfuellt auf 2,8e-10 | Reproduktion | bestaetigt |
| H698b m_tau(gamma_W) | 1776,9973, z = 0,747 vs PDG 2026 (6 phi: z = 0,427) | Bericht | gamma_W traegt, 6 phi praeziser |
| H698c \|6 phi - gamma_W\| = 1,2028e-5; Kodierung | 13 Kandidaten, Shifts 0/+-1/2 | <= 5e-8 | **0 Hits** |

## Lesart

gamma_W ist ein eigener Wert 1,2e-5 neben 6 phi, kodiert durch keine Bestand-Groesse, und verletzt die Zaehlgleichung um 4,7e-4 — er ist kein gemeinsamer Nenner, sondern ein weiterer gesetzter Kandidat auf der Massen-Seite. Die Daten (PDG 2026) bevorzugen 6 phi (z = 0,43) gegenueber gamma_W (z = 0,75). Kandidat 2 erklaert die Naehe, aber nicht die exakte Spaltung; Selektor bleibt unerklaert (H696: 0 Treffer). OP1 offen. Teilweise blind — kein Mensch hat geprueft.
