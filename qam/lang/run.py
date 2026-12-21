"""MML 2 stage 4: run a program against real MMA receipts (MMA instruction RUN_PROGRAM).

The program is compiled as in stage 1 (static requests). It is then evaluated once more in run mode: a request is
executed by MMA when the evaluation reaches it, so its receipt is known to everything after it. A `match` or `if`
whose subject is a receipt therefore chooses its arm on the real receipt, and only the chosen arm executes its
requests; the other arms are still type-checked, their requests are listed as skipped. Every `check` that depends on
a receipt is decided by the machine.

Computed requests (feedback): an effect whose argument is read from an earlier receipt (`r.result...`, `r.status`)
is a computed request. The compiler lists it under `computed` with a fixed id (`<module>_cNNN`, its place in the
program) and its argument as a template; the run builds the arguments from the real receipts and executes it then.
The step names the receipts it read (`computed_from`) and its arguments, so a replay rebuilds the same request. A value
read from a receipt is typed by its actual value at run time; a declared type it does not match rejects the program.

Program status (the MMA store transition of Companion def:mma-store-transition, read for a whole program):
  reject   the program does not compile, or a failed `check ... else reject`;
  guard    a failed `check ... else guard`, a check, `match` or `if` that stays undecided, a computed request whose
           arguments stay unknown (the receipt it reads has no such result), or a request that ended
           in guard or reject while the program never reads its `.status` (a guard is never lost, also inside a
           rolled-back branch);
  continue otherwise.
"""

import hashlib
from pathlib import Path

from . import syntax as S
from .check import Checker, check_source, load_env

HERE = Path(__file__).resolve().parent
RANK = {"reject": 0, "guard": 1, "continue": 2}


class NestedProgram(Exception):
    pass


def language_hash():
    """SHA-512 over the sources of the language, so a replay notices a changed compiler."""
    digest = hashlib.sha512()
    for path in sorted(HERE.glob("*.py")):
        digest.update(path.name.encode("utf-8") + b"\0" + path.read_bytes() + b"\0")
    return digest.hexdigest()


def run_program(source_text, execute):
    """Compile, execute every request with ``execute(request) -> receipt`` and decide the program.

    Returns (status, result, obligations, errors). ``result`` holds no timestamps, only hashes and decisions,
    so a replay against the same context reproduces it bit for bit.
    """
    plan = check_source(source_text)
    errors = [f"{d['level']}[{d['code']}] line {d['line']}: {d['message']}"
              for d in plan["diagnostics"] if d["level"] == "error"]
    result = {"module": plan["module"], "version": plan["version"], "source_sha512": plan["source_sha512"],
              "kernel": plan["kernel"], "language_sha512": language_hash()}
    if errors:
        return "reject", dict(result, steps=[], checks=[], matches=[]), [], errors
    program = S.parse(source_text)

    def step(request):
        if request["instruction"] == "RUN_PROGRAM":
            raise NestedProgram()
        return execute(request)

    try:
        checker = Checker(program, load_env(program), execute=step).run()
    except NestedProgram:
        return "reject", dict(result, steps=[], checks=[], matches=[]), [], ["RUN_PROGRAM does not nest"]
    known = {(d["code"], d["line"]) for d in plan["diagnostics"]}
    for d in checker.diags:
        if d.level == "error" and (d.code, d.line) not in known:
            errors.append(f"error[{d.code}] line {d.line}: at run time: {d.message}")
    receipts = checker.receipts
    steps = []
    for entry in checker.step_log:
        receipt = receipts[entry["id"]]
        item = {"id": entry["id"], "instruction": entry["instruction"],
                "receipt_hash": receipt["receipt_hash"], "mma_status": receipt["mma_status"]}
        if entry["branch"]:
            item["branch"] = entry["branch"]
        if entry.get("rolled_back"):
            item["rolled_back"] = True
        if "computed_from" in entry:
            item["computed_from"] = entry["computed_from"]
            item["arguments"] = entry["arguments"]
        steps.append(item)
    skipped = [{"id": r["id"], "instruction": r["instruction"]}
               for r in plan["requests"] + plan.get("computed", []) if r["id"] not in receipts]
    obligations, status = [], "continue"
    if errors:
        status = "reject"
    for item in checker.uncomputed:
        obligations.append(f"line {item['line']}: computed request {item['id']} not built: "
                           f"{', '.join(item['arguments'])} unknown after reading {', '.join(item['from'])}")
        status = min(status, "guard", key=RANK.get)
    for outcome in checker.check_outcomes:
        if outcome["holds"] is True:
            continue
        what = outcome["message"] or outcome["condition"]
        if outcome["holds"] is None:
            obligations.append(f"line {outcome['line']}: check undecided after the run: {what}")
            status = min(status, "guard", key=RANK.get)
        elif outcome["on_failure"] == "reject":
            errors.append(f"line {outcome['line']}: check failed (reject): {what}")
            status = "reject"
        else:
            obligations.append(f"line {outcome['line']}: check failed (guard): {what}")
            status = min(status, "guard", key=RANK.get)
    for outcome in checker.match_outcomes + checker.if_outcomes:
        if outcome["arm"] is None:
            what = outcome.get("subject") or outcome.get("condition")
            obligations.append(f"line {outcome['line']}: no arm chosen after the run: {what}")
            status = min(status, "guard", key=RANK.get)
    for step in steps:
        if step["mma_status"] != "continue" and step["id"] not in checker.inspected:
            obligations.append(f"request {step['id']} ended {step['mma_status']} and the program never reads its "
                               "status")
            status = min(status, "guard", key=RANK.get)
    result.update(steps=steps, skipped=skipped, uncomputed=checker.uncomputed, checks=checker.check_outcomes, matches=checker.match_outcomes,
                  ifs=checker.if_outcomes, inspected=sorted(checker.inspected))
    return status, result, obligations, errors
