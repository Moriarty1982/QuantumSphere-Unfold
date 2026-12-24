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
  SHA-512 hash chain (header ``% hash sha512``; records before 24 Dec 2026 stay MD5 and can be migrated with
  ``qamhash.py migrate``), one claim per file with its SHA-256, each output derived from its scripts, the agreement of the cross-check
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


def settle(roles):
    """{path: role} with the main computation named: without a script, a Wolfram or Lean file whose name does not
    mark it as cross-check (``kNNNb``, ``gegenprobe``) is the script (tests computed in Wolfram, checked in Python)."""
    if "script" not in roles.values():
        for path, role in roles.items():
            if role == "gegenprobe" and not CROSS.search(Path(path).name):
                roles[path] = "script"
    return roles


def collect(folder, extra_vorab):
    roles = settle({path: role_of(path) for path in sorted(Path(folder).iterdir()) if path.is_file() and role_of(path)})
    files = [{"path": rel(path), "role": role, "sha256": sha256(path)} for path, role in roles.items()]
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


def first_commits(top="notes/research"):
    """{path: [short hash, ISO date]} of the commit that added each file below ``top`` (one pass over the history)."""
    try:
        out = subprocess.run(["git", "-c", "core.quotepath=off", "log", "--diff-filter=A", "--name-only",
                              "--format=@%h %cI", "--", top], cwd=ROOT, capture_output=True, text=True,
                             encoding="utf-8", check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return {}
    found, commit = {}, None
    for raw in out.split("\n"):
        if raw.startswith("@"):
            commit = raw[1:].split(" ", 1)
        elif raw.strip() and commit:
            found[raw.strip()] = commit          # log runs from new to old: the oldest addition stays
    return found


def shallow():
    try:
        out = subprocess.run(["git", "rev-parse", "--is-shallow-repository"], cwd=ROOT, capture_output=True,
                             text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return True
    return out.strip() != "false"


def git_order(files, known=None):
    """Declared order of first commits; True when every Vorab note came before every script and output."""
    firsts = {f["path"]: (known.get(f["path"]) if known is not None else first_commit(f["path"])) for f in files}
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
    digest = qamhash.sha512(canon)
    known[key] = digest
    body = "claim" if kind == "claim" else f"derive({','.join(premises)})"
    return (f"{key} := {body}; frame {frame}; status {status}; inputs {{}}; hash {digest}; "
            f"sources {{{','.join(sources)}}}; statement {statement}"), digest


def qam_record(test, files, receipt, frame):
    """Claims: files (claims; outputs derived from their scripts), agreement, verdict. Status conditional throughout."""
    known, lines, hashes = {}, [], []
    keys = {}

    def add(kind, key, premises, statement):
        base, count = key, 1
        while key in known:                      # the same file name in two folders
            count += 1
            key = f"{base}_{count}"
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
    record = qamhash.sha512("".join(h + "," for h in hashes))
    head = [f"% {test}: hashed test record, generated by python -m qam.tools.htest_record make",
            "% bookkeeping only: files, cross-check agreement, verdict and blindness as declared; no physics checked",
            *qamhash.hash_header("sha512"),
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
    record_hash = write(out, args.test, request, receipt, files, args.frame)
    print(f"{args.test}: {len(files)} files, MMA {receipt['mma_status']}, receipt {receipt['receipt_hash'][:16]}, "
          f"record {record_hash[:8]} -> {rel(out)}/")
    for item in receipt.get("obligations", []) + receipt.get("errors", []):
        print("  " + item)
    return 0 if receipt["mma_status"] != "reject" else 1


NOTE = re.compile(r"^Ergebnis_(H[0-9]+)(?![0-9])")
MORE = re.compile(r"^Ergebnis_H[0-9]+((?:_H[0-9]+)+)(?![0-9])")
PATHS = re.compile(r"`([A-Za-z0-9_.\-/]+/[A-Za-z0-9_.\-/]*)`")
VORAB = re.compile(r"^Vorab(?:_Notiz)?_?(H[0-9]+)(?![0-9])")
MENTION = re.compile(r"[A-Za-z0-9_.\-]+\.(?:py|wl|wls|nb|txt|json|csv|lean|sv|dat|log|out|npy|npz)\b")
KNUMBER = re.compile(r"^(k[0-9]+)(?![0-9])", re.IGNORECASE)


def plan(research):
    """{(folder, test): files} for every result note ``Ergebnis_HNNN*`` below ``research``.

    A folder that holds the notes of one test only gives all its files.  In a folder shared by several tests
    (``predictions``, ``llm``, round folders) a test gets its own notes, the files whose name carries its number
    (``..._hNNN...``), the files its result note names, and every file of the folder that shares a k-number with
    one of those, and the files of a folder of its own named after the test (``h125_...``) that holds no result
    note.  A Vorab note is also looked up by its name elsewhere below ``research``; a file the note names is looked
    up in the folder and below it, a ``kNNN`` file also elsewhere when its name is unique, a path from the
    repository root (a Lean file) as written.  One note for two tests (``Ergebnis_H584_H585``) counts for both.
    """
    by_name, vorab_of, notes = {}, {}, {}
    for path in sorted(research.rglob("*")):
        if not path.is_file() or "qam" in path.relative_to(research).parts[:-1]:
            continue
        by_name.setdefault(path.name, []).append(path)
        hit = VORAB.match(path.name)
        if hit:
            vorab_of.setdefault(hit.group(1), []).append(path)
        hit = NOTE.match(path.name)
        if hit:
            notes.setdefault((path.parent, hit.group(1)), []).append(path)
    folders = [x for x in research.rglob("*") if x.is_dir() and x.name != "qam"]
    for (folder, test), own in list(notes.items()):      # one note for two tests: Ergebnis_H584_H585.md
        for note in own:
            hit = MORE.match(note.name)
            for other in (hit.group(1).strip("_").split("_") if hit else []):
                if other in vorab_of and not any(t == other for _, t in notes):
                    notes.setdefault((folder, other), []).append(note)
    plans = {}
    for (folder, test), own in sorted(notes.items(), key=lambda item: (int(item[0][1][1:]), str(item[0][0]))):
        inside = [x for x in sorted(folder.iterdir()) if x.is_file()]
        tests_here = {m.group(1) for x in inside for m in (NOTE.match(x.name), VORAB.match(x.name)) if m}
        chosen = {x: "ergebnis" for x in own}
        for x in vorab_of.get(test, []):
            if x.parent == folder or not any(v.parent == folder for v in vorab_of[test]):
                chosen[x] = "vorab"
        named = set()
        tag = re.compile(rf"(?<![a-z0-9]){test.lower()}(?![0-9])")
        for note in own:
            body = note.read_text(encoding="utf-8", errors="replace")
            for name in MENTION.findall(body):
                local = [x for x in by_name.get(name, []) if folder in x.parents]
                unique = KNUMBER.match(name) and len(by_name.get(name, [])) == 1
                found = local if len(local) == 1 else (by_name[name] if unique else [])
                named.update(found)
            for shown in PATHS.findall(body):            # a path from the repository root, e.g. a Lean file
                if ".." not in shown and (ROOT / shown).is_file() and research not in (ROOT / shown).resolve().parents:
                    named.add((ROOT / shown).resolve())
        for other in folders:                            # a folder of its own named after the test, e.g. h125_...
            if tests_here != {test} and other != folder and tag.search(other.name.lower()) and not any(NOTE.match(x.name) for x in other.iterdir()):
                named.update(x for x in other.iterdir() if x.is_file())
        if tests_here == {test}:
            pool = set(inside)
        else:
            pool = {x for x in inside if tag.search(x.name.lower()) and not NOTE.match(x.name) and not VORAB.match(x.name)}
            pool |= {x for x in named if x.parent == folder}
            numbers = {m.group(1).lower() for x in pool | named for m in [KNUMBER.match(x.name)] if m}
            pool |= {x for x in inside if (m := KNUMBER.match(x.name)) and m.group(1).lower() in numbers}
        for x in sorted(pool | named):
            if x in chosen or NOTE.match(x.name) or VORAB.match(x.name):
                continue
            role = role_of(x)
            if role:
                chosen[x] = role
        settle(chosen)
        plans[(folder, test)] = [{"path": rel(x), "role": role, "sha256": sha256(x)} for x, role in sorted(chosen.items())]
    return plans


def backfill(args):
    """Records for the tests written before 21 Dec 2026: hashes and verdict only, open points stay obligations."""
    research = ROOT / "notes" / "research"
    if shallow():
        print("the clone is shallow: first commits would be wrong; run 'git fetch --unshallow --filter=blob:none' first",
              file=sys.stderr)
        return 2
    known = first_commits()
    made = skipped = 0
    statuses = {}
    for (folder, test), files in plan(research).items():
        out = folder / "qam"
        if (out / f"{test}_mml.json").is_file() and not args.force:
            skipped += 1
            continue
        if args.only and test not in args.only:
            continue
        if args.dry_run:
            roles = sorted({f["role"] for f in files})
            print(f"{test}: {rel(folder)}: {len(files)} files ({', '.join(roles)})")
            made += 1
            continue
        arguments = {"recipe": "htest.check", "test": test, "files": files, "compare": [],
                     "require_blindness": True, "git": git_order(files, known)}
        # no reason for a missing cross-check is invented and no blindness is waived: both stay obligations
        request = {"id": f"htest_{test.lower()}", "instruction": "READOUT", "guards": [], "arguments": arguments}
        receipt = run_mma(request, args.db)
        write(out, test, request, receipt, files, args.frame)
        statuses[receipt["mma_status"]] = statuses.get(receipt["mma_status"], 0) + 1
        made += 1
    print(f"backfill: {made} tests {'listed' if args.dry_run else 'recorded'}, {skipped} already recorded; "
          + ", ".join(f"{k} {v}" for k, v in sorted(statuses.items())))
    return 0


def write(out, test, request, receipt, files, frame):
    out.mkdir(exist_ok=True)
    (out / f"{test}_mml.json").write_text(json.dumps(request, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (out / f"{test}_quittung.json").write_text(json.dumps(receipt, indent=1, ensure_ascii=False) + "\n",
                                               encoding="utf-8")
    record, record_hash = qam_record(test, files, receipt, frame)
    target = out / f"{test}.qam"
    if target.is_file():                         # a rewritten record names the record it replaces (git keeps the old file)
        old = qamhash.parse(str(target))[0]
        if old.get("record") and old.get("record") != record_hash:
            lines = record.split("\n")
            lines.insert(lines.index(f"% record {record_hash}"),
                         f"% replaces {old.get('hash', qamhash.LEGACY)} record {old['record']}")
            record = "\n".join(lines)
    target.write_text(record, encoding="utf-8")
    return record_hash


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
    b = commands.add_parser("backfill", help="records for all result notes without one: hashes and verdict only")
    b.add_argument("--dry-run", action="store_true")
    b.add_argument("--force", action="store_true", help="also rewrite records that exist")
    b.add_argument("--only", action="append", default=[], help="H number, may be repeated")
    b.add_argument("--frame", default="*")
    b.add_argument("--db", type=Path, default=ROOT / "build" / "qam.sqlite3")
    args = parser.parse_args(argv)
    return {"make": make, "verify": verify, "backfill": backfill}[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
