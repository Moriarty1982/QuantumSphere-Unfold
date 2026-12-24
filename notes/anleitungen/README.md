# Anleitungen für alle Sprachmodelle

Dieser Ordner ist die **einzige Quelle** der Arbeitsabläufe im Projekt Quantum Sphaera (auf GitHub
`notes/anleitungen/`, im lokalen Ordner des Autors `notes/anleitungen/`, inhaltsgleich). Er gilt für Claude, ChatGPT,
Codex und jedes andere Modell gleich. Werkzeugspezifische Hüllen (Claude-Skills unter `.claude/skills/`) verweisen nur
hierher und enthalten keine eigenen Regeln. Wer einen Ablauf ändert, ändert ihn **hier**.

Die [Methoden-Sammlung](../../skills/README.md) enthält die fachlichen Prüfschritte, die in diesen Abläufen wiederverwendet werden.
Jedes Modell kann die passende `SKILL.md` direkt lesen.

## Welche Anleitung wann

| Anlass | Anleitung |
|---|---|
| LLM-Kontext sparsam nutzen | [llm-cache-optimieren.md](llm-cache-optimieren.md) |
| Arbeiten mit Mistral (Vibe CLI/Desktop): Einrichtung, Kompaktregeln | [mistral-vibe.md](mistral-vibe.md) |
| Neue Sitzung, „weitermachen“, „wo waren wir“ | `weitermachen.md` |
| Ende eines Arbeitsblocks, „übergeben“, vor einer Kontextverdichtung | `sitzung-uebergeben.md` |
| Ein Test HNN mit Entscheidungskriterium (Vorab-Notiz, Rechnung, Ergebnis) | `hypothese-testen.md` |
| Welches Werkzeug in welchem Frame, welcher Versatz (Pflicht in jeder Vorab-Notiz) | [frame-werkzeug-matrix.md](frame-werkzeug-matrix.md), Modul `tools/framematrix/` |
| Rechnung am OP5-Vergleichsmodell | `op5-vergleichsmodell-rechnen.md` (zusätzlich zu `hypothese-testen.md`) |
| Neue Runde v4.9.0-rNN schreiben und einbauen | `qsc-runde-einbauen.md` |
| Wiki im selben PR nachziehen | `wiki-nachziehen.md` |
| Querverweise, Theoremnummern, Guards, Ledger, Audit, Manifest | `qs-werkzeug.md` |
| Aussagen-Datenbank und LLM-Kontext für eine Zenodo-Veröffentlichung abgleichen | [zenodo-datenbank-vorbereiten.md](zenodo-datenbank-vorbereiten.md) |
| Neue Version auf Zenodo veröffentlichen | `zenodo-release.md` |
| Eigenständiges Paper (QAM-Paper, Physik-Paper „One Object, Three Frames“) auf Zenodo veröffentlichen | [paper-release.md](paper-release.md) |
| Zenodo-Release-Vorbereitung an ein LLM übergeben | [zenodo-release-uebergabe.md](zenodo-release-uebergabe.md) |
| GitHub-Einstellungen und Copilot-Einrichtung für Releases | [github-einstellungen.md](github-einstellungen.md) |

Regeln, Rundenstand und Projektfakten stehen in `AGENTS.md`; der Stand der letzten Sitzung im lokalen Ordner in
`llm/Uebergabe.md`, auf GitHub in der jüngsten Runde unter `notes/research/`, den offenen PRs und Actions-Läufen.

## Wie jedes Modell sie nutzt

- **Claude (Code, Desktop):** Die Skills `weitermachen`, `qs-sitzung-uebergeben`, `qs-hypothese-testen`,
  `qs-wiki-nachziehen`, `qsc-runde-einbauen`, `op5-vergleichsmodell-rechnen`, `quantum-sphaera` und `zenodo-release`
  im lokalen Ordner des Autors laden die passende Datei aus diesem Ordner. `CLAUDE.md` verweist auf `AGENTS.md`.
- **Codex:** liest `AGENTS.md` automatisch; dort steht die Liste dieser Anleitungen.
- **ChatGPT (Projekt oder mit GitHub-Verbindung):** Zu Beginn eines Chats die Anleitung nennen oder anhängen. Bewährter
  Einstieg:

  > Lies `AGENTS.md`, `llm/Uebergabe.md` (falls vorhanden) und `notes/anleitungen/weitermachen.md` und arbeite
  > danach. Für jeden weiteren Ablauf gilt die passende Datei aus `notes/anleitungen/` (Übersicht in
  > `notes/anleitungen/README.md`).

  Ohne Dateizugriff: die genannten Dateien als Projektdateien hochladen. Ohne Shell nennt das Modell die Befehle,
  statt sie auszuführen, und der Autor führt sie aus.

## Schreibregeln für diese Anleitungen

- Keine Werkzeugnamen eines bestimmten Modells als Pflicht (z. B. „Grep-Tool“, „Unteragent“, „Write-Tool“). Stattdessen
  sagen, was zu tun ist; Modellspezifisches höchstens als Hinweis „(Claude: …)“.
- Pfade relativ zum Repo-Wurzelverzeichnis; keine festen absoluten Pfade.
- Befehle so, dass sie in einer POSIX-Shell (Git-Bash, Linux, macOS) laufen; Python als `python3` (unter Windows `python`).
- Freigaben nach außen (Merge, Zenodo, Veröffentlichen) bleiben beim Autor, gleich welches Modell arbeitet.
