---
test: H701
blind: partial
not_blind: ["H694–H700 lagen vor (H698 zv-Werte; H699 6φ einziger skalar kodierter Treffer; H700 n_both=0, Spaltung gezwungen)", "Autor: „weiter“ — Anpassbarkeit der Zählregel testen"]
---

# Ergebnis H701: Die Spaltung ist robust gegen Skalen-Anpassung der Zählregel — die nötige Anpassung für 6φ ist exakt das Verhältnis γ_Z/6φ, also tautologisch

**29.12.2026. Vorab `Vorab_H701_Zaehlregel_Anpassung.md` (Commit 32f3c4d1, vor der Rechnung). Skript `k976_h701_zaehlregel.py` (`k976_out.txt`, `k976_daten.json`); Gegenprobe `k976b_gegenprobe.py` (mpmath 50) (`k976b_out.txt`, `k976b_daten.json`); `vergleich976.json` 8/8. Status: H701a-c — Urteil: **trägt (Robustheit)**: In der Skalen-Familie zv(γ;s) = Σ 2e^{−2πsγ√{j(j+1)}} − 1 braucht 6φ die Skala s = 1,0002912 (rel. Anpassung 2,91e-4), zerstört damit aber γ_Z (zv = −5,72e-4); umgekehrt bleibt 6φ bei s_Z um +5,72e-4 inkonsistent. both_consistent = 0 → keine gemeinsame Skala. Die nötige Anpassung s−1 = 2,91236e-4 stimmt auf 1,4e-10 (rel.) mit γ_Z/6φ − 1 = 2,91236e-4 überein: Die „Anpassung“, die 6φ retten würde, ist genau der Tausch 6φ → γ_Z im Exponenten — tautologisch, keine neue Regel. OP1 bleibt offen; Seed-Liste 6/1/8, Register v5.16.0 unverändert.**

## Ergebnis (Tabelle)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K0 | β via γ_Z, \|d\| = 5,93e-11 | ≤ 1e-10 | PASS |
| H701a Wurzeln | s_Z = 1−1,4e-10; s_6 = 1,0002912; s_W = 1,0002406 | Bericht | rel_adj(6φ) = 2,91e-4 |
| H701b Kreuz-Konsistenz | zv(6φ; s_Z) = +5,72e-4; zv(γ_Z; s_6) = −5,72e-4 | \|zv\| ≤ 1e-9 | beide FAIL |
| H701c Entscheidung | both_consistent = 0; s−1 vs γ_Z/6φ−1: Δ = 1,4e-10 rel. | both = 0 | **robust_split = 1** |

## Lesart

Die Zählregel lässt sich nicht „zurechtbiegen“, um den Massen-Kanal aufzunehmen: Die Skala, die 6φ konsistent machen würde, ist bis auf 1,4e-10 genau das Verhältnis γ_Z/6φ — die Anpassung ist äquivalent damit, im Exponenten 6φ durch γ_Z zu ersetzen (H696: r = γ_Z/(6φ) = 1,0002912, damals als tautologisch eingestuft). Es gibt also keine minimale Skalen-Modifikation, die beide Kanäle in einer Regel unterbringt; die Spaltung aus H700 ist robust. OP1 offen — kein OP geschlossen. Teilweise blind — kein Mensch hat geprüft.
