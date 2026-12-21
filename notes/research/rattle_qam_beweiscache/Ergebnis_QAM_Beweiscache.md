---
test: keiner (Erkundung, kein Vorab-Kriterium, keine H-Nummer)
blind: no
not_blind: [Ergebnis eines Caches bei unveränderten Eingaben ist vorher klar, gemessen wird nur die Größe des Gewinns]
---

# Ergebnis: Rattles Bootstrap mit dem QAM-ZFS-Speicher

Stand 21.12.2026. Entwurf: [`Entwurf_QAM_Beweiscache.md`](Entwurf_QAM_Beweiscache.md). Werkzeug:
[`qam/examples/proofcache/`](../../../qam/examples/proofcache/). Rattle-Stand 3237c149, unverändert.
Maschine: Cloud-Container, 4 Kerne, 15 GiB, ohne GPU. Python 3.13, Rust nightly-2026-08-15.

## Ablauf

- **A, normal:** `bootstrap.sh` mit Zeitstempeln (`run_timed.py`), auf Wunsch des Autors nach 1517 s angehalten.
- **Übernahme:** Der angehaltene Stand von A wird in den Speicher gelegt (`ingest_baseline.sh`, 8 s). Das sind das
  antt-Programm unter dem Schlüssel K0, der Cache-Ordner von antt und 1021 fertige antt-Schritte von `stage0.sh`
  (512 `nf`, 509 `check`). Das entspricht einem kalten QAM-Lauf.
- **C, mit QAM:** `qam_bootstrap.sh` mit leerem `build/` (der Ordner von A wurde weggeschoben). Cargo hat also keinen
  eigenen Zwischenstand. Jeder Gewinn kommt aus dem Speicher.

## Zeiten bis zum Punkt, an dem A angehalten wurde

| Abschnitt | A normal | C mit QAM |
|---|---:|---:|
| Stufe 0: antt bauen (Cargo, LTO „fat“) | 1037 s | 0,9 s (Treffer K0, gleiche Bytes, gleiche Build-ID) |
| Quellen erzeugen, Salz | 29 s | 32 s |
| Stufe 1 bis „syntax: 509 batches“ (Mounts, Beweis des Backends, Stücke) | 72 s | 35 s |
| Syntax: 509 Stapel (je `nf` + `check`) | 355 s | 35 s (1021 Treffer) |
| names core: Part1–3 | 14 s | 4 s |
| **bis Part3_core fertig** | **1506 s** | **107 s** |

Danach rechnete C neue Schritte (Part4–Part9 je 7–12 s) und legte sie ab. Die Mehrkosten des Memos betragen
0,10–0,20 s je Schritt (rund 1–2 %). Ein Treffer kostet im Mittel 2,6 ms für das Nachschlagen. Den größeren Teil
macht der Start des Python-Prozesses aus.

Die Prüfung des Backend-Beweises (`bootstrap/proof/src/Theorem.antt`) war in C kein Memo-Treffer. Sie dauerte trotzdem
nur 0,86 s, weil antts eigener Cache-Ordner aus dem Speicher zurückkam und antt die Artefakte selbst als gültig
annahm. `bootstrap.sh` wirft diesen Ordner bei jedem Lauf weg.

Speicher danach: 9479 Blöcke, 2,0 GB. Der SCRUB fand 9479 geprüfte Blöcke ohne Fehler. Das Ledger ist geschlossen
verkettet. Schnappschüsse mit Merkle-Wurzel: `stage0-…` (antt), `antt-cache-…`, `stage1-work-C-…`.

## Einordnung

**Hergeleitet bzw. gemessen:** Bei unveränderten Eingaben erreicht der QAM-Lauf den Haltepunkt von A etwa 14-mal
schneller (107 s gegen 1506 s). Den größten Teil macht Stufe 0 aus (Cargo-Build von antt). Bei Stufe 1 ist der Faktor
etwa 10.

**Gesetzt:** der Schlüssel (Kanonform, Entwurf Abschnitt 3), insbesondere das grobe Salz für Stufe 1. Es umfasst das
ganze Repository, also macht jede Änderung an Rattle alle Stufe-1-Einträge ungültig. antts eigener Cache hilft dann
weiter, weil antt selbst über die Gültigkeit entscheidet.

**Nicht gemessen:**
- Die Stufen 2–5 mit dem Schritt-Memo. A kam nicht so weit, denn Stufe 1 allein braucht hier Stunden.
- Ein Lauf nach einer kleinen Änderung an Rattle.
- Die Determinismus-Stichprobe (SCRUB b).
- Die Nachprüfung mit `antt-core` (SCRUB c).

**Grenzen:** Das ist der beste Fall (gleiche Eingaben, gleiche Maschine). Der Speicher gehört zur vertrauten Basis.
Er darf nicht mit fremden Jobs geteilt werden.

Seed-Liste: nicht berührt (Werkzeug, keine Modellaussage).

## Rohdaten

`run/A_bootstrap_normal.log`, `run/C_bootstrap_qam.log` (Sekunden je Zeile), `run/C_memo.jsonl` (jeder antt-Aufruf
mit Treffer, Dauer und Mehrkosten), `run/store_ledger.jsonl`.

## Nachtrag 21.12.2026: Schlüssel je Bibliothek (Wahl des Autors)

Erkundung, nicht blind (welche Schritte ungültig werden, folgt aus dem Schlüssel; gemessen wird, wie viel das kostet).

**Änderung am Schlüssel.** Das Stufe-1-Salz ist nur noch die Build-ID von antt (`qam_salt`). Der Rest steckt je
Schritt im Schlüssel (`memo.antt_parts`):

- das eigene Modul und alle Module des eigenen Projekts, die es transitiv einbindet (`from Build.X use`);
- je Bibliothek, die das Projekt über `antt-project.json` transitiv einhängt, ein Hash ihrer Projektdatei und aller
  Dateien unter `src/`. Für die Schritte von `stage0.sh` sind das 79 Bibliotheken (`std`, `RattleReference`,
  `RattleStage0`, die Mounts unter `build/mounts/`, die Semantik unter `logic/` usw.);
- die Rattle-Kisten (`*.rt`) stehen schon im Text der Syntax-Schritte. Eine Änderung daran trifft nur den Stapel mit
  der Datei und die Schritte, die dessen Ergebnis importieren. Ist das Ergebnis gleich (etwa bei einem Kommentar),
  bleibt alles danach gültig.

Bei einem Fehlschlag schreibt das Protokoll (`why`), welcher Bestandteil sich seit dem letzten Lauf desselben Schritts
geändert hat. Die Bibliotheks-Hashes werden je Lauf einmal berechnet und eingefroren (`$QAM_LIBS_FROZEN`), sonst
kostete jeder der rund tausend Prozesse 0,05–0,1 s. Die Compiler-Schritte der Stufen 2–5 behalten das grobe Salz
(`qam_step_salt`), weil sie nicht gemessen sind.

**Messung.** Gleicher Container und gleicher Rattle-Stand. Der Speicher wurde aus dem Arbeitsordner von C mit den
neuen Schlüsseln gefüllt (`ingest-stage1`, 115 s). Darin ist die ganze Kiste `core`. Jeder Lauf ist
`qam_bootstrap.sh` und hält bei „names: os“, also nach der ganzen Kiste `core` (`run_timed.py --stop-on`). Nach jedem
Lauf wurde die Änderung an Rattle zurückgenommen.

| Lauf | Änderung an Rattle | Dauer | gültig | neu gerechnet |
|---|---|---:|---:|---|
| R0 | keine | 155 s | 1043 von 1044 | Beweis des Backends (erstmals unter neuem Schlüssel, 0,9 s) |
| R1 | Zeile in `docs/BY_HAND.md` und Kommentar in `compiler/cli/header/src/lib.rt` (Kiste `file_header`) | 120 s | 1041 | 3 Schritte, 0,7 s |
| R2 | Kommentar am Ende von `library/core/src/hint.rt` | 127 s | 1041 | 3 Schritte, 3,4 s |
| R3 | neue leere Funktion `qam_measure` in `library/core/src/hint.rt` | 448 s | 1015 | 29 Schritte, 328 s |

Einzelheiten:

- In R1 und R2 ändert sich `compiler_source` mit: diese erzeugte Kiste enthält einen Hash aller Quellen des
  Compilers. Ihr Syntax-Stapel wird neu gerechnet (2 Schritte), dazu der Stapel mit der geänderten Datei. Dessen
  Prüfung (`check`) blieb gültig, weil der Kommentar das geparste Ergebnis nicht ändert.
- In R3 ändert sich das geparste Ergebnis von Stapel 106 (`core`). Danach verfallen alle 23 `Part`-Schritte,
  `Imported_core` und `Crate_core` (Kette über die Importe). Die übrigen 506 Syntax-Stapel und der Beweis des Backends
  bleiben gültig. Die Zeit geht fast ganz in die Namensauflösung von `core`
  (Imported 62 s, Crate 67 s, die Parts 3–18 s).

**Vergleich mit dem alten Schlüssel (geschätzt, nicht gemessen).** Das alte Salz hing am ganzen Repository
(`git ls-files -s` und `git status`). Schon R1 hätte jeden Stufe-1-Eintrag ungültig gemacht (gezeigt: das grobe Salz
wechselt von `…:e5b824cf…` auf `…:027fee97…`). Stufe 0 bliebe ein Treffer, also wäre Stufe 1 kalt gelaufen. Nach den
Zeiten von A und C sind das für die ganze Kiste `core` rund 800 s, mit wiederhergestelltem antt-Cache etwas weniger.
Ein normaler `bootstrap.sh` braucht bis zum selben Punkt geschätzt rund 1850 s (A bis Part3: 1506 s, dazu die in C
gemessenen 351 s für Part4 bis Crate_core).

**Grenzen.** Ein Schlüssel je Bibliothek ist gröber als nötig: alle Schritte von `stage0.sh` laden dieselbe
Importdatei und damit alle 79 Bibliotheken. Eine Änderung an der Logik unter `logic/` oder `reference/` macht deshalb
weiter alle Schritte ungültig. Feiner ginge es nur mit dem Modulgraphen von antt selbst oder mit den Hashes je Eintrag
aus `antt-export`. Ob die gültigen Ergebnisse auch nach einer Änderung wirklich dieselben sind wie bei einem kalten
Lauf, ist nicht geprüft (SCRUB b). Die Annahme ist, dass antt deterministisch ist und nichts außer den genannten
Eingaben liest.

Rohdaten: `run/fein/R0_leer.log` bis `run/fein/R3_core_code.log` (Sekunden je Zeile) und `run/fein/R*_memo.jsonl`
(jeder antt-Aufruf, bei Fehlschlag mit Grund).
