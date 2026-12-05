# Anleitung: Zenodo-Release

Werkzeugunabhängig. Projektfakten (DOIs, Guard-Listen, Verhältnis lokal ↔ GitHub) stehen in `AGENTS.md`. Diese
Anleitung beschreibt den Ablauf auf GitHub. Werkzeuge dort: Workflow `.github/workflows/zenodo_release.yml`, Hilfsskript
`tools/zenodo_publish.py`, Metadaten unter `release/zenodo/`.

Für die Delegation der Vorbereitung gibt es einen [Arbeitsauftrag für ein LLM](zenodo-release-uebergabe.md).

## Freigaben — nie ohne ausdrückliches Wort des Nutzers

| Schritt | Wirkung nach außen |
|---|---|
| Reservierung (`dry_run=false`) | legt einen **unveröffentlichten** Entwurf im Zenodo-Konto an (verwerfbar) |
| Upload (`reserve_only=false`, `dry_run=false`) | lädt Dateien in den Entwurf |
| Veröffentlichen (`publish=true` **und** `confirm_publish=true`) | **endgültig**, DOI wird öffentlich |
| Merge eines Release-PRs, Push auf `main`, Tag | ändert das öffentliche Repository |

Trockenläufe (`dry_run=true`) und alles im lokalen Klon brauchen keine Freigabe.

## Ablauf

### 0. Klon und Ausgangslage

```bash
git clone --branch main https://github.com/Moriarty1982/QuantumSphere-Unfold.git <arbeitsordner>/qsu
cd <arbeitsordner>/qsu && git config core.autocrlf false && git checkout -- .
```

Die globale Git-Einstellung des Nutzers ist `core.autocrlf=true`; ohne die zweite Zeile erscheinen Hunderte Dateien als
geändert (CRLF im Arbeitsbaum, LF im Repository). Neue Dateien mit **LF** schreiben. Das lokale Monolith-Repository hat
keinen gemeinsamen Vorfahren mit GitHub — dort nicht arbeiten.

Vorher prüfen, dass die Vorgängerversion auf Zenodo **veröffentlicht** ist (`https://zenodo.org/records/<id>`); von einem
unveröffentlichten Entwurf lässt sich keine neue Version abzweigen.

### 0.05. Offene Vorarbeiten vor der nächsten Veröffentlichung

- Derzeit keine. (Erledigt am 03.12.2026: Windows-Test beschleunigt, PR #621; `tests (windows-latest)` von 10:16 auf 4:46 Minuten,
  Store-Tests 7:36 → 3:08, Secure Boot 1:19 → 0:18.)

### 0.1. Aussagen-Datenbank und LLM-Kontext abgleichen

Vor den Metadaten die [Anleitung zur Vorbereitung der Aussagen-Datenbank und des LLM-Kontexts](zenodo-datenbank-vorbereiten.md) ausführen.

### 0.2. Pflichtliste ab v5 (Anlass v5.10.0/v5.11.0)

Die Abschnitte 1–7 unten stammen aus der v4-Zeit (Payload unter `release/vX.Y.Z/*`). Ab v5 baut und verpackt die CI das Paket
(Abschnitt 5); die Release-Notiz `release/vX.Y.Z/README.md` liegt **nur im Repository** und ist nicht Teil des Zenodo-Pakets (das
Paket enthält ein eigenes, vom Packer erzeugtes `README.md`). Bei v5.10.0 und v5.11.0 fehlte deshalb nichts auf Zenodo, aber der
LLM-Kontext blieb auf v5.9.0 stehen, und der Vermerke-PR bekam keine CI. Ab jetzt gilt diese Liste; der Release-Thread hakt sie in
seiner Checkliste ab. Releases mindestens mit Opus vorbereiten (Entscheidung des Autors vom 05.12.2026); Tags und GitHub-Releases
auf dem Rechner des Autors dürfen ein kleineres Modell setzen.

| Schritt | Ergebnis | Wo |
|---|---|---|
| Vorbereitungs-PR | `release/vX.Y.Z/README.md`, `release/zenodo/metadata_vX_Y_Z.json`, Version in `qam/editions/v5_release.json`, Register-Runde, Artikel | ein PR |
| LLM-Kontext (Schritt 3 der [Datenbank-Anleitung](zenodo-datenbank-vorbereiten.md)) | Kernkarte `notes/research/v4_8_0_r03_r12/llm/Kernkarte_Quantum_Sphaera_v1.md` (Kopfzeile nennt vX.Y.Z), `wiki/Hinweise-fuer-LLMs.md`, Stand-Zeile in `llm/training/README.md` | im Vorbereitungs-PR |
| Prüfung | `python tools/release_check.py` ohne Fehler; läuft als Workflow `docs-check.yml` bei jedem PR und auf `main` | CI |
| Reservieren, Stempeln, Hochladen, Veröffentlichen | nur mit Freigabe des Autors; Stempel-PR mit reservierten DOIs | Abschnitte 2, 6 |
| Vermerke-PR | AGENTS.md-Baseline, Status in allen vier Release-Notizen auf „veröffentlicht“, Wiki | eigener PR; `docs-check` muss grün sein, dann Merge nach der Dauerregel |
| Tags, GitHub-Releases | v5.x.y und die drei Paper-Tags auf dem Paketquellstand | Abschnitt 7 |
| Lokaler Klon des Autors | `git pull` im lokalen Ordner, damit dort `release/vX.Y.Z/` erscheint (bei v5.11.0 fehlte der Ordner lokal, weil der Klon nicht nachgezogen war) | Remote Control, zusammen mit den Tags |
| Zweige | erst nach dem Merge löschen (`git merge-base --is-ancestor`); den Zweig eines offenen PRs nie löschen | nach jedem Merge |

### 1. Metadaten

`release/zenodo/metadata_vX_Y_Z.json` nach dem Muster der Vorversion anlegen:

- `version`: `"vX.Y.Z"`; `related_identifiers`: `isVersionOf` Concept-DOI `10.5281/zenodo.19210728`,
  `isNewVersionOf` die Version-DOI der Vorgängerversion, `isSupplementTo` das GitHub-Repository.
- Beschreibung nur aus dem belegten Inhalt (README des Kandidaten, Änderungsübersicht in `analysis/`), mit
  Scope-Guard-Absatz; keine verbotene Aussage (Guard-Liste in `AGENTS.md`).
- `publication_date` vorläufig; vor dem Veröffentlichen auf das tatsächliche Datum setzen.

Prüfen:

```bash
python tools/zenodo_publish.py --metadata release/zenodo/metadata_vX_Y_Z.json --files "release/vX.Y.Z/*" \
  --environment production --new-version-of <vorgaenger-id> --reserve-only --dry-run
python <lokal>/llm/training/guard_linter.py release/zenodo/metadata_vX_Y_Z.json
```

Auf einen Zweig `release/vX.Y.Z-prep` committen und pushen; der Workflow liest die Metadaten vom Zweig, auf dem er läuft.

### 2. Reservierung

**Die Voreinstellungen des Workflows zeigen auf eine alte Version** (`metadata_v4_8_0.json`, `release/v4.8.0/*`) und
`dry_run` steht auf `true`. Immer alle Eingaben ausdrücklich setzen. Auch `reserve_only` **schreibt die Metadaten** in den
Entwurf — mit falschen Metadaten bekäme der neue Entwurf die Beschreibung der Vorversion.

Erst Trockenlauf, dann (nach Freigabe) dasselbe mit `dry_run=false`:

```bash
gh workflow run "Zenodo Release" --repo Moriarty1982/QuantumSphere-Unfold --ref release/vX.Y.Z-prep \
  -f environment=production -f new_version_of=<vorgaenger-id> -f reserve_only=true \
  -f replace_files=false -f publish=false -f confirm_publish=false -f dry_run=true \
  -f metadata=release/zenodo/metadata_vX_Y_Z.json -f files_glob='release/vX.Y.Z/*'
```

Im Protokoll stehen `deposition_id` und `reserved_doi` (die DOI-Nummer ist die Deposition-ID). Beides sofort festhalten:
in der Beschreibung der Metadaten (`Version DOI: …`), in `AGENTS.md` (DOI-Disziplin, als reserviert/unveröffentlicht).
Der Entwurf **erbt die Dateien der Vorversion**; beim Upload deshalb `replace_files=true`.

Ab hier nicht mehr `new_version_of` verwenden — das legte einen zweiten Entwurf an —, sondern `deposition_id=<id>`.

### 3. Titelseite

Im v4.9-Kandidaten kommt die Titelseite aus `sources/research/parts/working-preamble.tex` (`\title`, `\author`,
`\date`, `\workingversion`, `\hypersetup`), **nicht** aus dem eingefrorenen Fragment `parts/v470/01_opening.tex`, das nur
`\maketitle` aufruft. Fragmente unter `parts/v470/` waren bis v4.9.0 eingefroren; seit der 4.10-Basis (PR #25) nur nach der
Überarbeitungsregel aus v4.9.0-r25 ändern (Archiv `parts/v4100-archive.tex`, Statusvermerke), eingefrorener Stand unter Tag `v4.9.0`.

Compact-Titlepage-Regel: genau eine Version-DOI-Zeile, genau eine Concept-DOI-Zeile; Vorgänger-DOIs und
Provenienz in den Fließtext. `\workingversion` von `X.Y.Z-draft` auf `X.Y.Z`; PDF-Metadaten (`pdftitle`, `pdfsubject`)
anpassen.

Prüfen mit dem erweiterten DOI-Kommando (ohne Parameter gilt v4.8.0 als aktuelle Version):

```bash
python tools/qs.py doi <pdf> --version-doi 10.5281/zenodo.<id> --version-label vX.Y.Z
```

Ziel: keine Beanstandung. Werden weitere DOIs Vorgänger, `DOI_ROLES` in `qs.py` nachziehen.

### 4. Build

- GitHub: Push auf `main` baut seit PR #20 auch `sources/research/` und lässt den Lauf scheitern, wenn der Kandidat nicht
  sauber baut (`qsc_research_gate.py`). Auf einem Zweig von Hand:
  `gh workflow run "QSC LaTeX PDF Build" --repo Moriarty1982/QuantumSphere-Unfold --ref <zweig>`.
- Lokal unter MiKTeX gegen den Vorstand: `qs.py audit <neu.log> --compare <ref.log>`. Harte Nullwerte: undefinierte
  Verweise/Zitate, doppelte Labels, Rerun. Overfull ist toolchain-abhängig (TeX Live 45, MiKTeX 58).

### 5. Payload und Repository

Unter `release/vX.Y.Z/`: PDF, Quelltext, `VX_Y_Z_SHA256_MANIFEST.csv` (`qs.py manifest`). Beim modularen Kandidaten
vorher entscheiden (Nutzer), ob der Quelltext als zusammengeführte Einzeldatei oder als Archiv der Teile beiliegt.
Dazu `CITATION.cff`, `.zenodo.json` und die Beschreibung aktualisieren. Alles als PR; Merge erst auf Freigabe.

**Ab Version 5 (Dokumentbau):** Der Workflow „QSC v5 paired document draft“ (`qsc-v5-dual-documents.yml`, Job `paired-documents`)
baut das Paket mit `python -m qam.tools.build_v5_documents`, `zenodo-v5-candidate.yml` prüft und verpackt es
(`qam.tools.package_v5_documents`). Welche Dokumente dazugehören, folgt aus der Version in `qam/editions/v5_release.json`
(Regel in `qam/tools/v5_document_set.py`): bis v5.6.0 der volle Companion (`Quantum_Sphaera_Companion_vX_Y_Z_full.pdf`) und
die Physik-Ausgabe „Graded carriers and physical readouts“ (`…_physics.pdf`), **ab v5.7.0 nur der volle Companion**
(Entscheidung des Autors vom 28.11.2026). Das englische Physik-Paper ist dann allein „One Object, Three Frames“
(`paper/physics-standalone/`, eigener Record nach [paper-release.md](paper-release.md)). Die Quellen der Physik-Ausgabe bleiben im
Repository, damit ältere Versionen reproduzierbar bleiben. `--physics-edition include|omit` setzt die Regel für einen Prüfbau außer
Kraft; der Packer lehnt ein solches Paket ab, wenn es nicht zur Version passt. Vorschau bleibt `…_full.pdf`.

### 6. Upload und Veröffentlichung

Erst `dry_run=true`, dann nach Freigabe:

```bash
-f deposition_id=<id> -f reserve_only=false -f replace_files=true -f publish=false -f confirm_publish=false \
-f dry_run=false -f metadata=release/zenodo/metadata_vX_Y_Z.json -f files_glob='release/vX.Y.Z/*' -f default_preview=Quantum_Sphaera_Companion_vX_Y_Z.pdf
```

`default_preview` (seit PR #74, gemergt als `9df5241`) lädt das Haupt-PDF zuerst hoch und bricht vor dem Veröffentlichen ab, wenn der Entwurf eine andere Vorschau gesetzt hat. Bei Upload **und** Veröffentlichen setzen; beim Veröffentlichen lädt der Lauf die Dateien noch einmal hoch.

Den Entwurf auf Zenodo vom Nutzer prüfen lassen. **Dabei ausdrücklich die Vorschau prüfen:** Zenodo muss das Haupt-PDF als Vorschau zeigen, nicht ein Neben-PDF (bei v4.10.0 war es die Abbildung `op5-slices-9x9.pdf`, weil `tools/zenodo_publish.py` keine Vorschau setzte und die Abbildung zuerst hochlud; vom Autor von Hand korrigiert). Abhilfe: Vorschau im Entwurf setzen (InvenioRDM-Feld `files.default_preview`) oder das Haupt-PDF zuerst hochladen. Veröffentlichen nur auf ausdrückliches Wort, mit `publish=true` und
`confirm_publish=true`.

**Vorschau nach jedem Hochladen kontrollieren** (Auftrag des Autors vom 24.11.2026): Nach jedem Lauf, der Dateien hochlädt,
also auch nach dem Veröffentlichen, die Vorschau des Entwurfs bzw. des veröffentlichten Records prüfen und bei Bedarf
korrigieren. Anlass: Bei v5.4.0 hat der erneute Upload im Veröffentlichungslauf die gesetzte Vorschau gelöscht, und der Record
zeigte `build-manifest.json`. Seit PR #288 setzt `tools/zenodo_publish.py` `files.default_preview` nach jedem Upload selbst.
Kontrolle danach: die Record-Seite öffnen (die Vorschau steht oben im Dateibereich) oder den Workflow
`zenodo-fix-preview.yml` mit `apply=false` starten (meldet `default_preview`). Ist sie falsch, denselben Workflow mit
`apply=true` starten. Das ist ein Metadaten-Edit, Dateien, DOI und Version bleiben gleich. Das Ergebnis in der Release-Notiz festhalten.

### 7. Danach

Ab v5 zuerst die Pflichtliste in Abschnitt 0.2 abarbeiten (Vermerke-PR mit grüner `docs-check`-CI, lokaler Klon, Zweige).


Tag `vX.Y.Z` und GitHub-Release auf dem Release-Commit, mit Version-DOI und Record-Link in der Release-Notiz (Regel in
`AGENTS.md`), in `AGENTS.md` die DOI-Disziplin umstellen (neue Version-DOI aktuell, bisherige als
Vorgänger, nur Provenienz), `DOI_ROLES` in `qs.py` aktualisieren.

## Fallstricke

- `git show "github/main:.github/…"` unter Git-Bash mit `MSYS_NO_PATHCONV=1`, sonst wird der Pfad umgeschrieben.
- Backslashes in Heredocs der Bash werden verschluckt: LaTeX und Regex-Skripte als Datei anlegen, nicht per Heredoc.
- Artefaktnamen dürfen kein `/` enthalten; der LaTeX-Workflow ersetzt es seit PR #20 selbst.
- Bis PR #22 (`8d26f14`) konnte `build-summary` Overfull dreifach zählen, weil `qsc_latex_build.py` die erste `*.log`
  im Ausgabeordner nahm (manchmal das latexmk-Konsolenprotokoll aller Läufe; bei v4.9.0: 135 gemeldet, tatsächlich 45).
  Seitdem liest es `<name>.log`. Bei Läufen vor diesem Stand im Zweifel `qs.py audit` auf das `.log` anwenden.
- Manifest nie in den Ordner schreiben, den es beschreibt, ohne `--only`: sonst zählt es sich selbst leer mit.
- Die Präambel des v4.9-Kandidaten ist ein eingefrorenes v4.7-Fragment mit `bookmarks=false`; das Release-PDF hat
  deshalb keine Lesezeichen (wie das veröffentlichte v4.8.0-PDF).
- Shell-Prüfungen auf CR mit `$'\r'` sind hier unzuverlässig (das Muster wird leer und passt auf jede Zeile); Bytes mit
  Python prüfen.

## Stand v4.9.0

| Feld | Wert |
|---|---|
| Vorgänger | v4.8.0, veröffentlicht 2026-10-14, Record `23365244` |
| Version-DOI | `10.5281/zenodo.23534954` (anfangs reservierter Entwurf `23534954`, seit 2026-10-21 veröffentlicht) |
| Metadaten | `release/zenodo/metadata_v4_9_0.json` auf Zweig `release/v4.9.0-prep` |
| Reservierungslauf | GitHub Actions `39605210856` (Trockenlauf `39605097888`) |
| Titelseite | erledigt auf `release/v4.9.0-prep` (`c8f5d91`): Version-DOI und Concept-DOI je einmal, Vorgänger-DOIs in `working-orientation.tex`; MiKTeX 1124 Seiten / 3590 Labels, GitHub-Build `39607324287` grün; `qs.py doi --version-doi` ohne Beanstandung |
| Payload | erledigt (`36e1c9b`): Einzeldatei aus 54 `\input` zusammengeführt (Hilfsskript im Arbeitsordner: Zeilen, die nur `\input{…}` enthalten, bytegenau ersetzen), SHA256 `787226d2…`; PDF aus dem TeX-Live-Container (Lauf `39608246966`), 1123 Seiten, SHA256 `57d20e0b…`; Text auf allen Seiten identisch mit dem modularen Build; `CITATION.cff` mit vorläufigem `date-released` |
| PR | #21, am 2026-10-22 in `main` gemergt (Merge-Commit `a412bd7`) |
| Upload | erledigt (Lauf `39620093156`, Trockenlauf `39619973773`): drei geerbte v4.8.0-Dateien entfernt, PDF, Quelltext und Manifest hochgeladen, Metadaten gesetzt, **nicht veröffentlicht**. MD5 zum Abgleich im Entwurf: PDF `8392b108…aff3`, Quelltext `6f00f594…cb78a`, Manifest `66c49875…ad90`. Das Hilfsskript prüft Zenodos Prüfsummen nicht selbst |
| Veröffentlicht | **2026-10-21 vom Nutzer**, https://zenodo.org/records/23534954; MD5 aller drei Dateien bestätigt; GitHub-Link als „Is supplement to" und „External resources" vorhanden. Datum in Metadaten und `CITATION.cff` passt (21.10.) |
| README | auf `release/v4.9.0-prep` aktualisiert (`fd4f8ca`): DOI-Badge, v4.9.0 als aktuelle Version, Links zu DOI und Record |
| GitHub-Abschluss | erledigt 2026-10-22: Tag und GitHub-Release `v4.9.0` auf `a412bd7` (https://github.com/Moriarty1982/QuantumSphere-Unfold/releases/tag/v4.9.0), Release-Notiz mit DOI/Record, ohne angehängte Dateien; `DOI_ROLES` in `qs.py` auf v4.9.0 |
| Danach | PR #23 (Runden v4.9.0-r01–r16, `parts/v490-post-release-layers.tex`, Notizordner `notes/research/v4_9_0_r01_r16/`) am 2026-10-22 gemergt (`67f965f`), Grundlage der nächsten Version |
| Freigabe (nur Claude Code) | Merges in diesem Repository laufen über die projektlokale Regel in `.claude/settings.local.json` (`gh pr ready`/`gh pr merge … --repo Moriarty1982/QuantumSphere-Unfold`); ohne sie blockiert der Auto-Modus-Filter einen Merge ohne Review. Befehle einzeln absetzen, nicht mit `cd … &&` verketten, sonst greift die Regel nicht |

## Stand v4.10.0

| Feld | Wert |
|---|---|
| Vorgänger | v4.9.0, Record `23534954` |
| Version-DOI | `10.5281/zenodo.23991357`, reserviert und veröffentlicht am 2026-11-06 (Reservierung Lauf `42130862373`, Trockenlauf `42130551910`) |
| Zweig, PR | `release/v4.10.0-prep`, PR #73 |
| Payload | Einzeldatei aus 58 `\input`-Zeilen (einzige Änderung: Abbildungspfad `figures/op5-slices-9x9.pdf` → `op5-slices-9x9.pdf`), PDF aus dem TeX-Live-Container (Lauf `42131442171`, 1360 Seiten, Overfull 45, Text per `pdftotext` identisch mit dem modularen Build), Abbildung, Manifest |
| Upload | Lauf `42132220658` (Trockenlauf `42132152400`), drei geerbte Dateien entfernt |
| Veröffentlicht | Lauf `42132440141` (`publish=true`, `confirm_publish=true`, `replace_files=false`) auf Freigabe des Autors im Chat; der Lauf lädt die Dateien noch einmal hoch (überschreibt gleichnamige), im Record stehen genau vier Dateien mit den lokalen MD5 |
| GitHub-Abschluss | PR #73 gemergt als `80bdd52`, Tag und GitHub-Release `v4.10.0` darauf (https://github.com/Moriarty1982/QuantumSphere-Unfold/releases/tag/v4.10.0), Release-Notiz mit DOI und Record, ohne angehängte Dateien |
