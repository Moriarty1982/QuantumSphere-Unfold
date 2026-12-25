# Turm-Sätze für Mathematiker (Entwurf)

`main.tex` ist ein eigenständiger englischer Text mit den vier Sätzen über die Kopien der Oktonionen im
Cayley-Dickson-Turm und ihren vollständigen Beweisen, so geschrieben, dass ein Fachmensch sie ohne das Modell, die
Runden oder die Notizen prüfen kann. Stand: Entwurf vom 25.12.2026. **Nicht veröffentlicht, nicht eingereicht, an
niemanden geschickt;** das entscheidet Marc.

| Satz im Text | Inhalt | Herkunft im Repo |
| --- | --- | --- |
| Theorem A | Zählung der Kopien, 4^R − 1, Typen, Richtungsalgebra | H638, Runde v5-r155 |
| Theorem B | Morenos Satz 3.3 über alternative Elemente | H641, Runde v5-r158 |
| Theorem C | Sorten (Bahnen) der Kopien, Formel, 1, 2, 7, 111, 561 431 | H640, Runde v5-r157 |
| Theorem D | volle Automorphismengruppe, Aut(A_n) ≅ G₂ × S₃^(n−3) | H642, Runde v5-r159 |
| Abschnitt 7 | Lean-Prüfung | H639 (v5-r156), H644 (v5-r161) |
| Abschnitt 10 | Abweichung zu Wilmot | H643 (v5-r160) |

Die Beweistexte sind aus den Runden übernommen und nur umbenannt (Nummern der Lemmata, Verweise, Projektbegriffe
entfernt). Inhaltlich geändert ist nur: In Theorem C (5) wird Morenos Satz nicht mehr zitiert, sondern Theorem B benutzt;
der eigene Schritt für Oktonionen aus v5-r157 entfällt dadurch (er steckt in Theorem B(B) für n = 3, wie Korollar
v5-r158.9 sagt). Theorem C (6) gilt ohne Voraussetzung, mit Theorem D(C).

Ehrlicher Status (steht auch vorn im Text): kein Mensch hat die Beweise geprüft; B und D sind bekannt (Moreno 2004;
Brown 1967, Eakin und Sathaye 1990), A für n = 4 bei Chan und Đoković 2006; die Zählungen von A und C wurden in der
Literatur nicht gefunden, was keine Neuheit zeigt. Lean prüft die Beweise der formalen Aussagen, nicht deren Übereinstimmung
mit dem Text.

Literatur-Nachtrag vom 25.12.2026: [Literatur_Nachtrag_2026-12-25.md](Literatur_Nachtrag_2026-12-25.md) (zweite Suche;
Eakin und Sathaye 1990 und Schafer 1954 weiterhin ohne Volltext, Aussage aus drei späteren Arbeiten bestätigt; neu gelesen:
Moreno math/0512516 und math/0404172, Kirshtein 1102.5151, Aryapoor, Bäck und Pautrel 2606.27798).

Bauen (TeX Live, nur Standardpakete):

```
pdflatex main.tex && pdflatex main.tex && pdflatex main.tex
```

## Veröffentlichung

**Veröffentlicht am 25.12.2026 (Freigabe des Autors):** Version 1.0.0, [Zenodo](https://zenodo.org/records/25621143),
DOI [10.5281/zenodo.25621143](https://doi.org/10.5281/zenodo.25621143), Concept-Record 25621142, Tag `tower-theorems-v1.0.0`.
Vorschau des Records geprüft (PDF). Für eine spätere Fassung: `new_version_of` = 25621143.

Eigener Zenodo-Record nach `notes/anleitungen/paper-release.md`, Version 1.0.0: Konfiguration
`release/papers/tower-theorems.json`, Metadaten `release/zenodo/metadata_tower_theorems_1_0_0.json`. Das Quellarchiv enthält
zusätzlich die Lean-Dateien (`formal/QSFormal/Kopienturm.lean`, `Kopienturm/`, `Turmsaetze/`). Probe-Build und Prüfung:

```
python tools/paper_release.py build --paper tower-theorems
python tools/paper_release.py check --paper tower-theorems
```

Reserviert mit Freigabe des Autors vom 25.12.2026: Entwurf 25621143, Version-DOI 10.5281/zenodo.25621143 (seit der Veröffentlichung öffentlich). Payload: `release/tower-theorems-v1.0.0/`. Upload und Veröffentlichen mit Freigabe des Autors vom 25.12.2026 („hochladen und danach veröffentlichen“).
