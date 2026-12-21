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

## Nachtrag 21.12.2026 (2): Schlüssel aus der Spur von antt (PR #1023)

Auftrag des Autors: den Schlüssel so verfeinern, dass eine Änderung unter `logic/` oder `reference/` nicht mehr alle
Stufe-1-Schritte verwirft. Erkundung mit Messung, keine Vorab-Notiz.

**Statischer Modulgraph verworfen.** Zuerst wurde ein Modulgraph aus den `use`-Zeilen, den Projektdateien und den
eingehängten Bibliotheken gebaut. Ein kalter `antt check src/Syntax100_core.antt` unter `strace` las aber 519
`.antt`-Dateien. Der Graph fand 260, und 268 gelesene Dateien fehlten darin, u. a. die Einzeldateien der std-Teile
(`antt/lib/src/Bool/…`) und Dateien der nativen Bibliotheken. Ein Schlüssel aus diesem Graphen hätte Änderungen
übersehen. Er ist nicht eingebaut.

**Prüfende Spur (wie Shake).** `memo.py` lässt antt bei einem Fehlschlag unter
`strace -f -y --seccomp-bpf -e trace=%file,getdents64` laufen. Jede Datei, die antt öffnet oder prüft (auch fehlende),
und jeder Ordner, den es auflistet, kommt mit Fingerabdruck in die Spur. Ein Treffer verlangt Salz und Argumente gleich
und alle Fingerabdrücke unverändert. Ausgenommen sind System-Pfade, der Speicher, der Ordner des antt-Programms (steckt
im Salz) und `ANTT_CACHE_DIR`. Ohne `strace` gilt weiter der Bibliotheks-Schlüssel aus #1022 (`QAM_KEY=libraries`).

Eine Stelle brauchte eine Regel: `stage0.sh` hängt nach jedem Schritt `pub mod NAME` an `src/Lib.antt` an, in der
Reihenfolge, in der die parallelen Schritte fertig werden. Mit dem Inhalts-Hash verfiel im ersten Leerlauf jede Spur
(488 von 489 Schritten neu, abgebrochen). Jetzt zählen in der Spur nur die Zeilen der Module, deren Datei antt im
Schritt gelesen hat, und die Spur gilt, solange diese Zeilen noch da sind.

**Messung.** Gleicher Container und Rattle-Stand, Halt bei „names: os“ (ganze Kiste `core`, 1044 antt-Aufrufe). Nach
jedem Lauf wurde die Änderung an Rattle zurückgenommen.

| Lauf | Änderung an Rattle | Dauer | gültig | neu gerechnet |
|---|---|---:|---:|---|
| T1 | Spuren füllen (jeder Schritt unter `strace`, antt-Cache warm) | 1825 s | 1 | 1043 Schritte, zusammen 3794 s auf 4 Kernen |
| M0 | keine | 119 s | 1044 von 1044 | – |
| M1 | Kommentar in `logic/semantics/language/src/Proofs/Copying.antt` (eingehängt, von antt nicht gelesen) | 116 s | 1042 | 2 Schritte `compiler_source` |
| M2 | Kommentar in `logic/assertions/src/Ghost.antt` (nur der Backend-Beweis liest es) | 131 s | 1041 | Beweis des Backends (5,4 s) und 2 Schritte `compiler_source` |

Mit dem Bibliotheks-Schlüssel aus #1022 hätten M1 und M2 alle 1044 Schritte verworfen (beide Bibliotheken sind
eingehängt). `compiler_source` enthält einen Hash aller Quellen und fällt bei jeder Quelländerung, das ist richtig.

Einzelheiten:

- Eine Spur hat im Median 982 Pfade (höchstens 4353). Die Prüfung eines Treffers kostet im Median 8 ms, zusammen
  10,5 s für 1044 Schritte. Die Spuren belegen 141 MB.
- Die Dateien unter `logic/` und `reference/` zerfallen fast ganz in zwei Gruppen: 232 liest jeder Schritt (über die
  gemeinsame Importdatei von `stage0.sh`), 250 liest nur der Backend-Beweis, 1693 liest kein Schritt. Eine Änderung in
  der ersten Gruppe verwirft weiter alle Schritte; das ist kein Fehler des Schlüssels, antt liest diese Dateien.
- Das Füllen kostet: T1 brauchte 1825 s, der Lauf mit Bibliotheks-Schlüssel und Füllen davor 1615 s (T0, alte
  Lib.antt-Regel), ein normaler `bootstrap.sh` bis zum selben Punkt geschätzt 1850 s. Der Aufschlag von `strace` je
  Schritt ist nicht getrennt gemessen.

**Grenzen.** `ANTT_CACHE_DIR` steht nicht in der Spur. antt nimmt Elaborationen „on trust“ aus diesem Cache und liest
dabei die Quellen der Bibliotheken (305 `.antt`-Dateien in einer warmen Stichprobe) und die importierten eigenen Module
(`src/Imported_core.antt` usw.), die damit in der Spur stehen. Ob antt mit einem veränderten Cache-Eintrag bei
gleichen Quellen ein anderes Ergebnis liefern kann, ist nicht geprüft. Ebenso nicht geprüft ist, ob die gültigen
Ergebnisse dieselben sind wie bei einem kalten Lauf (SCRUB b). Die Regel für `src/Lib.antt` nimmt an, dass eine
`pub mod`-Zeile für ein Modul, das antt im Schritt nicht liest, das Ergebnis nicht ändert. Stufen 2–5 sind nicht
gemessen.

Rohdaten: `run/spur/T1_fuellen.log`, `M0_leer.log`, `M1_ungelesen.log`, `M2_gelesen.log` (Sekunden je Zeile) und
`run/spur/*_memo.jsonl` (jeder antt-Aufruf, bei Fehlschlag mit dem ersten geänderten Pfad).
