"""Secure boot for the QAM project chains: a sealed kernel of set premises and a start check.

1. **Kernel.** The current kernel (``kernel_v6.json``; ``kernel_v1.json`` to ``kernel_v5.json`` stay sealed as history) lists every premise the project chains may rest on: postulates (J, r67.P),
   settings (field value in the level, Dirac principle, N-hat real, ...), identifications, readings, fitted choices,
   placeholders, conventions, cited theorems, and the measured inputs.  Each kernel's SHA-256 is sealed in ``SEALS``;
   any edit of a kernel fails the boot until a new kernel version is sealed.  Overtaken entries carry ``only_for``
   (they hold only for the frozen register that used them); settings found after the data carry ``post_hoc``.
2. **Start check.** ``boot()`` recomputes or verifies, from the kernel outward:
   - the frozen prediction registers (hash) and their QAM records (``qamhash``): every root claim of a record must
     be a set-premise claim whose items all map to kernel entries, and every QAM input must be a kernel measured input;
     a kernel boots the register versions it lists in ``registers`` (kernels v4 and v5: v5.6.0 and v5.7.0; kernel v6:
     v5.6.0 to v5.16.0), older kernels boot v5.6.0 only; registers a kernel does not list are still checked for hash
     and QAM record;
   - every research recipe in ``qam.recipes``: a fixed probe per recipe is run, its status must be ``continue`` and
     each declared set premise must map to at least one kernel entry;
   - the set premises that the statement store registers (frame profiles, PR #436): each postulate object must be a
     kernel entry;
   - from kernel v3 on, every catalogue figure of the graphics module (PR #438): its source files must exist (their
     hashes are recorded) and each assumption must map to a kernel entry; a line that says it "is display only"
     describes the drawing and is no premise;
   Anything that does not lead back to the kernel is rejected and the boot fails.
3. **Report.** For every statement (register entry, recipe, store postulate, figure) the report lists the kernel entries it
   rests on, grouped by class (``boot_report_v6.md``, and the reports of the older kernels, are generated and kept in sync by the tests).

Passing the boot proves bookkeeping only: what rests on the kernel is as good as the kernel, and the kernel is set.

    python -m qam.boot.secure_boot              # run the start check, exit 1 on rejection
    python -m qam.boot.secure_boot --report     # rewrite boot_report_v6.md
    python -m qam.boot.secure_boot --kernel kernel-v1 --report   # the old kernel
"""

import argparse
import copy
import hashlib
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
# Append-only: a new kernel gets a new file and a new seal; older kernels and their seals are never changed.
SEALS = {
    "kernel-v1": "116e48bb286237b7939758722d1e7651f7356c4c27964b20e19cbd2c461bcd65",
    "kernel-v3": "2fb116b64d775e057b39b61c7e1eeed4e12e37b7cb7c928e26e2517dbdc0fe33",
    "kernel-v2": "5de99618cbb8409f15ac4cf138203831ce13fb289b4a060cd3bbcac8af1f0ae0",
    "kernel-v4": "a60458bb5c3930fb7b08411ffd07414b0ab11bee69a7acdf5bdc53c16e800a31",
    "kernel-v5": "cab318da88001fcb71323dcee73ededd03910b4aa07ae72ad172b95017a37b8b",
    "kernel-v6": "6f4465fd02d9289e901da7bc3fd91edae87f96f7799c8317f44c1899e2280f0b",
}
KERNEL_FILES = {"kernel-v1": HERE / "kernel_v1.json", "kernel-v2": HERE / "kernel_v2.json",
                "kernel-v3": HERE / "kernel_v3.json", "kernel-v4": HERE / "kernel_v4.json",
                "kernel-v5": HERE / "kernel_v5.json", "kernel-v6": HERE / "kernel_v6.json"}
REPORT_FILES = {"kernel-v1": HERE / "boot_report_v1.md", "kernel-v2": HERE / "boot_report_v2.md",
                "kernel-v3": HERE / "boot_report_v3.md", "kernel-v4": HERE / "boot_report_v4.md",
                "kernel-v5": HERE / "boot_report_v5.md", "kernel-v6": HERE / "boot_report_v6.md"}
CURRENT = "kernel-v6"
# Register versions a kernel boots when it does not list them (kernels v1-v3 were sealed before v5.7.0).
DEFAULT_REGISTERS = ("v5.6.0",)
DISPLAY_ONLY = "is display only"  # a figure assumption that only describes the drawing is no premise
KERNEL_FILE = KERNEL_FILES[CURRENT]
REPORT_FILE = REPORT_FILES[CURRENT]
KERNEL_HASH = SEALS[CURRENT]
PROBES_FILE = HERE / "probes_v1.json"
STORE_MODULES = ("qam/tools/register_frame_premises.py",)
STORE_ID = re.compile(r"'object_id':\s*'(postulate-[a-z0-9-]+)'")
CLASS_ORDER = ("postulate", "setting", "identification", "reading", "fitted", "placeholder", "convention",
               "cited_theorem")


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def load_kernel(path=KERNEL_FILE):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def kernel_hash(kernel):
    return hashlib.sha256(canonical(kernel)).hexdigest()


def resolve(kernel, premise):
    """Kernel ids a free-text set premise rests on (exact alias or lower-case pattern)."""
    text = premise.strip().lower()
    return sorted({entry["id"] for entry in kernel["set"]
                   if text in (alias.lower() for alias in entry["exact"])
                   or any(pattern in text for pattern in entry["match"])})


class Boot:
    def __init__(self, kernel):
        self.kernel = kernel
        self.rejections = []
        self.statements = []
        self.checked = {}

    def reject(self, where, reason):
        self.rejections.append({"where": where, "reason": reason})

    def rests_on(self, where, kind, premises, measured=(), derived=()):
        ids = set()
        by_id = {entry["id"]: entry for entry in self.kernel["set"]}
        for item in derived:  # a derivation "from the postulate" rests on that postulate
            ids.update(kid for kid in resolve(self.kernel, item) if by_id[kid]["class"] == "postulate")
        for premise in premises:
            found = resolve(self.kernel, premise)
            if not found:
                self.reject(where, f"set premise does not lead back to the kernel: {premise!r}")
            for kid in found:
                scope = by_id[kid].get("only_for")
                if scope and not any(where.startswith(prefix) for prefix in scope):
                    self.reject(where, f"kernel entry {kid} is overtaken and only holds for {', '.join(scope)}")
            ids.update(found)
        for key in measured:
            if key not in self.kernel["measured"]:
                self.reject(where, f"measured input {key!r} is not a kernel input")
        self.statements.append({"statement": where, "kind": kind, "kernel": sorted(ids),
                                "measured": sorted(set(measured))})


def check_seal(boot):
    digest = kernel_hash(boot.kernel)
    boot.checked["kernel_hash"] = digest
    sealed = SEALS.get(boot.kernel.get("version"))
    if sealed is None:
        boot.reject("kernel", f"kernel version {boot.kernel.get('version')!r} has no seal")
    elif digest != sealed:
        boot.reject("kernel", f"kernel hash {digest} differs from the sealed {sealed}")
    for version, path in KERNEL_FILES.items():  # older kernels stay as sealed
        if version != boot.kernel.get("version") and kernel_hash(load_kernel(path)) != SEALS[version]:
            boot.reject("kernel", f"sealed {version} ({path.name}) was changed")
    ids = [entry["id"] for entry in boot.kernel["set"]]
    if len(ids) != len(set(ids)):
        boot.reject("kernel", "duplicate kernel ids")
    for entry in boot.kernel["set"]:
        if entry["class"] not in CLASS_ORDER:
            boot.reject("kernel", f"{entry['id']}: unknown class {entry['class']}")


def check_registers(boot):
    from qam.recipes import prediction_register as pr
    from qam.tools.qamhash import verify

    for problem in pr.verify():
        boot.reject("prediction register", problem)
    for version in boot.kernel.get("registers", DEFAULT_REGISTERS):
        if version not in pr.REGISTERS:
            boot.reject("prediction register", f"kernel names unknown register version {version}")
            continue
        register = pr.load_register(version)
        rows = register["dependencies"]
        record = pr.DATA / pr.QAM_RECORDS[version]
        _, claims, record_hash, errors = verify(str(record))
        for error in errors:
            boot.reject(record.name, error)
        boot.checked[record.name] = {"claims": len(claims), "record_hash": record_hash}
        set_claims = {pr.qam_key("set_" + row): row for row in rows}
        for claim in claims:
            if claim["kind"] == "input" and claim["key"] not in boot.kernel["measured"]:
                boot.reject(record.name, f"QAM input {claim['key']} is not a kernel measured input")
            if claim["kind"] in ("claim", "thesis") and claim["key"] not in set_claims:
                boot.reject(record.name, f"root claim {claim['key']} is not a set-premise claim of the register")
        for entry in register["entries"]:
            row = rows[entry["depends_on"]]
            boot.rests_on(f"register {version} {entry['id']}", "prediction", row["set"], row["measured_keys"],
                          row["derived"])


# Probe results of pure recipe modules (exact algebra, no data files), keyed by module hash and arguments.
# Booting repeatedly in one process (tests, MCP server) then recomputes the sedenion tables only once.
PURE_RECIPE_MODULES = {"hs_tower.py", "z3_copies.py"}
_PROBE_CACHE = {}


def _run_probe(module, function, name, arguments):
    module_path = Path(module.__file__)
    if module_path.name not in PURE_RECIPE_MODULES:
        return function(dict(arguments, recipe=name))
    key = (name, hashlib.sha256(module_path.read_bytes()).hexdigest(), json.dumps(arguments, sort_keys=True))
    if key not in _PROBE_CACHE:
        try:
            _PROBE_CACHE[key] = ("ok", function(dict(arguments, recipe=name)))
        except ValueError as error:
            _PROBE_CACHE[key] = ("error", str(error))
    kind, value = _PROBE_CACHE[key]
    if kind == "error":
        raise ValueError(value)
    return copy.deepcopy(value)


def check_recipes(boot):
    from qam import recipes

    probes = json.loads(PROBES_FILE.read_text(encoding="utf-8"))
    table = recipes.registry()
    missing = sorted(set(table) - set(probes))
    for name in missing:
        boot.reject(f"recipe {name}", "no boot probe for this recipe")
    for name, arguments in probes.items():
        if name not in table:
            boot.reject(f"recipe {name}", "probe names a recipe that is not registered")
            continue
        module, function = table[name]
        if name == "register.compare-measurement":
            from qam.recipes import prediction_register as pr
            register = pr.load_register(arguments["version"])
            arguments = dict(arguments, entry_hash=pr.entry_hashes(register)[arguments["entry"]])
        try:
            out = _run_probe(module, function, name, arguments)
        except ValueError as error:
            boot.reject(f"recipe {name}", f"probe rejected: {error}")
            continue
        if out["obligations"]:
            boot.reject(f"recipe {name}", "probe did not continue: " + "; ".join(out["obligations"]))
        module_hash = hashlib.sha256(Path(module.__file__).read_bytes()).hexdigest()
        boot.checked[f"recipe {name}"] = module_hash
        label = f" (probe {arguments['entry']})" if "entry" in arguments else ""
        boot.rests_on(f"recipe {name}{label}", "recipe", out["set_premises"])


def check_store(boot):
    store_ids = {sid: entry["id"] for entry in boot.kernel["set"] for sid in entry.get("store_ids", [])}
    for path in STORE_MODULES:
        source = ROOT / path
        if not source.exists():
            boot.reject(path, "store module named in the boot list is missing")
            continue
        for object_id in STORE_ID.findall(source.read_text(encoding="utf-8")):
            if object_id not in store_ids:
                boot.reject(path, f"store postulate {object_id} is not a kernel entry")
                continue
            boot.statements.append({"statement": f"store {object_id}", "kind": "store postulate",
                                    "kernel": [store_ids[object_id]], "measured": []})


def check_figures(boot):
    """Every catalogue figure (qam.tools.plot_figures, PR #438): sources present and hashed, each assumption on the kernel."""
    from qam.tools import plot_figures

    for figure_id, spec in plot_figures.FIGURES.items():
        where = f"figure {figure_id}"
        hashes = {}
        for path in dict.fromkeys(spec["sources"] + plot_figures.COMMON):
            source = ROOT / path
            if not source.exists():
                boot.reject(where, f"figure source {path} is missing")
                continue
            hashes[path] = hashlib.sha256(source.read_bytes()).hexdigest()
        boot.checked[where] = hashes
        premises = [text for text in spec["assumptions"] if DISPLAY_ONLY not in text.lower()]
        boot.rests_on(where, "figure", premises)


def boot(kernel=None):
    state = Boot(kernel or load_kernel())
    check_seal(state)
    check_registers(state)
    check_recipes(state)
    check_store(state)
    if "figures" in state.kernel.get("covers", []):
        check_figures(state)
    used = {kid for item in state.statements for kid in item["kernel"]}
    unused = [entry["id"] for entry in state.kernel["set"] if entry["id"] not in used]
    return {"format": "qsc-boot-report/1", "kernel": state.kernel["version"],
            "kernel_hash": state.checked["kernel_hash"], "passed": not state.rejections,
            "rejections": state.rejections, "checked": state.checked, "statements": state.statements,
            "unused_kernel_entries": unused}


def report_markdown(result, kernel):
    by_id = {entry["id"]: entry for entry in kernel["set"]}

    def label(kid):
        return f"{kid} ({by_id[kid]['class']})"

    def flags(entry):
        marks = []
        if entry.get("post_hoc"):
            marks.append("**post hoc**")
        if entry.get("only_for"):
            marks.append("only for " + ", ".join(entry["only_for"]) + " (overtaken)")
        return f"{entry['class']}" + ("; " + "; ".join(marks) if marks else "")

    lines = ["# Boot report (generated)", "",
             f"Kernel `{result['kernel']}`, SHA-256 `{result['kernel_hash']}`. "
             f"Boot {'passed' if result['passed'] else 'FAILED'}: {len(result['statements'])} statements, "
             f"{len(result['rejections'])} rejections.", "",
             "Generated by `python -m qam.boot.secure_boot --report`. Each line names the kernel entries a statement "
             "rests on, by class. Passing the boot is bookkeeping, not a derivation; OP1-OP5 stay open.", "",
             "## Kernel", "", "| id | class | statement | source |", "|---|---|---|---|"]
    for entry in kernel["set"]:
        lines.append(f"| `{entry['id']}` | {flags(entry)} | {entry['statement']} | {entry['source']} |")
    lines += ["", "Measured inputs: " + ", ".join(f"`{key}`" for key in kernel["measured"]) + ".", "",
              "## Statements", "", "| statement | postulates | other set premises | measured |", "|---|---|---|---|"]
    for item in result["statements"]:
        post = [k for k in item["kernel"] if by_id[k]["class"] == "postulate"]
        other = sorted((k for k in item["kernel"] if by_id[k]["class"] != "postulate"),
                       key=lambda k: (CLASS_ORDER.index(by_id[k]["class"]), k))
        lines.append(f"| {item['statement']} | {', '.join(post) or '-'} | "
                     f"{', '.join(label(k) for k in other) or '-'} | "
                     f"{', '.join(item['measured']) or '-'} |")
    lines += ["", "## Kernel entries no checked statement uses", "",
              ", ".join(f"`{k}`" for k in result["unused_kernel_entries"]) or "none", ""]
    if result["rejections"]:
        lines += ["## Rejections", ""] + [f"- {r['where']}: {r['reason']}" for r in result["rejections"]] + [""]
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--kernel", choices=sorted(KERNEL_FILES), default=CURRENT, help="kernel version to boot")
    parser.add_argument("--report", action="store_true", help="rewrite the boot report of that kernel")
    parser.add_argument("--json", action="store_true", help="print the full boot result as JSON")
    args = parser.parse_args(argv)
    kernel = load_kernel(KERNEL_FILES[args.kernel])
    result = boot(kernel)
    if args.report:
        REPORT_FILES[args.kernel].write_text(report_markdown(result, kernel), encoding="utf-8", newline="\n")
    if args.json:
        print(json.dumps(result, indent=1, ensure_ascii=False))
    else:
        print(f"kernel {result['kernel']} {result['kernel_hash'][:16]}: "
              f"{len(result['statements'])} statements, {len(result['rejections'])} rejections")
        for item in result["rejections"]:
            print(f"  REJECT {item['where']}: {item['reason']}")
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
