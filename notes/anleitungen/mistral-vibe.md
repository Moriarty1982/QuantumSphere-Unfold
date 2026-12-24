# Arbeiten mit Mistral (Vibe CLI / Vibe Desktop)

Stand 24.12.2026. Gilt zusätzlich zu `AGENTS.md`; bei Widerspruch gilt `AGENTS.md`. Kurz gehalten, weil Mistral-Kontexte
kleiner sein können. Quellen: docs.mistral.ai/vibe (Configuration, Agents, Skills, MCP servers).

## Einrichtung (einmal pro Rechner)
1. Ordner in Vibe als **vertrauenswürdig** bestätigen. Ohne Vertrauen laden weder `.vibe/config.toml` noch Projekt-Skills.
2. API-Schlüssel und Modell nur in `~/.vibe/.env` bzw. `~/.vibe/config.toml` (nie ins Repo).
3. `.vibe/config.toml` im Repo setzt `skill_paths = ["skills"]` und die MCP-Server `qsc-audit` und `qsc-qam`
   (beide schreibgeschützt bzw. eng begrenzt, siehe `mcp/README.md`). Falls Vibe `skills` nicht relativ zum Repo
   findet, in der Nutzerdatei den absoluten Pfad eintragen oder `--workdir <Repo>` verwenden.
4. Vibe lädt `AGENTS.md` ab dem Arbeitsordner aufwärts automatisch (Grenze 1 MiB). `CLAUDE.md` liest Vibe nicht.

## Sitzungsstart (Einstieg, in den Chat kopieren)
> Lies `notes/anleitungen/mistral-vibe.md` und `notes/anleitungen/weitermachen.md`, dann `llm/Uebergabe.md` (nur den
> obersten Eintrag). Arbeite auf Deutsch. Lies `AGENTS.md` nur gezielt: die Abschnitte „Für alle Modelle verbindlich“ und
> „Arbeitsweise des Autors“ genügen; den langen Absatz „Forschungsschicht nach v5.16.0“ überspringen.

## Kompaktregeln (die wichtigsten aus AGENTS.md)
- **Sprache:** mit Marc Deutsch. Keine Schlüssel, Mailadressen oder Zugangsdaten in Dateien, Commits oder Anfragen.
- **Test HNN:** erst Vorwissen im Repo suchen, dann Vorab-Notiz mit Entscheidungskriterium festschreiben und committen,
  dann rechnen, dann Ergebnis-Notiz mit Blindheits-Kopf (`test:`, `blind:`, `not_blind:`). Ablauf: `hypothese-testen.md`.
- **Urteile:** trägt / trägt teilweise / widerlegt (nach Wortlaut der Vorab-Regel). Hergeleitet, gesetzt, nachträglich
  getrennt ausweisen. Nicht blind heißt Erkundung. OP1–OP5, C5, C6/T2 nie als geschlossen darstellen.
- **Seed-Liste** (`notes/research/Seed_Liste.md`) ist Maßstab: jede Vorab-Notiz nennt den Eintrag, den der Test senken
  könnte; jede Ergebnis-Notiz sagt, ob die Zahl sank, gleich blieb oder stieg. Umbenennen zählt nicht.
- **Append-only:** bestehende Runden nie umschreiben; Korrekturen in eine neue Runde.
- **Nummern:** nächste freie H-/k-/v5-r-Nummer vor Vergabe gegen `origin/main` und offene Zweige prüfen
  (`git grep -n "H65"`); vergebene Nummer in der Übergabe nennen.
- **Rechnung:** Hauptrechnung Python (`kNNN_*.py`, Ausgabe `kNNN_out.txt`), unabhängige Gegenprobe in Wolfram
  (`kNNNb_gegenprobe.wl`) oder Qiskit. Vor großen Läufen freien Speicher prüfen, große Ausgaben nach `run/*.txt`.
- **Frames:** Konvention F (R, M, T, P) einhalten, Größen verschiedener Frames erst nach erklärter Abbildung vergleichen.
- **Git:** Arbeit auf Zweig und PR, nie direkt auf `main` (außer reine Buchführung). PR erst mergen, wenn die CI grün ist.
  Zenodo, neue öffentliche Version und Merge ohne grüne CI nur mit Freigabe von Marc.
- **Wiki:** inhaltliche Änderungen ziehen `wiki/` im selben PR mit (`wiki-nachziehen.md`).

## Wofür Mistral sich anbietet
Marcs Modellweiche (24.12.2026) sperrt für Zahlentheorie, Kryptologie, Komplexität und Quantenalgorithmen die
5.6-Modelle von Anthropic; Mistral ist der Ausweichweg. Rechnung dort möglichst in Lean, Wolfram, PARI/GP oder SageMath.
Fachliche Prüfschritte stehen in `skills/` (Übersicht `skills/README.md`), Krypto-Muster in `skills/crypto-pattern-scan`
und `skills/chance-look-elsewhere`.

## Kleinere Kontexte schonen
- Große Dateien nie ganz lesen: mit `grep`/Zeilenbereich arbeiten (`llm/Uebergabe.md`, `AGENTS.md`, `sources/research/parts/*.tex`
  sind sehr lang).
- Ausgaben von Rechenläufen in `run/*.txt` schreiben, nur Zusammenfassung und Tail in den Chat nehmen.
- Pro Aufgabe nur die passende `SKILL.md` und Anleitung laden (Tabelle in `notes/anleitungen/README.md`).
- Neue Sitzung statt endlos langer: Stand vorher mit `sitzung-uebergeben.md` in `llm/Uebergabe.md` sichern.

## Bekannte Grenze
`AGENTS.md` ist wegen des langen Stand-Absatzes sehr groß (über 200 KB) und wird von Vibe vollständig als Kontext geladen.
Eine Auslagerung dieses Absatzes (etwa nach `notes/research/`) würde alle Modelle betreffen und braucht Marcs Entscheidung.
