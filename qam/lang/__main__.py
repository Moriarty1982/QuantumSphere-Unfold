"""Command line: ``python -m qam.lang check FILE``, ``compile FILE --out DIR`` and ``qam FILE [--out PATH]``.

``qam`` writes the QAM record for the Lean checker ``qamcheck`` even when the program has errors, so that both
checkers can be compared on the same program.

Exit codes: 0 no error, 1 type errors, 2 syntax or file error.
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
    for name in ("check", "compile"):
        p = sub.add_parser(name)
        p.add_argument("file")
        p.add_argument("--json", action="store_true", help="print the full plan as JSON")
        if name == "compile":
            p.add_argument("--out", required=True, help="directory for plan.json and the MML requests")
    args = parser.parse_args(argv)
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


if __name__ == "__main__":
    sys.exit(main())
