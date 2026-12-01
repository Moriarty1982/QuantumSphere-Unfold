"""Versioned, read-only Secure Boot context for the local QAM assistant."""

import re
from typing import Any

from qam.boot import secure_boot as sb
from qam.recipes import prediction_register as pr


# Pin the released context. v5.8.0 has a verified register but its rows are
# outside the sealed list in kernel-v5.
RELEASE_KERNELS = {
    "v5.6.0": "kernel-v1",
    "v5.7.0": "kernel-v5",
    "v5.8.0": "kernel-v5",
}
ENTRY_LIMIT = 6
REJECTION_LIMIT = 4
ENTRY_FIELDS = ("id", "class", "statement", "source", "post_hoc", "only_for")
STOP_WORDS = frozenset(
    "about are can does for from how the what when which why with was were "
    "aus bei das dem den der des die ein eine gibt ist kann mit sind und von was welche wie zum zur".split()
)


def _words(text: str) -> set[str]:
    return {
        word for word in re.findall(r"[^\W_]+", text.casefold())
        if len(word) >= 3 and word not in STOP_WORDS
    }


def _entry_score(question: str, words: set[str], entry: dict[str, Any]) -> int:
    entry_id = entry["id"].casefold()
    if re.search(rf"(?<!\w){re.escape(entry_id)}(?!\w)", question):
        return 20
    if any(alias.casefold() in question for alias in entry["match"] + entry["exact"] if len(alias) >= 3):
        return 12
    return len(words & _words(f"{entry_id} {entry['statement']} {entry['source']}"))


def _select_entries(
    kernel: dict[str, Any], version: str, question: str, traced_ids: set[str], have_sources: bool
) -> list[dict[str, Any]]:
    question = question.casefold()
    words = _words(question)
    candidates = []
    for entry in kernel["set"]:
        if entry.get("only_for") and f"register {version}" not in entry["only_for"]:
            continue
        score = 30 if entry["id"] in traced_ids else _entry_score(question, words, entry)
        if score and (not have_sources or score >= 20):
            compact = {key: entry[key] for key in ENTRY_FIELDS if key in entry}
            candidates.append((score, compact))
    for key, statement in kernel["measured"].items():
        exact = re.search(rf"(?<!\w){re.escape(key.casefold())}(?!\w)", question)
        if key in traced_ids or exact:
            candidates.append((30 if key in traced_ids else 12, {"id": key, "class": "measured", "statement": statement}))
    candidates.sort(key=lambda hit: (-hit[0], hit[1]["id"]))
    return [entry for _, entry in candidates[:ENTRY_LIMIT]]


def get_boot_context(
    companion_version: str, question: str, source_ids: tuple[str, ...] = ()
) -> dict[str, Any]:
    """Verify the release kernel and return compact scoped premises and guards."""
    if companion_version not in RELEASE_KERNELS:
        raise ValueError(f"Unknown Companion version. Supported: {', '.join(RELEASE_KERNELS)}")
    kernel_version = RELEASE_KERNELS[companion_version]
    answer: dict[str, Any] = {
        "companion_version": companion_version,
        "kernel": kernel_version,
        "kernel_hash": sb.SEALS[kernel_version],
        "status": "rejected",
        "guards": [],
        "entries": [],
    }
    try:
        kernel = sb.load_kernel(sb.KERNEL_FILES[kernel_version])
        if kernel.get("version") != kernel_version or sb.kernel_hash(kernel) != answer["kernel_hash"]:
            answer["guards"] = ["kernel_seal_mismatch"]
            return answer
        result = sb.boot(kernel)
    except (OSError, ValueError):
        answer["guards"] = ["boot_source_unavailable_or_invalid"]
        return answer
    if not result["passed"]:
        answer.update(
            guards=["secure_boot_rejected"],
            rejection_count=len(result["rejections"]),
            rejections=result["rejections"][:REJECTION_LIMIT],
        )
        return answer
    traced = companion_version in kernel.get("registers", sb.DEFAULT_REGISTERS)
    labels = {f"register {companion_version} {source_id}": source_id for source_id in source_ids}
    traces = {
        labels[item["statement"]]: {"premises": item["kernel"], "measured": item["measured"]}
        for item in result["statements"] if item["statement"] in labels and traced
    }
    traced_ids = {key for trace in traces.values() for keys in trace.values() for key in keys}
    answer.update(
        status="verified" if traced else "register_only",
        guards=[] if traced else ["register_kernel_trace_missing"],
        register_hash=pr.FROZEN[companion_version],
        entries=_select_entries(kernel, companion_version, question, traced_ids, bool(source_ids)),
        traces=traces,
    )
    return answer
