---
test: H703
blind: partial
not_blind: ["H694–H702 lagen vor (H700 n_both=0; H701/H702 Zählseite robust in Skala/Shift/Power)", "Autor: „weiter“ — Massenseite auf Anpassbarkeit testen"]
---

# Ergebnis H703: Die Massenseite ist anpassbar — eine kleine Winkelregel-Modifikation macht γ_Z PDG-konsistent, ohne 6φ zu zerstören; PDG allein diskriminiert die Kanäle nicht, die Spaltung wird allein von der Zählseite gezwungen

**29.12.2026. Vorab `Vorab_H703_Massenseite.md` (Commit f937da2d, vor der Rechnung). Skript `k978_h703_masseseite.py` (`k978_out.txt`, `k978_daten.json`); Gegenprobe `k978b_gegenprobe.py` (mpmath 50) (`k978b_out.txt`, `k978b_daten.json`); `vergleich978.json` 11/11. Status: H703a-c — Urteil: **widerlegt (Massenseite anpassbar, robust_mass = 0)**: Skalen-Familie t: t_Z = 0,9996413 (rel. 3,59e-4) macht γ_Z auf z = 0, lässt 6φ bei z = −1,840 (weiter PDG-ok); t_6 = 0,9999324 lässt γ_Z bei z = +1,841 (PDG-ok). Divisor-Familie c: c_Z = 2,9998083 lässt 6φ bei z = −1,841; c_6 = 2,9999639 lässt γ_Z bei +1,841. both_M = 1. Damit ist die in H701/H702 gefundene Robustheit asymmetrisch: Die Zählseite ist robust (6φ dort nie konsistent), die Massenseite nicht — dort liegen z(6φ) = 0,427 und z(γ_Z) = 2,268 so nah beieinander, dass eine ~3,6e-4-Anpassung der Winkelregel beide in |z| ≤ 2 bringt. Die Spaltung wird also allein von der Zählgleichung gezwungen (H700), nicht von PDG. OP1 bleibt offen; Seed-Liste 6/1/8, Register v5.16.0 unverändert.**

## Ergebnis (Tabelle)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K0 | β via γ_Z, \|d\| = 5,93e-11; z(6φ)=0,427, z(γ_Z)=2,268, z(γ_W)=0,747 bei t=1 | ≤ 1e-10 | PASS |
| H703a Skala t | t_Z = 0,9996413 → z(6φ; t_Z) = −1,840; t_6 = 0,9999324 → z(γ_Z; t_6) = +1,841 | \|z\| ≤ 2 | beide PDG-ok |
| H703b Divisor c | c_Z = 2,9998083 → z(6φ; c_Z) = −1,841; c_6 = 2,9999639 → z(γ_Z; c_6) = +1,841 | \|z\| ≤ 2 | beide PDG-ok |
| H703c Entscheidung | both_M = 1 → robust_mass = 0 | both_M = 0 erwartet für Robustheit | **widerlegt (anpassbar)** |

## Lesart

Die Spaltung γ_Z vs 6φ ist asymmetrisch robust: Die Zählgleichung schließt 6φ/γ_W hart aus (zv ≈ 5e-4, robust in drei Familien), während die Massenseite weich ist — z(γ_Z) = 2,27 liegt nur knapp über der 2σ-Grenze, und eine Winkelregel-Anpassung von 3,6e-4 verschiebt beide Kanäle in den PDG-ok-Bereich. "Welcher Wert wann" wird also nicht von PDG selektiert, sondern allein von der Zählregel: γ_Z ist der einzige zähl-konsistente Wert (Frame-Seite), 6φ der einzige skalar kodierte PDG-Treffer (Massen-Seite, H699). OP1 offen — kein OP geschlossen. Teilweise blind — kein Mensch hat geprüft.
