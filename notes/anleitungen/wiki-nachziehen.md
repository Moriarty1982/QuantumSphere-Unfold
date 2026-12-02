# Anleitung: Wiki nachziehen

Werkzeugunabhängig. Gilt für `Moriarty1982/QuantumSphere-Unfold`. Quelle des Wikis ist der Ordner `wiki/` im
GitHub-Repository; `.github/workflows/wiki-sync.yml` spiegelt ihn nach dem Merge auf `main`. **Nie direkt im
Wiki-Repository oder in der Wiki-Oberfläche ändern.** Maßgeblich ist `wiki/Wiki-Pflege.md`; diese Anleitung ist die
Arbeitsliste dazu. Der lokale Monolith-Ordner hat kein `wiki/`; gearbeitet wird im GitHub-Klon.

## 1. Welche Seiten
| Änderung | Seiten |
|---|---|
| neue Runde (ab v5-rNN) | `Forschungsstand`, `Offene-Probleme`, `Versionen-und-Quellen`, `Wiki-Pflege`; ggf. `Forschungslinie`, `Inhalt` + `Content-overview` (EN), Stand-Zeilen in `Home`, `_Footer` |
| Vorhersage-Register, neue öffentliche Version | `Pruefbare-Vorhersagen`, `Versionen-und-Quellen` (alle vier Werke mit DOI), `Home` |
| neuer Test HNN | `Vorhersagen-und-Tests` (Abschnitt offen / abgeschlossen / Erkundungen), ggf. `Offene-Probleme` |
| OP1–OP5, C5, C6/T2 berührt | `Offene-Probleme` (ehrlicher Status, nichts als geschlossen darstellen) |
| These T1–T15 verschoben, Autorentscheidung, vor jeder Übergabe | `Gesamtbild` (Thesen, Mindmap, Entwicklung), `Hinweise-fuer-LLMs` |
| Kernkarte oder Trainingsdatensatz (`notes/research/v4_8_0_r03_r12/llm/`) geändert | `Hinweise-fuer-LLMs` (öffentlich im Repo, nie auf Zenodo) |
| neue oder geänderte Methode unter `skills/` | `Hinweise-fuer-LLMs` (Verweis auf `skills/README.md`) |
| neuer Begriff | `Begriffe` |
| Leseweg/Struktur | `Dokumentfuehrer` + `Document-guide` (EN), `Leseweg` |
| Arbeitsabläufe für Modelle | `Hinweise-fuer-LLMs` |
| neue Seite | `_Sidebar.md` |

Vor dem Schreiben: `git diff origin/main --stat` und die Runde/Ergebnis-Notizen lesen; was die Quelle sagt, nicht was die
Zusammenfassung sagt.

## 2. Wie schreiben
- **Inhalt wiedergeben, nicht verlinken:** was die Quelle sagt, unter welchen Voraussetzungen, wie weit es trägt, was
  offen ist; wichtigste Formeln und Zahlen. Links auf TeX/Labels stehen dahinter zum Nachprüfen.
- Widerlegte Tests, Korrekturen und zurückgezogene Aussagen ausdrücklich kennzeichnen; ältere Aussagen nicht still ändern,
  sondern als korrigiert markieren.
- Formeln: `$…$` inline, `$$` auf eigenen Zeilen. In Tabellen Ausdrücke mit `|` oder `_` als Backtick-Mathe
  (`` $`...`$ ``). Keine Formelbilder.
- Operatornamen wie diag, sgn und sech für die Wiki-Vorschau mit `\mathrm{...}` setzen. Für einen schmalen
  Abstand vor unklammertem Argument `\thinspace{}` verwenden.
- Technische Hinweise in eingerückte **Anmerkungen für LLMs und Quellenprüfung** (EN: **Note for LLMs and source checking**).
- Deutsch zuerst, dann die englische Begleitseite inhaltsgleich (Fundstellen, Voraussetzungen, Status).
- Keine dauerhaften PDF-Seitenzahlen; Labels und Abschnittstitel verwenden. Für reproduzierbare Angaben vollen Commit verlinken.
- Stand-Zeilen (`**Stand: <Datum>**`, „Stand nach rNN“) auf allen berührten Seiten nachziehen.
- `Offene-Probleme.md`: Absätze sind mehrzeilig; nie „nach der ersten Zeile“ einfügen, sondern nach dem ganzen Absatz.
- Urteile wörtlich: trägt / trägt teilweise / widerlegt / Erkundung; hergeleitet, gesetzt und nachträglich getrennt. Namen der
  Frames: Ruheframe R, Materie-Frame M, Dual-Frame T, Lichtpunkt P (alte Namen beim ersten Auftreten in Klammern).

## 3. Prüfen
- Links: `grep -oE '\]\(https://github.com/Moriarty1982/QuantumSphere-Unfold/wiki/[^)]+' wiki/*.md | sed 's/.*wiki\///' | sort -u`
  gegen `ls wiki` abgleichen.
- Version/DOI: die in `AGENTS.md` genannte aktuelle Baseline mit Version-DOI und Concept-DOI 10.5281/zenodo.19210728 –
  Forschungsrunden sind keine Releases. Bei einer neuen Version alle vier Werke (Companion, deutscher Preprint,
  „One Object, Three Frames“, QAM-Paper) mit ihren DOIs nennen.
- Kurzer Eintrag oben im **Änderungsnachweis** von `Wiki-Pflege.md` (Datum, Layer, Seiten, was).

## 4. Abgeben
- Im selben Branch/PR wie die Repo-Änderung committen; reine Wiki-Nachzüge als eigener Branch `docs/wiki-…`.
- Im selben Schritt das OP-Register #17 und die berührten OP-Issues aktualisieren (fehlt einem offenen Problem ein Issue:
  anlegen und in #17 verlinken; kein OP als geschlossen darstellen).
- Merge ohne Rückfrage, sobald die CI grün ist, danach kurz melden (Dauerauftrag vom 26./27.11.2026); ohne CI oder bei roter
  CI nur mit Freigabe. Nach dem Merge prüfen: `gh run list -w wiki-sync.yml -L 1` oder
  `gh api 'repos/Moriarty1982/QuantumSphere-Unfold/actions/workflows/wiki-sync.yml/runs?per_page=1' --jq '.workflow_runs[0].conclusion'`;
  nach Veröffentlichung Formeln auf GitHub stichprobenartig ansehen.
