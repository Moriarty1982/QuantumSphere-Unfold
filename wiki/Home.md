# Quantum Sphaera Companion

Dieses Wiki erschließt den **Quantum Sphaera Companion**: ein strukturorientiertes mathematisches Forschungsprojekt mit lokalen, bedingten und readout-abhängigen Aussagen. Es bietet Menschen und LLMs einen Einstieg, eine Quellenkarte und benannte Aussagegrenzen.

**Veröffentlicht am 26.12.2026** · [Quantum Sphaera Companion v5.17.0](https://doi.org/10.5281/zenodo.25666594) · [Deutscher Preprint 0.16.0](https://doi.org/10.5281/zenodo.25668576) · [One Object, Three Frames 1.13.0](https://doi.org/10.5281/zenodo.25668577) · [What a Conclusion Rests On 1.10.0](https://doi.org/10.5281/zenodo.25668582)

Die Runden v5-r177 bis v5-r181 untersuchen OP5 und C5 im Sondenlauf: Satz 7 ist numerisch belegt (H662), dazu das D_T≤0-Komplement (H663), die lokale Schließung (H664) und die globale Betrachtung (H665) — die Sperre gilt damit im Sondenlauf für fast alle Starts, die Ausnahmen sind die Satz-4/7-Familien (Maß null, Monte-Carlo 0/48). C5: die Detektorschwelle entscheidet, exaktes Nullwerden von J nur auf Maß-null-Familien (H666). Seed-Liste und Register bleiben unverändert (27 Vorhersagen). OP1–OP5, C5 und C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt (Einordnung in [Offene Probleme](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Offene-Probleme); Caveats in `release/v5.17.0/README.md`).

**v5.18.0 in Vorbereitung (30.12.2026), noch nicht veröffentlicht** — die nächste Version trägt die Runden v5-r182 bis v5-r234 (Tests H667 bis H720); Version-DOI [10.5281/zenodo.25817907](https://doi.org/10.5281/zenodo.25817907) (reserviert 31.12.2026, unveröffentlicht, Entwurf 25817907). Upload und Veröffentlichen warten auf das Wort des Autors.

[Paketquellstand 63c6b2ba](https://github.com/Moriarty1982/QuantumSphere-Unfold/commit/63c6b2ba81db55abb7e5511a6ee11ef30f23e539) · [GitHub](https://github.com/Moriarty1982/QuantumSphere-Unfold/releases/tag/v5.17.0) · [Alle Versionen](https://doi.org/10.5281/zenodo.19210728) · [Vorgänger v5.16.0](https://doi.org/10.5281/zenodo.25453434)

## Einstieg

Version 5 führt das datenbankgestützte Aussageninventar mit Inhaltsversionen,
Abhängigkeiten, offenen Guards und geordneten LaTeX-Ausgaben ein. Das Paket
enthält die englische Langfassung (1402 Seiten) und die Physikfassung (28 Seiten).
Die offene Frage zur ungleichen Stringrelaxation unter Expansion steht in
Abschnitt 46 bzw. 7.6. Der vollständige Argumentationsbaum bleibt unter Prüfung;
die Veröffentlichung schließt keine offenen physikalischen Probleme.

- **[Gesamtbild](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Gesamtbild):** das ganze Werk auf einer Seite: Mindmap, die zentralen Thesen mit ihrem heutigen Stand und eine Karte, wo was im Dokument steht.
- **[Was im Companion steht](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Inhalt):** der Inhalt selbst, Teil für Teil: Annahmen, Definitionen, Ergebnisse und wie weit sie heute tragen.
- **[Forschungslinie](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Forschungslinie):** was die Runden seit v4.8.0 ergeben haben, nach Themen.
- **[Vorhersagen und Tests](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Vorhersagen-und-Tests):** alle vorab festgelegten Tests mit Ergebnis und die offenen Vorhersagen.
- **[Offene Probleme](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Offene-Probleme):** OP1–OP5, C4–C6 und woran die Arbeit derzeit hängt.
- **[Prüfbare Vorhersagen](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Pruefbare-Vorhersagen):** die registrierten Vorhersagen nach Experiment, mit Abhängigkeiten.
- **[Schritt für Schritt durch das Dokument](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Dokumentfuehrer):** ein gemeinsamer Leseweg für Menschen und LLMs: acht verständliche Lernstationen mit gesetzten Formeln, Rechenbeispiel und gesonderten Anmerkungen zur Quellenprüfung.
- **[English reader entry](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/English):** English guide and worked example; Deutsch bleibt die redaktionelle Hauptfassung.
- [Leseweg](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Leseweg): Wo anfangen und welche Quellen anschließend lesen?
- [Versionen und Quellen](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Versionen-und-Quellen): Veröffentlichung, Arbeitsstand und historische Unterlagen unterscheiden.
- [Forschungsstand](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Forschungsstand): Bedingte Ergebnisse, jüngste Korrekturen und offene Pflichten.
- **[QAM: Buchführungsprüfung](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/QAM):** QAM/MML/MMA-Werkzeuge, Quittungen und Beispielprogramme (QAM, MMA, MML 2).
- [Begriffe](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Begriffe): Readouts, Guards, Residuen und QAM/MML/MMA.
- [Hinweise für LLMs](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Hinweise-fuer-LLMs): Quellengebundene Antworten und Versionsdisziplin.
- [Wiki-Pflege](https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/Wiki-Pflege): Wie diese Übersicht aktualisiert wird.

## Veröffentlichung und Reichweite

[Zenodo v5.17.0 (Record 25666594)](https://zenodo.org/records/25666594) · [Version DOI](https://doi.org/10.5281/zenodo.25666594) · [Concept DOI](https://doi.org/10.5281/zenodo.19210728) · [Repository](https://github.com/Moriarty1982/QuantumSphere-Unfold) · ältere Veröffentlichung z. B. [v4.9.0](https://zenodo.org/records/23534954)

Der Companion beansprucht laut Repository-README keinen peer-reviewten Beweis globaler physikalischer Closure, globaler All-Readout-Terminalität, der Riemannschen Vermutung oder einer globalen QFT/GR-Vereinigung. Bedingte Sätze, endliche Rechnungen, deklarative Prüfungen und physikalische Identifikation sind getrennt zu beurteilen.

Dieses Wiki ist eine redaktionelle Orientierung. Für mathematische Aussagen gelten die genaue Quellstelle, ihre Voraussetzungen und die zum betrachteten Stand gehörenden Korrekturen. Quellenbasis dieser Erstfassung: [Commit 64973ef](https://github.com/Moriarty1982/QuantumSphere-Unfold/tree/64973efe8409cfd2ae985fbbd17b4ebc95845780).
