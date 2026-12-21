# Beweis- und Build-Cache nach ZFS-Vorbild (Rattle-Experiment)

Dateiebene des Zustandsspeichers [`hdl/qstore.sv`](../coprocessor/hdl/qstore.sv): inhaltsadressierte Blöcke mit
zwei Spiegeln, Selbstheilung, SNAP/CLONE/ROLLBACK/SCRUB, Merkle-Wurzel je Schnappschuss, verkettetes Ledger.
Damit wird Rattles Bootstrap (https://github.com/anthropics/rattle) gecacht, ohne Rattle zu ändern.

| Datei | Zweck |
|---|---|
| `qzfs.py` | der Speicher |
| `memo.py` | Schritt-Memo: als `$ANTT` (Stufe 1) und als `$RUN_UNDER` (Stufen 2–5) |
| `qam_bootstrap.sh` | `bootstrap.sh` mit Speicher (Stufe 0 inhaltsadressiert, Memo, AnTT-Cache bleibt erhalten) |
| `qam_keys.sh` | Schlüssel K0 und Salz, gemeinsam für beide Skripte |
| `ingest_baseline.sh` | Stand eines normalen, angehaltenen Laufs in den Speicher übernehmen |
| `qam_snapshot.py` | Kommandozeile: save, restore-latest, ingest-stage1, scrub, report |
| `run_timed.py` | Build mit Zeitstempel je Zeile, nach einer Frist angehalten |
| `antt_experiment.py` | kleines AnTT-Experiment auf `antt/lib` (kalt, warm, Änderung, zweites Projekt, Scrub) |
| `test_qzfs.py`, `test_memo.py` | Tests ohne AnTT (CI) |

Entwurf und Ergebnisse: [`notes/research/rattle_qam_beweiscache/`](../../../notes/research/rattle_qam_beweiscache/).

```sh
export QAM_STORE=/pfad/zum/speicher
qam/examples/proofcache/qam_bootstrap.sh /pfad/zu/rattle/rattle "$QAM_STORE"
python -m qam.examples.proofcache.qam_snapshot report
```
