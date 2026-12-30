---
test: H706
blind: partial
not_blind: ["H694–H705 lagen vor (H699: 6φ einziger skalar kodierter Treffer; H700/H705: Spaltung gezwungen, T* = 2,2684)", "Autor: „weiter“ — Vielfachen-Scan c·Z3"]
---

# Ergebnis H706: c = 6 ist das einzige ganzzahlige Vielfache von Z3 im PDG-Fenster — die 6 ist selektiert; die Zählwurzel liegt mit c_Z = 6,00175 bewusst non-ganzzahlig daneben

**29.12.2026. Vorab `Vorab_H706_Vielfache.md` (Commit a443acf8, vor der Rechnung). Skript `k981_h706_vielfache.py` (`k981_out.txt`, `k981_daten.json`); Gegenprobe `k981b_gegenprobe.py` (mpmath 50) (`k981b_out.txt`, `k981b_daten.json`); `vergleich981.json` 8/8. Status: H706a-c — Urteil: **trägt**: PDG-Fenster in c = γ/Z3 ist [5,99770, 6,00149] (z = ∓2); darin liegt als einziges ganzzahliges c die **6** (z(6·Z3) = +0,427). Kein ganzzahliges c ∈ [4,8] ist zähl-konsistent (zv: c=4: +1,07, c=5: +0,41, c=6: +5,72e-4, c=7: −0,27, c=8: −0,46); die Zählwurzel liegt bei c_Z = γ_Z/Z3 = 6,00175 — non-ganzzahlig. Die 6 ist also unter den ganzen Vielfachen von Z3 der einzige PDG-Treffer, und die Zählseite „verfehlt“ die 6 knapp (6,00175). OP1 bleibt offen; Seed-Liste 6/1/8, Register v5.16.0 unverändert.**

## Ergebnis (Tabelle)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K0 | β via γ_Z, \|d\| = 5,93e-11 | ≤ 1e-10 | PASS |
| H706a PDG-Fenster | c ∈ [5,99770, 6,00149]; einzige ganze: c = 6 | c = 6 einzige ganze? | **ja** |
| H706b Zählseite | zv(c·Z3) für c = 4..8: alle \|zv\| ≥ 5,7e-4; Zählwurzel c_Z = 6,00175 | \|zv\| ≤ 1e-9? | nein für alle ganzen c |
| H706c Entscheidung | int_hits = [6] → unique_integer_6 = 1 | = [6]? | **trägt** |

## Lesart

Die 6 in 6φ ist kein Zufall: Unter allen Vielfachen c·Z3 ist c = 6 das einzige ganzzahlige im PDG-2σ-Fenster — die Massenseite selektiert die 6. Umgekehrt ist die Zählwurzel mit c_Z = 6,00175 knapp non-ganzzahlig, sodass kein ganzzahliges Vielfaches die Zählgleichung erfüllt. Beide Seiten „wollen“ die 6, aber aus verschiedenen Gründen (PDG vs. exakte Zählung), und sie landen bei verschiedenen γ (6φ vs. γ_Z) — genau die Spaltung aus H700. OP1 offen — kein OP geschlossen. Teilweise blind — kein Mensch hat geprüft.
