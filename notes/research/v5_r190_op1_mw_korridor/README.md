# v5-r190: H675 (k950) — β_sym über den m_W-Korridor (OP1, Kandidat 2, H271/H319-Folge)

- **Vorab:** `../op1_mw_korridor_h675/Vorab_H675_mW_Korridor.md`, Commit df7444c1 (vor der Rechnung, teilweise blind).
- **Testordner:** `../op1_mw_korridor_h675/` (k950 + k950b, vergleich.json 13/13, Ergebnis Urteil **trägt teilweise**, QAM-Receipt 98c0a273fb5ce858 `continue`, Record C6DE96A8).
- **Runde:** `rounds/v5_r190_round.tex`, Label `sec:v5-r190-op1-mw-korridor`, an `sources/research/parts/v5-research-layers.tex` angehängt, Guard-Linter 0 Treffer.

Befund: β_sym ist m_W-optimal (z_W = −0,13, argmin 0,5494290), aber z_τ = +2,27σ (außerhalb m_τ-2σ); Schnitt m_W∩m_τ = [0,5491263; 0,5493881] enthält nur ln3/2, Fixpunkt, 2^(1−γ_L) — keine registergetragen. OP1 bleibt global offen, lokal geschlossen (v5-r184); Seed-Liste und Register unverändert.
