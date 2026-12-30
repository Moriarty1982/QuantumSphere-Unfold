---
test: H700
blind: partial
not_blind: ["H694–H699 lagen vor (Koide 6φ z=0,427; H696 Selektor-Scan 0 Treffer; H697 0/15; H698 γ_W zv=4,72e-4; H699: 6φ einziger skalar kodierter Treffer unter Skalar-Prämisse)", "Autor: „weiter“ — Zwanghaftigkeit der Prämisse testen"]
---

# Ergebnis H700: Die Spaltung Zählkanal ≠ Massenkanal ist gezwungen — kein Kandidat erfüllt gleichzeitig Zählgleichung und PDG 2026; die Skalar-Prämisse ist im Modell erzwungen

**29.12.2026. Vorab `Vorab_H700_Zwanghaftigkeit.md` (Commit b3f0f4bc, vor der Rechnung). Skript `k975_h700_zwang.py` (`k975_out.txt`, `k975_daten.json`); Gegenprobe `k975b_gegenprobe.py` (mpmath 50) (`k975b_out.txt`, `k975b_daten.json`); `vergleich975.json` 7/7. Status: H700a-c — Urteil: **trägt** (Zwanghaftigkeit): unter 190 Kandidaten (Token-Kombinationen) ist allein γ_Z zähl-konsistent (zv = −2,8e-10), aber PDG-inkonsistent (z = +2,268 > 2); allein 6φ (z = 0,427) und γ_W (z = 0,747) sind PDG-konsistent, beide zähl-inkonsistent (zv = 5,72e-4 bzw. 4,72e-4). n_both = 0 → kein γ erfüllt beides. Zusammen mit H699 (6φ einziger skalar kodierter PDG-Treffer) folgt: Der Massen-Kanal kann notwendig nicht der Zählkanal sein — die Skalar-Prämisse ist nicht mehr nur gesetzt, sondern im Modell erzwungen. OP1 bleibt offen; Seed-Liste 6/1/8, Register v5.16.0 unverändert.**

## Ergebnis (Tabelle)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K0 | β via γ_Z, \|d\| = 5,93e-11 | ≤ 1e-10 | PASS |
| H700a PDG-konsistent \|z\|≤2 | 2 Kandidaten: 6φ (z=0,427, zv=5,72e-4), γ_W (z=0,747, zv=4,72e-4) | Bericht | n_z2 = 2 |
| H700b zähl-konsistent \|zv\|≤1e-9 | 1 Kandidat: γ_Z (zv=−2,8e-10, z=+2,268) | Bericht | n_zv0 = 1 |
| H700c Schnittmenge | n_both = 0 | n_both = 0 bei n_z2 ≥ 1 | **Spaltung gezwungen** |

## Lesart

Die beiden Modell-Gleichungen — Zählgleichung (Frame-Seite) und Koide/PDG-Massenseite — haben leere Schnittmenge in der Kandidatenmenge: γ_Z trägt β_sym und erfüllt die Zählung, verfehlt aber PDG 2026 mit z = 2,27; 6φ trägt m_τ, verletzt aber die Zählgleichung um 5,7e-4. Es gibt keinen Wert, der beides leistet. Damit ist "welcher Wert wann" nicht mehr bloße Setzung: Der Massen-Kanal muss ein anderer, skalar kodierter Wert sein (und unter den PDG-Treffern ist 6φ nach H699 der einzige skalar kodierte). Die Prämisse aus H699 ist im Modell erzwungen, nicht nur physikalisch motiviert. OP1 offen — kein OP geschlossen. Teilweise blind — kein Mensch hat geprüft.
