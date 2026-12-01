---
name: qsc-qam-evidence
description: Prüfe gespeicherte QAM- und MMA-Belege des Quantum Sphaera Companion per Hash, verfolge Prämissen und Guards und vergleiche bei Bedarf autorisierte MMA-Spuren mit HDL.
---

# QAM-Belege und Prämissenspuren prüfen

## Schreibgeschützte Belegprüfung

- Für gespeicherte Belege verwende zuerst die verfügbare schreibgeschützte QAM-Schnittstelle. Suche ohne Belegschlüssel nach Anweisung, Aussage oder Prämisse. Rufe gefundene Belege per Hash ab, prüfe die Integrität und fordere bei Bedarf die Prämissenspur separat an. Verfolge gemeinsame Prämissen einmal und in Abhängigkeitsreihenfolge.
- Verwende ohne MCP die lokalen Lesebefehle aus [MCP-Handbuch](../../mcp/README.md). Für Stapelberichte ohne bekannten Hash nutze die Berichtsliste und prüfe anschließend die gefundenen Hashes. Wenn nur ein Katalog oder eine Textnotiz vorliegt, kennzeichne entsprechend, was verifiziert werden konnte.
- Berichte Beleg- und Prämissenhashes, MMA-Status, fehlende Prämissen, offene Guards und die Reichweite der Aussage. Unterscheide Integritätsprüfung, mathematischen Nachweis unter Prämissen und native physikalische Herleitung.
- Bei einer reinen Belegprüfung arbeite lesend. Bei mehreren unabhängigen Beleggruppen prüfe parallel, wenn Delegation verfügbar ist. Sonst verwende dieselbe Gruppierung seriell.

## Neue Rechnung oder Maschinenvergleich

Neue MML-Rechnungen und ausdrücklich beauftragte Stapel laufen über den vorgesehenen MMA-Ablauf in [QAM-README](../../qam/README.md). Halte Eingabereihenfolge und blockierende Vorgänger fest. Verwende bei Änderungen an RUN_TAPE oder einer Aussage, die von dessen Maschinenablauf abhängt, den [MMA/HDL-Vergleich](../../qam/examples/zuse_machine/hdl/README.md). Ergänze bei Bedarf gezielte Fälle für den verwendeten Ablauf und protokolliere geprüften Bereich, erste Abweichung und offene Voraussetzungen.

Konkrete MCP-Namen, Berechtigungsmodi und lokale Entsprechungen stehen im [MCP-Handbuch](../../mcp/README.md).
