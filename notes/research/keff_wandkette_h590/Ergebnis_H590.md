# Ergebnis H590 (k863) — Effektive Ringzahl k_eff: konsistent mit k=4

**Runde:** v5-r98 · **Branch:** rechnen/h590-keff-wandkette · **Vorab:** Vorab_H590.md (vor der Rechnung) · **Strang:** OP1

## Befund (exakt, nicht blind)
- **(a)** k_eff(β_sym) = 2/β_sym − τ₀/(2π) = **4,0000786**; σ(k_eff) = (2/β_sym²)·σ_β = 4,04·10⁻⁴ (k526/k527, σ_β = 6,1·10⁻⁵) → **k_eff − 4 = 7,9·10⁻⁵ = 0,19σ** — konsistent mit dem Integer 4.
- **(b)** Intervall-Ränder: k_eff(β_S) = 4 exakt (β_S ist die Leiter β₄); k_eff(½ ln 3) = 4,00074. Das ganze Intervall [½ ln 3, β_S] liegt bei k_eff ∈ [4, 4,00074].
- **(c)** Leiter: β₃ = 0,7575, β₄ = 0,5494175, β₅ = 0,4310 — β_sym = 0,5494056 liegt β₄ auf 0,19σ am nächsten. k=4 bleibt die einzige plausible Wahl; k_eff ≈ 4,00008 eröffnet keinen neuen Freiheitsgrad (0,19σ).

## Urteil: trägt
Die Fenster-Wahl k=4 (H549: nur aus dem m_W-Fenster) ist quantitativ abgesichert: die effektive Ringzahl aus dem Register-β_sym weicht nur 0,19σ von 4 ab. Zusammen mit H584 (Schließzahl = β₄, 0,19σ vom Register) ist die Wandkette konsistent; β_sym selbst bleibt gesetzt — OP1 bleibt offen, aber k=4 braucht keinen weiteren Anker.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen); Register v5.13.0 unverändert; OP1 offen. Dateien: k863_test_h590.py / k863_out.txt.
