# Leseweg

**Für den geführten Einstieg:** [Schritt für Schritt durch das Dokument](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Dokumentfuehrer). Acht Stationen erklären die Ideen im Fließtext für Menschen und nennen die passenden Abschnitte. LLMs nutzen denselben Weg; zusätzliche Prüfhinweise sind als Anmerkungen markiert. Das [Koide-Beispiel](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Beispiel-Koide) führt eine zentrale Unterscheidung vollständig vor.

**English:** [Eight-step guide](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Document-guide) · [Worked example](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Worked-example-Koide).

Die nachfolgende Übersicht bleibt als kurze Quellennavigation erhalten.

## Für den ersten Überblick

1. [Startseite](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Home) und [Forschungsstand](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Forschungsstand) lesen: Veröffentlichung und Aussagegrenzen zuerst klären.
2. Das [Repository-README](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/README.md) für öffentliche Baseline, DOI und Projektstruktur verwenden.
3. Für die veröffentlichte Fassung das [v5.17.0-Release-Verzeichnis](https://github.com/Moriarty1982/QuantumSphere-Unfold/tree/v5.17.0/release/v5.17.0) oder den [Zenodo-Datensatz 25666594](https://zenodo.org/records/25666594) öffnen (26.12.2026; ältere Veröffentlichungen siehe [Versionen und Quellen](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Versionen-und-Quellen)).
4. Für laufende Forschung den [Forschungsstand](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Forschungsstand) (aktuell Runden bis v5-r181) und die Testordner unter `notes/research/` nutzen; die [4.10-Basis](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/notes/research/v4_10_0_base/README.md) mit den Notizen zu r63–r70 bleibt historische Einordnung. Wer zuerst den Inhalt ohne Quelltext verstehen will, beginnt mit [Was im Companion steht](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Inhalt).

## Für konkrete mathematische Fragen

Für den Aussagestand im aktuellen Vollmanuskript beginnt der Leseweg bei „Results, Conditions, and Reading Route“. Die Übersicht verweist auf mathematische Belege, offene physikalische Voraussetzungen und spätere Korrekturen. [Quelldatei](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/sources/research/parts/working-orientation.tex)

Den Quellstand festhalten, die genaue Behauptung samt Definitionen und Voraussetzungen lesen und nach späteren Korrekturen suchen. Die Forschungsdatei [v480-companion.tex](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/sources/research/v480-companion.tex) ist der historische Einstiegspfad der vollständigen Arbeitsquellen; ihr Name bezeichnet nicht die aktuelle Arbeitsversion. Die Include-Reihenfolge bestimmt den Lesepfad durch Haupttext und Unterstützungsmaterial.

Das [Forschungs-README](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/sources/research/README.md) beschreibt Bereiche und verweist auf Analysen. Seine älteren Abschnitte enthalten historische Aussagen über eingefrorene Fragmente; für die 4.10-Basis gilt die neuere Einordnung am Anfang und in den Basisnotizen.

### Aktuelle OP2-Korrektur im modularen Active-Core (01.01.2027)

Für diese Frage im modularen Active-Core zuerst `sec:op2-native-h724` lesen: $D_-=A L_0 A$ mit Projektoren auf dem umgebenden Raum, Sektorerhalt und $D_-^2=A L_0^2A-K$; Versatz ½ statt $\beta_{\mathrm{sym}}$. Die alte OP2/GOE-Closure ist nicht übernommen und steht nur noch wortgleich in 17 Fragmenten unter `app:op2-pre-h724-archive` (Beweisgeschichte). **OP2 bleibt offen.**

## Werkzeuge und Reproduzierbarkeit

Die [Framework-Schnittstelle](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/scripts/qsc_audit/FRAMEWORK_INTERFACE.md) erklärt QAM/MML/MMA und ihre Grenzen. Die [Tensorgrammatik](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/scripts/qsc_audit/TENSOR_GRAMMAR.md) erläutert Rollenprüfungen. Das [MCP-README](https://github.com/Moriarty1982/QuantumSphere-Unfold/blob/main/mcp/README.md) dokumentiert begrenzte Audit- und Build-Werkzeuge. Die Wiki-Seite [QAM](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/QAM) zeigt die Werkzeuge am Lauf und listet Beispielprogramme in QAM, MMA und MML 2 (`qam/lang/examples/`). Ein erfolgreicher Lauf belegt nur die jeweils geprüfte Eigenschaft.

[Quellen und Versionen](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Versionen-und-Quellen) · [LLM-Hinweise](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Hinweise-fuer-LLMs)
