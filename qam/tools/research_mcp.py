"""Read-only checks behind the MCP tools for prediction registers, secure boot and typed frame maps.

Every function returns a JSON-serialisable dict and changes nothing in the repository.  The MCP servers run these
functions through ``python -m qam.tools.research_mcp <command> '<json arguments>'`` under a time limit, so a model can
read and check the registers, the boot and the frame maps without a shell.  Three groups:

* **Prediction registers** (``qam.recipes.prediction_register``): list the frozen registers with their recomputed
  hashes, list and read entries, compare two register versions entry by entry (content, dependency row, the register's
  own ``change`` label, ``withdrawn`` and ``changes``), and dry-run the recipe ``register.compare-measurement`` for one
  measurement.  A stored MMA receipt for a comparison comes from the full MCP server (``store=True``) or ``run_qam_mml``.
* **Secure boot** (``qam.boot.secure_boot``): list the sealed kernels, read kernel entries, and boot any sealed kernel,
  reporting rejections, the premises each statement rests on and whether the stored boot report is in sync.
* **Frame maps** (``qam.tools.register_frame_premises``): list the four frame profiles R/M/T/P and the three typed maps
  with their exact matrices; recompute the map algebra in a temporary statement store (the same checker
  ``frame-map-algebra-v1`` and the same receipt hash as the project store); apply a chain of maps to an exact value
  ``a + b i`` and refuse a map applied outside its declared domain.

Passing any of these checks is bookkeeping, not a derivation.  OP1-OP5, C5 and C6/T2 stay open.
"""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
SCOPE = ("Read-only bookkeeping check: a passed check is not a derivation, a rejection names a missing premise or a changed "
         "file. OP1-OP5, C5 and C6/T2 stay open.")
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._+-]{0,80}")
VERSION = re.compile(r"v\d+\.\d+\.\d+")
KERNEL = re.compile(r"kernel-v\d+")
EXACT = re.compile(r"-?[0-9]{1,30}(?:/[1-9][0-9]{0,29})?")
MAX_LIMIT = 100


class ToolError(ValueError):
    """Invalid arguments for a research tool."""


def _text(value, name, pattern=ID):
    if not isinstance(value, str) or pattern.fullmatch(value) is None:
        raise ToolError(f"{name} has an invalid form")
    return value


def _limit(value):
    if type(value) is not int or not 1 <= value <= MAX_LIMIT:
        raise ToolError(f"limit must be an integer between 1 and {MAX_LIMIT}")
    return value


def _query(value):
    if value is None:
        return None
    if not isinstance(value, str) or not value.strip() or len(value) > 200:
        raise ToolError("query must be a nonempty text of at most 200 characters")
    return value.strip().lower()


# ---------------------------------------------------------------------------------------------- prediction registers

def _register(version):
    from qam.recipes import prediction_register as pr

    _text(version, "version", VERSION)
    if version not in pr.REGISTERS:
        raise ToolError(f"unknown register version {version}; known: {', '.join(pr.REGISTERS)}")
    return pr, pr.load_register(version)


def list_registers():
    """All frozen registers with recomputed hashes, the verify result and the correction list."""
    from qam.recipes import prediction_register as pr

    problems = pr.verify()
    registers = []
    for version in pr.REGISTERS:
        register = pr.load_register(version)
        digest = pr.register_hash(register)
        registers.append({
            "version": version, "doi": register["doi"], "concept_doi": register.get("concept_doi"),
            "round": register["round"], "published": register["published"],
            "package_source_commit": register.get("package_source_commit"),
            "predecessor": register.get("predecessor"), "entries": len(register["entries"]),
            "withdrawn": [item["id"] for item in register.get("withdrawn", [])],
            "file": f"qam/recipes/data/{pr.REGISTERS[version]}", "qam_record": f"qam/recipes/data/{pr.QAM_RECORDS[version]}",
            "frozen_hash": pr.FROZEN.get(version), "recomputed_hash": digest, "frozen_ok": pr.FROZEN.get(version) == digest})
    corrections = [{key: item.get(key) for key in ("id", "date", "frozen_version", "entered_in", "reason", "values_change",
                                                    "entries", "new_entries", "status")}
                   for item in pr.load_corrections()]
    return {"verified": not problems, "problems": problems, "registers": registers, "corrections": corrections,
            "rule": "A published register is never changed; a correction takes effect only in the next version (r75.1(c)).",
            "scope": SCOPE}


def list_register_entries(version, query=None, limit=MAX_LIMIT):
    """Entries of one register (id, quantity, prediction text, fixing date, change label), optionally filtered."""
    pr, register = _register(version)
    query, limit = _query(query), _limit(limit)
    hashes = pr.entry_hashes(register)
    rows = []
    for entry in register["entries"]:
        line = {"id": entry["id"], "quantity": entry["quantity"], "quantity_key": entry["quantity_key"],
                "prediction": entry["prediction"].get("text"), "fixed": entry["fixed"], "depends_on": entry["depends_on"],
                "change": entry.get("change"), "entry_hash": hashes[entry["id"]]}
        if query is None or query in json.dumps(line, ensure_ascii=False).lower():
            rows.append(line)
    return {"version": version, "doi": register["doi"], "register_hash": pr.register_hash(register),
            "frozen_ok": pr.FROZEN.get(version) == pr.register_hash(register), "count": len(rows),
            "entries": rows[:limit], "truncated": len(rows) > limit}


def read_register_entry(version, entry):
    """One entry with its dependency row (derived / set / measured / post hoc), hashes and corrections."""
    pr, register = _register(version)
    _text(entry, "entry")
    found = next((item for item in register["entries"] if item["id"] == entry), None)
    if found is None:
        withdrawn = [item for item in register.get("withdrawn", []) if item["id"] == entry]
        if withdrawn:
            return {"version": version, "entry": entry, "withdrawn": withdrawn[0],
                    "note": "Withdrawn in this version; the frozen predecessor entry stays the test for earlier data."}
        raise ToolError(f"unknown entry {entry} in register {version}")
    corrections = pr.load_corrections()
    return {"version": version, "doi": register["doi"], "round": register["round"],
            "register_hash": pr.register_hash(register), "frozen_ok": pr.FROZEN.get(version) == pr.register_hash(register),
            "entry": found, "dependency": register["dependencies"][found["depends_on"]],
            "entry_hash": pr.entry_hashes(register)[entry], "qam_claim_hash": pr.qam_record(register)[1][entry],
            "corrections_for_next_version": [item["id"] for item in corrections
                                             if entry in item["entries"] and item["frozen_version"] == version],
            "introduced_by": [item["id"] for item in corrections
                              if entry in item.get("new_entries", []) and item.get("entered_in") == version],
            "scope": SCOPE}


def compare_registers(previous, current):
    """Compare two register versions entry by entry and check the labels the newer register gives itself."""
    pr, old = _register(previous)
    _, new = _register(current)
    old_entries = {e["id"]: e for e in old["entries"]}
    new_entries = {e["id"]: e for e in new["entries"]}
    withdrawn = {item["id"]: item for item in new.get("withdrawn", [])}
    rows, findings = [], []

    def content(entry):
        return {key: value for key, value in entry.items() if key != "change"}

    for ident, entry in new_entries.items():
        label = entry.get("change")
        if ident not in old_entries:
            found = "new"
            same_entry = same_row = None
        else:
            same_entry = content(entry) == content(old_entries[ident])
            same_row = (new["dependencies"][entry["depends_on"]]
                        == old["dependencies"][old_entries[ident]["depends_on"]])
            found = "unchanged" if same_entry else "changed"
        rows.append({"id": ident, "found": found, "label": label, "entry_content_equal": same_entry,
                     "dependency_row_equal": same_row})
        if label is not None and label != found:
            findings.append(f"{ident}: labelled {label!r} in {current}, but the entry content is {found!r}")
    for ident in old_entries:
        if ident not in new_entries:
            if ident in withdrawn:
                rows.append({"id": ident, "found": "withdrawn", "reason": withdrawn[ident]["reason"],
                             "replaced_by": withdrawn[ident].get("replaced_by")})
            else:
                findings.append(f"{ident}: present in {previous}, missing in {current} and not listed as withdrawn")
                rows.append({"id": ident, "found": "missing"})
    for ident in withdrawn:
        if ident not in old_entries:
            findings.append(f"{ident}: listed as withdrawn in {current} but not an entry of {previous}")
    named = (new.get("predecessor") or {}).get("version")
    if named is not None and named != previous:
        findings.append(f"{current} names {named} as predecessor, not {previous}")
    counts = {}
    for row in rows:
        counts[row["found"]] = counts.get(row["found"], 0) + 1
    return {"previous": {"version": previous, "register_hash": pr.register_hash(old),
                         "frozen_ok": pr.FROZEN.get(previous) == pr.register_hash(old)},
            "current": {"version": current, "register_hash": pr.register_hash(new),
                        "frozen_ok": pr.FROZEN.get(current) == pr.register_hash(new)},
            "counts": counts, "entries": rows, "dependency_rows_changed": sorted(
                name for name in set(old["dependencies"]) & set(new["dependencies"])
                if old["dependencies"][name] != new["dependencies"][name]),
            "changes_table": new.get("changes", []), "consistent": not findings, "findings": findings,
            "note": "'found' compares the entry content without its change label; the dependency row (input classes) "
                    "is compared separately, since a row can move (e.g. a setting becoming a consequence) while no value moves.",
            "scope": SCOPE}


def measurement_request(version, entry, measurement):
    """The MML READOUT request for ``register.compare-measurement`` with the frozen entry hash filled in."""
    pr, register = _register(version)
    _text(entry, "entry")
    hashes = pr.entry_hashes(register)
    if entry not in hashes:
        raise ToolError(f"unknown entry {entry} in register {version}")
    if not isinstance(measurement, dict):
        raise ToolError("measurement must be a JSON object")
    return {"id": f"mcp_{version}_{entry}".replace(".", "_"), "instruction": "READOUT", "guards": [],
            "arguments": {"recipe": "register.compare-measurement", "version": version, "entry": entry,
                          "entry_hash": hashes[entry], "measurement": measurement}}


def compare_measurement(version, entry, measurement):
    """Dry run of the recipe (no receipt stored): verdict, obligations and set premises, plus the request to store it."""
    from qam.recipes import prediction_register as pr

    request = measurement_request(version, entry, measurement)
    try:
        out = pr.compare_measurement(request["arguments"])
    except ValueError as error:
        return {"mma_status_expected": "reject", "error": str(error), "request": request, "receipt": None}
    return {"mma_status_expected": "guard" if out["obligations"] else "continue", "result": out["result"],
            "obligations": out["obligations"], "set_premises": out["set_premises"], "request": request,
            "receipt": None,
            "note": "Dry run without a receipt. A stored MMA receipt comes from compare_register_measurement with "
                    "store=true on the full server, or from run_qam_mml with this request saved under qam/recipes/examples/."}


# ------------------------------------------------------------------------------------------------------- secure boot

def _kernel(kernel):
    from qam.boot import secure_boot as sb

    _text(kernel, "kernel", KERNEL)
    if kernel not in sb.KERNEL_FILES:
        raise ToolError(f"unknown kernel {kernel}; sealed: {', '.join(sorted(sb.KERNEL_FILES))}")
    return sb, sb.load_kernel(sb.KERNEL_FILES[kernel])


def list_kernels():
    """The sealed kernels with recomputed hashes, sizes, covered parts and booted register versions."""
    from qam.boot import secure_boot as sb

    kernels = []
    for version in sorted(sb.KERNEL_FILES, key=lambda name: int(name.split("-v")[1])):
        kernel = sb.load_kernel(sb.KERNEL_FILES[version])
        digest = sb.kernel_hash(kernel)
        kernels.append({"kernel": version, "current": version == sb.CURRENT, "date": kernel.get("date"),
                        "file": f"qam/boot/{sb.KERNEL_FILES[version].name}", "seal": sb.SEALS[version],
                        "recomputed_hash": digest, "seal_ok": digest == sb.SEALS[version],
                        "set_entries": len(kernel["set"]), "measured_inputs": len(kernel["measured"]),
                        "covers": kernel.get("covers", ["registers", "recipes", "store"]),
                        "registers": kernel.get("registers", list(sb.DEFAULT_REGISTERS)),
                        "post_hoc": [e["id"] for e in kernel["set"] if e.get("post_hoc")],
                        "overtaken": {e["id"]: e["only_for"] for e in kernel["set"] if e.get("only_for")}})
    return {"current": sb.CURRENT, "kernels": kernels,
            "rule": "Kernels are append-only: a change makes a new kernel file with a new seal.", "scope": SCOPE}


def read_kernel_entries(kernel="kernel-v5", query=None, limit=MAX_LIMIT):
    """Kernel entries (set premises and measured inputs), optionally filtered by id, statement or source."""
    sb, data = _kernel(kernel)
    query, limit = _query(query), _limit(limit)
    entries = [entry for entry in data["set"]
               if query is None or query in json.dumps(entry, ensure_ascii=False).lower()]
    measured = {key: text for key, text in data["measured"].items()
                if query is None or query in (key + " " + text).lower()}
    return {"kernel": kernel, "seal_ok": sb.kernel_hash(data) == sb.SEALS[kernel], "count": len(entries),
            "set": entries[:limit], "truncated": len(entries) > limit, "measured": measured}


def run_boot(kernel="kernel-v5", statement=None, limit=20):
    """Boot one sealed kernel: rejections, check counts, the premises of matching statements and report sync."""
    sb, data = _kernel(kernel)
    query, limit = _query(statement), _limit(limit)
    result = sb.boot(data)
    report = sb.REPORT_FILES[kernel]
    in_sync = report.exists() and report.read_text(encoding="utf-8") == sb.report_markdown(result, data)
    statements = [item for item in result["statements"] if query is None or query in item["statement"].lower()]
    by_kind = {}
    for item in result["statements"]:
        by_kind[item["kind"]] = by_kind.get(item["kind"], 0) + 1
    return {"kernel": kernel, "kernel_hash": result["kernel_hash"], "passed": result["passed"],
            "rejections": result["rejections"], "statements_checked": len(result["statements"]),
            "statements_by_kind": by_kind, "checked": sorted(result["checked"]),
            "statements": statements[:limit], "statements_matching": len(statements),
            "truncated": len(statements) > limit, "unused_kernel_entries": result["unused_kernel_entries"],
            "report": f"qam/boot/{report.name}", "report_in_sync": in_sync,
            "note": "A rejection means a statement rests on a premise this kernel does not list, or a sealed file changed; "
                    "an older kernel may reject newer statements by design (e.g. kernel v4 and the setting SÂ of r81).",
            "scope": SCOPE}


# -------------------------------------------------------------------------------------------------------- frame maps

# Declared domains of the typed maps, read from the stored map bodies (register_frame_premises.MAPS): the quarter turn
# is the Convention-F map from M to T (declared 'requires' edge to the profile of M); the exchange J swaps M and T; time
# reversal "is not the map from M to T" and keeps the frame.  R and P have no typed map in the store.
DOMAINS = {
    "frame-map-tachyon-quarter-turn": {"M": "T"},
    "frame-map-time-reversal": {"M": "M", "T": "T"},
    "frame-map-exchange-J": {"M": "T", "T": "M"},
}
DOMAIN_SOURCE = ("Domains read from the stored map bodies and the declared edge of the quarter turn to the profile of M; "
                 "the boost R -> M (rapidity artanh beta_sym) and the light point P are described in the profiles but are "
                 "no typed maps, and the inverse quarter turn T -> M (z -> -iz) is not registered.")


def _frames_module():
    from qam.tools import register_frame_premises as fp
    return fp


def list_frames():
    """Frame profiles R/M/T/P and the three typed maps with rule line, exact matrix, properties and domain."""
    fp = _frames_module()
    maps = []
    for object_id, (title, body) in fp.MAPS.items():
        matrix = fp.parse_rule(body)
        maps.append({"id": object_id, "title": title, "rule": re.search(r"Rule: [^.]*", body).group(0),
                     "matrix_on_re_im": [[str(x) for x in row] for row in matrix], "properties": fp.properties(matrix),
                     "domain": DOMAINS[object_id], "body": body})
    return {"convention": "F (M, T, P); naming r69: R rest frame, M matter frame, T dual frame, P light point",
            "frames": {key: {"title": title, "body": body} for key, (title, body) in fp.FRAMES.items()},
            "frame_assumptions": fp.FRAME_ASSUMPTIONS, "maps": maps, "map_assumptions": fp.MAP_ASSUMPTIONS,
            "domain_source": DOMAIN_SOURCE,
            "warning": "Do not confuse the quarter turn z -> iz (M -> T, not an involution) with time reversal z -> conj(z) "
                       "or with the exchange J z = i conj(z) (r51, r81). Compare quantities of different frames only after a "
                       "declared map.", "scope": SCOPE}


def check_frame_maps():
    """Register the profiles and maps in a temporary store and run the checker frame-map-algebra-v1 (stored receipt)."""
    fp = _frames_module()
    from qam.store.orm import store_session
    from qam.store.registry import register

    with TemporaryDirectory() as folder:
        database = Path(folder) / "frames.sqlite3"
        versions, frames = {}, {}
        for letter, (title, body) in fp.FRAMES.items():
            frames[letter] = register(database, ROOT, {
                "object_id": "frame-profile-" + letter, "kind": "definition", "frame": letter, "status": "declared",
                "source": fp.file_source(ROOT, fp.R69, "Convention r69.1 and r69.4; heights from r70.1"),
                "payload": {"title": title, "body": body, "scope": "Convention F frame profile; naming of r69",
                            "assumptions": fp.FRAME_ASSUMPTIONS}})["version_hash"]
        for object_id, (title, body) in fp.MAPS.items():
            versions[object_id] = register(database, ROOT, {
                "object_id": object_id, "kind": "definition", "frame": fp.MAP_FRAME, "status": "declared",
                "source": fp.file_source(ROOT, fp.R02, "Theoremlet v4.9.0-r02.3 and its introduction"),
                "payload": {"title": title, "body": body, "scope": "Frame map of Convention F on one complex coordinate",
                            "assumptions": fp.MAP_ASSUMPTIONS}})["version_hash"]
        receipt = fp.check_frame_maps(database, versions)
        with store_session(database) as (session, models):
            stored = json.loads(session.get(models.qstore_checks, receipt["receipt_hash"]).receipt_json)
    return {"checker": stored["checker"], "checker_hash": stored["checker_hash"], "receipt_hash": receipt["receipt_hash"],
            "result": receipt["result"], "error": stored["error"], "map_versions": versions, "frame_versions": frames,
            "residuals": stored["residuals"], "assertion_tested": stored["assertion_tested"], "scope": stored["scope"],
            "note": "The temporary store holds only the profiles and maps; the version and receipt hashes equal those of the "
                    "project store built by register_frame_premises (same payloads and sources). One complex coordinate only."}


def _exact(value, name):
    if not isinstance(value, str) or EXACT.fullmatch(value.strip()) is None:
        raise ToolError(f"{name} must be an exact rational such as '3', '-1/2' (as a string)")
    return Fraction(value.strip())


def apply_frame_maps(maps, frame, re_part="1", im_part="0"):
    """Apply typed maps in order to z = re + i im in the given frame; refuse a map used outside its domain."""
    fp = _frames_module()
    if not isinstance(maps, list) or not 1 <= len(maps) <= 8:
        raise ToolError("maps must be a list of one to eight map ids")
    if frame not in fp.FRAMES:
        raise ToolError(f"frame must be one of {', '.join(fp.FRAMES)}")
    z = (_exact(re_part, "re"), _exact(im_part, "im"))
    steps, current = [], frame
    for object_id in maps:
        if object_id not in DOMAINS:
            raise ToolError(f"unknown map {object_id!r}; typed maps: {', '.join(DOMAINS)}")
        if current not in DOMAINS[object_id]:
            return {"ok": False, "refused_at": object_id, "frame": current, "steps": steps,
                    "reason": f"{object_id} is not declared on frame {current} (domain: {', '.join(DOMAINS[object_id])})",
                    "domain_source": DOMAIN_SOURCE}
        m = fp.parse_rule(fp.MAPS[object_id][1])
        z = (m[0][0] * z[0] + m[0][1] * z[1], m[1][0] * z[0] + m[1][1] * z[1])
        target = DOMAINS[object_id][current]
        steps.append({"map": object_id, "from": current, "to": target, "value": {"re": str(z[0]), "im": str(z[1])}})
        current = target
    return {"ok": True, "start": {"frame": frame, "re": re_part, "im": im_part}, "result_frame": current,
            "result": {"re": str(z[0]), "im": str(z[1])}, "steps": steps, "domain_source": DOMAIN_SOURCE,
            "note": "Exact arithmetic on one complex coordinate; the value is a coordinate, not a physical quantity, until a "
                    "readout in the target frame is declared.", "scope": SCOPE}


COMMANDS = {
    "list-registers": list_registers,
    "register-entries": list_register_entries,
    "register-entry": read_register_entry,
    "compare-registers": compare_registers,
    "compare-measurement": compare_measurement,
    "measurement-request": measurement_request,
    "list-kernels": list_kernels,
    "kernel-entries": read_kernel_entries,
    "boot": run_boot,
    "frames": list_frames,
    "check-frame-maps": check_frame_maps,
    "apply-frame-maps": apply_frame_maps,
}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("command", choices=sorted(COMMANDS))
    parser.add_argument("arguments", nargs="?", default="{}", help="keyword arguments as one JSON object")
    args = parser.parse_args(argv)
    try:
        kwargs = json.loads(args.arguments)
        if not isinstance(kwargs, dict):
            raise ToolError("arguments must be a JSON object")
        result = COMMANDS[args.command](**kwargs)
    except (ToolError, TypeError, json.JSONDecodeError) as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False))
        return 2
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
