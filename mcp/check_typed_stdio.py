"""Verify the typed QAM entry point over the actual MCP stdio transport."""

import asyncio
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from qam.recipes import prediction_register as pr  # noqa: E402
TOOLS = {"get_release_boot", "get_release_entry", "run_framework_operation"}


def is_error(response):
    return getattr(response, "is_error", getattr(response, "isError", False))


async def call(session, tool, **arguments):
    response = await session.call_tool(tool, arguments)
    assert not is_error(response), response
    data = getattr(response, "structured_content", getattr(response, "structuredContent", None))
    data = data or json.loads(response.content[0].text)
    return data["result"] if data.keys() == {"result"} else data


async def check_release(session):
    old = await call(session, "get_release_boot", companion_version="v5.6.0")
    assert old["status"] == "verified" and old["kernel"] == "kernel-v1", old

    latest = await call(session, "get_release_entry", entry_id="H227-sum-mnu")
    assert latest["status"] == "found" and latest["entry"]["id"] == "H227-sum-mnu", latest
    # The claim hash of the latest register changes once when its DOI is stamped; compare with the recomputed record.
    expected = pr.qam_record(pr.load_register(pr.LATEST))[1]["H227-sum-mnu"]
    assert latest["entry"]["qam_claim_hash"] == expected, latest
    assert latest["boot"]["status"] == "verified" and latest["boot"]["kernel"] == "kernel-v6", latest
    assert "H227-sum-mnu" in latest["boot"]["traces"], latest
    assert len(latest["boot"]["kernel_hash"]) == 64, latest

    traced = await call(session, "get_release_entry", companion_version="v5.7.0", entry_id="H227-sum-mnu")
    assert traced["boot"]["status"] == "verified" and "H227-sum-mnu" in traced["boot"]["traces"], traced
    assert (await call(session, "get_release_entry", entry_id="H227"))["status"] == "not_found"
    response = await session.call_tool("get_release_boot", {"companion_version": "v5.1.0"})
    assert is_error(response), response


async def check_framework(session):
    async def run(operation, **fields):
        return await call(session, "run_framework_operation", request={"operation": operation, **fields})

    exported = await run("export")
    assert exported["mma_status"] == "continue" and exported["receipt_hash"], exported
    assert exported["instruction"] == "EXPORT" and exported["result"]["payloads_evaluated"] is False, exported

    mask = await run("mask_union", universe="readout_menu", left=1, right=2)
    assert mask["mma_status"] == "continue" and mask["receipt_hash"], mask
    assert mask["result"]["operation_receipts"][0]["result"]["value"] == 3, mask
    complement = await run("mask_complement", universe="readout_menu", left=1)
    assert complement["mma_status"] == "continue" and complement["receipt_hash"] != mask["receipt_hash"], complement
    assert complement["result"]["operation_receipts"][0]["result"]["value"] == 2, complement

    valid = await run("contract", left_object="A", left_index="mu", right_object="T", right_index="mu")
    assert valid["mma_status"] == "continue", valid
    assert valid["result"]["operation_receipts"][0]["result"]["role_expansion"]["right"]["label"] == "mu", valid
    rejected = await run("contract", left_object="A", left_index="mu", right_object="T", right_index="unknown")
    assert rejected["mma_status"] == "reject" and rejected["errors"], rejected
    assert rejected["result"]["operation_receipts"][0]["status"] == "rejected", rejected

    for request in (
        {"operation": "not-an-operation"},
        {"operation": "mask_union", "universe": "readout_menu", "left": 1},
        {"operation": "mask_union", "universe": "readout_menu", "left": "1", "right": 2},
        {"operation": "export", "question": "export my data"},
    ):
        response = await session.call_tool("run_framework_operation", {"request": request})
        assert is_error(response), response


async def check():
    with TemporaryDirectory() as cwd:
        params = StdioServerParameters(command=sys.executable, args=["-B", str(HERE / "qam_typed_server.py")], cwd=cwd)
        async with stdio_client(params) as (reader, writer):
            async with ClientSession(reader, writer) as session:
                await session.initialize()
                assert {tool.name for tool in (await session.list_tools()).tools} == TOOLS
                await check_release(session)
                await check_framework(session)
    print("typed QAM stdio: release verification, MMA receipts, and schema checks passed")


if __name__ == "__main__":
    asyncio.run(asyncio.wait_for(check(), timeout=170))
