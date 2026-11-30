# QAM-Artikel, eigenständige Fassung (Englisch)

*What a Conclusion Rests On: Checked Bookkeeping of Status, Inputs and Frames in Long Research Records*

Entwurf vom 25.11.2026, am 26.11.2026 nach einer Richtigkeitsprüfung gegen das Repo berichtigt (28 Seiten). Am 29.11.2026 auf Fassung 1.0.0 nachgezogen: Aufbau nach Knuth mit Teil I (Kern) und Teil II (vier Faszikel: Register/Rezepte/Secure Boot, Schaltungen, Anbindungen, Grafik), Übungen je Abschnitt mit Lösungen und Anhang „Changes by version“ (50 Seiten). Veröffentlicht am 29.11.2026 als eigener Zenodo-Record: DOI [10.5281/zenodo.24655030](https://doi.org/10.5281/zenodo.24655030), zusammen mit Companion v5.7.0 (10.5281/zenodo.24648448), Preprint 0.6.0 und „One Object, Three Frames“ 1.3.0. Fassung 1.1.0 ist am 30.11.2026 vorbereitet (nicht reserviert, keine DOI; `release/papers/qam-standalone-1.1.0-prep.md`), zusammen mit Companion v5.8.0, Preprint 0.7.0 und „One Object, Three Frames“ 1.4.0: lesender Forschungsserver mit elf MCP-Werkzeugen für Register, Secure Boot und Frame-Abbildungen, Register v5.8.0 in Faszikel 1, neue Übungen; die Titelseite zeigt bis zum Stempeln die Entwurfszeile. Der Artikel stellt die QAM vollständig in sich dar: Modell, Regeln, Beweise ihrer
Eigenschaften, LaTeX-Paket, Lean-Prüfer, MML/MMA mit Belegen, Prämissengraph, Bandmaschine mit HDL-Vergleich und MCP. Man muss
weder den Companion noch das Physik-Paper kennen. Als durchgehendes Beispiel dient ein Gram-Register unter einem Lorentz-Boost
(E = 2e_x, v = 1/4, Intervall [121/162, 961/1202]), das im Text vollständig hergeleitet wird. Das Spinorband steht in Abschnitt 9 als
bedingte Hypothese, die Frage nach einem Quantenrechner im Träger als gekennzeichnete Spekulation in Abschnitt 11.

Der deutsche Entwurf vom 22.11. unter `paper/qam/` bleibt unverändert; aus ihm sind Modell, Lean-Teil, Maschine, MCP und verwandte
Arbeiten übernommen. Koide-Beispiel und Projektzahlen sind entfallen.

Bauen (der Artikel lädt `qam.sty` und `qam-physics.sty`; seine eigene Akte wird beim Setzen geprüft und nach `main.qam` exportiert):

```sh
cd paper/qam-standalone && sh build.sh
```

`build.sh` setzt dreimal, schreibt `record_snapshot.qam` (Anhang C) und prüft die Hashes mit `qamhash.py`. Der Workflow
`qam-paper.yml` baut den Artikel und prüft `main.qam` zusätzlich mit dem Lean-Prüfer `qamcheck`.

| Datei | Inhalt |
|---|---|
| `main.tex` | Präambel, Zusammenfassung, Übungsumgebung, Gliederung in Teil I und II |
| `s1_introduction.tex` | stille Übergänge, Beiträge, Zuse und Turing, Leseanleitung (Knuth) |
| `s2_example.tex` | das Beispiel: Gram-Register unter einem Boost |
| `s3_model.tex` | Akte, Frames, Eintrag, Status, Regeln R1–R4, Hash-Kette |
| `s4_properties.tex` | Sätze mit Beweisen: keine Beförderung, Eingaben, Frames, Hash-Verweise |
| `s5_frames.tex` | Frames als Schnittstelle (`qam-physics.sty`), live geprüft |
| `s6_latex.tex` | `qam.sty`, Fehlermeldungen, Export, drei Prüfer, live geprüft |
| `s7_requests.tex` | MML/MMA, drei Ausgänge, Beleg, abstrakte Maschine, Befehlssatz, Rezept-Schnittstelle |
| `s8_graph.tex` | SQLite-Prämissengraph |
| `s9_tape.tex` | Bandmaschine, HDL-Vergleich, Spinorband-Hypothese |
| `s11_related.tex` | verwandte Arbeiten, Grenzen des Kerns |
| `f1_register.tex` | Faszikel 1: Rezepte, eingefrorene Vorhersage-Register, Secure Boot, Frames/Postulate im Speicher |
| `f2_circuits.tex` | Faszikel 2: Guard-Stream, Kontextfilter, exakter 2-Qubit-Coprozessor, Codes, Ausblick Quantenrechner (H137) |
| `f3_bindings.tex` | Faszikel 3: Anbindungen an LaTeX, Python, Lean, Qiskit, Wolfram, MCP (vier Server, Forschungswerkzeuge) |
| `f4_figures.tex` | Faszikel 4: Abbildungen als geprüfte Speicherobjekte |
| `s12_conclusion.tex` | Schluss |
| `a_lean.tex`, `a_reproduction.tex`, `a_record.tex` | Anhänge A–C |
| `a_answers.tex` | Anhang D: Lösungen der Übungen, mit Prüfbefehlen |
| `a_changes.tex` | Anhang E: Änderungen je Version |
