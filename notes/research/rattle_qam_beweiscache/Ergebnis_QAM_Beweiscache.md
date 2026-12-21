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
