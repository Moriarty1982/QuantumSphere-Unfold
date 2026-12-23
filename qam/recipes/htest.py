"""MMA recipe ``htest.check``: hashed record of one hypothesis test HNNN and its Wolfram cross-check.

A test HNNN consists of a Vorab note (written and committed before the computation), the main computation
(Python script and its output), usually an independent cross-check in Wolfram Language (``kNNNb_gegenprobe.wl``
and its output), optional addenda (``kNNNc_*``) and the result note with the verdict.  This recipe turns that folder
into an MMA receipt:

* every declared file is read from the repository and its SHA-256 recomputed (CRLF read as LF); a mismatch, a missing file or a path
  outside the repository is an obligation (status ``guard``);
* the result note is read: blindness header (``test``/``blind``/``not_blind``, mandatory for result notes from
  21 Dec 2026 on, ``hypothese-testen.md`` section 4) and the verdict line (``Urteil: ...``);
* each declared comparison reads one number from the main output and one from the cross-check output (a regular
  expression with one group each; CRLF read as LF, as for the hashes) and checks that they agree within the declared
  tolerance; a disagreement is an obligation, and so is a cross-check without any declared comparison (open point, e.g.
  in the records of the tests before 21 Dec 2026 made with ``htest_record backfill``).

The receipt proves bookkeeping only: the files are the ones named, the declared numbers of the two tools agree and
the note carries its blindness header and verdict.  It does not check the physics, the Vorab criterion or whether the
verdict follows from it, and it closes no open problem (OP1-OP5, C5, C6/T2).  The order "Vorab before computation"
is only echoed from the request (``git``), not verified here.

Request arguments (all paths relative to the repository root, ``/`` as separator)::

    {"recipe": "htest.check", "test": "H618",
     "files": [{"path": "...", "role": "vorab|ergebnis|script|output|gegenprobe|gegenprobe_output|nachtrag",
                "sha256": "<hex>"}, ...],
     "compare": [{"name": "D_3", "main": {"path": "...", "pattern": "..."},
                  "cross": {"path": "...", "pattern": "..."}, "rel": "1e-12", "abs": "0"}, ...],
     "require_blindness": true,          # default true; false for notes written before 21 Dec 2026
     "no_cross_check": "reason",         # only when the test has no cross-check on purpose
     "git": {...}}                       # optional, echoed as declared (first commits of the files)
"""

from decimal import Decimal, InvalidOperation
import hashlib
from pathlib import Path, PurePosixPath
import re

from qam.recipes import outcome

ROOT = Path(__file__).resolve().parents[2]
ROLES = ("vorab", "ergebnis", "script", "output", "gegenprobe", "gegenprobe_output", "nachtrag")
REQUIRED = ("vorab", "ergebnis", "script", "output")
VERDICTS = (("trägt teilweise", "trägt teilweise"), ("traegt teilweise", "trägt teilweise"),
            ("teilweise bestätigt", "teilweise bestätigt"),
            ("nur umbenannt", "nur umbenannt"), ("umbenennung", "nur umbenannt"),
            ("nicht widerlegt", "nicht widerlegt"), ("widerlegt", "widerlegt"),
            ("trägt nicht", "trägt nicht"), ("traegt nicht", "trägt nicht"),
            ("trägt", "trägt"), ("traegt", "trägt"),
            ("nicht bestätigt", "nicht bestätigt"), ("bestätigt", "bestätigt"), ("erkundung", "Erkundung"))
NUMBER = re.compile(r"^[+-]?(\d+([.,]\d*)?|[.,]\d+)([eE][+-]?\d+)?$")
VERDICT_WINDOW = 60
MAX_FILES = 128
MAX_COMPARE = 64


def file_sha256(raw):
    """SHA-256 of file bytes with CRLF read as LF, so a Windows checkout gives the same hash as the repository."""
    return hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()


def front_matter(text):
    """``key: value`` / ``key: [a, b]`` lines between two ``---`` lines at the top (None without front matter)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    meta = {}
    for raw in lines[1:]:
        if raw.strip() == "---":
            return meta
        if ":" not in raw:
            continue
        key, value = raw.split(":", 1)
        value = value.strip()
        if value.startswith("[") and value.endswith("]"):
            value = [v.strip().strip('"').strip("'") for v in value[1:-1].split(",") if v.strip()]
        else:
            value = value.strip('"').strip("'")
        meta[key.strip()] = value
    return None


def verdict(text):
    """Line that names the verdict, its text and its class.

    The class is read only where the note states it as the verdict: directly after ``Urteil ...:`` on a line (within
    the first characters), in a heading ``## Ergebnis: ...`` (notes before H160), or at the start of one of the three
    lines below a heading with ``Urteil`` (the line must begin with the class).  Table rows are skipped.  The first such place with a known class wins.
    Without one, the first line with ``Urteil`` is returned with class None; None when the note has no such line.
    The class is taken from the wording, the line itself is kept in the receipt.
    """
    lines = text.splitlines()

    def shown(line):
        return re.sub(r"[*_`]", "", line).strip()

    def classed(fragment, start=False):
        lowered = fragment.lstrip(" :#").lower()[:VERDICT_WINDOW]
        for needle, name in VERDICTS:
            if lowered.startswith(needle) if start else needle in lowered:
                return name
        return None

    first = None
    for index, raw in enumerate(lines):
        line = shown(raw)
        if line.startswith("|"):
            continue
        heading = raw.lstrip().startswith("#")
        lowered = line.lower()
        if "urteil" in lowered:
            rest = line[lowered.index("urteil") + len("urteil"):]
            colon = rest.find(":")
            name = classed(rest[colon + 1:]) if 0 <= colon <= 60 else None
            if name:
                return {"line": line, "class": name}
            first = first or {"line": line, "class": None}
            if heading and index:
                for other in [x for x in lines[index + 1:index + 12] if x.strip()][:3]:
                    if other.lstrip().startswith(("#", "|")):
                        break
                    name = classed(shown(other), start=True)
                    if name:
                        return {"line": shown(other), "class": name}
        elif heading and index and re.match(r"#+\s*ergebnis\s*:", lowered):
            name = classed(line.split(":", 1)[1])
            if name:
                return {"line": line, "class": name}
    return first


def resolve(path):
    """Repository file for a declared relative path; ValueError for an absolute path or one leaving the repository."""
    if not isinstance(path, str) or not path or "\\" in path:
        raise ValueError(f"path must be a non-empty repository-relative string with '/': {path!r}")
    pure = PurePosixPath(path)
    if pure.is_absolute() or ".." in pure.parts:
        raise ValueError(f"path must stay inside the repository: {path}")
    return ROOT.joinpath(*pure.parts)


def number(text, where):
    value = text.strip().replace("\u2212", "-")
    if not NUMBER.match(value):
        raise ValueError(f"{where}: matched text {text!r} is not a number")
    if "," in value and "." not in value:
        value = value.replace(",", ".")
    try:
        return Decimal(value)
    except InvalidOperation as error:
        raise ValueError(f"{where}: {text!r} is not a number") from error


def read_value(side, label, texts, obligations):
    if not isinstance(side, dict) or set(side) != {"path", "pattern"}:
        raise ValueError(f"{label} needs exactly 'path' and 'pattern'")
    if side["path"] not in texts:
        raise ValueError(f"{label}: {side['path']} is not a declared file")
    try:
        rx = re.compile(side["pattern"], re.MULTILINE)
    except (re.error, TypeError) as error:
        raise ValueError(f"{label}: bad pattern: {error}") from error
    if rx.groups != 1:
        raise ValueError(f"{label}: pattern needs exactly one group")
    text = texts[side["path"]]
    if text is None:
        return None
    # CRLF read as LF, as for the hashes: a pattern that ends with ``$`` also matches in a Windows checkout.
    match = rx.search(text.replace("\r\n", "\n"))
    if match is None:
        obligations.append(f"{label}: pattern not found in {side['path']}")
        return None
    return match.group(1), number(match.group(1), label)


def evaluate(arguments):
    test = arguments.get("test")
    if not isinstance(test, str) or not re.fullmatch(r"H[0-9]+", test):
        raise ValueError("test must be an H number such as 'H618'")
    files = arguments.get("files")
    if not isinstance(files, list) or not files or len(files) > MAX_FILES:
        raise ValueError(f"files must be a list of 1 to {MAX_FILES} entries")
    obligations, rows, texts, seen = [], [], {}, set()
    for entry in files:
        if not isinstance(entry, dict) or set(entry) != {"path", "role", "sha256"}:
            raise ValueError("each file needs exactly 'path', 'role' and 'sha256'")
        if entry["role"] not in ROLES:
            raise ValueError(f"unknown role {entry['role']!r} (allowed: {', '.join(ROLES)})")
        if not isinstance(entry["sha256"], str) or not re.fullmatch(r"[0-9a-f]{64}", entry["sha256"]):
            raise ValueError(f"sha256 of {entry['path']} must be 64 lower-case hex digits")
        if entry["path"] in seen:
            raise ValueError(f"file declared twice: {entry['path']}")
        seen.add(entry["path"])
        source = resolve(entry["path"])
        if not source.is_file():
            obligations.append(f"missing file: {entry['path']}")
            rows.append(dict(entry, found=None))
            texts[entry["path"]] = None
            continue
        raw = source.read_bytes()
        found = file_sha256(raw)
        if found != entry["sha256"]:
            obligations.append(f"sha256 of {entry['path']} changed: declared {entry['sha256'][:12]}, found {found[:12]}")
        rows.append(dict(entry, found=found))
        texts[entry["path"]] = raw.decode("utf-8", errors="replace")
    roles = {row["role"] for row in rows}
    for role in REQUIRED:
        if role not in roles:
            obligations.append(f"no file with role {role}")
    reason = arguments.get("no_cross_check")
    if reason is not None and (not isinstance(reason, str) or not reason.strip()):
        raise ValueError("no_cross_check must be a non-empty reason")
    if "gegenprobe" in roles and "gegenprobe_output" not in roles:
        obligations.append("cross-check script without its output")
    if "gegenprobe" not in roles and not reason:
        obligations.append("no cross-check (role gegenprobe) and no reason given in no_cross_check")
    if "gegenprobe" in roles and reason:
        raise ValueError("no_cross_check given although a cross-check is declared")

    require = arguments.get("require_blindness", True)
    if not isinstance(require, bool):
        raise ValueError("require_blindness must be true or false")
    notes = [row for row in rows if row["role"] == "ergebnis" and texts.get(row["path"]) is not None]
    blindness, judged = None, None
    for row in notes:
        meta = front_matter(texts[row["path"]])
        if meta is not None and "blind" in meta:
            blind = str(meta.get("blind")).lower()
            if blind not in ("yes", "partial", "no"):
                obligations.append(f"{row['path']}: blind must be yes, partial or no, found {meta.get('blind')!r}")
            if meta.get("test") not in (None, test):
                obligations.append(f"{row['path']}: front matter names test {meta.get('test')}, not {test}")
            reasons = meta.get("not_blind") or []
            if isinstance(reasons, str):
                reasons = [reasons] if reasons and reasons != "[]" else []
            if blind in ("partial", "no") and not reasons:
                obligations.append(f"{row['path']}: blind: {blind} without not_blind reasons")
            blindness = {"note": row["path"], "blind": blind, "not_blind": reasons}
        judged = judged or verdict(texts[row["path"]])
    if blindness is None and require:
        obligations.append("result note has no blindness header (test/blind/not_blind), hypothese-testen.md section 4")
    if judged is None:
        obligations.append("result note names no verdict (line with 'Urteil')")
    elif judged["class"] is None:
        obligations.append(f"verdict line has no known verdict class: {judged['line']}")

    compare = arguments.get("compare", [])
    if not isinstance(compare, list) or len(compare) > MAX_COMPARE:
        raise ValueError(f"compare must be a list of at most {MAX_COMPARE} entries")
    checks = []
    for spec in compare:
        if not isinstance(spec, dict) or not {"name", "main", "cross"} <= set(spec) <= {"name", "main", "cross", "rel", "abs"}:
            raise ValueError("each comparison needs 'name', 'main', 'cross' and optionally 'rel', 'abs'")
        name = spec["name"]
        rel = number(str(spec.get("rel", "1e-12")), f"{name} rel")
        tol = number(str(spec.get("abs", "0")), f"{name} abs")
        if rel < 0 or tol < 0:
            raise ValueError(f"{name}: tolerances must not be negative")
        main = read_value(spec["main"], f"{name} main", texts, obligations)
        cross = read_value(spec["cross"], f"{name} cross", texts, obligations)
        row = {"name": name, "rel": str(rel), "abs": str(tol), "main": main and main[0], "cross": cross and cross[0]}
        if main and cross:
            diff = abs(main[1] - cross[1])
            bound = max(tol, rel * max(abs(main[1]), abs(cross[1])))
            row.update(difference="0" if diff == 0 else f"{diff:.3E}", agree=diff <= bound)
            if diff > bound:
                obligations.append(f"{name}: main {main[0]} and cross-check {cross[0]} differ by {diff:.3E} > {bound:.3E}")
        checks.append(row)
    if "gegenprobe" in roles and not compare:
        cross_state = "hashed only, no values compared"
        obligations.append("cross-check hashed only: no values of main computation and cross-check compared (compare is empty)")
    elif compare:
        cross_state = "values compared"
    else:
        cross_state = f"none: {reason}"

    git = arguments.get("git")
    if git is not None and not isinstance(git, dict):
        raise ValueError("git must be an object")
    result = {
        "recipe": "htest.check", "test": test, "files": rows, "verdict": judged, "blindness": blindness,
        "cross_check": cross_state, "comparisons": checks,
        "git_declared": git,
        "honest_limit": ("bookkeeping only: files hashed, declared numbers of main computation and cross-check agree, "
                         "note carries blindness header and verdict; physics, Vorab criterion and the order "
                         "'Vorab before computation' are not checked here; no open problem is closed"),
    }
    return outcome(result, obligations)


RECIPES = {"htest.check": evaluate}
