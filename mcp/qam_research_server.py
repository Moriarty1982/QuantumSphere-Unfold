"""Stdio MCP entry point for the read-only research tools: prediction registers, secure boot and typed frame maps.

Run from a full clone (the tools read qam/recipes, qam/boot and qam/tools). Nothing in the repository is written:
the measurement comparison is a dry run without a receipt (a stored receipt comes from the full server), the boot
does not rewrite its report, and the frame check uses a temporary store.
"""

from typing import Any

from qsc_mcp_server import (
    FastMCP, apply_frame_maps, check_frame_maps, compare_prediction_registers, list_boot_kernels, list_frame_maps,
    list_prediction_register_entries, list_prediction_registers, read_boot_kernel_entries,
    read_prediction_register_entry, run_secure_boot, _research,
)


def compare_register_measurement(version: str, entry: str, measurement_json: str) -> dict[str, Any]:
    """Dry run of register.compare-measurement for one measurement against a frozen entry (no receipt is stored)."""
    import json

    try:
        measurement = json.loads(measurement_json)
    except ValueError as error:
        return {"error": f"measurement_json is not valid JSON: {error}"}
    return _research("compare-measurement", version=version, entry=entry, measurement=measurement)


TOOLS = (list_prediction_registers, list_prediction_register_entries, read_prediction_register_entry,
         compare_prediction_registers, compare_register_measurement, list_boot_kernels, read_boot_kernel_entries,
         run_secure_boot, list_frame_maps, check_frame_maps, apply_frame_maps)


if __name__ == "__main__":
    server = FastMCP("qsc-qam-research")
    for tool in TOOLS:
        server.add_tool(tool)
    server.run()
