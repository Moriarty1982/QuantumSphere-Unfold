#!/usr/bin/env python3
"""Check the research tools (prediction registers, secure boot, typed frame maps) through the real MCP stdio transport.

Run from the repository root (needs the MCP Python SDK, e.g. ``pip install mcp==2.3.0``, and the statement-store
dependencies of ``qam/store/requirements.txt``):

    python mcp/check_research_stdio.py

1. The read-only server ``qam_research_server.py`` must publish its eleven tools; calls must show the frozen registers
   verified (v5.6.0, v5.7.0, v5.8.0, v5.9.0, v5.10.0, v5.11.0, v5.12.0, v5.14.0, v5.15.0, v5.16.0), the comparison v5.6.0 -> v5.7.0 consistent (22 unchanged, 5 new, 1 withdrawn), the
   default comparison v5.11.0 -> v5.12.0 consistent (27 unchanged, no dependency row moved), kernel v5 booting, kernel v4
   rejecting exactly the four full-model rows of register v5.7.0, the frame-map receipt passed and a quarter turn applied
   twice refused.
2. The full server must store an MMA receipt for a register comparison (``store=true``) with status ``continue`` after
   the index has been rebuilt, and must refuse a malformed measurement.
"""
from __future__ import annotations

import asyncio
import json
from pathlib import Path
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

HERE = Path(__file__).resolve().parent
EXPECTED = {"list_prediction_registers", "list_prediction_register_entries", "read_prediction_register_entry",
            "compare_prediction_registers", "compare_register_measurement", "list_boot_kernels",
            "read_boot_kernel_entries", "run_secure_boot", "list_frame_maps", "check_frame_maps", "apply_frame_maps"}
MEASUREMENT = {"type": "value", "quantity": "m_W", "source": "EXAMPLE", "label": "m_W", "version": "illustrative",
               "date": "2027-06-01", "value": "80.3640", "sigma": "0.0050"}


def payload(response):
    data = getattr(response, "structured_content", getattr(response, "structuredContent", None))
    if data is None and response.content:  # unstructured result: the JSON is in the text content
        data = json.loads(response.content[0].text)
    if getattr(response, "is_error", getattr(response, "isError", False)) or not data:
        raise AssertionError(f"MCP call failed: {response}")
    data = data.get("result", data)  # SDKs wrap dict results differently
    if "data" not in data:
        raise AssertionError(f"research tool returned no data: {data}")
    return data["data"]


async def call(session, name, arguments=None):
    return payload(await session.call_tool(name, arguments or {}))


async def check_read_only():
    server = HERE / "qam_research_server.py"
    parameters = StdioServerParameters(command=sys.executable, args=["-B", str(server)], cwd=HERE.parent)
    async with stdio_client(parameters) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            names = {tool.name for tool in (await session.list_tools()).tools}
            if names != EXPECTED:
                raise AssertionError(f"read-only research server publishes {sorted(names)}")
            registers = await call(session, "list_prediction_registers")
            assert registers["verified"] and all(r["frozen_ok"] for r in registers["registers"]), registers
            diff = await call(session, "compare_prediction_registers", {"previous": "v5.6.0", "current": "v5.7.0"})
            assert diff["consistent"] and diff["counts"] == {"unchanged": 22, "new": 5, "withdrawn": 1}, diff["counts"]
            versions = [r["version"] for r in registers["registers"]]
            assert versions == ["v5.6.0", "v5.7.0", "v5.8.0", "v5.9.0", "v5.10.0", "v5.11.0", "v5.12.0", "v5.13.0", "v5.14.0", "v5.15.0", "v5.16.0"], versions
            latest = await call(session, "compare_prediction_registers")  # defaults: v5.15.0 -> v5.16.0
            assert (latest["previous"]["version"], latest["current"]["version"]) == ("v5.15.0", "v5.16.0"), latest
            assert latest["consistent"] and latest["counts"] == {"unchanged": 27}, latest["counts"]
            assert latest["dependency_rows_changed"] == [], latest["dependency_rows_changed"]
            entries = await call(session, "list_prediction_register_entries", {"limit": 5})
            assert entries["version"] == "v5.16.0" and entries["frozen_ok"], entries
            dry = await call(session, "compare_register_measurement",
                             {"version": "v5.6.0", "entry": "H15-mW", "measurement_json": json.dumps(MEASUREMENT)})
            assert dry["mma_status_expected"] == "continue" and dry["receipt"] is None, dry
            v6 = await call(session, "run_secure_boot", {"kernel": "kernel-v6"})
            assert v6["passed"] and v6["report_in_sync"], v6["rejections"]
            v5 = await call(session, "run_secure_boot", {"kernel": "kernel-v5"})
            assert v5["passed"] and v5["report_in_sync"], v5["rejections"]
            v4 = await call(session, "run_secure_boot", {"kernel": "kernel-v4"})
            assert not v4["passed"] and len(v4["rejections"]) == 4, v4["rejections"]
            frames = await call(session, "check_frame_maps")
            assert frames["result"] == "passed", frames
            twice = await call(session, "apply_frame_maps",
                               {"maps": ["frame-map-tachyon-quarter-turn"] * 2, "frame": "M"})
            assert twice["ok"] is False and twice["frame"] == "T", twice
            print(f"read-only research server: {len(names)} tools; registers verified; v5.6.0 -> v5.7.0 {diff['counts']}; "
                  f"v5.15.0 -> v5.16.0 {latest['counts']}; "
                  f"kernel-v6 and kernel-v5 passed, kernel-v4 {len(v4['rejections'])} rejections; frame receipt "
                  f"{frames['receipt_hash'][:16]} passed; quarter turn twice refused")


def check_full_server():
    sys.path.insert(0, str(HERE))
    import qsc_mcp_server as server

    server.rebuild_qam_index()  # the receipt links the QAM claim of the frozen prediction as premise
    stored = server.compare_register_measurement("v5.6.0", "H15-mW", json.dumps(MEASUREMENT), store=True)
    status = stored.get("data", {}).get("mma_status") if isinstance(stored.get("data"), dict) else None
    if status != "continue":
        raise AssertionError(f"stored comparison: expected continue, got {stored}")
    bad = server.compare_register_measurement("v5.6.0", "H15-mW", json.dumps(dict(MEASUREMENT, quantity="m_Z")),
                                              store=True)
    bad_status = bad.get("data", {}).get("mma_status") if isinstance(bad.get("data"), dict) else None
    if bad_status != "reject":
        raise AssertionError(f"malformed measurement: expected reject, got {bad}")
    digest = stored["data"].get("receipt_hash") or stored["data"].get("hash")
    print(f"full server: stored register comparison continue (receipt {str(digest)[:16]}), wrong quantity reject")


if __name__ == "__main__":
    asyncio.run(asyncio.wait_for(check_read_only(), timeout=170))
    check_full_server()
