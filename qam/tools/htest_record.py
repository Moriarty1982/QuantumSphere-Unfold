"""QAM record and MMA receipt for one hypothesis test HNNN (Vorab, computation, Wolfram cross-check, result note).

    python -m qam.tools.htest_record make notes/research/<thema>_hNNN --test HNNN [--compare SPEC.json]
           [--vorab PATH] [--frame M] [--no-cross-check REASON] [--no-blindness] [--db build/qam.sqlite3]
    python -m qam.tools.htest_record verify [FOLDER ...]      # all notes/research/**/qam/ when no folder is named

``make`` collects the files of the test folder by name (``Vorab_*`` vorab, ``Ergebnis_*`` result note, ``kNNN*.py``
script, ``kNNNb_*`` cross-check, ``*.wl``/``*.wls`` cross-check, ``kNNNc_*`` addendum, other text and data files
output; README and images are left out), hashes them, runs the MMA recipe ``htest.check`` (``qam/recipes/htest.py``)
through the guarded adapter and writes three files into ``FOLDER/qam/``:

* ``HNNN_mml.json``: the MML request (SHA-256 of every file, comparisons, declared git order);
* ``HNNN_quittung.json``: the full MMA receipt (status ``continue``/``guard``/``reject``, receipt hash);
* ``HNNN.qam``: the QAM record in the ``qam.sty`` format, checkable with ``qamhash.py verify`` and ``qamcheck``:
  one claim per file with its SHA-256, each output derived from its scripts, the agreement of the cross-check
  derived from both outputs (with the receipt hash) and the verdict derived from all of them.

``SPEC.json`` is the list ``compare`` of the recipe: ``[{"name": ..., "main": {"path": ..., "pattern": ...},
"cross": {"path": ..., "pattern": ...}, "rel": "1e-12"}]``; a path without ``/`` is taken relative to the folder.

``verify`` recomputes the record hashes and re-runs every stored request through the recipe; it fails when a record
hash, a file hash or the MMA status changed.  Exit codes: 0 fine, 1 a check failed, 2 usage error.
The receipt proves bookkeeping only (see ``qam/recipes/htest.py``); no open problem is closed by it.
"""

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from qam.tools import qamhash  # noqa: E402

CONTEXT = ROOT / "scripts" / "qsc_audit" / "examples" / "framework_context.json"
SKIP_SUFFIX = {".png", ".pdf", ".jpg", ".jpeg", ".svg", ".gif"}
TEXT_SUFFIX = {".txt", ".json", ".csv", ".md", ".npy", ".npz", ".dat", ".out", ".log"}
CROSS = re.compile(r"^k\d+b(_|$)|gegenprobe", re.IGNORECASE)
ADDENDUM = re.compile(r"^k\d+[c-z](_|$)", re.IGNORECASE)


def rel(path):
    return Path(path).resolve().relative_to(ROOT).as_posix()


def sha256(path):
    from qam.recipes.htest import file_sha256
    return file_sha256(Path(path).read_bytes())


def role_of(path):
    name, suffix = path.name, path.suffix.lower()
    if suffix in SKIP_SUFFIX or name.lower() == "readme.md":
        return None
    if name.startswith("Vorab"):
        return "vorab"
    if name.startswith("Ergebnis"):
        return "ergebnis"
    if suffix == ".md":
        return None
    if ADDENDUM.match(name):
        return "nachtrag"
    cross = bool(CROSS.search(name)) or suffix in (".wl", ".wls", ".nb", ".m")
    if suffix in (".py", ".wl", ".wls", ".nb", ".m", ".lean", ".sv"):
        return "gegenprobe" if cross else "script"
    if suffix in TEXT_SUFFIX or not suffix:
        if CROSS.search(name) or re.match(r"^k\d+b", name):
            return "gegenprobe_output"
        return "output"
    return None


def collect(folder, extra_vorab):
    files = []
    for path in sorted(Path(folder).iterdir()):
        if path.is_file():
            role = role_of(path)
            if role:
                files.append({"path": rel(path), "role": role, "sha256": sha256(path)})
    for path in extra_vorab:
        files.append({"path": rel(path), "role": "vorab", "sha256": sha256(path)})
    return files


def first_commit(path):
    """(short hash, ISO date) of the commit that added the file, None without git history."""
    try:
        out = subprocess.run(["git", "log", "--diff-filter=A", "--format=%h %cI", "--", path], cwd=ROOT,
                             capture_output=True, text=True, check=True).stdout.split("\n")
    except (OSError, subprocess.CalledProcessError):
        return None
    lines = [x for x in out if x.strip()]
    return lines[-1].split(" ", 1) if lines else None


def git_order(files):
    """Declared order of first commits; True when every Vorab note came before every script and output."""
    firsts = {f["path"]: first_commit(f["path"]) for f in files}
    if any(v is None for v in firsts.values()):
        return {"first_commits": {k: v and v[0] for k, v in firsts.items()}, "vorab_before_computation": None,
                "note": "some files are not committed yet; order not determined"}
    vorab = [firsts[f["path"]] for f in files if f["role"] == "vorab"]
    work = [firsts[f["path"]] for f in files if f["role"] in ("script", "output", "gegenprobe", "gegenprobe_output")]
    commits = {k: v[0] for k, v in firsts.items()}
    if not vorab or not work:
        return {"first_commits": commits, "vorab_before_computation": None, "note": "no Vorab note or no computation"}
    if {c for c, _ in vorab} & {c for c, _ in work}:
        return {"first_commits": commits, "vorab_before_computation": None,
                "note": "Vorab note and computation first appear in the same commit (e.g. a squash merge); "
                        "the order is not visible here, see the Vorab commit named in the result note"}
    order = max(d for _, d in vorab) < min(d for _, d in work)
    return {"first_commits": commits, "vorab_before_computation": order}


def key_of(path, prefix):
    stem = re.sub(r"[^a-z0-9]+", "_", Path(path).name.lower()).strip("_")
    return stem if stem.startswith(prefix + "_") else f"{prefix}_{stem}"


def text(value):
    return " ".join(str(value).replace(";", ",").split())


def line(kind, key, frame, status, premises, statement, known):
    sources = [known[p] for p in premises]
    canon = ";".join([kind, key, frame, status, "", ",".join(sources), statement])
    digest = qamhash.md5(canon)
    known[key] = digest
    body = "claim" if kind == "claim" else f"derive({','.join(premises)})"
    return (f"{key} := {body}; frame {frame}; status {status}; inputs {{}}; hash {digest}; "
            f"sources {{{','.join(sources)}}}; statement {statement}"), digest


def qam_record(test, files, receipt, frame):
    """Claims: files (claims; outputs derived from their scripts), agreement, verdict. Status conditional throughout."""
    known, lines, hashes = {}, [], []
    keys = {}

    def add(kind, key, premises, statement):
        text_line, digest = line(kind, key, frame, "conditional", premises, text(statement), known)
        lines.append(text_line)
        hashes.append(digest)
        return key

    by_role = {}
    for f in files:
        by_role.setdefault(f["role"], []).append(f)
    prefix = {"vorab": "vorab", "ergebnis": "note", "script": "script", "gegenprobe": "cross", "nachtrag": "addendum",
              "output": "out", "gegenprobe_output": "crossout"}
    for role in ("vorab", "script", "gegenprobe", "nachtrag"):
        for f in by_role.get(role, []):
            keys[f["path"]] = add("claim", key_of(f["path"], prefix[role]), [],
                                  f"{role} {f['path']} sha256 {f['sha256']}")
    for role, parents in (("output", "script"), ("gegenprobe_output", "gegenprobe")):
        premises = [keys[f["path"]] for f in by_role.get(parents, [])]
        for f in by_role.get(role, []):
            kind = "derive" if premises else "claim"
            keys[f["path"]] = add(kind, key_of(f["path"], prefix[role]), premises,
                                  f"{role} {f['path']} sha256 {f['sha256']}")
    result = receipt.get("result") or {}
    status = receipt["mma_status"]
    outs = [keys[f["path"]] for f in by_role.get("output", [])]
    crossouts = [keys[f["path"]] for f in by_role.get("gegenprobe_output", [])]
    verdict_premises = [keys[f["path"]] for f in by_role.get("vorab", [])] + outs
    tag = test.lower()
    if outs and crossouts:
        names = ", ".join(c["name"] for c in result.get("comparisons", [])) or "none"
        agree = add("derive", f"{tag}_cross_check", outs + crossouts,
                    f"{test} cross-check: {result.get('cross_check')}, compared values: {names}, "
                    f"MMA htest.check receipt {receipt['receipt_hash'][:32]} status {status}")
        verdict_premises.append(agree)
    verdict_premises += [keys[f["path"]] for f in by_role.get("nachtrag", [])]
    judged = result.get("verdict") or {}
    blind = result.get("blindness") or {}
    for f in by_role.get("ergebnis", []):
        statement = (f"{test} result note {f['path']} sha256 {f['sha256']}, verdict {judged.get('class')}, "
                     f"blind {blind.get('blind', 'not declared')}, not_blind {', '.join(blind.get('not_blind', [])) or 'none'}, "
                     f"MMA receipt {receipt['receipt_hash'][:32]} status {status}")
        kind = "derive" if verdict_premises else "claim"
        add(kind, key_of(f["path"], "verdict"), verdict_premises, statement)
    record = qamhash.md5("".join(h + "," for h in hashes))
    head = [f"% {test}: hashed test record, generated by python -m qam.tools.htest_record make",
            "% bookkeeping only: files, cross-check agreement, verdict and blindness as declared; no physics checked",
            f"% record {record}"]
    return "\n".join(head + lines) + "\n", record


def run_mma(request, db_path):
    from qam.tools import readout_db

    context = json.loads(CONTEXT.read_text(encoding="utf-8"))
    db = readout_db.connect(db_path)
    try:
        return readout_db.execute_mml(db, context, request)
    finally:
        db.close()


def make(args):
    folder = Path(args.folder)
    if not folder.is_dir():
        print(f"not a folder: {folder}", file=sys.stderr)
        return 2
    if not re.fullmatch(r"H[0-9]+", args.test):
        print("--test must be an H number such as H618", file=sys.stderr)
        return 2
    files = collect(folder, args.vorab)
    compare = []
    if args.compare:
        compare = json.loads(Path(args.compare).read_text(encoding="utf-8"))
        for spec in compare:
            for side in ("main", "cross"):
                if "/" not in spec[side]["path"]:
                    spec[side]["path"] = rel(folder / spec[side]["path"])
    arguments = {"recipe": "htest.check", "test": args.test, "files": files, "compare": compare,
                 "require_blindness": not args.no_blindness, "git": git_order(files)}
    if args.no_cross_check:
        arguments["no_cross_check"] = args.no_cross_check
    request = {"id": f"htest_{args.test.lower()}", "instruction": "READOUT", "guards": [], "arguments": arguments}
    receipt = run_mma(request, args.db)
    out = folder / "qam"
    out.mkdir(exist_ok=True)
    (out / f"{args.test}_mml.json").write_text(json.dumps(request, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (out / f"{args.test}_quittung.json").write_text(json.dumps(receipt, indent=1, ensure_ascii=False) + "\n",
                                                    encoding="utf-8")
    record, record_hash = qam_record(args.test, files, receipt, args.frame)
    (out / f"{args.test}.qam").write_text(record, encoding="utf-8")
    print(f"{args.test}: {len(files)} files, MMA {receipt['mma_status']}, receipt {receipt['receipt_hash'][:16]}, "
          f"record {record_hash[:8]} -> {rel(out)}/")
    for item in receipt.get("obligations", []) + receipt.get("errors", []):
        print("  " + item)
    return 0 if receipt["mma_status"] != "reject" else 1


def comparable(receipt):
    result = dict(receipt.get("result") or {})
    return receipt.get("mma_status"), result


def verify(args):
    from qam import recipes

    if args.folders:
        requests = sorted(p for f in args.folders for p in (Path(f) / "qam").glob("H*_mml.json"))
    else:
        requests = sorted((ROOT / "notes" / "research").rglob("qam/H*_mml.json"))
    if not requests:
        print("no stored test requests found")
        return 0
    _, function = recipes.registry()["htest.check"]
    failed = 0
    for path in requests:
        test = path.name[:-len("_mml.json")]
        problems = []
        record = path.with_name(f"{test}.qam")
        if record.is_file():
            problems += qamhash.verify(str(record))[3]
        else:
            problems.append(f"missing {record.name}")
        request = json.loads(path.read_text(encoding="utf-8"))
        stored = json.loads(path.with_name(f"{test}_quittung.json").read_text(encoding="utf-8"))
        try:
            now = function(request["arguments"])
        except ValueError as error:
            problems.append(f"recipe rejects the stored request now: {error}")
        else:
            status = "guard" if now["obligations"] else "continue"
            if status != stored["mma_status"]:
                problems.append(f"MMA status {stored['mma_status']} stored, {status} now: " + "; ".join(now["obligations"]))
            elif now["result"] != stored.get("result"):
                problems.append("recipe result differs from the stored receipt")
        where = rel(path.parent)
        if problems:
            failed += 1
            print(f"{where}: {test} FAIL")
            for item in problems:
                print("  " + item)
        else:
            print(f"{where}: {test} ok ({stored['mma_status']})")
    return 1 if failed else 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    m = commands.add_parser("make")
    m.add_argument("folder")
    m.add_argument("--test", required=True)
    m.add_argument("--compare")
    m.add_argument("--vorab", action="append", default=[], type=Path)
    m.add_argument("--frame", default="*")
    m.add_argument("--no-cross-check")
    m.add_argument("--no-blindness", action="store_true", help="for result notes written before 21 Dec 2026")
    m.add_argument("--db", type=Path, default=ROOT / "build" / "qam.sqlite3")
    v = commands.add_parser("verify")
    v.add_argument("folders", nargs="*")
    args = parser.parse_args(argv)
    return make(args) if args.command == "make" else verify(args)


if __name__ == "__main__":
    sys.exit(main())
