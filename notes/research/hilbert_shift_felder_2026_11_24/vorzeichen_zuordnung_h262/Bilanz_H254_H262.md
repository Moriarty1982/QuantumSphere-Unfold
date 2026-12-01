# Bilanz der Setzungen H254–H262 (θ₁₂-Störung im OP4-Strang)

**Datum:** 2026-11-29. Anlass: Regel „Bilanz der Setzungen“ (AGENTS.md) und Projektauftrag nach H262. Ziel: Lage, Stärke und Vorzeichen der Störung in
G_anti, die θ₁₂ vom TM1-Wert 1/3 (H208/H246) auf die Daten zieht (Fenster a ∈ [−40°, −18°]).

| Runde | Urteil | gesetzt | hergeleitet | wohin die offene Wahl wanderte |
|---|---|---|---|---|
| H254/k471 | trägt teilweise | Vorzeichen c₂, Rahmenfaktor 2/3 (nachträglich) | G_anti = Kantenströme ohne Umlauf; −30° = Strom auf Kante (0,1); Versatz-Antwort −30° − x/2 | Stärke, Vorzeichen |
| H255/k472 | trägt teilweise | Knotenkopie-Regel, Vorzeichenbit | a = −30° exakt; 2/3 nicht aus dualer Rahmenbasis für N̂ | Bit im Kopie↔Kante-Wörterbuch |
| H256/k473 | trägt teilweise | Kopplung c‖C+P‖², c > 0 | Gegenumlauf wählt −30° bei festem Vakuum | nach Nachfit energiegleich: nur Regel |
| H257/k474 | trägt teilweise (Diagnose) | — | Ein-Sektor-Wirkungen spektrum-blind; N̂ trägt die Knotenkopie nur unter √ | Kopien-Amplituden als eigener Freiheitsgrad |
| H258/k475 | trägt teilweise | Zuordnung Kopien-S₃ ↔ Orts-S₃, Normierung | 12 Zuordnungen, je dim 1; Geraden alle 30°; Z01/Z11 im Fenster | Zuordnung, Stärke 1,53κ* |
| H259/k476 | widerlegt | — | Kernphase richtungsblind bis 2. Ordnung, sin 3a in 3. | Zuordnung bleibt; Vorzeichen gegen L(e₈) |
| H260/k477 | trägt teilweise | V = cos 6δ, λ | Baum-Anteil null; Kraft = Versatz × 36 | Stärke als 2/3 nach 1/V″ |
| H261/k478 | trägt | Anteils-Lesart (Ströme c = (2/3)o, Massen o) | straffer Rahmen, κ = 2√(2/3)x führend; θ₁₃ Vorhersage | Stärke geschlossen |
| H262/k479 | Erkundung | — | Kernphase exakt spiegelsymmetrisch um −30°: Z01 ≡ Z11 | Zuordnung, Vorzeichen |

## Prüffragen der Regel
- **Ist das Ziel selbst eine gesetzte Eingabe?** Teilweise: das Fenster kommt aus den Daten, und die Lage −30° ist seit H254 als Strom auf der Kante (0,1)
  verstanden. Die Zuordnung verschiebt nur um ±x/2 innerhalb des Fensters; sie ist für die Vorhersage zweitrangig (θ₁₂ +0,07…+0,32σ).
- **Entsteht die Frage nur in einer gewählten Zerlegung?** Ja für die Zuordnung: Sie entsteht, weil Kopien-S₃ und Orts-S₃ als getrennte Gruppen behandelt
  werden (H258). Wäre die Kopie k fest mit einer Kante verbunden (wie in der Feldgleichung über die G₂-Kopien, H237, vorgesehen), gäbe es nur eine Zuordnung.
  Diese Verbindung ist bisher nicht hergeleitet. Das Vorzeichen entsteht aus der Orientierung L(e₈)/R(e₈); es gehört zur Feldgleichung, nicht zur Mischung.
- **Stillschweigend gewählte Weggabel:** In H254–H260 wurde die Stärke immer über Regel (iv) gesetzt; H261 hat das ersetzt. Weitere stille Gabeln nicht gefunden.

## Weggabel für den Autor
1. **Strang ruhen (empfohlen):** Vorzeichen als Regel und Zuordnung als Vorhersageband (−30° ± x/2 bzw. ± x) festhalten; Lage, Stärke und θ₁₃ sind jetzt ohne
   Datenanpassung. Weiter nur mit neuer Idee.
2. **Feldgleichung:** die Kopie↔Kante-Verbindung und die Orientierung aus der Feldgleichung (Thread Feldgleichung, G₂-Kopien) herleiten; dort wären
   Zuordnung und Vorzeichen eine Folge. Für Fable geeignet.
