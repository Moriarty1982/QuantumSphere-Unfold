# Vorab-Notiz H556 (k825): Ist die „2“ längs der Tiefe (Wandkette) dieselbe wie die „2“ quer dazu (Feldgleichung)?

Stand 11.12.2026, vor der Rechnung. **Teilweise nicht blind** (siehe unten). Anlass: Auftrag des Autors („weiter“), Nachtrag aus H554.
Bezug: OP1, Wandkette, H280, H288, H318, H552, H554. Nummern H556, k825 gegen `main` und offene PRs geprüft (frei).

## Frage
In der Wandkette steht die Zahl 2 als Drehrate längs der Tiefe: u_eff = j + (K_ρ/2)·i, Rang 1 bei K_ρ = ±2 (H280, H552). In der
Feldgleichung D_θ steht sie als Drehrate quer zur Tiefe: lichtartiger Tiefenfluss bei K² + K_perp² = 4ω² und K_ρ = 0 (H318, H554).
Ist das dieselbe Aussage in zwei Schreibweisen, und wenn ja: Verträgt sich die Wandkette (Ringrate 2, Meridianrate 1 oder 2) mit ihr?

## Vorwissen geprüft
- **H554 (k823):** det M_V1 = (4ω² + 4iK_ρω − K² − K_perp² − K_ρ²)⁶·(4ω² − 4iK_ρω + 3(K² + K_perp² + K_ρ²))²/2¹⁶; bei K_ρ = 0
  charakteristisches Polynom (ω² − κ²/4 − λ²)⁶·(ω² + 3κ²/4 − λ²)² mit κ² = K² + K_perp²; sechs Jordan-Blöcke bei κ = 2ω; M vertauscht
  nicht mit J. Bei K = K_perp = 0 Eigenwerte ±(ω + iK_ρ/2) siebenfach, ±(ω − 3iK_ρ/2) einfach.
- **H318 (k542):** j ↔ i·L(e₈), i ↔ L(e₈)L(u); u² = 0 ist der Lichtkegel ω = k; D_θ unterscheidet t und it nicht.
- **H288 (k505):** Gewicht ½ von G auf den Richtungen, 3/2 auf dem Kern; H295: L(e₈) = 2G = −R(e₈) auf den Richtungen.
- **H280, H552:** Kräuselung längs der Tiefe, d(θ) = exp(−θi/2). **H546c:** auf dem Kern d(θ) = S(θ/3).
- **k790:** ohne Meridianvarianz (K_perp = 0) keine Quantisierung des Schlauchradius.
- Suche nach einer Zusammenführung der zwei Lesarten („längs“ gegen „quer“) unter `notes/research/`: kein Vorbefund.

## Aufbau
𝕊 und Operatoren wie k823 (V1, die tatsächliche Form von D_θ im mitgedrehten Rahmen). Python exakt/numerisch, Gegenprobe Wolfram.
- **Teil a (Isomorphie, blind).** K_ρ = 0, κ beliebig: Gibt es einen 12-dimensionalen M-invarianten Unterraum U, auf dem
  M² = (ω² − κ²/4)·1 gilt, und Operatoren J_w = (Spiegelanteil von M)/ω, I_w = (Drehanteil von M)/(κ/2) mit J_w² = 1, I_w² = −1,
  {J_w, I_w} = 0 auf U, so dass M|_U = ω·J_w + (κ/2)·I_w ist? Das wäre die Wandalgebra mit u_eff = j + (κ/2ω)·i, sechsfach.
  Dazu: Lage von U gegen Kern und Richtungen (Gewichte auf C und A), Unabhängigkeit vom Richtungspaar, Verhalten des
  4-dimensionalen Rests (Faktor ω² + 3κ²/4).
- **Teil b (Herkunft der 2).** Ersetzt man G durch G_g mit Gewicht g auf den Richtungen (G_g = g·L₈-artig auf A, Kern unverändert;
  genaue Form: G_g = G + (g − ½)·L₈·A), wird die Null-Bedingung dann κ = ω/g? In der Wandalgebra mit d_g(θ) = exp(−gθi): u_eff² =
  1 − g²K_ρ²? Beide „2“ wären dann 1/g mit g = ½.
- **Teil c (Tiefe in D_θ).** K = K_perp = 0: M auf den Richtungen und auf dem Kern. Mit reeller Rate a in x₀ statt iω (elliptische
  Lesart, ohne x₀ = it): Verschwindet M auf den Richtungen bei K_ρ = 2a, und mit welchem Rang?
- **Teil d (Verträglichkeit mit der Kette, nicht blind).** Unter dem Wörterbuch „Tiefenrate der Wandalgebra = Querrate κ von D_θ“:
  Rang 1 ⇔ κ = 2. Mit Ringrate K = 2 folgt K_perp = 0; mit K_perp = 1 oder 2 folgt K = √3 oder 0. β = K/(k + c) für K = √3,
  k = 1 … 8, gegen das Fenster [0,54907; 0,54978] (Bericht).

## Entscheidungskriterien (fest)
- **H556a:** Teil a gilt exakt (Reste ≤ 10⁻¹², Wolfram symbolisch 0) für alle geprüften Richtungspaare.
- **H556b:** Teil b: Null-Bedingung κ = ω/g in D_θ und K_ρ = 1/g in der Wandalgebra für g ∈ {¼, ½, 1, 3/2}.
- **H556c:** Unter dem Wörterbuch aus Teil d liegt ein Punkt der Wandkette (K = 2 mit K_perp ∈ {1, 2}) auf κ = 2, oder die Kette
  kommt mit K_perp = 0 aus.
- **Urteil:** *trägt*, wenn a, b und c gelten (dann wären Tiefenrate und Ringrate eine Annahme). *Trägt teilweise*, wenn a und b gelten,
  c nicht: Die Zahl ist dieselbe (Kehrwert des Gewichts ½ von G bzw. des Spin-Lifts), die Richtungen sind verschieden, und die Kette ist
  mit der Feldgleichung in dieser Lesart nicht verträglich. *Widerlegt*, wenn a oder b nicht gilt.
- **Was nicht zählt:** ein anderes Wörterbuch als das in Teil d genannte, nachträglich gewählte Unterräume, Abgleich mit dem Fenster
  außer als Bericht.

## Was vorab feststeht (nicht blind) und Erwartung
- Nicht blind: Teil d (Arithmetik: 4 + K_perp² ≠ 4 für K_perp ≠ 0; k790 verlangt K_perp ≠ 0). Also ist c nicht erfüllt. Die Eigenwerte
  in Teil a und c sind aus H554 bekannt.
- Blind: ob M auf U wirklich die Wandalgebra trägt (M² skalar, Zerlegung in Spiegel und Drehung, Lage von U), Teil b, der Rang in Teil c.
- Erwartetes Urteil: trägt teilweise.

## Seed-Liste
Kein Eintrag kann direkt fallen. Der Test könnte zwei Restannahmen der Wandkette (Verzweigungs-Lesart mit Tiefenrate 2, „eine Rate“)
auf eine zurückführen. Ohne „trägt“ bleibt die Liste gleich.

## Frame und Versatz
Rahmenfrei in 𝕊 und in der Wandalgebra, Wandeinheiten, x₀ = it als Lesart aus H318. Kein Vergleich mit Messwerten; das Fenster nur als
Bericht in Teil d. Werkzeug D_θ: invariant sind Spektrum und Jordan-Struktur.

## Grenzen
θ(x) linear im Feldraum gesetzt; nur V1; G_g in Teil b ist eine Hilfsfamilie, kein Bestand.
