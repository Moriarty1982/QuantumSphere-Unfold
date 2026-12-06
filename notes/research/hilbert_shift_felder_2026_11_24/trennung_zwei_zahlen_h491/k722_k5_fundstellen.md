# k722 K5 (H491): Fundstellen zu ln 2, γ_L, γ_M = γ_BI, x und was (A) an denselben Stellen ergibt

Nur ablesen und nachrechnen, nichts gesetzt. Pfade relativ zur Repo-Wurzel; `HS` = `notes/research/hilbert_shift_felder_2026_11_24`,
`TEX` = `sources/research/parts/v4100-post-release-layers.tex`. Zahlen aus `k722_out.txt` (Python) und `k722b_out.txt` (Wolfram, gleich).
Kennzeichen: **folgt aus der Definition** / **in (A) nicht festgelegt**.

## 1. Woher kommt ln 2 in ΔA = 4 ln 2 l_P² und in ω_n = n ln 2/(2π)·κ (H105)?
- Definition von γ_T: T zählt nur j = ½ mit Gewicht 2, Bedingung 2·exp(−2πγ_T·a(½)) = 1, a(½) = √3/2. Daraus γ_T = ln 2/(π√3) = 0,127384023.
  Fundstellen: `HS/gewicht_zwei_h355/Ergebnis_H355_Gewicht_Zwei.md:18` („T zählt nur Spin ½: 2·exp(−2π γ_T·√3/2) = 1“);
  `notes/research/op1_readout_frequency_2026_11_17/README.md:66` („Identität. Für jedes Flächenspektrum a(j) gilt: T (nur j = ½, Gewicht 2) hat das kleinste Quant 8πγ_T a(½) = 4 ln 2, denn 2e^{−2πγ_T a(½)} = 1“);
  `TEX:9045` (C3: „T counts only j = ½, and one such puncture carries one bit“) und `TEX:9042` (C1: Gewicht 2).
- Flächenstufe: ΔA = 8πγ_T·√(¾)·l_P² = 4 ln 2·l_P²: `notes/research/predictions/Vorab_Notiz_H105_Flaechenschritte_Echos.md:30`; Linien ω_n = n·(ln 2/(2π))·κ + mΩ_H: ebd. `:32`
  (= n·α κ/(8π), α = 4 ln 2); Skript `notes/research/predictions/k227_test_h105.py:17` (`ALPHA = 4 * np.log(2)`). Register: `qam/recipes/data/register_v5_11_0.json`, Zeile `H105-area-steps`.
- Nachgerechnet (k722, Python und Wolfram): 2·exp(−2πγ_T√3/2) = 1 (Wolfram exakt 1); 8πγ_T·√3/2 = 2,77258872223978 = 4 ln 2 = Log[16].
- **Folgt aus der Definition:** ln 2 steht hier, weil T genau einen Term (j = ½) mit **Gewicht 2** zählt (zwei Zustände, ein Bit). Der Wert hängt weder an β noch an γ_L noch am Flächenspektrum a(j)
  (Identität `README.md:66`). `notes/research/op1_crossing_test_search_2026_11_16/README.md:17–19`: „α = 4 ln 2, also dem Wert für zwei Zustände je Quant“;
  `Vorab_Notiz_H105…md:12`: „folgt aus jeder Zählung, die nur j = ½-Punktierungen kennt“; Rundentext `TEX:8524–8531` (r64.5, V1; „not specific to the construction“).
  `HS/../abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md:144`: „H105: ΔA = 4 ln 2·l_P² hängt nur an V1.“

## 2. Hängt dieses ln 2 an derselben 2 wie die Zählregel?
- Ja, an der Gewicht-2 (zwei äußerste Zustände m = ±j). `HS/gewicht_zwei_h355/Ergebnis_H355_Gewicht_Zwei.md:18–19`: „In beiden [T und M] steht vorn die 2 für die zwei äußersten Zustände m = ±j.
  Zusammen: Σ_k 2·2^(−γ_L c_k) = 1. Die 2 kommt in der Formel zweimal vor (als Gewicht und als Basis), es ist aber eine Setzung“; ebd. `:34–35` (Gewicht und Basis wirken gegenläufig, Steigungen +0,266 und −0,779).
- Woher die Basis 2 in 2^(1−γ_L c_k) kommt (nachgerechnet): γ_L = γ_M/γ_T (`TEX:9050–9056`); wegen 2πγ_T·a(½) = ln 2 und c_k = a_k/a(½) ist exp(−2πγ_M a_k) = exp(−γ_L·ln 2·c_k) = 2^(−γ_L c_k).
  Die Basis 2 ist also das ln 2 aus der T-Zählung (Gewicht 2, Ein-Term); das Gewicht 2 vor der Summe ist das Gewicht von M. **Folgt aus der Definition**: Basis und ΔA_T teilen dieselbe T-Regel (C3), das Gewicht in M (C1) ist formal getrennt, hat denselben Wert 2 (Setzung, H355).

## 3. Definitionen γ_L, γ_M = γ_BI, x im Bestand
- γ_L: eindeutige positive Wurzel von Z(γ_L) = Σ_{k≥1} 2^{1−γ_L c_k} = 1, c_k = √(k(k+2)/3); γ_L = γ_M/γ_T: `TEX:9050–9056`; Wert 1,8646997646; β_sym = √((γ_L−1)/(γ_L+1)) = 0,5494056410 (ebd.).
  Zweite Lesart, derselbe Zahlenwert: γ_L = cosh(2η_M) = (1+β²)/(1−β²), gegenseitiger Lorentzfaktor von M und M̄: `qam/recipes/data/register_v5_11_0.json:33` (v5-r05.2); Formel in `notes/research/op1_herkunft_beta_sym_h165/k358_empfindlichkeit.py:28` (`gl = lambda b: (1 + b*b)/(1 - b*b)`).
- γ_M = γ_BI = γ_L·γ_T = γ_L·ln 2/(π√3) = 0,2375330 (0,237532957966): `register_v5_11_0.json:30`; `k358_empfindlichkeit.py:25–26`; `notes/research/abhaengigkeiten_modellgroessen_k525/Abhaengigkeiten_Modellgroessen.md:45`; `k525_modell.py:60–61`. Es geht nur über H102 ein (m_τ).
- x: Im Bestand ist „x“ im Register die H176-Anpassung x = 0,04478 (`register_v5_11_0.json:230`), **nicht** die Zählbasis. Die Zählbasis x = 2^(−γ_L) steht nur in `HS/summe_eins_h487/k718_summe_eins_h487.py:348–385` (`x`, `gam = -mp.log(x, 2)`) und im Rundentext für die glatte Variante als x = 2^(−γ_L/2) (`TEX:9062`). Wert (R): x = 2^(−γ_L) = 0,274580340.
- Wirksamer Faktor je Stufe in (R): x^(c_{k+1}−c_k) = 0,4412, 0,4586, 0,4650, 0,4681, 0,4699, 0,4710 für k = 1…6; Grenzwert x^(1/√3) = 0,474150; nie 1/3 (k722_out.txt; ebenso `HS/summe_eins_h487/Ergebnis_H487.md:24`: „0,441 bis 0,474, nicht 1/3“).

## 4. Was die Kette (A) an denselben Stellen ergibt
(A): Faktor 1/3 je Stufe, Gewicht 2, Summe 2·Σ3^(−k) = 1, tanh η = ½, η = ½ ln 3 (`HS/summe_eins_h487/Ergebnis_H487.md:17`, K1a); Casimir durch die einseitige Rate k·η ersetzt (`HS/tiefe_fluss_jb_h486/Ergebnis_H486.md:33`, `:36`, `:55`).
- **ΔA_T und ω_n (H105):** Wenn die T-Regel (C3: nur j = ½, Gewicht 2) unverändert bleibt, gilt in (A) dasselbe 4 ln 2 (Identität, unabhängig vom Spektrum). Ob (A) die T-Regel unverändert lässt, sagt die Kette nicht (H486/H487 betreffen die Zählung in M/an der Wand, nicht T). **In (A) nicht festgelegt**; unter C3 unverändert: kein Unterschied zu (R).
- **ln 3 an derselben Stelle?** Nur in einer Rechnung, die (A) nicht vorgibt: `notes/research/op1_readout_frequency_2026_11_17/README.md:31`: lineares Spektrum a(j) = j, M mit Gewicht 2: x = 1/3, γ_M = ln 3/π = 0,349699, kleinstes M-Quant 4 ln 3 = 4,394 (Dreyers Quasinormal-Quant). Dort bleibt T bei 4 ln 2 (`:33`). Ob das die „Fläche“ von (A) ist, ist **in (A) nicht festgelegt** (H486 setzt eine Rate, keine Fläche).
- **Kontrolle γ_L = −log₂ x mit x = 1/3:** γ = log₂ 3 = 1,58496250072; β = √((γ−1)/(γ+1)) = 0,475704094507 (nicht ½ ln 3 = 0,549306144334; Differenz −0,073602); die zugehörige m_W-Formel gäbe 77,121038 GeV. (Python und Wolfram gleich.) Das ist dieselbe Zahl wie γ_M/γ_T im linearen Spektrum (ln 3/π geteilt durch ln 2/π = log₂ 3).
  Umgekehrt: γ_L(β_A) = (1+β²)/(1−β²) = 1,86425127495, daraus 2^(−γ_L) = 0,274665711557 statt 1/3. **Die zwei Definitionen von γ_L (Zählwurzel bzw. −log₂ x bzw. cosh 2η) fallen in (A) nicht zusammen**; (A) legt keine davon fest.
- **γ_M = γ_BI in (A):** **in (A) nicht festgelegt** (braucht γ_T und γ_L). Nur bedingte Zahl, nicht aus der Kette: mit γ_T unverändert und γ_L = γ_L(β_A) wäre γ_M = 0,237475828 (R: 0,237532958; Differenz 5,71·10⁻⁵, relativ 2,4·10⁻⁴), und H102 m_τ = 1776,99726 MeV (R: 1777,13416 MeV, Differenz 0,1369 MeV, Messwert PDG 1776,93 ± 0,09 im Bestand: `k525_modell.py` INPUTS „mtau“). Bedingte Zahl, kein (A)-Wert.
- **Gewicht und Faktor:** Mit q = 1/3 gibt nur Gewicht N = 2 die Summe 1 (N = 1: 0,5; N = 3: 1,5; Ein-Term-Zählung 2q = ⅔ ≠ 1, `H487:24`). Das T-Gegenstück (Ein-Term, Gewicht 2) hätte q_T = ½, nicht ⅓; ein Gewicht 3 (q = 1/3, 4 ln 3 für T) widerspräche C3. Folgt aus den Zahlen; ob T in (A) so zählt, ist **in (A) nicht festgelegt**.
- **Kandidat für eine trennende Messgröße außer β-Größen?** Aus den Quellen: H105 (4 ln 2) trennt (R) und (A) nicht, solange C3 gilt; ein 4 ln 3 für T oder M ist in (A) nicht festgelegt. Eine eigene Vorhersage für (A) neben β liegt damit nicht vor; gerechnet ist nur die Verschiebung der β-Größen (Tabelle in `k722_out.txt`) und die bedingte H102-Verschiebung (0,137 MeV bei Unsicherheit 0,09 MeV, davon die Eingabe γ_T/γ_M gesetzt).
