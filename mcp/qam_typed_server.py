"""Typed MCP stdio tools for frozen Companion sources and the framework example."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, StrictInt, StringConstraints

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from qam.boot import secure_boot as sb
from qam.recipes import prediction_register as pr
from qam.tools.research_mcp import ToolError, read_register_entry
from qsc_mcp_server import FastMCP
from scripts.qsc_audit.framework_interface import FrameworkInterface
from scripts.qsc_audit.tensor_grammar_check import load_json

Release = Literal["v5.6.0", "v5.7.0", "v5.8.0", "v5.9.0", "v5.10.0", "v5.11.0", "v5.12.0", "v5.13.0", "v5.14.0", "v5.15.0", "v5.16.0"]
Identifier = Annotated[str, StringConstraints(pattern=r"^[A-Za-z0-9][A-Za-z0-9._+-]{0,80}$")]
DEFAULT_RELEASE: Release = "v5.16.0"
RELEASE_KERNELS = {"v5.6.0": "kernel-v1", "v5.7.0": "kernel-v5", "v5.8.0": "kernel-v6", "v5.9.0": "kernel-v6", "v5.10.0": "kernel-v6", "v5.11.0": "kernel-v6", "v5.12.0": "kernel-v6", "v5.13.0": "kernel-v6", "v5.14.0": "kernel-v6", "v5.15.0": "kernel-v6", "v5.16.0": "kernel-v6"}
EXAMPLE_CONTEXT = ROOT / "scripts/qsc_audit/examples/framework_context.json"


def _boot(companion_version: Release, entry_id: str | None = None) -> dict[str, Any]:
    kernel_id = RELEASE_KERNELS[companion_version]
    reply: dict[str, Any] = {
        "companion_version": companion_version,
        "kernel": kernel_id,
        "kernel_hash": sb.SEALS[kernel_id],
        "status": "rejected",
    }
    try:
        kernel = sb.load_kernel(sb.KERNEL_FILES[kernel_id])
        if kernel.get("version") != kernel_id or sb.kernel_hash(kernel) != reply["kernel_hash"]:
            return {**reply, "guards": ["kernel_seal_mismatch"]}
        report = sb.boot(kernel)
    except (KeyError, OSError, ValueError):
        return {**reply, "guards": ["boot_source_unavailable_or_invalid"]}
    if not report["passed"]:
        return {**reply, "guards": ["secure_boot_rejected"], "rejection_count": len(report["rejections"]),
                "rejections": report["rejections"][:4]}

    traced = companion_version in kernel.get("registers", sb.DEFAULT_REGISTERS)
    label = f"register {companion_version} {entry_id}"
    traces = {
        entry_id: {"premises": item["kernel"], "measured": item["measured"]}
        for item in report["statements"] if traced and entry_id and item["statement"] == label
    }
    return {
        **reply, "status": "verified" if traced else "register_only",
        "register_hash": pr.FROZEN[companion_version],
        "guards": [] if traced else ["register_kernel_trace_missing"],
        "traces": traces,
    }


def get_release_boot(companion_version: Release = DEFAULT_RELEASE) -> dict[str, Any]:
    """Verify the sealed boot kernel and frozen register for a Companion release."""
    return _boot(companion_version)


def get_release_entry(entry_id: Identifier, companion_version: Release = DEFAULT_RELEASE) -> dict[str, Any]:
    """Read one exact frozen prediction-register entry with hashes and boot status."""
    boot = _boot(companion_version, entry_id)
    if boot["status"] == "rejected":
        return {"status": "verification_failed", "boot": boot}
    try:
        raw = read_register_entry(companion_version, entry_id)
    except ToolError as error:
        if str(error).startswith("unknown entry "):
            return {"status": "not_found", "boot": boot, "entry_id": entry_id}
        raise
    if "withdrawn" in raw:
        entry = {"id": entry_id, "status": "withdrawn", "withdrawn": raw["withdrawn"]}
    else:
        if not raw["frozen_ok"] or raw["register_hash"] != boot["register_hash"]:
            return {"status": "verification_failed", "boot": boot, "guards": ["register_hash_mismatch"]}
        data = raw["entry"]
        entry = {key: data[key] for key in ("id", "quantity", "prediction", "unit", "fixed", "refuted_if")}
        entry.update({key: raw[key] for key in ("doi", "entry_hash", "qam_claim_hash")})
        dependency = raw["dependency"]
        entry["dependency"] = {key: dependency[key] for key in ("frame", *pr.CLASSES)}
        criterion_guards = {
            "manual": "Refutation criterion requires manual review.",
            "none": "No refutation criterion fixed for this entry.",
        }
        entry["status"] = "conditional"
        entry["guards"] = [criterion_guards[rule["kind"]] for rule in data["rules"] if rule["kind"] in criterion_guards]
    return {"status": "found", "boot": boot, "entry": entry}


class Operation(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Export(Operation):
    operation: Literal["export"]


class MaskUnion(Operation):
    operation: Literal["mask_union"]
    universe: Identifier
    left: StrictInt
    right: StrictInt


class MaskComplement(Operation):
    operation: Literal["mask_complement"]
    universe: Identifier
    left: StrictInt


class Contract(Operation):
    operation: Literal["contract"]
    left_object: Identifier
    left_index: Identifier
    right_object: Identifier
    right_index: Identifier


FrameworkOperation = Annotated[Export | MaskUnion | MaskComplement | Contract, Field(discriminator="operation")]


def _framework_request(request: FrameworkOperation) -> dict[str, Any]:
    if isinstance(request, Export):
        return {"id": request.operation, "instruction": "EXPORT", "guards": [],
                "arguments": {"view": "framework"}}
    operation: dict[str, Any] = {"id": request.operation, "guards": []}
    if isinstance(request, Contract):
        operation.update(type="contract", left={"object": request.left_object, "index": request.left_index},
                         right={"object": request.right_object, "index": request.right_index})
    else:
        operation.update(type="mask", universe=request.universe, left=request.left,
                         operator=request.operation.removeprefix("mask_"))
        if isinstance(request, MaskUnion):
            operation["right"] = request.right
    return {"id": request.operation, "instruction": "SCRUB", "guards": [],
            "arguments": {"view": "tensor_roles", "operations": [operation]}}


def run_framework_operation(request: FrameworkOperation) -> dict[str, Any]:
    """Compile and run one typed MML operation in the fixed illustrative framework context."""
    operation = request.operation
    mml = _framework_request(request)
    receipt = FrameworkInterface(load_json(EXAMPLE_CONTEXT)).execute(mml)
    result = receipt["result"]
    if "report" in result:
        report = result["report"]
        result = {"counts": report["counts"], "operation_receipts": report["receipts"]}
    elif "framework" in result:
        qam = result["framework"]["qam"]
        result = {"objects": sorted(qam["objects"]), "relations": sorted(qam["relations"]),
                  "mask_universes": qam["mask_universes"], "payloads_evaluated": result["payloads_evaluated"]}
    summary = {key: receipt[key] for key in ("mma_status", "receipt_hash", "context_hash", "request_hash",
                                             "errors", "obligations", "declared_guards")}
    return {**summary, "operation": operation, "instruction": mml["instruction"], "result": result}


if __name__ == "__main__":
    server = FastMCP("qsc-qam-typed")
    for tool in (get_release_boot, get_release_entry, run_framework_operation):
        server.add_tool(tool)
    server.run()
