# Ergebnis H556 (k825): Die „2“ der Wandkette und die „2“ der Feldgleichung sind dieselbe Zahl, aber in verschiedenen Richtungen

**Stand:** 11.12.2026. Vorab-Notiz `Vorab_H556_Die_Zwei_laengs_und_quer.md` (Commit ccb576a9, vor der Rechnung, unverändert). Rechnung
`k825_test_h556.py` → `k825_out.txt` (Python numpy und sympy, 43 von 44 Kontrollen; die eine nicht bestandene ist eine nicht eingetretene
Erwartung in Teil c, kein Kriterium), Gegenprobe `k825b_k826b_gegenprobe.wl` → `k825b_k826b_out.txt` (Wolfram, Teil a symbolisch null;
stimmt überein). Rechnung Claude Sonnet (Subagent); Hypothese, Kriterium, Gegenprobe und Urteil Claude Fable 5.2. Freier Arbeitsspeicher
15,7 GB. Teil d nicht blind, Teil a bis c blind.

## Urteil: trägt teilweise
H556a und H556b erfüllt, H556c nicht erfüllt.

## Ergebnis
**Teil a (Isomorphie).** Bei K_ρ = 0 zerfällt der Tiefen-Erzeuger M = ω·J_m + R_m (J_m = i·L(e₈), R_m = L(e₈)(K·L(n_ℓ) +
K_perp·L(n_m))G) exakt: {J_m, R_m} = 0 auf ganz 𝕊, und M² hat nur die zwei Eigenwerte ω² − κ²/4 (zwölffach) und ω² + 3κ²/4 (vierfach),
κ² = K² + K_perp². Auf dem zwölfdimensionalen Unterraum U gilt J_m² = 1, I_w² = −1 mit I_w = R_m/(κ/2), {J_m, I_w} = 0, also
**M|_U = ω·J_m + (κ/2)·I_w**: die Wandalgebra mit u_eff = j + (κ/2ω)·i, sechsfach. U liegt ganz in den Richtungen (P_U·C = 0), ist
unabhängig von ω und vom Betrag κ und hängt nur an der Richtung von (K, K_perp). Der vierdimensionale Rest enthält den ganzen Kern und
zwei Richtungen; dort wirkt R_m als Spiegel (M² = ω² + 3κ²/4), kein Null-Fluss.

**Teil b (Herkunft der 2).** G wirkt auf den Richtungen als ½·L(e₈) (exakt). Mit Gewicht g statt ½ ist die Determinante
(g²κ² − ω²)⁶·(3gκ² + 2ω²)²/4: Null-Bedingung κ = ω/g, sechs Jordan-Blöcke, für g = ¼, ½, 1, 3/2 geprüft. In der Wandalgebra mit
d_g(θ) = exp(−gθi) ist u_eff² = 1 − g²K_ρ², Rang 1 bei K_ρ = 1/g. Beide „2“ sind der Kehrwert desselben Gewichts ½.

**Teil c (Tiefe in D_θ).** Bei K = K_perp = 0 vertauscht M mit J; auf den Richtungen ±(ω + iK_ρ/2), auf dem Kern ±(ω − 3iK_ρ/2). In
der elliptischen Lesart (reelle Rate a in x₀) verschwindet M bei K_ρ = 2a auf allen 14 Richtungen ganz (Rang 2, nur der Kern bleibt,
Eigenwerte ±4ia), ohne Jordan-Block. Die vorab vermutete Jordan-Struktur gibt es dort nicht.

**Teil d (nicht blind).** Unter dem Wörterbuch „Tiefenrate der Wandalgebra = Querrate κ von D_θ“ heißt Rang 1 κ = 2. Mit Ringrate 2
folgt K_perp = 0 (gegen k790), mit K_perp = 1 folgt K = √3; β = √3/(k + c) liegt für kein k ≤ 8 im Fenster (0,656 bei k = 3, 0,476 bei
k = 4). Die Punkte der Kette haben κ² = 5 oder 8.

## Lesart
- **Hergeleitet (exakt, zwei Werkzeuge):** Die Feldgleichung enthält die Wandalgebra der Kette wörtlich, sechsfach, auf zwölf
  Richtungen. Der Spiegel ist die Zeit (i·L(e₈), Stärke ω), die Drehung kommt von der Drehung des Rahmens quer zur Tiefe (Stärke κ/2).
  Die Zahl 2 in „Rang 1 bei Rate 2“ ist in beiden Bildern 1/g mit g = ½, dem Gewicht von G auf den Richtungen (H288) bzw. dem
  Spin-Lift d(θ) = exp(−θi/2).
- **Nicht dasselbe:** Die Kette legt die Rate 2 längs der Tiefe (Kräuselung, H280), die Feldgleichung quer dazu. Eine Drehung des
  Rahmens längs der Tiefe hebt in D_θ den Spiegel nicht auf (Teil c). In der Lesart der Feldgleichung müsste die Quadratsumme von Ring-
  und Meridianrate 4 sein; die Kette braucht 5 oder 8. Die Wandkette ist damit kein Lösungstyp von D_θ in diesem Aufbau.
- **Gesetzt bleibt:** Verzweigungs-Lesart mit Tiefenrate 2, „eine Rate“ bzw. Ringrate 2 und Meridianrate, θ(x) linear, x₀ = it.
- **Nachträglich (kein Befund, kein Test):** Der Kern nimmt an der Wandalgebra in D_θ nicht teil (U liegt in den Richtungen). Das
  passt zu H545/H553 (der Zusatzterm verbindet nur Kern und Richtungen) und steht quer zu den Lesarten, in denen die Wand eine Aussage
  über den Kern ist (H276, H479).

## Kontrollen und Grenzen
Frame und Versatz: rahmenfrei, Wandeinheiten, x₀ = it als Lesart aus H318; Fenster nur als Bericht. Grenzen: θ(x) linear gesetzt, nur
V1, G_g ist Hilfsfamilie. Erster Lauf ohne Skriptfehler.

## Folgen
- **Seed-Liste:** Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); nicht geändert. OP1 offen. Register v5.13.0 unverändert.
- Restannahmen der Wandkette unverändert; neu benannt ist der Widerspruch zwischen der Lage der Rate 2 in der Kette (Tiefe) und in der
  Feldgleichung (quer).
