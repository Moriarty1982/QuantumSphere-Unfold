# Ergebnis H554 (k823): Die Feldgleichung D_θ bindet die Raten der Wand nicht aneinander; sie kennt nur die Quadratsumme der Querraten

**Stand:** 11.12.2026. Vorab-Notiz `Vorab_H554_Eine_Rate_aus_der_Feldgleichung.md` (Commit 7a02b22b, vor der Rechnung, unverändert).
Rechnung `k823_test_h554.py` → `k823_out.txt` (Python numpy/scipy und sympy, 20 von 20 Kontrollen bestanden), Gegenprobe
`k823b_k824b_gegenprobe.wl` → `k823b_k824b_out.txt` (Wolfram, eigene Sedenion-Implementierung, exakt; stimmt überein). Rechnung Claude
Sonnet (Subagent); Hypothese, Kriterium, Gegenprobe und Urteil Claude Fable 5.2. Freier Arbeitsspeicher 15,7 GB. Teil a nicht blind,
Teil b bis d blind.

## Urteil: widerlegt
H554a ist in beiden Varianten nicht erfüllt (der Aufbau reproduziert die Wandbedingung K_ρ = ±2ω nicht), H554b und H554c ebenfalls nicht.

## Ergebnis
**Teil 0.** S(θ)L(e₈)S(θ)ᵀ = L(e₈), S(θ)L(n)S(θ)ᵀ = L(u_θ(n)), Clifford-Relationen für 42 Basispaare und 10 Zufallspaare, Produktregel
für Variante V1: alle bestanden. V1 ist also die tatsächliche Form von D_θ(x) im mitgedrehten Rahmen.

**Teil a (nicht blind).** M_exp² = (ω² − k_ℓ² − k_m²)·1 (468 Fälle, Wolfram symbolisch 0). Runder Kegel, wie vorab notiert.

**Teil b.** Tiefen-Erzeuger im mitgedrehten Rahmen, Determinante exakt (sympy und Wolfram, unabhängig vom Richtungspaar):
- V1: det M = (4ω² + 4iK_ρω − K² − K_perp² − K_ρ²)⁶ · (4ω² − 4iK_ρω + 3(K² + K_perp² + K_ρ²))² / 2¹⁶
- V2: det M = (2ω + iK_ρ)¹² · (4ω² − 4iK_ρω + 4K² + 4K_perp² + 3K_ρ²)² / 2¹⁶

Für reelle Raten und ω ≠ 0 hat V2 keinen Eigenwert 0. V1 hat ihn genau bei **K_ρ = 0 und K² + K_perp² = 4ω²**; dort stehen sechs
Jordan-Blöcke der Größe 2 (dim ker M = 6, dim ker M² = 12; auf dem ganzen Kreis, für alle geprüften Richtungspaare). Die Tiefenrate
geht als Drehung um e₈ ein, die mit dem Spiegel i·L(e₈) vertauscht (Eigenwerte ω + iK_ρ/2 siebenfach und ω − 3iK_ρ/2 bei
K = K_perp = 0); sie kann den Spiegel nicht aufheben. K und K_perp treten nur als K² + K_perp² auf. M vertauscht nicht mit J, Kern und
Richtungen trennen sich nicht.

**Teil c.** (2, 2, 2), (2, 2, 1), (2, 0, 0), (2, 2, 0) bei ω = 1: in beiden Varianten kein Eigenwert 0, kein Jordan-Block (kleinster
Singulärwert 1,00 bis 1,41).

**Teil d (Bericht).** Mit Impulsen p_ℓ, p_m im mitgedrehten Rahmen verschiebt sich der Ort in V1 (Nullstellen auch bei K_ρ ≠ 0, etwa
p = (1, 0) bei (1,98; −0,35; 1,98)); V2 bleibt ohne Eigenwert 0. Nur numerische Stichproben.

## Lesart
- **Hergeleitet (exakt, zwei Werkzeuge):** Die Feldgleichung D_θ mit einem Winkel θ(x), der linear in Tiefe, Ring und Meridian läuft,
  hat einen lichtartigen Tiefenfluss nur ohne Drehung längs der Tiefe und nur, wenn die Quadratsumme der Querraten 4ω² ist. Eine
  Gleichheit der Raten folgt nicht; (2, 2) und (2, 1) für Ring und Meridian sind sogar ausgeschlossen, zulässig wäre etwa (2, 0).
- **Der Aufbau ist kein Abbild der Wandgleichung.** In der Wandalgebra hebt die Drehung längs der Tiefe den Spiegel auf (u_eff² =
  1 − K_ρ²/4, H552). In D_θ tut das die Drehung quer zur Tiefe (H318: u² = 0 ist der Lichtkegel ω = k). Beide Bilder teilen die Zahl 2
  (Gewicht ½ von G auf den Richtungen, K/2 = ω), aber sie ordnen sie verschiedenen Richtungen zu.
- **Gesetzt bleibt:** „eine Rate“ (oder Ringrate 2 und Meridianrate), θ(x) linear im Feldraum, x₀ = it, ω = 1.
- **Nachträglich (kein Befund, kein Test):** Liest man die Wand der Kette nach H318 (Tiefe x₈, Drehung nur quer), dann wäre die
  Bedingung K² + K_perp² = 4 und damit K_perp = 0 bei K = 2. Das widerspricht der Kette (k790: ohne Meridianvarianz keine
  Quantisierung). Die beiden Lesarten der Zahl 2 (H280/H552 längs der Tiefe, H318 quer) sind im Bestand nicht zusammengeführt.

## Kontrollen und Grenzen
Frame und Versatz: rahmenfrei in 𝕊, x₀ = it als Lesart aus H318, kein Vergleich mit Messwerten. Grenzen: θ(x) linear ist gesetzt; nur
zwei Varianten des Zusatzterms; Moden mit Impuls im mitgedrehten Rahmen nur als Stichprobe; D_θ ohne Massenterm. Erster Lauf des
Skripts lief in ein sympy-Zeitlimit (volles charakteristisches Polynom); danach Determinante voll, Polynom in Spezialfällen. Zwei
Gitterpunkte (0; 0,5; 2) und (0; 2; 0,5) erscheinen in der Ausgabe als Nullpunkte, sind aber Schwellen-Artefakte (|λ|¹⁶ unter 10⁻⁹);
echt sind nur (0, 2, 0) und (0, 0, 2). Kein Kriterium ist betroffen.

## Folgen
- **Seed-Liste:** Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); nicht geändert. OP1 offen. Register v5.13.0 unverändert.
- Restannahmen der Wandkette unverändert: Verzweigungs-Lesart, „eine Rate“ bzw. Ringrate 2 und Meridianrate, Tiefe ½ ln 3 mit u² = 0,
  Auswahl k = 4 (Fenster), Drehsinn H540 (Fenster), η nicht gebaut (H543).
