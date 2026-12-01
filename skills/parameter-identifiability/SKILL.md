---
name: parameter-identifiability
description: Prüfe anhand von Sensitivitäten, Messkovarianz und Profilen, welche Modellparameter oder Parameterkombinationen Daten bestimmen und wo lokale oder globale Entartungen bleiben.
---

# Parameter-Identifizierbarkeit

- Lege freie Parameter, feste Eingaben, Observable, Messframe, zulässigen Bereich und Kovarianz fest. Wähle begründete Parameterkoordinaten, etwa Logarithmen für strikt positive Größen. Dokumentiere Einheiten und bei fitbedingten Abhängigkeiten die gemeinsamen Messungen.
- Bilde die Jacobi-Matrix der Observablen und gewichte sie bei regulärer Messkovarianz mit deren inverser Quadratwurzel. Prüfe singuläre oder unzuverlässige Kovarianz in ihrem tatsächlich gestützten Unterraum. Vergleiche gewichtete und ungewichtete Richtungen mit expliziter Skalierung. Bei fester Kovarianz ergibt das Gram-Produkt der gewichteten Jacobi-Matrix die lokale Fisher-Information für ein Gaußmodell.
- Gib Singulärwerte, schwache Parameterkombinationen und Stabilität gegenüber Schrittweite, Toleranz und Messpunkt an. Volle lokale Rangzahl schließt mehrere entfernte Lösungen nicht aus. Verfolge schwache Richtungen mit Profilen, Nebenbedingungen und einer Suche nach diskreten Zweigen.
- Teste, ob eine vorgeschlagene neue Messgröße eine fehlende Richtung tatsächlich anregt. Werte daraus gewonnene Prognosen an unabhängigen Daten aus. Ein kleiner Fitrest oder ein Parameterwert am Rand ersetzt diese Prüfung nicht.

Projektbeispiel: [Abhängigkeitsgeometrie H305](../../notes/research/abhaengigkeitsgeometrie_h305/Ergebnis_H305_Geometrie_der_Abhaengigkeitskarte.md).
