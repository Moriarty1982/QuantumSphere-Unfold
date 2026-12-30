---
test: H709
blind: partial
not_blind: ["H694–H708 lagen vor (H708: m_τ* = 1776,969 MeV, z_K = −0,43; H699: 6φ einziger skalar kodierter Treffer; H706: c = 6)", "Autor: „weiter“ — Modell-Masse vs Koide-exaktes m_τ*"]
---

# Ergebnis H709: Die Modell-Masse m_τ(6φ) = 1776,96844 MeV landet auf dem Koide-exakten, PDG-verankerten m_τ* = 1776,96903 MeV — Differenz nur −0,0059 MeV = −0,0065σ

**29.12.2026. Vorab `Vorab_H709_Koide_Exakt.md` (Commit 5605ee32, vor der Rechnung). Skript `k984_h709_koide_exakt.py` (`k984_out.txt`, `k984_daten.json`); Gegenprobe `k984b_gegenprobe.py` (mpmath 50) (`k984b_out.txt`, `k984b_daten.json`); `vergleich984.json` 7/7. Status: H709a-c — Urteil: **trägt (Kanal konsistent)**: m_τ(6φ) = 1776,96844 MeV (z vs PDG = +0,427), m_τ* = 1776,96903 MeV; diff = −0,00059 MeV = −0,0065σ → koide_exact_match = 1 (|z_diff| ≤ 0,1). Der 6φ-Kanal reproduziert also nicht nur PDG (z = 0,43), sondern trifft das extern aus PDG allein bestimmte Koide-exakte m_τ* auf 0,007σ. Semi-zirkulär (beide Seiten nutzen die Koide-Struktur), aber als interner-externer Konsistenzcheck aussagekräftig. OP1/OP3 bleiben offen; Seed-Liste 6/1/8, Register v5.16.0 unverändert.**

## Ergebnis (Tabelle)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K0 | β via γ_Z, \|d\| = 5,93e-11 | ≤ 1e-10 | PASS |
| H709a Modell-Masse | m_τ(6φ) = 1776,96844 MeV, z vs PDG = +0,427 | Bericht | — |
| H709b m_τ* | 1776,96903 MeV | Bericht | — |
| H709c Differenz | −0,00059 MeV = −0,0065σ | \|z_diff\| ≤ 0,1 | **match** |

## Lesart

Modell und externe Daten konvergieren auf dieselbe Masse: Der 6φ-Kanal liegt innerhalb 0,007σ am Koide-exakten PDG-Wert — die Massenseite des Modells ist damit doppelt verankert (PDG-direkt via z = 0,43 und Koide-exakt via z_diff = −0,0065). OP1/OP3 offen — kein OP geschlossen. Teilweise blind — kein Mensch hat geprüft.
