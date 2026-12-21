# QSC audit MCP server

`qsc_mcp_server.py` exposes the repository's audit and check scripts as fixed MCP tools. It is deliberately narrow:
no arbitrary shell, no rewriting of the paper, no Zenodo upload, no claim promotion, no merge. Every tool runs one
fixed script with validated arguments and a time limit, and reports; nothing in the sources is changed.

## Tools

| Tool | What it runs | Writes |
|---|---|---|
| `run_metadata_hygiene_audit(version)` | `scripts/qsc_audit/metadata_hygiene_audit.py` | `audits/<version>/` |
| `run_version_scan(version)` | `scripts/qsc_audit/version_scan.py` (version drift) | `audits/<version>/` |
| `run_doi_scan(version, target_doi)` | `scripts/qsc_audit/doi_scan.py` (non-target DOIs) | `audits/<version>/` |
| `run_claim_scan(version)` | `scripts/qsc_audit/claim_scan.py` (claim-strength language) | `audits/<version>/` |
| `run_freeze_audit(version)` | `scripts/qsc_audit/freeze_audit.py` (the four scans above, with an index) | `audits/<version>/` |
| `list_audit_reports(version)` | lists `audits/<version>/` | — |
| `run_guard_lint(path, start_line, end_line)` | `scripts/qsc_audit/guard_linter.py` on a `.tex` file under `sources/`: the five forbidden claims and RH stated as proved; without `path`, the newest layer file | — |
| `list_layers()` | lists the append-only layers (label, title, file, line) in `sources/research/parts/v*-release-layers.tex` and `v*-post-release-layers.tex`, found by name and ordered by release line, so a new layer file needs no code change | — |
| `build_research_candidate()` | `.github/scripts/qsc_latex_build.py` on `sources/research` and the CI research gate | `build/mcp-research/` |

`version` defaults to `v4.9.0`, the current public release; use for example `v4.10.0-draft` for the candidate. Paths for
`run_guard_lint` must lie under `sources/`. `build_research_candidate` needs a LaTeX installation with `latexmk` on `PATH`
(on Windows: MiKTeX's `bin\x64` folder) and takes several minutes.

`guard_linter.py` is a copy of `notes/research/v4_8_0_r03_r12/llm/training/guard_linter.py`.

## Install and register

Requires Python 3.10 or later and the MCP Python SDK; both SDK 1.x (`FastMCP`) and 2.x (`MCPServer`) work.

```
pip install "mcp>=1.2"
```

Claude Code, from the repository root:

```
claude mcp add qsc-audit -- python mcp/qsc_mcp_server.py
```

Claude Desktop (`claude_desktop_config.json`), with the absolute path of your clone:

```json
{
  "mcpServers": {
    "qsc-audit": {
      "command": "python",
      "args": ["C:\\path\\to\\QuantumSphere-Unfold\\mcp\\qsc_mcp_server.py"]
    }
  }
}
```

The server resolves the repository root from its own location, so it must stay in `mcp/` of a full clone.

## QAM database and MMA tools

These tools use the local `build/qam.sqlite3` database through the same
CLI as the QAM examples.

| Tool | What it does | Writes |
|---|---|---|
| `rebuild_qam_index()` | Rebuilds the claim index while preserving receipts and cached calculations | SQLite |
| `find_qam_claims(query, limit)` | Finds indexed claims with their frames, status and premises | None |
| `list_qam_receipts(instruction, status, premise_hash, limit)` | Lists receipts and can follow recorded indirect premise dependencies | None |
| `get_qam_receipt(receipt_hash, trace, replay)` | Checks stored hashes, optionally returns the premise trace or recomputes without cache | None |
| `run_qam_mml(context, request)` | Executes a declared MML JSON request with MMA guards, including READOUT, SEARCH_ROUTE, RUN_TAPE, RUN_QTAPE, RUN_HCOP and RUN_PROGRAM (MML 2 program, see `qam/lang/README.md`) | SQLite |
| `run_qam_mml_batch(context, batch, workers)` | Runs a saved MML pair batch in dependency order and returns its report | SQLite |

Use `get_qam_receipt(receipt_hash, summary=true)` for the verified hash,
instruction, MMA status, errors, obligations and declared guards. The
summary supports `replay=true` and adds the result and receipt comparisons,
the new hash and changed field names. Request the trace separately.
Use `run_qam_mml(context, request, summary=true)` for the same concise
diagnostics on execution. SQLite stores the full receipt in either mode.
For `RUN_QTAPE`, set `arguments.backend` to `hdl` to run the bounded
SystemVerilog tape controller through Icarus. The receipt records the
selected backend and the source hashes for an HDL execution. Replay uses
the same backend. [Example request](../qam/examples/coprocessor/run_qtape_hdl.json)
For route searches, the summary also reports the number of candidates and
the distinct open guards across them. It also lists the operations and guards
for the candidates with the fewest open guards, including ties.
For checked channels, the summary includes any exclusion reasons and available
input, output, declared environment and minimum environment dimensions.

Run the index tool first if the local database does not exist.

For a pair search, call `run_qam_mml` with context
`scripts/qsc_audit/examples/framework_context.json` and request
`qam/examples/marked_ring_pair_search_mml.json`. With `summary=true`, the
response includes the candidate count and, when the count is zero, the
conflicting constraint and a witness from the preceding step. Retrieve the
same summary by hash using `get_qam_receipt` on the full server or
`read_qam_receipt` on the read-only server.
MML inputs must be existing JSON files under `qam/examples/`, `qam/recipes/examples/`,
`scripts/qsc_audit/examples/`, or `notes/research/`. These tools run a
fixed Python module with a 60-second timeout. Search limits range from
one to 50. The response preserves the MMA status and exit code, so
a guarded route can return a valid result with code 1.

## Prediction registers, secure boot and frame maps

These tools run the fixed module `qam.tools.research_mcp` under a time limit and write nothing to the
repository (the boot does not rewrite its report, the frame check uses a temporary store). They are on the
full server and on the read-only research server `qam_research_server.py`.

| Tool | What it returns |
|---|---|
| `list_prediction_registers()` | the frozen registers (v5.6.0, v5.7.0, v5.8.0, v5.9.0, v5.10.0, v5.11.0, v5.12.0) with DOI, recomputed and frozen hash, the check of their QAM records and the append-only corrections |
| `list_prediction_register_entries(version, query, limit)` | entries of one register (default: the latest, v5.12.0): id, quantity, prediction, fixing date, change label, entry hash |
| `read_prediction_register_entry(version, entry)` | one entry with its dependency row (derived / set / measured / post hoc), entry hash, QAM claim hash and corrections; a withdrawn entry with its reason |
| `compare_prediction_registers(previous, current)` | (default v5.11.0 → v5.12.0: 27 unchanged, no dependency row moved) unchanged / changed / new / withdrawn per entry, changed dependency rows, the table of changes, and every mismatch with the labels the newer register gives itself |
| `compare_register_measurement(version, entry, measurement_json, store)` | recipe `register.compare-measurement` for one measurement; the frozen entry hash is filled in. Dry run without receipt; `store=true` (full server only) runs it through MMA and saves the receipt |
| `list_boot_kernels()` | the sealed kernels v1–v5 with seal check, size, covered parts, booted register versions, post-hoc and overtaken entries |
| `read_boot_kernel_entries(kernel, query, limit)` | set premises and measured inputs of one kernel |
| `run_secure_boot(kernel, statement, limit)` | start check of one kernel: passed, every rejection, counts per kind, the kernel entries of matching statements, unused entries, and whether the stored boot report is in sync |
| `list_frame_maps()` | frame profiles R/M/T/P and the typed maps (quarter turn z ↦ iz, time reversal z ↦ z̄, exchange J z = i z̄) with exact matrices, properties and declared domains |
| `check_frame_maps()` | the checker `frame-map-algebra-v1` on the stored rule lines in a temporary store; same version and receipt hashes as the project store |
| `apply_frame_maps(maps, frame, re, im)` | applies typed maps in order to an exact value re + i·im; a map outside its declared domain is refused |

Declared domains: the quarter turn goes M → T only (its inverse is not registered), the exchange J swaps M and T,
time reversal keeps M or T. R and P have no typed map; the boost R → M is described in the profiles, not stored as a
map. Older kernels reject newer statements by design: `run_secure_boot("kernel-v4")` rejects the four full-model
rows of register v5.7.0, because the setting SÂ (r81) enters only in kernel v5. Register v5.8.0 (r85) brings no new
setting; kernel v5 stays sealed with the registers v5.6.0 and v5.7.0, so the boot checks v5.8.0 by hash and QAM record
only (tracing its rows needs a kernel v6, see `qam/boot/README.md`). The same holds for register v5.9.0
(v5-r05, 2 Dec 2026), v5.10.0 (v5-r18, 4 Dec 2026) v5.11.0 (v5-r28, 5 Dec 2026) and v5.12.0 (v5-r43, 7 Dec 2026): every dependency row of the predecessor unchanged; v5.11.0 corrects the wording of one row (quadrant, error), v5.12.0 corrects none; the others only descriptive changes.

Register the read-only research server from the repository root (needs the store dependencies of
`qam/store/requirements.txt`):

```
claude mcp add qsc-qam-research -- python mcp/qam_research_server.py
```

`python mcp/check_research_stdio.py` checks discovery and calls through MCP stdio, including a stored comparison
receipt on the full server; continuous integration runs it together with `qam.tools.test_research_mcp`. Passing these
checks is bookkeeping; OP1–OP5 stay open.

## Typed QAM tools

`qam_typed_server.py` exposes three tools over MCP stdio. The client calls
a tool with named, typed arguments and receives structured data or an MMA
receipt summary. The server builds MML requests from the allowed operations.
The tools run directly in Python and need no local language model.
[MCP stdio specification](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports#stdio)

| Tool | Purpose |
|---|---|
| `get_release_boot(companion_version="v5.12.0")` | Check the release's frozen register and assigned Secure Boot kernel. |
| `get_release_entry(entry_id, companion_version="v5.12.0")` | Check an exact prediction entry in the frozen register. Reports `found`, `not_found` or `verification_failed`. |
| `run_framework_operation(request)` | Build and run one MML operation against the fixed [example framework context](../scripts/qsc_audit/examples/framework_context.json). Returns a compact MMA receipt summary. |

Supported releases are v5.6.0, v5.7.0, v5.8.0, v5.9.0, v5.10.0, v5.11.0 and v5.12.0. The v5.6.0 register is
traced with `kernel-v1` and the v5.7.0 register with `kernel-v5`. For v5.8.0 to v5.12.0,
the check verifies the frozen register and QAM record and reports
`register_only` with `kernel-v5`. Full premise tracing for v5.8.0 to v5.12.0 requires
`kernel-v6`. [Secure Boot](../qam/boot/README.md#kernel-versions)

The `request` object selects one of the following operations.

| `operation` | Additional fields |
|---|---|
| `export` | None |
| `mask_union` | `universe`, `left`, `right` |
| `mask_complement` | `universe`, `left` |
| `contract` | `left_object`, `left_index`, `right_object`, `right_index` |

For example, pass `{"entry_id":"H227-sum-mnu","companion_version":"v5.12.0"}`
to `get_release_entry`, or pass
`{"request":{"operation":"mask_union","universe":"readout_menu","left":1,"right":2}}`
to `run_framework_operation`. The server runs MMA in memory and returns
the status, receipt hash, errors, obligations, declared guards and a
compact result. Use the full server's `run_qam_mml` tool for saved MML
requests and persistent receipts.

Install the MCP SDK as described above and the repository's store dependencies
with `python -m pip install -r qam/store/requirements.txt`.

Point the MCP host at the server script in a full clone. For hosts using
`mcpServers` JSON, replace the example path with the path in your clone.
Existing local configurations for `ask_qam` can switch to this server.

```json
{
  "mcpServers": {
    "qsc-qam-typed": {
      "command": "python",
      "args": ["-B", "C:/path/to/QuantumSphere-Unfold/mcp/qam_typed_server.py"]
    }
  }
}
```

Run `python -B mcp/check_typed_stdio.py` to verify the tools over MCP stdio.

## Local batch server for Codex

`qam_batch_server.py` exposes `run_qam_mml_batch` for saved JSON and
`run_qam_pair_batch` for a batch supplied directly as JSON with
`requests`, optional `depends_on` and optional `requires_match`.
Both use the same repository
database as the local CLI and save individual receipts when they run.
The inline tool defaults to the example framework context. Register the
server from the repository root:

```powershell
$qamPython = (Get-Command python.exe).Source
$qamBatchServer = (Resolve-Path mcp/qam_batch_server.py).Path
codex mcp add qsc-qam-batch -- $qamPython $qamBatchServer
```

In a fresh Codex chat, use the context
`scripts/qsc_audit/examples/framework_context.json` and batch
`qam/examples/marked_ring_pair_batch_mml.json` to run the example.
Use `qsc-qam` to read the resulting individual receipts by hash.
Use `replay_qam_batch_report` on `qsc-qam-batch` to recompute a saved report
without saving new receipts. It verifies the stored input and context,
then resolves premises against the current index.

## HDL and MMA comparison in Codex

On the local `qsc-qam-batch` server, call `run_qam_hdl_check()` to run
both SystemVerilog controllers against MMA on the 209 reference cases.
The result includes the number of matched cases, stop reasons, clock
counts, and the example tape trace. Call
`run_qam_hdl_check(synthesis=true)` to add generic Yosys cell counts.
The tool runs a fixed suite using temporary files. Its only parameter
toggles synthesis.

Install `iverilog` and `vvp` on the server's PATH. Synthesis also
requires `yosys`. On Windows the tool can use the default WSL distribution
with Python 3 and the same tools if they are unavailable natively.
Portable WSL launchers named `iverilog`, `vvp`, and optionally `yosys`
can also be placed in the ignored `build/hdl-tools/` directory.

Start a fresh Codex chat to discover the added tool on the existing server.
The following command checks discovery and the full call through MCP
stdio locally.

```powershell
python mcp/check_hdl_stdio.py
```

## Select context receipts

`select_qam_context(context_hash, frame, status, limit, backend)` returns
compact receipt IDs and their metadata for context selection on `qsc-qam`.
All filters are optional and match exact values. `context_hash` identifies
a stored MMA input context. `frame` reads the explicit
`request.arguments.frame` field, with missing declarations returned as
`null`. `status` is the MMA outcome (`continue`, `guard`, or `reject`).
Call `read_qam_receipt(receipt_hash, summary=true)` to verify the saved
receipt and read its guard diagnostics. Request a premise trace separately
when the task depends on it.

SQLite is the default. `backend="hdl"` sends only interned metadata and
row IDs to the separate SystemVerilog filter and reads back matching IDs.
It uses Icarus Verilog and handles snapshots with up to 4096 receipts.
The CLI exposes both paths and reports filter time, including simulation
setup and data transfer for HDL:

~~~sh
python -m qam.tools.readout_db context-receipts --status guard --limit 5
python -m qam.tools.readout_db context-receipts --status guard --limit 5 --backend hdl
~~~

The local HDL path uses `iverilog` and `vvp` from PATH or the same Windows
WSL launcher convention as the tape comparison above. For a read-only
Docker server with HDL, build with `--build-arg QSC_WITH_HDL=1` and add
`--tmpfs /tmp` to the run command so Icarus can write its temporary files.
The mounted snapshot remains read-only.

On one local WSL snapshot of 130 receipts, 11 queries returned identical
ordered results. The median filter times were 2.647 ms for SQLite and
39.117 ms for HDL with per-request compilation. These figures describe the
Icarus prototype on that snapshot.

## Read-only QAM container

Build from the repository root. Use an existing, consistent SQLite snapshot
containing both the claim index and the receipts you want to query. To create
an index in a fresh database, run `python -m qam.tools.readout_db index`.
Receipts come from previous MML runs.

```powershell
docker build -f mcp/Dockerfile.qam -t qsc-qam .
$qamDb = (Resolve-Path build/qam.sqlite3).Path
docker run --rm -i --read-only --network none --mount "type=bind,source=$qamDb,target=/app/build/qam.sqlite3,readonly" qsc-qam
```

Configure the MCP client to launch that `docker run` command over stdio,
with the absolute database path substituted for `$qamDb`. For example, in
Codex on Windows, add this entry to the MCP configuration.

```toml
[mcp_servers.qsc-qam]
command = "docker"
args = ["run", "--rm", "-i", "--read-only", "--network", "none", "--mount", 'type=bind,source=C:\path\to\qam.sqlite3,target=/app/build/qam.sqlite3,readonly', "qsc-qam"]
```

The client starts the container on demand. It exposes `find_qam_claims`,
`list_qam_receipts`, `select_qam_context`, `read_qam_receipt` (with optional trace or summary),
`list_qam_batch_reports(limit, request_id, status)`, and
`read_qam_batch_report(report_hash)`.
The list shows the most recently stored distinct reports first, with request
IDs and counts for each status. Optional filters match the same entry
by exact ID and status. The full report includes blocked entries
and references to individual receipts.
Use `compare_qam_batch_reports(previous_hash, current_hash)` to compare
stored reports by request ID and check whether batch input, context and
request order agree.
Use `audit_qam_batch_report(report_hash)` to verify a report's saved context,
individual receipts and blocked entries without recalculating the batch.
The snapshot is mounted read-only. Build the index and run MML using the
local CLI or the full MCP server when you need to update it.
