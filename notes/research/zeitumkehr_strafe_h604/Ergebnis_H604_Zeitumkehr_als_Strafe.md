# Ergebnis H604 (k877): Antilineare Zeitumkehr C als Strafe auf das Feld

Stand 15.12.2026. Vorab-Notiz: `Vorab_H604_Zeitumkehr_als_Strafe.md` (Commit cf51211d, vor der Rechnung).
Modell: Opus 5.5 (Claude Code, Cloud), Denktiefe nicht dokumentiert. Strang OP1 (Stelle, Deckel u² = 0).

## Urteil: nur umbenannt (nach Wortlaut der Vorab-Regel; Erwartung der Handrechnung bestätigt, nicht blind)

Die Strafe λ‖F − C F̄‖² mit der Zeitumkehr des Bestands C = C16 ist exakt die mit θ = π/2 gedrehte J_B-Strafe:
C16 = −S(π/2) J_B S(π/2)ᵀ = −J_B(π/2) (exakt, Python und Wolfram). Sie trägt den Deckel daher genau bei θ ∈ π/2 + πℤ,
also dort, wo die feste J_B-Strafe scheitert, und nirgends bei einem Bestandswinkel. Die Wahl „θ = 0 mit J_B“ wird zur
Wahl „θ = π/2 mit C“; die Winkelwahl der Stelle ist verschoben, nicht gesenkt. Auf dem Kern wirkt C als diag(1, −1):
Fixstrahlen 0° und 90°, nicht 45°, Z2 ginge mit der C-Strafe verloren.

## Teile

| Teil | Befund | Kriterium |
|---|---|---|
| a Zerlegung | pen(C16, λ) = 2λ·1 + 2λ·Paarkopplung(M = C16), Verstimmung = |g| = 2λ (exakt, Norm 0; Wolfram W0 symbolisch in λ) | erfüllt (nicht blind) |
| b Deckelwinkel | C16 vertauscht mit L_i (i = 1…7), antikommutiert mit L8 und L_{i+8}; mit allen acht Einheiten genau bei θ/π ∈ {½, 3/2}. Deckel (10 Richtungen, stabil, Jordan (16, 32)) genau bei θ/π ∈ {0,5; 1,5} (Gitter 2400); Wolfram W2 bei π/2: (1 + x²)³², Jordan 16/32. Bei π/6, π/3, π/6 − 2φ, π/3 − 2φ, 0, π kein Deckel (max Re bis 1,7; π/3 mit λ = ½ stabil ohne Jordan-Block) | b nicht erfüllt (b' = Handrechnung erfüllt) |
| c Kern | C auf span{1, e₈} = diag(1, −1), Fixstrahlen 0°, 90°; J_B = σ_x mit 45°, 135° | nicht erfüllt |
| d Bestand | {C16, J_B} = {C16, X} = 0, [C16, J_L] = 0 (Wolfram W1). Im Bestand ist C16 die Abbildung, die Kompensator- und Partnerport tauscht (v4.9.0-r30, r51(d): T J T⁻¹ = −J, J_B = R∘T), nicht selbst der Kompensator; keine Fundstelle setzt C als Strafe auf das Feld | nicht erfüllt |
| e Zusatz | C16 = −J_B(π/2) exakt (min-Abstand 6·10⁻¹⁵ im Gitter; Wolfram W1 FullSimplify True); S(π/2) L_i S(π/2)ᵀ = L(u_{π/2})_i, S L8 Sᵀ = L8, also ist die C-Strafe bei θ das S-Konjugat der (−J_B)-Strafe bei θ − π/2; Spektren gleich (Zuordnung, max Abweichung 1,7·10⁻⁸, √ε an den Jordan-Blöcken); Wolfram W3: C bei π/6 und J_B bei π/6 − π/2 beide max Re 0,855599677167 | erfüllt ⇒ gedrehte J_B-Strafe (H602) |

Python `k877_test_h604.py` → `k877_out.txt`: 5 PASS, 2 FAIL (die FAILs sind die Kriterien b und c, keine Rundungsschwellen).
Wolfram `k877b_gegenprobe.wl` → `k877b_out.txt`: W0–W3 bestätigen a, e, Kernwirkung, Deckel bei π/2 und Instabilität bei π/6.
Erster Lauf von e' mit sortierten Eigenwerten schlug fehl (3,3), weil die Sortierung bei entarteten Eigenwerten instabil ist;
ersetzt durch Zuordnung (linear_sum_assignment), dann 1,7·10⁻⁸. Diagnose: max Re stimmt in allen geprüften Fällen überein.

## Hergeleitet / gesetzt / nachträglich
- Hergeleitet (exakt): Zerlegung, C16 = −J_B(π/2), Deckelmenge π/2 + πℤ, Kernwirkung, Klein-Relationen.
- Gesetzt bleiben: „Kompensator als Strafe auf das Feld“, der Winkel der Stelle (θ = 0 mit J_B oder θ = π/2 mit C), u² = 0,
  T-Vorzeichen (H77 Lesart B).
- Nachträglich, kein Befund: Bei λ = ½ ist die C-Strafe für θ/π ∈ [⅓, ⅔] stabil (ohne Jordan-Blöcke außer bei ½), die
  J_B-Strafe entsprechend für [−⅙, ⅙]; die Ränder liegen bei den Baumwerten π/3 bzw. π/6. Bei λ = 1 ist π/3 instabil;
  Lage der Ränder in λ nicht untersucht.
- Nichts rückwärts bestimmt.

## Seed-Liste
Gleich: 6 Zahlen, 1 Bit, 8 Setzungen. Register v5.14.0 unverändert, OP1–OP5 offen.

## Grenzen
10 zufällige Richtungen, Gitter 2400 Punkte, λ ∈ {½, 1}; Jordan-Zählung mit Rang-Toleranz 10⁻⁶; Fundstellensuche nach
fester Begriffsliste (Zeitumkehr/time reversal/C16 neben Strafe/penalty/Kompensator).

## Möglicher Folgetest
Die drei bisher geprüften Strafen (J_B, J_B(θ), C) sind alle Konjugate einer Strafe unter dem G-Fluss; ein Grund für den
Winkel der Stelle müsste von außerhalb der G-Bahn kommen, etwa aus dem stabilen Band der Strafe (Rand bei den Baumwerten,
nachträglich) als Funktion von λ: liegt der Rand für jedes λ bei π/6 bzw. π/3?
