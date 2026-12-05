# Ergebnis H478 · Die „Halb“-Setzungen sind keine Ablesungen eines Punkts; sie hängen an zwei getrennten Wahlen (Kern, Spiegelung)

Datum 05.12.2026. Vorab `Vorab_H478.md` (Commit 46f618b, vor der Rechnung, unverändert). Rechnung `k708_setzungen_wurzel_h478.py` → `k708_out.txt`
(Python, numerisch), Gegenprobe `k708b_gegenprobe.wl` → `k708b_out.txt` (Wolfram, exakt, über den Wolfram-Evaluator ausgeführt; alle Zahlen gleich).
Hypothese, Kriterium, Vorwissen und Urteil: Fable. Rechnung und Gegenprobe: Sonnet-Subagent.

## Urteil: widerlegt (nach der Vorab-Regel)
K1 ist erfüllt. K2 und K3 sind für den 45°-Strahl formal erfüllt, aber die Kontrollen zeigen, dass der Punkt 45° darin keine Rolle spielt: Der
0°-Strahl leistet in K2 dasselbe, und in K3 leistet jeder Kern-Strahl dasselbe. Die Wurzel-Setzung W („der Zustand, den M abliest, ist unter dem
Frame-Tausch von beiden Seiten fest“) erzeugt also C1 und u² = 0 nicht. Was bleibt, ist eine Karte: Die Namen fallen in vier Gruppen, und
innerhalb der „Halb“-Gruppe gibt es zwei getrennte Wahlen statt einer.

## Befunde der Rechnung
| Teil | Befund | Status |
|---|---|---|
| K1 | Auf dem Kern ist J_B = X = L8·C16 = σ_x (Viertelphase mal Zeitumkehr = Frame-Tausch). C_B·C_X = \|v₊⟩⟨v₊\| auf ganz ℝ¹⁶ (Rang 1). C_L ist der Kernprojektor. v₊ ist unter C fair (½ : ½). e₊ = ½(1 + σ_x) = \|v₊⟩⟨v₊\|. Alle Reste 0 (exakt). | erfüllt (teils nicht blind) |
| K1, Eigenstrahlen | Unter den vertauschenden Paaren aus {C, J_B, X, J_L, J_L·C} gibt es genau zwei Familien von Eigenstrahlen der Dimension 1, beide im Kern: Paare aus {J_B, X, J_L} geben 45°/135°, Paare mit C geben 0°/90°. J_L allein passt zu beiden. | blind |
| K2 | Kern, 2 Variablen: Der Bahn-Spann von harm(⟨v₊, x⟩^k) unter e^{tG} hat Dimension 1, 2, 2, 2, 2, 2 (k = 0 … 5) und ist genau span{Re w₀^k, Im w₀^k}. **Kontrolle (a): Vom 0°-Strahl aus identisch.** Kontrolle (b), Quaternionen: von (e₀ + e₁)/√2 aus Dimension 4, 6, 10. Vom Kern-Strahl aus mit der Projektion in 4 Variablen Dimension 2, 3, 4; für k ≥ 2 liegt die Bahn nicht im Raum der Kern-Moden. | Punkt spielt keine Rolle; C1 folgt in voller Dimension nicht |
| K3 | Für jeden Kern-Strahl (45°, 0°, 20°) ist der Annullator {u : u·v = 0} in der Wandalgebra genau eine Gerade mit u² = 0, ebenso für uᵀ. Die Geraden sind n∓ = e± i e∓, gebaut aus den Idempotenten der Spiegelung, die den Strahl festhält (45°: J_B, 0°: C, 20°: die Spiegelung zu 20°). | Punkt spielt keine Rolle |

## K4 · Was jede Form zusätzlich braucht
| Form | folgt aus W und Bestand? | was fehlt |
|---|---|---|
| Z2 (Kern 45°, fair unter C, K = ⅔, fest unter der Viertelphase, Kanal J_B) | ja, das ist W auf dem Kern (so schon H386, H380, H389, H472) | nichts außer W selbst; W ist die Setzung |
| HC-Hälften ½(1 ± j) | ja, mit j = J_B auf dem Kern | Zuordnung j = J_B (in H389 als Annahme vermerkt) |
| C1 (M zählt nur Kern-Moden, Teil von S2) | nein | „im Kern“ genügt in 2 Variablen (jeder Kern-Strahl), in voller Dimension nicht (K2 b; H475). Eigene Lesart: Projektor (1 + J_L)/2 auf jedem Faktor |
| u² = 0 | nein | gilt für den Annullator jedes Strahls; eigene Lesart: „die Wand hat einen ruhenden reellen Strahl“. Der Winkel des Strahls ist dann Z2. Unverträglich mit (k+1)² an derselben Wand (H372) |
| Z4 (λ = ⅔) | nein | Anteils-Lesart (H379: die zwei ⅔ messen verschiedene Vektoren) |
| S10 | nein | Stromerhaltung beim Spalten; bei v₊ nur der Sonderfall z = 0 (faire Hälften) |
Zusätzliche Lesarten: vier (C1, u² = 0, Z4, S10). Kein Seed-Eintrag der Gruppe fällt.

## Teil A · Karte der Setzungen (Zusammenstellung, nicht blind)
**Gruppe 1, Spiegelung im Kern (eine Wahl, viele Namen).** Z2 ⇔ Kern bei 45° ⇔ fair unter der Zeitumkehr C ⇔ Eigenstrahl von J_B ⇔ fest unter
der Viertelphase ⇔ K = ⅔ lichtartig in (1, J) ⇔ Vorzeichen β > 0 mit Kanal J_B. Das sind bewiesene Gleichwertigkeiten (H379, H380, H386–H392,
H471, H472, hier K1). Inhalt der Wahl: Unter allen Spiegelungen des Kerns (Familie T(a, b) aus H380; D4 aus H392) liest die Koide-Ablesung
die des Frame-Tauschs J_B und nicht die der Zeitumkehr C. Kürzeste Fassung: **S1 gilt für den Zustand, nicht nur für die Regel.**

**Gruppe 2, Kern statt Richtungen.** C1 in S2 ⇔ größte G-Ladung je Grad ⇔ größter J-Grad ⇔ Seite (1 + J)/2 (H363, H474–H476). Getrennt von
Gruppe 1: J_L passt zu 45° und zu 0° (K1), und Z2 als Lichtbedingung ist zweiseitig (H476). Die Zahl 2 folgt aus dem Kern, S6 und S1 (H474).

**Gruppe 3, ruhender Strahl der Wand.** u² = 0 ⇔ Einbahn ⇔ Haftung ⇔ Nullteiler ⇔ Feld des Lichtpunkts ⇔ kleinste Verdrehung ⇔ gleiche
Gewichte (H276–H296, H311). Hier neu: gleichwertig mit „die Wand hat einen ruhenden reellen Strahl“, für jeden Strahl. Kein Seed-Eintrag
(das Register nutzt S2; H372: nicht beides an derselben Wand). Mit Gruppe 1 verbunden nur über die Frage, welcher Strahl ruht.

**Gruppe 4, Orientierungen (diskret).** Klammerungs-Bit in S3, S4 (Lage), S11 (Zweig und reelle Form), B4 (relatives S₃-Element). Paarweise
getrennt nachgewiesen: S4/S11 (H378), S4/B2 (H446), S6/S4 (H419), S11/B4 (H470), Baum-Vorzeichen/δ_CP (H427). Die Alternativen sind Bilder
unter Symmetrien des Bestands (H416), deshalb wählt kein Bestandsprinzip. Zusammen folgen aus ihnen B1, B2, S9 (gestrichen).

**Einzeln.** S6 (Zeit, legt mit S8 das i fest; H404, H413), S8 (Wörterbuch; H407), S10 (H359; mit S2 nur bei m = 0 verträglich, H415),
S2-Rest (C2 Casimir, alle Spins; H360–H364, H471).

**Brücken zwischen den Gruppen (bewiesen).** S1 → Z2 bis auf W (H386). S1 + S6 → Zahl 2 in S2 (H474). S3 + Z2 + Z3 → Massenordnung (H357).
S3 + Z4 + B4 → Ebene (H450/H451). S6 + S8 + B4 → Vorzeichen von δ_CP (H468). S3 + S11 → Zweig π/6 − φ (H245). S4 + S8 → s = +1 (H293/H295).

**Paare ohne Befund im Bestand (ungeprüft):** S1–S3, S1–S4, S1–S8, S1–S10, S2–S3, S2–S4, S2–S8, S2–S11, S3–S8, S3–S10, S4–S10, S4–Z4, S8–S10,
S8–Z2, S8–Z4, S10–S11, S10–Z2, S10–Z4, S10–B4, S11–Z2, S11–Z4, S4–B4 direkt, S6–Z4.

## Hergeleitet / gesetzt / nur umbenannt
- Hergeleitet (exakt, blind): zwei Familien von Eigenstrahlen (45°/135° über den Frame-Tausch, 0°/90° über die Zeitumkehr); Kern-Moden
  hängen in 2 Variablen nicht vom Strahl ab; der Annullator jedes Kern-Strahls ist eine Nullgerade.
- Nur umbenannt: Z2 als „S1 gilt für den Zustand“ (W); u² = 0 als „ruhender Strahl der Wand“.
- Gesetzt bleiben: W bzw. Z2; C1; u² = 0 (außerhalb der Liste); Z4; S10; alle Orientierungen.

## Lesart
Die Namen sind nicht ein Problem, sondern drei: (1) welche Spiegelung des Kerns die Ablesung benutzt (Z2), (2) warum M nur den Kern sieht
(C1), (3) ob die Wand zu M einen ruhenden Strahl hat (u² = 0). Die fünf bis sieben Namen je Gruppe sind jeweils wirklich dieselbe Aussage.
Zwischen den Gruppen gibt es keinen gemeinsamen Punkt: Der Strahl 45° trägt nur Gruppe 1. Die engste Stelle der Liste ist Z2: Es ist S1,
angewandt auf den Zustand statt auf die Regel, und damit die einzige Zahl, die an einer schon vorhandenen Setzung hängt.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Vermerk bei Z2 (W-Fassung) und S2 (C1 getrennt von Z2).

## Grenzen
Die Karte in Teil A fasst vorhandene Ergebnisse zusammen und prüft sie nicht neu. Die Gruppe ⟨C, L8, R8⟩ wurde nur über fünf Involutionen
abgetastet, nicht vollständig aufgezählt. K2 in voller Dimension nur für Quaternionen (k ≤ 3). Python rechnet numerisch (sympy fehlte), exakt ist
nur die Wolfram-Gegenprobe. Mögliche nächste Fragen (nicht gerechnet): Kopplung von Gruppe 1 und 3 („ruht an der Wand der J_B-feste Strahl?“,
gegen H372 zu prüfen); die ungeprüften Paare mit S10.
