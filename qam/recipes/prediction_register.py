"""Machine-checkable prediction registers (v4.10.0-r75 for v5.6.0, v4.10.0-r80 for v5.7.0, v4.10.0-r85 for v5.8.0, v5-r05 for v5.9.0, v5-r18 for v5.10.0, v5-r28 for v5.11.0, v5-r43 for v5.12.0, v5-r78 for v5.13.0, v5-r113 for v5.14.0).

The register in ``data/register_v5_6_0.json`` copies r75.2-r75.4 of the
Companion, ``data/register_v5_7_0.json`` copies r80.2-r80.5 (successor; r75 stays
frozen and visible), ``data/register_v5_8_0.json`` copies r85.2-r85.4 (every row of
v5.7.0 unchanged, inputs restated after r82-r84), ``data/register_v5_9_0.json`` copies v5-r05.2-v5-r05.4
(every row of v5.8.0 unchanged, inputs restated after v5-r01 to v5-r04), ``data/register_v5_10_0.json`` copies
v5-r18.2-v5-r18.4 (every row and dependency row of v5.9.0 unchanged, inputs restated after v5-r06 to v5-r17), ``data/register_v5_11_0.json`` copies
v5-r28.2-v5-r28.4 (26 rows and every dependency row of v5.10.0 unchanged, one row corrected in wording, inputs restated after v5-r19 to v5-r27), ``data/register_v5_12_0.json`` copies
v5-r43.2-v5-r43.4 (every row and every dependency row of v5.11.0 unchanged, no correction, inputs restated after v5-r29 to v5-r42), ``data/register_v5_13_0.json`` copies
v5-r78.2-v5-r78.4 (every row and every dependency row of v5.12.0 unchanged, no correction, no input restated after v5-r44 to v5-r77), ``data/register_v5_14_0.json`` copies
v5-r113.2-v5-r113.4 (every row and every dependency row of v5.13.0 unchanged, no correction; the setting swap Z4 of v5-r83.3 not applied, author decision of 15 Dec 2026): every prediction is its own entry with version, DOI, fixing date,
deciding data, refutation criterion and the classification of its inputs
(derived / set / measured / post hoc).  Each entry has a SHA-256 hash over its
content, its dependency row and the version identity; the register hash covers
all entry hashes.  The frozen hash is a constant of this module, so any
readjustment of a published register changes the hash and is refused.
Corrections live in ``data/register_corrections.json`` (append-only) and take
effect only in the next version (r75.1(c)); the v5.7.0 register lists the rows it
changes against v5.6.0 with their reason (``changes``, ``withdrawn``, r80.5); the v5.8.0 register lists
descriptive changes of inputs (``values_change: false``) and read-outs recorded but not registered (``not_registered``).

Recipe ``register.compare-measurement`` compares a new measurement with the
frozen entry: it checks the hash, the date (the version fixed before the
measurement counts), blindness against data known at fixing time (shared test
``qam.store.blindness``) and the machine form of the refutation criterion.
Criteria without a numerical form are returned as guards, never decided.

    python -m qam.recipes.prediction_register verify
    python -m qam.recipes.prediction_register qam        # rewrite the QAM record
    python -m qam.recipes.prediction_register show H227-sum-mnu
    python -m qam.recipes.prediction_register show Full-s12 --version v5.7.0
    python -m qam.recipes.prediction_register show Full-s12 --version v5.8.0
    python -m qam.recipes.prediction_register show Full-delta --version v5.9.0
    python -m qam.recipes.prediction_register show Full-delta --version v5.10.0
    python -m qam.recipes.prediction_register show Full-delta --version v5.11.0
    python -m qam.recipes.prediction_register show Full-delta --version v5.12.0
    python -m qam.recipes.prediction_register show Full-delta --version v5.13.0
    python -m qam.recipes.prediction_register show Full-delta --version v5.14.0
"""

import argparse
from datetime import date
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import sys

from qam.recipes import outcome
from qam.store.blindness import blindness_findings

DATA = Path(__file__).resolve().parent / "data"
REGISTERS = {"v5.6.0": "register_v5_6_0.json", "v5.7.0": "register_v5_7_0.json", "v5.8.0": "register_v5_8_0.json",
             "v5.9.0": "register_v5_9_0.json", "v5.10.0": "register_v5_10_0.json", "v5.11.0": "register_v5_11_0.json",
             "v5.12.0": "register_v5_12_0.json", "v5.13.0": "register_v5_13_0.json",
             "v5.14.0": "register_v5_14_0.json", "v5.15.0": "register_v5_15_0.json", "v5.16.0": "register_v5_16_0.json"}
QAM_RECORDS = {"v5.6.0": "register_v5_6_0.qam", "v5.7.0": "register_v5_7_0.qam", "v5.8.0": "register_v5_8_0.qam",
               "v5.9.0": "register_v5_9_0.qam", "v5.10.0": "register_v5_10_0.qam", "v5.11.0": "register_v5_11_0.qam",
               "v5.12.0": "register_v5_12_0.qam", "v5.13.0": "register_v5_13_0.qam",
               "v5.14.0": "register_v5_14_0.qam", "v5.15.0": "register_v5_15_0.qam", "v5.16.0": "register_v5_16_0.qam"}
LATEST = "v5.16.0"
CORRECTIONS = "register_corrections.json"
# Frozen register hashes.  Changing a published register must fail here; a new
# version gets a new file and a new line (r75.1(c)).  v5.7.0 is frozen at its Stand of
# 29 Nov 2026 (r80) with "to be reserved" as DOI; filling in the reserved DOI and the
# package commit before publication changes the hash once and is a release step.  v5.8.0 is frozen at its Stand
# of 30 Nov 2026 (r85) with the reserved DOI and companion records entered on 30 Nov 2026 (package commit to be set).  v5.9.0 is frozen at its Stand
# of 2 Dec 2026 (v5-r05) with the reserved DOI and companion records entered on 2 Dec 2026 (package commit to be set).  v5.10.0 is frozen at its Stand
# of 4 Dec 2026 (v5-r18) with the reserved DOI and companion records entered on 4 Dec 2026 (package commit to be set).  v5.11.0 is frozen at its Stand
# of 5 Dec 2026 (v5-r28); v5.12.0 at its Stand of 7 Dec 2026 (v5-r43) with the reserved DOIs entered on 7 Dec 2026 (package commit to be set); v5.13.0 at its Stand
# of 10 Dec 2026 (v5-r78) with "to be reserved" as DOI (stamping the reserved DOIs changes the hash once); v5.14.0 at its Stand of 15 Dec 2026 (v5-r113) with "to be reserved"
# as DOI (four full-model rows moved by the setting swap Z4, v5-r83.3; stamping changes the hash once).
FROZEN = {"v5.6.0": "7cb062c087c30c65f81c22647d068b1b337445af4bffac3140a34b3685a2669d",
          "v5.7.0": "6ac9a4be6c4755c3a93f926dc188e50e8e05bd35188e0b8939949fc7338f0d2e",
          "v5.8.0": "f5d493568f4612adca5dac0b2ff3ed819bd77fcc0f7616d70aa4754f709e31ca",
          "v5.9.0": "807dc206cf24237f6d9f42b432667fbf1d11fb0bbbcd21d99c4f9e7fb027d8d1",
          "v5.10.0": "79bcd464dfd44a1caa3c7da5282615111b4c1cc3416648d9ec1f3e85ef5f2eb5",
          "v5.11.0": "d4ae836f2775c371d87f809183d6114eb3103a4dc1fe1ac83778bf49473cadf3",
          "v5.12.0": "f62cc4d633aa5ea051d5691bed459b4e3ba99f6b0d25368aa303710681126205",
          "v5.13.0": "dd252fa3a5df708428c6672381c45a03afdaaa3275f27796a4dc237960816fa9",
          "v5.14.0": "7109c5483160f383bae5f92432d61a910f56c0ae7c27b42de315501c9dc0cb38",
          "v5.15.0": "d16d39f01bd7e6af9ed9bf827d2e5fe907f071424091fe9eb74d971980e5f8de",
          "v5.16.0": "b295ea3d9b86e64bbaba2c83b834738528cac469727208ae53224156b96f98e6"}
# Keys hashed only when a register has them (v5.6.0 has none of them, so its hash is unchanged; v5.7.0 has no
# not_registered, so its hash is unchanged too).
OPTIONAL_HASHED = ("predecessor", "withdrawn", "changes", "not_registered")
CHANGE_STATES = ("unchanged", "changed", "new")
REASONS = ("model progress", "error")
# A change that moves no value (values_change: false) may also rest on a decision of the author, e.g. a convention
# (r85.4: axis of Convention F, r83.3); a correction of a value needs one of REASONS (r75.1(c)).
DESCRIPTIVE_REASONS = REASONS + ("author decision",)
FORMAT = "qsc-prediction-register/1"
CLASSES = ("derived", "set", "measured", "post_hoc")
RULE_KINDS = {"z", "band_z", "category", "limit_below", "detection_above", "interval_above",
              "interval_below", "interval_disjoint", "exclusion", "manual", "none"}
MEASUREMENT_FIELDS = {
    "value": {"value", "sigma"},
    "upper_limit": {"limit", "cl"},
    "interval": {"low", "high", "sigma_level"},
    "detection": {"value", "sigma"},
    "category": {"value", "sigma_level"},
    "exclusion": {"bayes_factor", "cl"},
}
COMMON_FIELDS = {"type", "quantity", "source", "label", "version", "date"}
NUMBER = re.compile(r"-?[0-9]{1,12}(?:\.[0-9]{1,12})?(?:/[1-9][0-9]{0,11})?")
TEXT = re.compile(r"[^\x00-\x1f;]{1,200}")
SCOPE = ("Register bookkeeping: a passed comparison is not a derivation, and a refutation refutes only the frozen "
         "entry. OP1-OP5, C5 and C6/T2 stay open.")


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def sha256(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def number(value, name):
    if not isinstance(value, str) or NUMBER.fullmatch(value) is None:
        raise ValueError(f"{name} must be a decimal or fraction string")
    return Fraction(value)


def iso_date(value, name):
    if not isinstance(value, str):
        raise ValueError(f"{name} must be an ISO date")
    try:
        return date.fromisoformat(value)
    except ValueError:
        raise ValueError(f"{name} must be an ISO date") from None


def load_register(version, data=DATA):
    if version not in REGISTERS:
        raise ValueError(f"Unknown register version {version!r}")
    register = json.loads((Path(data) / REGISTERS[version]).read_text(encoding="utf-8"))
    validate(register)
    return register


def load_corrections(data=DATA):
    return json.loads((Path(data) / CORRECTIONS).read_text(encoding="utf-8"))["corrections"]


def validate(register):
    """Check the structure; values stay as published, nothing is normalised."""
    if register.get("format") != FORMAT:
        raise ValueError("Unexpected register format")
    for key in ("version", "doi", "round", "published"):
        if not isinstance(register.get(key), str):
            raise ValueError(f"Register needs {key}")
    iso_date(register["published"], "published")
    rows = register["dependencies"]
    for name, row in rows.items():
        if set(row) != {"frame", "measured_keys", *CLASSES}:
            raise ValueError(f"Dependency row {name} must list frame, measured_keys and {', '.join(CLASSES)}")
        if len(row["measured_keys"]) != len(row["measured"]):
            raise ValueError(f"Dependency row {name}: one QAM input key per measured input")
    seen = set()
    for entry in register["entries"]:
        ident = entry["id"]
        if ident in seen:
            raise ValueError(f"Duplicate entry {ident}")
        seen.add(ident)
        if "change" in entry and entry["change"] not in CHANGE_STATES:
            raise ValueError(f"{ident}: change must be one of {', '.join(CHANGE_STATES)}")
        if entry["depends_on"] not in rows:
            raise ValueError(f"{ident}: unknown dependency row {entry['depends_on']}")
        iso_date(entry["fixed"], f"{ident}.fixed")
        if entry["valid_until"] is not None:
            iso_date(entry["valid_until"], f"{ident}.valid_until")
        if not entry["rules"]:
            raise ValueError(f"{ident}: at least one rule (use kind none when r75 fixes no criterion)")
        for rule in entry["rules"]:
            if rule.get("kind") not in RULE_KINDS:
                raise ValueError(f"{ident}: unknown rule kind {rule.get('kind')!r}")
            for key, value in rule.items():
                if key in {"threshold", "tension", "max_sigma", "low", "high", "sigma_level", "min_sigma",
                           "max_bayes_factor", "min_cl"}:
                    number(value, f"{ident}.{key}")
        prediction = entry["prediction"]
        for key in ("value", "sigma", "low", "high"):
            if key in prediction and prediction["kind"] != "category":
                number(prediction[key], f"{ident}.prediction.{key}")
        if prediction["kind"] == "candidates":
            for name, value in prediction["values"].items():
                number(value, f"{ident}.candidate {name}")
        for item in entry["known_data"]:
            if set(item) != {"source", "label", "version"}:
                raise ValueError(f"{ident}: known data need source, label and version")
    for item in register.get("withdrawn", []):
        if item["id"] in seen:
            raise ValueError(f"Withdrawn entry {item['id']} is still listed")
    for item in register.get("withdrawn", []) + register.get("changes", []):
        allowed = DESCRIPTIVE_REASONS if item.get("values_change") is False else REASONS
        if item["reason"] not in allowed:
            raise ValueError(f"Change reason must be one of {', '.join(allowed)} (r75.1(c))")
    for item in register.get("not_registered", []):
        if not {"what", "value", "status"} <= set(item):
            raise ValueError("A read-out that is not registered needs what, value and status")


def entry_identity(register, entry):
    return {"version": register["version"], "doi": register["doi"], "round": register["round"],
            "entry": entry, "dependency": register["dependencies"][entry["depends_on"]]}


def entry_hashes(register):
    return {entry["id"]: sha256(entry_identity(register, entry)) for entry in register["entries"]}


def register_hash(register):
    return sha256({key: register[key] for key in (
        "format", "version", "doi", "concept_doi", "round", "published", "package_source_commit",
        "companion_records", "rule", "model_state") + tuple(k for k in OPTIONAL_HASHED if k in register)}
        | {"entry_hashes": entry_hashes(register)})


def check_frozen(register):
    digest = register_hash(register)
    if FROZEN.get(register["version"]) != digest:
        raise ValueError(f"Register {register['version']} differs from its frozen hash "
                         f"{FROZEN.get(register['version'])} (now {digest}); corrections belong in a new version")
    return digest


# ---------------------------------------------------------------- QAM record

def qam_key(text):
    key = re.sub(r"[^A-Za-z0-9]+", "_", text).strip("_")
    return key if key[:1].isalpha() else "x" + key


def _md5(text):
    return hashlib.md5(text.encode("utf-8")).hexdigest().upper()


# Hash algorithm of each register's QAM record.  The records of the published registers stay MD5 (they are part of
# the released packages and their hashes are cited); every later register is written with SHA-512 (24 Dec 2026).
LEGACY_MD5_RECORDS = frozenset({"v5.6.0", "v5.7.0", "v5.8.0", "v5.9.0", "v5.10.0", "v5.11.0", "v5.12.0", "v5.13.0",
                                "v5.14.0", "v5.15.0", "v5.16.0"})


def _record_hash(text, version):
    if version in LEGACY_MD5_RECORDS:
        return _md5(text)
    return hashlib.sha512(text.encode("utf-8")).hexdigest().upper()


def _statement(text):
    return re.sub(r"\s+", " ", text.replace(";", ",")).strip()


def qam_record(register):
    """QAM record: each prediction derives from its set premises; measured inputs are QAM inputs."""
    hashes = entry_hashes(register)
    lines = [f"% Prediction register {register['version']} ({register['round']}), DOI {register['doi']}",
             "% generated by python -m qam.recipes.prediction_register qam from "
             f"{REGISTERS[register['version']]}, register hash {register_hash(register)}"]
    if register["version"] not in LEGACY_MD5_RECORDS:
        lines.append("% hash sha512")
    known, order = {}, []

    def emit(key, kind, body, frame, status, inputs, prem, statement):
        sources = [known[p] for p in prem]
        canon = ";".join([kind, key, frame, status, ",".join(inputs), ",".join(sources), statement])
        digest = _record_hash(canon, register["version"])
        known[key] = digest
        order.append(digest)
        tail = f"; statement {statement}" if statement else ""
        lines.append(f"{key} := {body}; frame {frame}; status {status}; inputs {{{','.join(inputs)}}}; "
                     f"hash {digest}; sources {{{','.join(sources)}}}{tail}")

    rows = register["dependencies"]
    used = {entry["depends_on"] for entry in register["entries"]}
    for name in [n for n in rows if n in used]:
        row = rows[name]
        for item in row["measured_keys"]:
            if item not in known:
                emit(item, "input", f"<6,{item}>", row["frame"], "computed", [item], [], "")
        statement = _statement(f"{register['version']} set premises of {name}: " + ", ".join(row["set"] or ["none"]))
        emit(qam_key("set_" + name), "claim", "claim", row["frame"], "conditional", [], [], statement)
    for entry in register["entries"]:
        row = rows[entry["depends_on"]]
        prem = row["measured_keys"] + [qam_key("set_" + entry["depends_on"])]
        prediction = entry["prediction"]
        shown = prediction.get("text") or " ".join(
            f"{k} {v}" for k, v in prediction.items() if k not in ("kind", "values")) or json.dumps(
            prediction.get("values"), ensure_ascii=False)
        statement = _statement(
            f"{entry['id']}: {entry['quantity']} = {shown}{' ' + entry['unit'] if entry['unit'] else ''}, "
            f"fixed {entry['fixed']}, {register['version']} DOI {register['doi']}, entry sha256 {hashes[entry['id']]}")
        body = f"derive({','.join(prem)})"
        emit(qam_key("pred_" + entry["id"]), "derive", body, row["frame"], "conditional",
             sorted(set(row["measured_keys"]), key=row["measured_keys"].index), prem, statement)
    lines.append(f"% record {_record_hash(''.join(h + ',' for h in order), register['version'])}")
    return "\n".join(lines) + "\n", {e["id"]: known[qam_key("pred_" + e["id"])] for e in register["entries"]}


# ------------------------------------------------------------- comparison

def _z_squared(measured, sigma_m, predicted, sigma_p):
    variance = sigma_m * sigma_m + sigma_p * sigma_p
    if variance == 0:
        raise ValueError("Measurement sigma must be positive")
    return (measured - predicted) ** 2 / variance


def _float(z_squared, sign=1):
    return round(sign * float(z_squared) ** 0.5, 3)


def _verdict_z(z2, rule):
    threshold = number(rule["threshold"], "threshold") ** 2
    if (z2 > threshold) if rule["strict"] else (z2 >= threshold):
        return "refuted"
    if "tension" in rule and z2 >= number(rule["tension"], "tension") ** 2:
        return "tension"
    return "compatible"


def apply_rule(entry, rule, measurement, values):
    """Return (verdict, detail) or (None, reason) if the rule does not decide this measurement."""
    kind, mtype, prediction = rule["kind"], measurement["type"], entry["prediction"]
    if kind == "manual":
        return None, f"criterion not machine-checkable ({rule['text']}); decide by the note: {entry['refuted_if']}"
    if kind == "none":
        return None, "r75.3 fixes no refutation criterion for this entry"
    if "required_source" in rule and measurement["source"] != rule["required_source"]:
        return None, f"deciding data must come from {rule['required_source']} ({entry['deciding_data']})"
    if "max_sigma" in rule and mtype == "value" and values["sigma"] > number(rule["max_sigma"], "max_sigma"):
        return None, f"measurement sigma exceeds {rule['max_sigma']} required by the deciding data"
    if "sigma_level" in rule and mtype in ("interval", "category"):
        if values["sigma_level"] < number(rule["sigma_level"], "sigma_level"):
            return None, f"interval must be given at {rule['sigma_level']} sigma or more"
    if kind == "z" and mtype == "value":
        if prediction["kind"] == "candidates":
            detail = {}
            for name, value in prediction["values"].items():
                z2 = _z_squared(values["value"], values["sigma"], Fraction(value), Fraction(0))
                detail[name] = {"z": _float(z2, 1 if values["value"] >= Fraction(value) else -1),
                                "verdict": _verdict_z(z2, rule)}
            refuted = {name for name, item in detail.items() if item["verdict"] == "refuted"}
            verdict = "refuted" if refuted == set(detail) else "compatible" if not refuted else "partly refuted"
            return verdict, {"candidates": detail}
        predicted, sigma_p = Fraction(prediction["value"]), Fraction(prediction["sigma"])
        z2 = _z_squared(values["value"], values["sigma"], predicted, sigma_p)
        return _verdict_z(z2, rule), {"z": _float(z2, 1 if values["value"] >= predicted else -1)}
    if kind == "band_z" and mtype == "value":
        low, high = Fraction(prediction["low"]), Fraction(prediction["high"])
        distance = max(low - values["value"], values["value"] - high, Fraction(0))
        z2 = _z_squared(distance, values["sigma"], Fraction(0), Fraction(0))
        return _verdict_z(z2, rule), {"distance_outside_band": str(distance), "z": _float(z2)}
    if kind == "category" and mtype == "category":
        if values["value"] == rule["refuting_value"] and values["sigma_level"] >= number(rule["min_sigma"], "min_sigma"):
            return "refuted", {"established": values["value"]}
        return "compatible", {"established": values["value"]}
    if kind == "limit_below" and mtype == "upper_limit":
        limit = values["limit"]
        return ("refuted" if limit < number(rule["threshold"], "threshold") else "compatible"), {"upper_limit": str(limit)}
    if kind == "detection_above" and mtype == "detection":
        above = values["value"] > number(rule["threshold"], "threshold")
        return ("refuted" if above else "compatible"), {"signal": str(values["value"])}
    if kind == "interval_above" and mtype == "interval":
        return ("refuted" if values["low"] > number(rule["threshold"], "threshold") else "compatible"), {}
    if kind == "interval_below" and mtype == "interval":
        return ("refuted" if values["high"] < number(rule["threshold"], "threshold") else "compatible"), {}
    if kind == "interval_disjoint" and mtype == "interval":
        low, high = number(rule["low"], "low"), number(rule["high"], "high")
        disjoint = values["high"] < low or values["low"] > high
        return ("refuted" if disjoint else "compatible"), {}
    if kind == "exclusion" and mtype == "exclusion":
        excluded = (("bayes_factor" in values
                     and values["bayes_factor"] <= number(rule["max_bayes_factor"], "max_bayes_factor"))
                    or ("cl" in values and values["cl"] >= number(rule["min_cl"], "min_cl")))
        return ("refuted" if excluded else "compatible"), {}
    return None, f"criterion '{entry['refuted_if']}' does not apply to a measurement of type {mtype}"


def parse_measurement(measurement):
    if not isinstance(measurement, dict) or measurement.get("type") not in MEASUREMENT_FIELDS:
        raise ValueError(f"measurement.type must be one of {', '.join(MEASUREMENT_FIELDS)}")
    expected = COMMON_FIELDS | MEASUREMENT_FIELDS[measurement["type"]]
    if measurement["type"] == "exclusion":
        expected = set(measurement) if COMMON_FIELDS < set(measurement) <= expected else expected
    if set(measurement) != expected:
        raise ValueError(f"measurement of type {measurement['type']} needs exactly {', '.join(sorted(expected))}")
    for key in ("quantity", "source", "label", "version"):
        if not isinstance(measurement[key], str) or TEXT.fullmatch(measurement[key]) is None:
            raise ValueError(f"measurement.{key} must be a short text without semicolons")
    iso_date(measurement["date"], "measurement.date")
    values = {}
    for key in MEASUREMENT_FIELDS[measurement["type"]] & set(measurement):
        if measurement["type"] == "category" and key == "value":
            if measurement[key] not in ("normal", "inverted"):
                raise ValueError("category value must be normal or inverted")
            values[key] = measurement[key]
        else:
            values[key] = number(measurement[key], f"measurement.{key}")
    if "sigma" in values and values["sigma"] <= 0:
        raise ValueError("measurement.sigma must be positive")
    if measurement["type"] == "interval" and values["low"] > values["high"]:
        raise ValueError("measurement interval needs low <= high")
    return values


def _arguments(arguments):
    if not isinstance(arguments, dict) or set(arguments) != {"recipe", "version", "entry", "entry_hash", "measurement"}:
        raise ValueError("register.compare-measurement needs recipe, version, entry, entry_hash and measurement")
    register = load_register(arguments["version"])
    digest = check_frozen(register)
    entries = {entry["id"]: entry for entry in register["entries"]}
    if arguments["entry"] not in entries:
        raise ValueError(f"Unknown register entry {arguments['entry']!r}")
    entry = entries[arguments["entry"]]
    expected = entry_hashes(register)[entry["id"]]
    if arguments["entry_hash"] != expected:
        raise ValueError(f"entry_hash does not match the frozen entry ({expected})")
    return register, digest, entry


def premise_roots(arguments):
    """QAM claim hash of the frozen prediction, so MMA traces its premises."""
    try:
        register, _, entry = _arguments(arguments)
    except (ValueError, OSError, KeyError, TypeError):
        return []
    return [qam_record(register)[1][entry["id"]]]


def compare_measurement(arguments):
    register, digest, entry = _arguments(arguments)
    measurement = arguments["measurement"]
    values = parse_measurement(measurement)
    if measurement["quantity"] != entry["quantity_key"]:
        raise ValueError(f"measurement.quantity must be {entry['quantity_key']} for {entry['id']}")
    obligations = []
    when = date.fromisoformat(measurement["date"])
    fixed = date.fromisoformat(entry["fixed"])
    counts_as_test = when > fixed
    if not counts_as_test:
        obligations.append(f"Measurement dated {when} is not after the fixing date {fixed}; it does not count as a test (r75.1(d))")
    if entry["valid_until"] is not None and when > date.fromisoformat(entry["valid_until"]):
        obligations.append(f"Entry was void after {entry['valid_until']} without deciding data")
    datum = {key: measurement[key] for key in ("source", "label", "version")}
    findings = blindness_findings([{"scheme": entry["id"], "status": "known at fixing time",
                                    "fitted_on": {"data": entry["known_data"]}}], [datum])
    if any(item["same_version"] for item in findings):
        obligations.append("Not blind: this data release was known when the entry was fixed (r75.5(e))")
    decided, reasons = [], []
    for rule in entry["rules"]:
        verdict, detail = apply_rule(entry, rule, measurement, values)
        if verdict is None:
            reasons.append(detail)
        else:
            decided.append({"rule": rule["kind"], "verdict": verdict, **detail})
    if not decided:
        obligations.extend(reasons)
    order = ("refuted", "partly refuted", "tension", "compatible")
    verdict = min((item["verdict"] for item in decided), key=order.index) if decided else "undecided"
    row = register["dependencies"][entry["depends_on"]]
    corrections = load_corrections()
    pending = [{key: item[key] for key in ("id", "reason", "status", "change", "values_change")}
               for item in corrections if entry["id"] in item["entries"]
               and item["frozen_version"] == register["version"]]
    introduced_by = [{key: item[key] for key in ("id", "reason", "source")}
                     for item in corrections if entry["id"] in item.get("new_entries", [])
                     and item.get("entered_in") == register["version"]]
    result = {
        "register": {"version": register["version"], "doi": register["doi"], "round": register["round"],
                     "published": register["published"], "register_hash": digest},
        "entry": {"id": entry["id"], "quantity": entry["quantity"], "unit": entry["unit"],
                  "prediction": entry["prediction"], "fixed": entry["fixed"], "refuted_if": entry["refuted_if"],
                  "deciding_data": entry["deciding_data"], "entry_hash": arguments["entry_hash"],
                  "change": entry.get("change"), "introduced_by": introduced_by,
                  "qam_claim_hash": qam_record(register)[1][entry["id"]]},
        "inputs": {key: row[key] for key in CLASSES},
        "measurement": measurement,
        "counts_as_test": counts_as_test and not any(item["same_version"] for item in findings),
        "blindness": {"verdict": "not_blind" if findings else "blind-with-respect-to-known-data",
                      "findings": findings},
        "decisions": decided,
        "verdict": verdict,
        "corrections_for_next_version": pending,
        "note": "The frozen entry is the test (r75.1(d), r75.5(c)); corrections listed here apply from the next version.",
        "scope": SCOPE,
    }
    return outcome(result, obligations, row["set"])


RECIPES = {"register.compare-measurement": compare_measurement}


# --------------------------------------------------------------------- CLI

def verify(data=DATA):
    problems = []
    for version in REGISTERS:
        register = load_register(version, data)
        try:
            check_frozen(register)
        except ValueError as error:
            problems.append(str(error))
        text, _ = qam_record(register)
        path = Path(data) / QAM_RECORDS[version]
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            problems.append(f"{path.name} is not the QAM record of {REGISTERS[version]}; run the qam command")
    by_version = {v: {e["id"] for e in load_register(v, data)["entries"]} for v in REGISTERS}
    for item in load_corrections(data):
        missing = set(item["entries"]) - by_version.get(item["frozen_version"], set())
        if missing or item["frozen_version"] not in REGISTERS:
            problems.append(f"Correction {item['id']} names unknown entries or versions: {sorted(missing)}")
        if "entered_in" in item:
            unknown = set(item.get("new_entries", [])) - by_version.get(item["entered_in"], set())
            if item["entered_in"] not in REGISTERS or unknown:
                problems.append(f"Correction {item['id']} names unknown new entries or versions: {sorted(unknown)}")
        if item["reason"] not in REASONS:
            problems.append(f"Correction {item['id']}: reason must be one of {', '.join(REASONS)}")
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("verify", help="check frozen hashes, QAM record and corrections")
    commands.add_parser("qam", help="rewrite the QAM records from the registers")
    commands.add_parser("hashes", help="print register and entry hashes")
    show = commands.add_parser("show", help="print one entry with its hash and QAM claim hash")
    show.add_argument("entry")
    show.add_argument("--version", default="v5.6.0", choices=list(REGISTERS))
    args = parser.parse_args(argv)
    if args.command == "verify":
        problems = verify()
        print("\n".join(problems) if problems else "register files, frozen hashes and QAM records agree")
        return int(bool(problems))
    if args.command == "qam":
        for version in REGISTERS:
            text, _ = qam_record(load_register(version))
            (DATA / QAM_RECORDS[version]).write_text(text, encoding="utf-8", newline="\n")
            print(f"wrote {QAM_RECORDS[version]}")
        return 0
    if args.command == "hashes":
        for version in REGISTERS:
            register = load_register(version)
            print(json.dumps({"version": version, "register_hash": register_hash(register),
                              "entries": entry_hashes(register)}, indent=1))
        return 0
    register = load_register(args.version)
    entry = next((e for e in register["entries"] if e["id"] == args.entry), None)
    if entry is None:
        parser.error(f"unknown entry {args.entry}")
    print(json.dumps({"entry": entry, "dependency": register["dependencies"][entry["depends_on"]],
                      "entry_hash": entry_hashes(register)[entry["id"]],
                      "qam_claim_hash": qam_record(register)[1][entry["id"]]}, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
