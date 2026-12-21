# Entwurf: Rattles Build über den QAM-ZFS-Speicher beschleunigen

Stand 21.12.2026. Erkundung (kein Test mit Vorab-Kriterium, keine H-Nummer). Auftrag des Autors: „mit der QAM die
Kompilierung von Rattle beschleunigen“, Speicher nach dem ZFS-Vorbild des Coprozessors (`hdl/qstore.sv`).
Rattle: https://github.com/anthropics/rattle (Apache-2.0, Research Preview, nicht gepflegt), Stand 3237c149.
Werkzeug: `qam/examples/proofcache/` (nur Python-Standardbibliothek). Kein Fork von Rattle, keine Änderung an Rattle.

## 1. Ausgangslage

Rattles `bootstrap.sh` baut den Compiler in sechs Stufen:

| Stufe | gebaut von | Ergebnis |
|---|---|---|
| 0 | Cargo | AnTT (Beweisprüfer und Interpreter, Rust, LTO „fat“) |
| 1 | AnTT | langsamer Compiler ohne Beweiser: `reference/stage0/stage0.sh`, jeder Schritt ein eigener `antt`-Prozess |
| 2 | Stufe 1 | ganzer Compiler |
| 3 | Stufe 2 | Dev-Build |
| 4, 5 | Stufe 3, 4 | O3-Builds, die Byte für Byte gleich sein müssen |

Laut Rattle-README dauert das 4–6 h auf 12 Kernen mit 32 GiB. Beim Lesen fiel auf:

- `bootstrap.sh` löscht am Anfang `build/stage1` bis `build/stage5` und setzt `ANTT_CACHE_DIR=build/stage1/antt-cache`.
  **Jeder Bootstrap beginnt also kalt**, auch der Beweis-Cache von AnTT wird weggeworfen.
- `stage0.sh` setzt einen abgebrochenen Lauf „mit demselben WORK“ fort, nach Dateinamen. Das ist nur richtig, wenn sich
  keine Eingabe geändert hat. Einen inhaltlichen Schlüssel gibt es nicht.
- AnTT hat einen eigenen, sorgfältigen Cache je Modul (`*.oantt`): gültig nur bei gleicher Build-ID des Programms,
  gleichem Quellhash und unveränderten aufgezeichneten Lesezugriffen (VALIDITY, `crates/antt-elab/src/artifact.rs`).
- Stufe 5 = Stufe 4 ist eine Determinismusprobe. Der Build ist also deterministisch, und genau das braucht ein
  inhaltsadressierter Cache.

## 2. Aufbau

Zwei Schichten, beide außerhalb von Rattle.

**Speicher `qzfs.py`** (Dateiebene, gleiche Befehle wie `qstore.sv`):

| Befehl | Wirkung |
|---|---|
| PUT | Block nach SHA-256 ablegen, gleicher Inhalt = derselbe Block (Dedup), zwei Spiegel a/b |
| GET | lesen, defekten Spiegel aus dem anderen reparieren (Selbstheilung), beide defekt = Fehler |
| SNAP | Schnappschuss Pfad → Block, nur lesbar, mit **Merkle-Wurzel** über alle Einträge |
| CLONE | schreibbarer Name auf denselben Blöcken |
| ROLLBACK | Schnappschuss in ein Verzeichnis zurückschreiben, Merkle-Wurzel wird vorher geprüft |
| SCRUB | alle Blöcke (oder eine Stichprobe) gegen die Prüfsumme lesen und reparieren, optional fachliche Nachprüfung |
| DEL | Schnappschuss löschen, Blöcke ohne Verweis frei (GC) |

Dazu ein append-only Ledger (jede Zeile trägt den Hash der vorigen), wie die Ledger der QAM-Runden.

**Memo `memo.py`** setzt sich zwischen Build-Skript und Werkzeug, ohne Rattle zu ändern:

- Stufe 0: Das fertige `antt`-Programm wird unter K0 abgelegt. Bei Treffer kommen dieselben Bytes zurück, also dieselbe
  Build-ID. Dadurch bleibt AnTTs eigener Cache gültig.
- Stufe 1: `memo.py antt` ist `$ANTT` für `stage0.sh`. Jeder `antt nf|check`-Prozess wird über seinen Schlüssel
  nachgeschlagen. Bei Treffer kommt die gespeicherte Ausgabe, ohne dass AnTT rechnet.
- Stufen 2–5: `memo.py step` ist `$RUN_UNDER` (von `steps.sh` vorgesehen) für jeden Compiler-Schritt.
- AnTTs Cache-Ordner wird nach jedem Lauf als Schnappschuss abgelegt und vor dem nächsten zurückgeholt. Ob ein Artefakt
  noch gilt, entscheidet AnTT selbst.

## 3. Kanonform: was in den Schlüssel gehört

Der Schlüssel ist SHA-256 über die kanonische JSON-Form (gleiche Regel wie `qam.store.registry.canonical`).

| Ebene | im Schlüssel | bewusst nicht im Schlüssel |
|---|---|---|
| K0 (antt-Programm) | `git ls-files -s` von `antt/`, `bootstrap/image/for-antt`, `bazel/rust.bzl`; `rustc --version` der festgelegten Toolchain; `RUSTFLAGS`; uncommittete Änderungen in `antt/` | Zeitstempel, Pfad des Zielordners |
| Salz Stufe 1 | Build-ID von antt (aus der ELF-Notiz); Hash aller versionierten Dateien des Repositorys und der erzeugten Mounts/Quellen | – (bewusst grob, siehe Risiken) |
| antt-Schritt | Salz; Unterbefehl und Argumente, `--step-limit`; Inhalt von `src/NAME.antt` **und aller transitiv über `from Build.X use` eingebundenen Module** | `--process-memory`, `--memory-limit` (Speichergrenzen ändern nur, ob ein Lauf durchkommt, nicht das Ergebnis), Pfade |
| Compiler-Schritt | Inhalt des Compilers; Schritt; alle Argumente; Inhalt jeder genannten Datei; bei einer Wurzel `*.rt` alle `*.rt` der Crate | Pfad der Ausgabedatei (nur ihr Name) |
| Beweis-Aussage (Modul) | Prüfer, Build-ID, Format, Modul, Quellhash, Tabellen-Hashes der Importe (`import`, `saw`), Grenzen | – |

Für die Deduplizierung **über Projekte hinweg** ist die feinste Kanonform die von AnTT selbst: `antt-export` gibt je
Definition einen SHA-256 der Schnittstelle und einen des Rumpfs, über eine injektive Kodierung ohne Namen gebundener
Variablen (α-äquivalente Terme haben denselben Hash, `docs/export-format.md`). Das ist genau die eindeutige
Normalform, die die Dedup im Coprozessor über die kanonische √2-Form hatte. Sie ist für einen späteren Schritt
vorgesehen (QAM-Aussage je Definition statt je Modul).

## 4. Status der Aussagen

| Status | woran erkennbar |
|---|---|
| hergeleitet | AnTT-Kern hat geprüft, Kopfzeile `axioms` leer |
| axiomgestützt | Kopfzeile `axioms` nicht leer; Aufrufe fremden Codes (FFI, Assembler ohne Beweis, `unsafe` ohne Vertrag) zählen als Axiom |
| übernommen | aus dem Speicher genommen, in diesem Lauf nicht geprüft (bei AnTT „admission 3, on trust“) |
| offen | Löcher (`--allow-holes`) |

Wie in der QAM gilt: **kein Statusaufstieg** durch den Speicher. Ein übernommenes Ergebnis wird nur durch eine echte
Nachprüfung wieder „hergeleitet“ (SCRUB Stufe c).

## 5. SCRUB-Regeln

a. **Prüfsummen** aller Blöcke bei jedem Lauf oder täglich (billig, repariert über den Spiegel).
b. **Determinismus-Stichprobe**: ein Anteil der Memo-Einträge wird mit `QAM_MEMO=off` neu gerechnet und Byte für Byte
   verglichen. Eine Abweichung heißt: Schlüssel unvollständig oder Werkzeug nicht deterministisch. Der Eintrag wird
   gesperrt, und der Fall wird untersucht.
c. **Fachliche Nachprüfung vor Releases**: frischer Cache und `antt-core` mit dem langsamen, bewiesenen Kern, wie Rattle
   es selbst empfiehlt. Erst danach gilt ein Stand als „hergeleitet“.
d. **Neue AnTT-Version** heißt neue Build-ID, also ein neuer Namensraum im Speicher. Mischstände gibt es nicht. Zurück
   geht es per ROLLBACK auf den Schnappschuss des letzten guten Builds.

## 6. Risiken

- **Unvollständiger Schlüssel.** Umgebungsvariablen, die das Ergebnis ändern (`MAX_TYPE_DEPTH`, `SEARCH_DEPTH` …),
  setzt `steps.sh` zurück. Neue Stellschrauben müssten in den Schlüssel aufgenommen werden. Abhilfe: SCRUB b.
- **Der Speicher wird Teil der vertrauten Basis**, wie Bazels Cache und AnTTs Cache-Ordner. Rattles README warnt: nie
  mit nicht vertrauenswürdigen Personen oder Jobs teilen. Merkle-Wurzel und Ledger machen eine Manipulation sichtbar,
  verhindern sie aber nicht.
- **Grobes Salz in Stufe 1.** Jede Änderung im Repository macht alle Stufe-1-Einträge ungültig. Feiner wäre ein Hash je
  eingebundener Bibliothek aus den `mounts` der `antt-project.json`. Der Inhalt jedes `Build`-Moduls ist schon fein
  erfasst.
- **Parallele Läufe** auf einem Speicher: Blöcke und Index werden atomar geschrieben (`os.replace`). Schnappschüsse
  haben eindeutige Namen.
- **Platz**: Stufe-1-Ausgaben sind groß. Alte Schnappschüsse müssen mit DEL entfernt werden (GC).

## 7. Experiment

Ergebnisse in `Ergebnis_QAM_Beweiscache.md` im selben Ordner.
