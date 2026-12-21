"""MML 2 stage 4: run a program against real MMA receipts (MMA instruction RUN_PROGRAM).

The program is compiled as in stage 1 (static requests). Each request is executed by MMA in plan order; then the
program is evaluated a second time with the receipts bound, so that every `check` and `match` that depends on a
receipt is decided by the machine instead of being left as a post-condition or dispatch.

Program status (the MMA store transition of Companion def:mma-store-transition, read for a whole program):
  reject   the program does not compile, or a failed `check ... else reject`;
  guard    a failed `check ... else guard`, a check that stays undecided, or a request that ended in guard or
           reject while the program never reads its `.status` (a guard is never lost);
  continue otherwise.
"""

import hashlib
from pathlib import Path

from . import syntax as S
from .check import Checker, check_source, load_env

HERE = Path(__file__).resolve().parent
RANK = {"reject": 0, "guard": 1, "continue": 2}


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
    receipts, steps = {}, []
    for request in plan["requests"]:
        if request["instruction"] == "RUN_PROGRAM":
            return "reject", dict(result, steps=steps, checks=[], matches=[]), [], ["RUN_PROGRAM does not nest"]
        receipt = execute(request)
        receipts[request["id"]] = receipt
        steps.append({"id": request["id"], "instruction": request["instruction"],
                      "receipt_hash": receipt["receipt_hash"], "mma_status": receipt["mma_status"]})
    program = S.parse(source_text)
    checker = Checker(program, load_env(program), receipts=receipts).run()
    obligations, status = [], "continue"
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
    for step in steps:
        if step["mma_status"] != "continue" and step["id"] not in checker.inspected:
            obligations.append(f"request {step['id']} ended {step['mma_status']} and the program never reads its "
                               "status")
            status = min(status, "guard", key=RANK.get)
    result.update(steps=steps, checks=checker.check_outcomes, matches=checker.match_outcomes,
                  inspected=sorted(checker.inspected))
    return status, result, obligations, errors
