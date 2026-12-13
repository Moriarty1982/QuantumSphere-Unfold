# Vorab H590 (k863) — Effektive Ringzahl k_eff der Wandkette: konsistent mit k=4?

**Status:** Vorab-Notiz VOR der Rechnung (AGENTS.md-Regel). Runde v5-r98, Strang OP1. Nummern H590/k863 gegen main (eb4a56aa) und offene Branches geprüft: frei.

## Frage
Die Wandkette gibt die Leiter β_k = 2/(k + τ₀/2π) mit τ₀ = −2·arctan(3/√2) (k581(i)); H549: k=4 ist nur aus dem m_W-Fenster gewählt. H584: die Schließzahl β_S = β_{k=4} = 0,549417509080936 weicht um Δ = 1,19·10⁻⁵ (0,19σ) vom Register β_sym = 0,5494056410 ab. Frage: Ist die effektive Ringzahl k_eff = 2/β_sym − τ₀/(2π) konsistent mit dem Integer 4 innerhalb der Mess-Auflösung (k526/k527: σ_β = 6,1·10⁻⁵), und braucht k=4 damit keinen weiteren Anker?

## Testkriterien (vorher festgelegt)
1. (a) k_eff exakt berechnen; σ(k_eff) = (2/β_sym²)·σ_β propagieren; k_eff − 4 in σ ausdrücken.
2. (b) Dieselbe Rechnung für die Intervall-Ränder: k_eff(½ ln 3) und k_eff(β_S) — wo liegen sie relativ zu 4?
3. (c) Vergleich mit H549 (k=4 nur Fenster-Wahl) und H584 (Schließzahl konsistent): bleibt k=4 die einzige Wahl, oder öffnet k_eff ≈ 4,0001 einen neuen Freiheitsgrad?
4. Urteil: trägt / trägt teilweise / widerlegt — exakt, nicht blind.

## Erwartung
k_eff = 4 + δ mit δ ≈ 1,0·10⁻⁴; σ(k_eff) ≈ 4,0·10⁻⁴ → δ ≈ 0,25σ: k_eff ist konsistent mit 4. Damit ist k=4 innerhalb der Mess-Auflösung kein zusätzlicher Freiheitsgrad — OP1 bleibt offen (β_sym selbst bleibt gesetzt), aber die Fenster-Wahl k=4 ist quantitativ abgesichert.
