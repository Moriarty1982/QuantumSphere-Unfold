# v4.10.0-r77: θ₁₂-Strang I – Korrektur der H208-Weggabel, Spin-Lift auf dem Kopien-Kreis, Vorzeichen der θ₁₂-Richtung, warum Vorzeichen und Stärke nicht schließen

Register-/Berichtsrunde ohne neue Rechnung (Stand 29.11.2026). Hält H246, H247 und H249–H257 fest (Skripte k463, k464, k466–k474, je mit
Wolfram-Gegenprobe). **Korrigiert eine frühere Aussage:** die H208-Weggabel „θ₁₂ ≳ 0,315 mit maximaler CP oder zentrales θ₁₂ (≈ 0,304) nur mit
|sin δ| ≈ 0,65“, eingetragen im Vorhersage-Register r75.3 (Zeile „sin²θ₁₂, structural reading H206–H208“, mit Widerlegungskriterium „JUNO zentral
nahe 0,3036 zusammen mit maximaler CP“) und in r75.4. Sie gilt nur für Einzelrichtungen und Paare; mit drei Richtungen (K₂, K₊, K₁ in G_anti) ist
0,3036 mit |sin δ| = 0,980 erreichbar. Grund: Fehler im Suchumfang von H208, gefunden durch Modellfortschritt (H246), kein Nachjustieren nach einer
Messung. Es bleiben: v₀ exakt Eigenvektor (|U_e1|² = 2/3) und die Minimalvorhersage mit K₂ allein, sin²θ₁₂ = 0,3195. H208 hatte keine eigene Runde;
die Aussage stand nur in der Ergebnis-Notiz und im Register r75. Das neue Register schreibt r80.

**H248:** nie vergeben. `git grep` findet H248/k465 nur als Reservierung in der Ergebnis-Notiz H247 und in `Fragenliste_2026_11_27.md`
(„reserviert für den Mischungsstrang“); keine Vorab-Notiz, kein Skript, kein Ordner. Bleibt unbenutzt (r77.2a).

| Teil | Inhalt | Urteil |
|---|---|---|
| r77.1 | H246: ℤ₃-Regel legt θ₁₂ nicht fest; Boden in G 0,2637 (unter den Daten), in G_anti 0,3094; nachträglich Familie X(a) in G_anti trifft 0,3036 bei a = −29,47° | trägt teilweise |
| r77.1a | **Korrektur zu H208** (Register r75.3/r75.4): Weggabel θ₁₂ ↔ δ_CP nur für Paare; Widerlegungskriterium zurückgezogen; 0,3195 mit K₂ bleibt | Korrektur (append-only) |
| r77.2 | H247: Spin-Lift S(θ) = exp(θG), G = −½L(e₈) − R(e₈); Holonomie −1; Ladungen 3/2 : 1/2 (Kern : Richtungen); ℤ₆; kein Treffer für φ | trägt teilweise |
| r77.2a | H248 nie vergeben | Vermerk |
| r77.3 | H249: Mischung im Spinorbild; c = √2·o₁, b² = −o₀o₂; v₀ = Zustand der negativen Wurzel; G_anti ℤ₃-Dublett; Vorzeichen von a gesetzt | trägt teilweise |
| r77.4 | H250: keine kanonische Orientierungsabbildung; nur 3δ eichinvariant; Spinor-Lesart der Majorana-Phase ausgeschlossen | widerlegt |
| r77.5 | H251: Vorzeichen der θ₁₂-Richtung aus der Chiralität L(e₈), unter gesetzter Kernphasen-Bedingung; Anker offen | trägt teilweise |
| r77.6 | H252: Regel (iii) folgt nicht aus H207; Regel (iv) „θ₁₃ fest“ gesetzt | trägt teilweise (grob) |
| r77.7 | H253: Kommutator-Kopplung der Sektorfelder; Nabe = Elektron, G_anti geladen und T-ungerade | widerlegt |
| r77.8 | H254: K₂-Term am Spinorfeld; K₂ im Wortlaut widerlegt; W2Δ bei −31,13° nur mit gesetztem Bit; Faktor 2/3 nachträglich | trägt teilweise |
| r77.9 | H255: 2/3 nicht aus der Rahmenbasis; Knotenkopie F3 (a = −30°, κ = 2√(2/3) sin x) gesetzt; Bit ≠ L(e₈) | trägt teilweise |
| r77.9a | Bilanz der Setzungen nach H254/H255 (Regel r45) | Bilanz |
| r77.10 | H256: Vorzeichen aus Stabilität nur bei festem Vakuum; nach Nachfit blind; Regel „Gegenumlauf“ | trägt teilweise |
| r77.11 | H257: Diagnose – N̂ enthält die Knotenkopie nur unter einer Wurzel (b ∝ s_b√x); Spektrum-Blindheit; σ = (0↔2)∘K tauscht s_b | trägt teilweise |
| r77.11a | Bilanz fortgeschrieben; Autor wählt Weg 2 (Kopien-Amplituden als Freiheitsgrad, weiter in r78) | Bilanz |
| Register | Korrektur von r75.3/r75.4 (Zeile H206–H208); alle anderen Zeilen unverändert, H227 unverändert | Korrektur |

Rundentext: `rounds/v4100_r77_round.tex` (zum wörtlichen Anhängen an `sources/research/parts/v4100-post-release-layers.tex`). Quellen: Ordner unter
`notes/research/hilbert_shift_felder_2026_11_24/` (`theta12_z3_h246/` bis `diagnose_schliessen_h257/`, dazu `theta12_tm1_h208/`). Kein Qiskit, kein
HDL/MMA-Vergleich. Guards unverändert (Γ_guard = (1,1,1,1,1), R_glob = (0,1,1,1,1), β₄ = 1/256), OP1–OP5, C5, C6/T2 offen.
