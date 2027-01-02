# AGENTS.md


Gemeinsame Arbeitsanleitung für alle KI-Assistenten in diesem Repository (Codex, Claude, ChatGPT und andere). Sie gilt
unabhängig vom Werkzeug. `CLAUDE.md` verweist nur hierauf. Regeln werden **hier** geändert.

Gemeinsame Arbeitsanleitung für alle KI-Assistenten in diesem Repository (Codex, Claude, ChatGPT, Mistral und andere),
unabhängig vom Werkzeug. `CLAUDE.md` verweist nur hierauf. **Diese Datei ist nur der Einstieg: sie sagt kurz, was wo steht
und wann es zu lesen ist.** Die Regeln selbst stehen in den Modulen unter `notes/agents/` und in `notes/anleitungen/`; Regeln werden
**dort** geändert (der Wortlaut ist beim Auslagern am 24.12.2026 unverändert übernommen worden).

**Zenodo v5.18.0, veröffentlicht am 2026-12-31.** Companion 10.5281/zenodo.25817907, Record 25817907 (https://zenodo.org/records/25817907), Paketquellstand 17fceb51e94b76bb8556d9440dda3edb7ddf46b0 (PR #1171).

## Was dieses Repository ist

Quellen, Notizen und Werkzeuge zum *Quantum Sphaera Companion*, dem mathematischen Unfold der Paper-Reihe „Quantum Sphaera“.
Die öffentliche Baseline ist **v5.18.0** vom 2026-12-31
(Version-DOI 10.5281/zenodo.25817907, Concept-DOI 10.5281/zenodo.19210728, Details `release/v5.18.0/README.md`). Vorgänger: v5.17.0, 10.5281/zenodo.25666594 (`release/v5.17.0/README.md`). Offene Probleme OP1–OP5, C5, C6/T2 bleiben offen. Der laufende Stand der Forschungsschicht
(Runden, Nummern, Urteile) steht in [notes/agents/stand.md](notes/agents/stand.md); der letzte Merge ist direkt anschließend als kurzer Rundenvermerk ergänzt.

**Rundenvermerk 02.01.2027:** H725/v5-r239 ist über PR #1193 als Squash `8f11fd07fd8d521692322ca9b624d540a3dc90bd` gemergt. Befund: begrenzter Negativbefund für die geprüfte Herleitungsroute — T1/T3/T4 fehlen im deklarierten Quellenkreis, T2 nur externe Tensoralgebra (1/4 eingeschränkt beziehungsweise 0/4 im strengen Review), isotroper Fluidkandidat nur `ρ=p=0`; Z1/S2 und Frame-Zuordnung bleiben Setzungen. QAM `continue` (`f49162e8608ef5f9`/`ED459197`), teilweise blind, vollständige Wolfram-Gegenprobe offen. Issue-Sync-Fix PR #1194 (`766b77c58232eeea8000b33c50be1e70dcc86025`), Artikel-Nachzug PR #1195 (`0aca490b603795475e6028ec17c3b55bdcaffe65`). Seed 6/1/8 und Register v5.16.0 (in v5.18.0 unverändert übernommen) bleiben unverändert; OP1–OP5, C5 und C6/T2 bleiben offen. **Nächste freie Nummern: H726, k1001, v5-r240.**

## Zuerst lesen (nach Anlass)

| Anlass | Lesen |
| --- | --- |
| Übersicht: welcher Ablauf, welche Methode, welches Werkzeug, welcher MCP-Server (ein Blick, nach Zweck) | [notes/MENUE.md](notes/MENUE.md) (CI-geprüft: vollständig) |
| Sitzungsstart / „weitermachen“ | [notes/anleitungen/weitermachen.md](notes/anleitungen/weitermachen.md), dann den Kopf von `llm/Uebergabe.md` (lokal) bzw. jüngste Runde unter `notes/research/`, offene PRs |
| Jede inhaltliche Arbeit | `wiki/Gesamtbild.md` (Mindmap, Thesen T1–T15, Dokumentkarte) |
| Aktueller Stand, letzte Runden, freie H-/k-/v5-r-Nummern | [notes/agents/stand.md](notes/agents/stand.md) (groß: nur den Anfang oder gezielt per Suche lesen; Nummern vor Vergabe gegen `origin/main` prüfen) |
| Wo liegt was (Ordner) | [notes/agents/repo-karte.md](notes/agents/repo-karte.md) |
| Rechnen, Wolfram/Qiskit, QAM/MMA/MML, Subagenten | [notes/agents/rechnen-werkzeuge-qam.md](notes/agents/rechnen-werkzeuge-qam.md) |
| Neue Hypothese oder Test HNNN, Urteile, Seed-Liste, „nicht blind“ | [notes/agents/tests-ehrlichkeit-wissen.md](notes/agents/tests-ehrlichkeit-wissen.md) und `hypothese-testen.md` |
| Commit, PR, Merge, Nummern, Zenodo, Artikel, Wiki, Vorhersage-Register | [notes/agents/git-releases-artikel.md](notes/agents/git-releases-artikel.md) |
| Frames (R, M, T, P), Sektoren, Namen | [notes/agents/frames-begriffe.md](notes/agents/frames-begriffe.md) |
| Modellwahl, Übergabe, Kontext sparen, Medien | [notes/agents/arbeitsweise-sonstiges.md](notes/agents/arbeitsweise-sonstiges.md) |
| Mistral (Vibe) | [notes/anleitungen/mistral-vibe.md](notes/anleitungen/mistral-vibe.md) |
| Methoden als Skills | [skills/README.md](skills/README.md) |

## Kernregeln (immer, Einzelheiten in den Modulen)

- Mit dem Autor auf **Deutsch** kommunizieren.
- **Ehrlicher Status:** OP1–OP5, C5, C6/T2 nie als geschlossen darstellen; hergeleitet / gesetzt / nachträglich / nur umbenannt offen trennen; nicht blind = offen sagen.
- **Append-only:** bestehende Runden nie umschreiben, Korrekturen in einer neuen Runde.
- **Vor jedem Rechenlauf** freien Arbeitsspeicher prüfen; Rechnung in Python plus unabhängige Gegenprobe (Wolfram/Qiskit); Ausgaben in `run/*.txt`.
- **Vor jeder neuen Hypothese** das Repo nach Vorbefunden durchsuchen; Vorab-Notiz vor der Rechnung committen.
- **Git:** inhaltliche Änderungen nur über Zweig und PR; PRs ohne Rückfrage mergen, sobald die CI grün ist; Zenodo-Schritte und neue öffentliche Versionen nur mit Freigabe des Autors.
- **Keine privaten Daten** (E-Mail-Adressen, Zugangsdaten, API-Schlüssel) in Dateien, Commits oder Anfragen an externe Dienste; keine festen absoluten Pfade.

## Abläufe (Schritt-für-Schritt)

- **Abläufe:** Schritt-für-Schritt-Anleitungen in `notes/anleitungen/` (Übersicht und Nutzung je Modell in
  `notes/anleitungen/README.md`). Sie sind die einzige Quelle; Claude-Skills im lokalen Ordner verweisen nur darauf.
  - `weitermachen.md`: Sitzungsstart, Stand aus Übergabe und Repo rekonstruieren.
  - `sitzung-uebergeben.md`: am Ende eines Arbeitsblocks die Übergabe neu schreiben.
  - `hypothese-testen.md`: Test HNN von der Vorab-Notiz bis zur Ergebnis-Notiz.
  - `qsc-runde-einbauen.md`: neue Runde schreiben und einbauen.
  - `op5-vergleichsmodell-rechnen.md`: Rechnungen am OP5-Vergleichsmodell.
  - `wiki-nachziehen.md`: Ordner `wiki/` im selben PR nachziehen.
  - `qs-werkzeug.md`: `tools/qs.py` (Querverweise, Guards, Ledger, Audit, Manifest).
  - `mistral-vibe.md`: Arbeiten mit Mistral (Vibe CLI/Desktop), Einrichtung und Kompaktregeln (Projektkonfiguration `.vibe/config.toml`).
  - `zenodo-release.md`: neue Version auf Zenodo.
  - `paper-release.md`: eigenständige Papers (QAM-Paper, Physik-Paper) als eigene Zenodo-Records.

## Lokale Arbeitskopie des Autors

Die Monolith-Fassung und die vollständige Rundentabelle liegen im lokalen Ordner des Autors. Dessen `AGENTS.md` ist die
ausführliche Fassung dieser Datei. Der aktuelle Forschungsstand für Leser steht im Wiki unter „Forschungsstand“ und
„Hinweise für LLMs“.
