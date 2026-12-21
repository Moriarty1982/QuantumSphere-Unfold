"""Command line: ``python -m qam.lang check FILE``, ``compile FILE --out DIR``, ``qam FILE [--out PATH]`` and
``codegen FILE [--check]`` (stage 3: Python recipe and Wolfram counter-check from `recipe` declarations) and
``run FILE [--db DB] [--context CTX] [--request OUT]`` (stage 4: MMA instruction RUN_PROGRAM; replay with
``python -m qam.tools.readout_db --db DB receipt HASH --replay``).

``qam`` writes the QAM record for the Lean checker ``qamcheck`` even when the program has errors, so that both
checkers can be compared on the same program.

Exit codes: 0 no error, 1 type errors, 2 syntax or file error. ``run``: 0 continue, 1 guard, 2 file error, 3 reject.
"""

import argparse
import json
import sys
from pathlib import Path

from .check import check_file
from .syntax import MMLSyntaxError


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m qam.lang", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    q = sub.add_parser("qam")
    q.add_argument("file")
    q.add_argument("--out", help="path of the .qam file (default: print)")
    g = sub.add_parser("codegen", help="generate the Python recipe module and the Wolfram counter-check (stage 3)")
    g.add_argument("file")
    g.add_argument("--py", help="path of the Python module (default: qam/recipes/mml2_<module>.py)")
    g.add_argument("--wl", help="path of the Wolfram file (default: qam/lang/examples/codegen/<module>_gegenprobe.wl)")
    g.add_argument("--cases", help="JSON list of recipe arguments for the counter-check "
                                   "(default: <file without .mml2>_cases.json if present)")
    g.add_argument("--check", action="store_true", help="only check that the generated files are in sync")
    r = sub.add_parser("run", help="run the program through MMA (RUN_PROGRAM) and decide its checks (stage 4)")
    r.add_argument("file")
    r.add_argument("--db", default=str(Path("build") / "mml2" / "qam.sqlite3"), help="MMA receipt store")
    r.add_argument("--context", default=str(Path("scripts") / "qsc_audit" / "examples" / "framework_context.json"),
                   help="MMA framework context")
    r.add_argument("--request", help="also write the RUN_PROGRAM request JSON here")
    r.add_argument("--json", action="store_true", help="print the full program receipt")
    for name in ("check", "compile"):
        p = sub.add_parser(name)
        p.add_argument("file")
        p.add_argument("--json", action="store_true", help="print the full plan as JSON")
        if name == "compile":
            p.add_argument("--out", required=True, help="directory for plan.json and the MML requests")
    args = parser.parse_args(argv)
    if args.command == "codegen":
        return codegen(args)
    if args.command == "run":
        return run(args)
    try:
        plan = check_file(args.file)
    except (MMLSyntaxError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    if args.command == "qam":
        if args.out:
            Path(args.out).parent.mkdir(parents=True, exist_ok=True)
            Path(args.out).write_text(plan["qam"], encoding="utf-8")
        else:
            sys.stdout.write(plan["qam"])
        return 0 if plan["ok"] else 1
    if args.json:
        print(json.dumps(plan, indent=1, ensure_ascii=False))
    else:
        for d in plan["diagnostics"]:
            print(f"{d['level']}[{d['code']}] line {d['line']}: {d['message']}")
        s = plan["summary"]
        print(f"{plan['module']} {plan['version']}  kernel {plan['kernel']}  status {s['status']}  "
              f"seed {', '.join(s['seed']) or '-'}  not blind {s['not_blind']}  "
              f"requests {s['requests']}  postconditions {s['postconditions']}  {'OK' if plan['ok'] else 'ERRORS'}")
    if args.command == "compile" and plan["ok"]:
        out = Path(args.out)
        out.mkdir(parents=True, exist_ok=True)
        for request in plan["requests"]:
            (out / f"{request['id']}.json").write_text(json.dumps(request, indent=2) + "\n", encoding="utf-8")
        (out / f"{plan['module']}.qam").write_text(plan["qam"], encoding="utf-8")
        (out / "plan.json").write_text(json.dumps(plan, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0 if plan["ok"] else 1


def run_request(path):
    path = Path(path)
    return {"id": f"mml2_run_{path.stem}", "instruction": "RUN_PROGRAM", "guards": [],
            "arguments": {"source": path.read_text(encoding="utf-8"), "file": path.name}}


def run(args):
    from qam.tools import readout_db
    from scripts.qsc_audit import tensor_grammar_check as tensor
    try:
        request = run_request(args.file)
        context = tensor.load_json(Path(args.context))
    except (OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    if args.request:
        Path(args.request).parent.mkdir(parents=True, exist_ok=True)
        Path(args.request).write_text(json.dumps(request, indent=2) + "\n", encoding="utf-8")
    Path(args.db).parent.mkdir(parents=True, exist_ok=True)
    db = readout_db.connect(Path(args.db))
    try:
        receipt = readout_db.execute_mml(db, context, request)
    finally:
        db.close()
    if args.json:
        print(json.dumps(receipt, indent=1, ensure_ascii=False))
    else:
        result = receipt.get("result", {})
        for step in result.get("steps", []):
            print(f"{step['id']} {step['instruction']} {step['mma_status']} {step['receipt_hash'][:16]}")
        for c in result.get("checks", []):
            print(f"check line {c['line']}: {c['holds']} ({c['on_failure']}) {c['message'] or c['condition']}")
        for m in result.get("matches", []):
            print(f"match line {m['line']}: {m['subject']} = {m['value']} -> arm {m['arm']}")
        for i in result.get("ifs", []):
            print(f"if line {i['line']}: {i['condition']} = {i['value']} -> {i['arm']}")
        for k in result.get("skipped", []):
            print(f"skipped {k['id']} {k['instruction']} (arm not chosen)")
        for o in receipt["obligations"]:
            print(f"obligation: {o}")
        for e in receipt["errors"]:
            print(f"error: {e}")
        print(f"RUN_PROGRAM {receipt['mma_status']} receipt {receipt['receipt_hash']}")
    return {"continue": 0, "guard": 1}.get(receipt["mma_status"], 3)


def codegen(args):
    from . import codegen as G
    from .check import ROOT, Checker, load_env
    from . import syntax as S
    path = Path(args.file).resolve()
    try:
        text = path.read_text(encoding="utf-8")
        program = S.parse(text)
    except (MMLSyntaxError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    checker = Checker(program, load_env(program)).run()
    errors = [d for d in checker.diags if d.level == "error"]
    for d in errors:
        print(f"{d.level}[{d.code}] line {d.line}: {d.message}", file=sys.stderr)
    if errors:
        return 1
    if not checker.recipes:
        print("error: the program declares no recipe", file=sys.stderr)
        return 1
    rel = path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else path.name
    py = Path(args.py) if args.py else ROOT / "qam" / "recipes" / f"mml2_{program.module}.py"
    wl = Path(args.wl) if args.wl else ROOT / "qam" / "lang" / "examples" / "codegen" / f"{program.module}_gegenprobe.wl"
    cases_path = Path(args.cases) if args.cases else path.with_name(path.stem + "_cases.json")
    cases = json.loads(cases_path.read_text(encoding="utf-8")) if cases_path.exists() else []
    try:
        files = {py: G.python_module(checker, rel, text), wl: G.wolfram_file(checker, rel, text, cases)}
    except G.CodegenError as error:
        print(f"error[G1] {error}", file=sys.stderr)
        return 1
    stale = [p for p, content in files.items() if not p.exists() or p.read_text(encoding="utf-8") != content]
    if args.check:
        for p in stale:
            print(f"out of sync: {p}", file=sys.stderr)
        return 1 if stale else 0
    for p, content in files.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8", newline="\n")
        print(f"wrote {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
