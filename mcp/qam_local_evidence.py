"""Retrieve bounded evidence from a single frozen Companion register."""

import re
import unicodedata

from qam.recipes import prediction_register as pr


MAX_RESULTS = 3
STOP_WORDS = frozenset((
    "and", "are", "aus", "das", "dem", "den", "der", "die", "does", "ein", "eine", "for", "fur", "hat",
    "ist", "mit", "qsc", "sagt", "sind", "the", "und", "von", "was", "welche", "welcher", "what", "wie",
    "which", "with", "wird", "zum", "zur", "register", "modell", "model", "prediction", "vorhersage",
))
GREEK = str.maketrans({"θ": "theta", "δ": "delta", "ω": "omega", "φ": "phi", "ν": "nu", "β": "beta"})
REGISTER_ID = re.compile(r"(?:h\d+|k\d+|full)(?:-[a-z0-9]+)+")


class EvidenceIntegrityError(ValueError):
    """The selected release's frozen evidence could not be verified."""


def _words(text: str) -> set[str]:
    normalized = unicodedata.normalize("NFKD", text.casefold()).translate(GREEK)
    normalized = "".join(char for char in normalized if not unicodedata.combining(char))
    normalized = re.sub(r"\b(theta|omega|delta|beta)[_ ]+(\d+|cp|m)\b", r"\1\2", normalized)
    normalized = re.sub(r"\bneutrinomassen?\b", "neutrino masses", normalized)
    return {word for word in re.findall(r"[a-z][a-z0-9]+", normalized) if word not in STOP_WORDS}


def _rank(query: set[str], title: str, details: str) -> int:
    return 3 * len(query & _words(title)) + len(query & _words(details))


def _prediction(entry: dict, dependency: dict, entry_hash: str, claim_hash: str) -> dict:
    criterion_guards = {
        "manual": "Refutation criterion requires manual review.",
        "none": "No refutation criterion fixed for this entry.",
    }
    return {
        "source": "prediction_register",
        "id": entry["id"],
        "status": "conditional",
        "entry_hash": entry_hash,
        "qam_claim_hash": claim_hash,
        "quantity": entry["quantity"],
        "prediction": entry["prediction"],
        "unit": entry["unit"],
        "fixed": entry["fixed"],
        "dependency": {key: dependency[key] for key in ("frame", *pr.CLASSES)},
        "refuted_if": entry["refuted_if"],
        "guards": [criterion_guards[rule["kind"]] for rule in entry["rules"] if rule["kind"] in criterion_guards],
    }


def get_evidence(question: str, companion_version: str) -> list[dict]:
    """Return verified, version-pinned register rows, with exact entry IDs preferred."""
    if companion_version not in pr.REGISTERS:
        raise ValueError(f"No frozen prediction register for {companion_version!r}.")
    try:
        register = pr.load_register(companion_version)
        if register["version"] != companion_version:
            raise ValueError("Version in register differs from requested version.")
        register_hash = pr.check_frozen(register)
        record, claim_hashes = pr.qam_record(register)
        if (pr.DATA / pr.QAM_RECORDS[companion_version]).read_text(encoding="utf-8") != record:
            raise ValueError("Stored QAM record differs from the frozen register.")
    except (ValueError, KeyError, OSError) as error:
        raise EvidenceIntegrityError(f"Evidence check failed for {companion_version}: {error}") from error

    entry_hashes = pr.entry_hashes(register)
    query = _words(question)
    ranked = []
    for entry in register["entries"]:
        evidence = _prediction(entry, register["dependencies"][entry["depends_on"]],
                               entry_hashes[entry["id"]], claim_hashes[entry["id"]])
        score = _rank(query, f"{entry['id']} {entry['quantity']} {entry['quantity_key']}",
                      f"{entry['prediction'].get('text', '')} {' '.join(entry['sources'])}")
        ranked.append((score, evidence))
    for entry in register.get("withdrawn", []):
        evidence = {"source": "prediction_register", "id": entry["id"], "status": "withdrawn",
                    "withdrawn": entry}
        ranked.append((_rank(query, f"{entry['id']} {entry['what']}", entry["reason_text"]), evidence))

    requested_tokens = set(re.findall(r"[\w][\w.-]*\w|\w", question.casefold()))
    exact = [evidence for _, evidence in ranked if evidence["id"].casefold() in requested_tokens]
    if exact or any(REGISTER_ID.fullmatch(token) for token in requested_tokens):
        matches = exact
    else:
        quantity_ids = {entry["id"] for entry in register["entries"]
                        if entry["quantity_key"].casefold() in requested_tokens}
        matches = [evidence for _, evidence in ranked if evidence["id"] in quantity_ids]
        if not matches:
            matches = [evidence for score, evidence in sorted(ranked, key=lambda row: -row[0]) if score > 0]
    return [dict(evidence, version=companion_version, doi=register["doi"], register_hash=register_hash)
            for evidence in matches[:MAX_RESULTS]]
