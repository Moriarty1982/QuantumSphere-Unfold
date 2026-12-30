---
test: H708
blind: partial
not_blind: ["H694–H707 lagen vor (H694: Koide modellseitig z_K = −0,43; H706: c = 6; H700: Spaltung)", "Autor: „weiter“ — Koide extern gegen PDG prüfen"]
---

# Ergebnis H708: Koide K = 2/3 ist extern bestätigt — PDG 2026 liefert K = 0,66666446 ± 5,1e-6, z_K = −0,43; exaktes m_τ* = 1776,969 MeV (z* = +0,43)

**29.12.2026. Vorab `Vorab_H708_Koide_PDG.md` (Commit 91c9601c, vor der Rechnung). Skript `k983_h708_koide.py` (`k983_out.txt`, `k983_daten.json`); Gegenprobe `k983b_gegenprobe.py` (mpmath 50) (`k983b_out.txt`, `k983b_daten.json`); `vergleich983.json` 7/7. Status: H708a-c — Urteil: **trägt (Koide extern bestätigt)**: Mit m_e = 0,51099895, m_μ = 105,6583755, m_τ = 1776,93 ± 0,09 MeV (PDG 2026) ist K = 0,6666644634, σ_K = 5,08e-6 (Fehlerfortpflanzung nur über m_τ), z_K = −0,4336 — innerhalb 2σ. Das m_τ*, das K = 2/3 exakt ergibt, ist 1776,969 MeV, nur +0,43σ vom PDG-Wert entfernt. Konsistent mit H694 (modellseitig z_K = −0,43). OP1/OP3 bleiben offen; Seed-Liste 6/1/8, Register v5.16.0 unverändert.**

## Ergebnis (Tabelle)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K0 | β via γ_Z, \|d\| = 5,93e-11 | ≤ 1e-10 | PASS |
| H708a K mit PDG | K = 0,6666644634, σ_K = 5,08e-6, z_K = −0,4336 | \|z_K\| ≤ 2 | **bestätigt** |
| H708b m_τ* | 1776,969 MeV, z* = +0,4336 | Bericht | PDG und K=2/3 kompatibel |

## Lesart

Die Koide-Relation ist nicht nur modellintern konsistent, sondern direkt aus den PDG-Massen ablesbar: K weicht um −0,43σ von 2/3 ab — die Abweichung ist also klein und statistisch unauffällig (das war die frühere Frage „ist die Abweichung bei Koide nicht zu groß?“: nein, z_K = −0,43). Damit steht die Massenseite (6φ-Kanal, H699/H706) auf extern bestätigtem Boden. OP1/OP3 offen — kein OP geschlossen. Teilweise blind — kein Mensch hat geprüft.
