# Hypothesis tests HNNN in QAM: record and MMA receipt (`htest.check`)

Since 21 Dec 2026 every new test HNNN gets a QAM record and an MMA receipt next to its notes. One command does it:

```sh
python -m qam.tools.htest_record make notes/research/<thema>_hNNN --test HNNN --compare vergleich.json
python -m qam.tools.htest_record verify notes/research/<thema>_hNNN    # without folder: all notes/research/**/qam/
qam/lean/.lake/build/bin/qamcheck notes/research/<thema>_hNNN/qam/HNNN.qam
```

`make` hashes the files of the test folder (Vorab note, result note, Python script and output, Wolfram cross-check and its
output, addenda `kNNNc_*`; README and images are skipped; a Vorab note elsewhere is added with `--vorab PATH`) and writes
`qam/HNNN_mml.json` (MML request), `qam/HNNN_quittung.json` (MMA receipt) and `qam/HNNN.qam` (record). SHA-256 is taken with
CRLF read as LF, so a Windows checkout gives the same hashes. The compared numbers are read the same way, so a pattern may
end with `$`.

`vergleich.json` names the numbers in which main computation and Wolfram cross-check must agree (a path without `/` is in the
test folder; the pattern has one group; `rel`/`abs` are tolerances, default `rel` 1e-12):

```json
[{"name": "D_3", "main": {"path": "k891_out.txt", "pattern": "m=3: .*?D_m=([0-9.]+)"},
  "cross": {"path": "k891b_out.txt", "pattern": "\\{3, ([0-9.]+)\\}"}, "rel": "1e-13"}]
```

The receipt is `continue` when all files are present with the declared hashes, every compared number agrees, the result
note carries the blindness header (`hypothese-testen.md` section 4) and names a verdict, and a cross-check exists (or
`--no-cross-check REASON` says why not), and at least one number is compared when a cross-check exists. Otherwise it is `guard` with the open items as obligations. Old notes without
blindness header: `--no-blindness`. The record has one claim per file with its SHA-256, each output derived from its
scripts, `hNNN_cross_check` derived from both outputs (with the receipt hash) and the verdict claim derived from Vorab
note, outputs, cross-check and addenda. Status is `conditional` throughout and the frame is `*` (`--frame` to name one).

`git` in the request records the first commits of the files and whether the Vorab note was committed before the computation;
after a squash merge both share a commit and the order is reported as not visible. This is declared, not checked by MMA.

CI: `qam-batch.yml` runs `htest_record verify` (record hashes, file hashes, MMA status and result unchanged), `qam-lean.yml`
runs `qamcheck` on every `notes/research/**/qam/H*.qam`. A deliberate change of a test file (append-only rules apply) needs a
new `make`. Example and boot probe: `notes/research/grund_d2_zaehlflaeche_h618/qam/` (H618, filled in afterwards).

## Tests before 21 Dec 2026 (`backfill`)

```sh
git fetch --unshallow --filter=blob:none   # only in a shallow clone: the first commits need the history
python -m qam.tools.htest_record backfill [--dry-run] [--only HNNN]
```

`backfill` writes a record for every result note `Ergebnis_HNNN*` below `notes/research/` that has none (decision of the
author, 21 Dec 2026: hashes and verdict only). It was run once on 21 Dec 2026 for the 585 tests H1 to H619 (without H618).
Nothing is waived: these receipts are `guard`, and the open points stay in them as obligations: no blindness header
(all 585), cross-check hashed but no values compared (470), no cross-check (115), verdict not readable by the rule below
(200), no output, script or Vorab note found (30, 6, 2). Closing a point means a new `make` for that test with
`--compare` (and, for the blindness header, a new note; old notes are not rewritten).

Which files belong to a test: a folder with the notes of one test gives all its files. In a shared folder (`predictions`,
`llm`, round folders) a test gets its notes, the files with its number in the name (`k75_test_h19.py`), the files its result
note names, every file of the folder sharing a k-number with those, and the files of a folder of its own named after the
test. A Wolfram file is the main computation when the folder has no other script. This assignment is by name, not checked
by anyone; `backfill --dry-run` lists it.

The verdict is read only where the note states it: after `Urteil ...:` on a line, in a heading `## Ergebnis: ...`, or at the
start of one of the three lines below a heading with `Urteil`; table rows are skipped. Known classes: trägt, trägt
teilweise, nur umbenannt, widerlegt, trägt nicht, bestätigt, teilweise bestätigt, nicht bestätigt, nicht widerlegt,
Erkundung. The class is taken from the wording and the line itself is kept in the receipt; a note with several parts and a
table of verdicts stays "not readable".

What it proves: bookkeeping only. The files are the ones named, the declared numbers of both tools agree, the note carries
blindness header and verdict. It does not check the physics, the Vorab criterion or whether the verdict follows from it, and
it closes no open problem (OP1-OP5, C5, C6/T2).
