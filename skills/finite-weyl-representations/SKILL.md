---
name: finite-weyl-representations
description: Prüfe Weyl- und CCR-Darstellungen, Stone–von Neumann, Clock und Shift sowie endliche Zyklusoperatoren auf Darstellungsäquivalenz, kompatible Eigenräume und modellinterne Realisierung.
---

# Weyl-Darstellungen prüfen

Bestimme zuerst den Träger, die Weyl-Relation, die zentrale Phase und den Typ der Darstellung. Bei gewöhnlichen Weyl-CCR prüfe die Voraussetzungen der gerade verwendeten Version von Stone–von Neumann (insbesondere starke Stetigkeit, Irreduzibilität und derselbe nichttriviale zentrale Charakter). Bei einem Quotienten oder kontinuierlichen Generator prüfe Domäne und Spektrum unabhängig von der Darstellungsäquivalenz.

Bei einem endlichen Zyklus:

1. Schreibe die Relation mit ihrer Konvention aus, etwa `Z S = ω S Z` für eine primitive Einheitswurzel der Ordnung q. Berechne die Eigenraummultiplizitäten von S. Invertierbares Z zyklisiert die q Grade. Auf einer vollen d-dimensionalen Darstellung erzwingt die Determinante q | d. Gleiche Gradmultiplizitäten geben die lineare Realisierbarkeit, ein algebraischer oder physikalischer Operator braucht eine eigene Konstruktion.
2. Ist der volle Träger unbalanciert, untersuche Teilräume. Die maximale balancierte Dimension ist q mal die kleinste Gradmultiplizität im betrachteten Zyklus. Für eine konkrete Konstruktion prüfe `Z†Z=P`, `Z^q=P` bei passender Normierung sowie die Weyl-Relation auf dem vollen Träger. Dokumentiere Kern, Rang und Eingabedaten.
3. Suche physikalisch verfügbare Projektoren, Ladungen oder Intertwiner (verflechtende Abbildungen zwischen Darstellungen). Ein Polynom in S vertauscht mit S. Eine äquivariante Konstruktion aus ausschließlich S-invarianten Eingaben liefert ebenfalls nur kommutierende Operatoren. Ein gewählter Bahnursprung, ein Basiswechsel oder ein mitlaufender Startprojektor sind Zusatzdaten.
4. Prüfe getrennt, ob der Operator die Produktstruktur, den Massenterm oder tatsächliche Observablen erhält und ob ein Rangkriterium eine Dynamik oder nur eine Diagnose ausdrückt.

In Quantum Sphaera liefert [H300](../../notes/research/hilbert_shift_felder_2026_11_24/bilder_zusammen_h300/Ergebnis_H300_Bilder_Zusammen.md) die Generationenbahn und ihre Stromrichtungen. Für die analytische Fortsetzung eines Zyklus siehe [Wick-Rotation](../wick-rotation-check/SKILL.md).
