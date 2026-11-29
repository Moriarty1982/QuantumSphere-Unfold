#!/usr/bin/env python3
"""Check that the full MCP server accepts and runs the example requests of the research recipes.

Run from the repository root (needs the MCP Python SDK, e.g. ``pip install mcp==2.3.0``):

    python mcp/check_recipe_requests.py

Every request under qam/recipes/examples must be accepted by the input-path allowlist and end with the MMA
status ``continue`` after the index has been rebuilt (without the index the register comparison ends in
``guard``, because its premise is missing); a JSON file outside the allowed directories must still be refused. Receipts are written to
the default local database build/qam.sqlite3, as for any other run_qam_mml call.
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import qsc_mcp_server as server  # noqa: E402

CONTEXT = "scripts/qsc_audit/examples/framework_context.json"


def main() -> int:
    failures = []
    index = server.rebuild_qam_index()  # the register comparison links its entry's QAM claim as a premise
    print("index:", index.get("returncode"))
    requests = sorted((ROOT / "qam/recipes/examples").glob("*_mml.json"))
    if not requests:
        failures.append("no recipe example requests found")
    for path in requests:
        relative = path.relative_to(ROOT).as_posix()
        result = server.run_qam_mml(CONTEXT, relative, summary=True)
        status = result.get("data", {}).get("mma_status") if isinstance(result.get("data"), dict) else None
        print(f"{relative}: {status}")
        if status != "continue":
            failures.append(f"{relative}: expected continue, got {result}")
    try:
        server._qam_json_path("qam/recipes/data/register_v5_7_0.json")
    except server.AuditError:
        print("qam/recipes/data/register_v5_7_0.json: refused (outside the allowlist)")
    else:
        failures.append("a JSON file outside the allowlist was accepted")
    for failure in failures:
        print("FAIL:", failure)
    print(f"{len(requests)} recipe requests checked, {len(failures)} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
