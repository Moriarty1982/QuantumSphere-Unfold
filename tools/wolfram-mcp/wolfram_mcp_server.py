#!/usr/bin/env python3
r"""Minimaler Wolfram-MCP-Server (stdio, Newline-delimited JSON-RPC 2.0).

Stellt zwei Werkzeuge bereit:

  wolfram_eval    Wolfram-Language-Code über das lokal installierte
                  wolframscript (Wolfram Engine 15.0) auswerten.
  wolfram_status  Prüfen, ob wolframscript existiert und aktiviert ist
                  (läuft ohne Aktivierung, billig).

Der Pfad zu wolframscript kann über die Umgebungsvariable
WOLFRAM_MCP_WOLFRAMSCRIPT überschrieben werden.

Registrierung (Vibe, benutzerweit — einmalig in der Shell):

    vibe mcp add wolfram --transport stdio \
        --command "C:/Users/marcb/AppData/Local/Programs/Python/Python312/python.exe" \
        --arg "C:/Users/marcb/OneDrive/Dokumente/Quantum Sphera/tools/wolfram-mcp/wolfram_mcp_server.py"

Registrierung (Codex, ~/.codex/config.toml):

    [mcp_servers.wolfram]
    command = "C:/Users/marcb/AppData/Local/Programs/Python/Python312/python.exe"
    args = ["C:/Users/marcb/OneDrive/Dokumente/Quantum Sphera/tools/wolfram-mcp/wolfram_mcp_server.py"]

Bewusst ohne SDK/Abhängigkeiten gehalten: nur Standardbibliothek.
Stand der Aktivierung (2026-12-10): NICHT aktiviert; Diagnose und
Aktivierungsweg siehe README.md.
"""

import json
import os
import subprocess
import sys

DEFAULT_WOLFRAMSCRIPT = (
    r"C:\Program Files\Wolfram Research\Wolfram Engine\15.0\wolframscript.exe"
)

NOT_ACTIVATED_HINT = (
    "Wolfram Engine is NOT activated. Fix (one-time, interactive -- the "
    "Wolfram ID password and activation key are user secrets and must not "
    "be typed by an agent): run 'wolframscript -activate' (or "
    "'wolframscript -activate <activation-key>' with the key from "
    "https://user.wolfram.com) in a normal terminal as the same user. Free "
    "Engine allows only 2 activations per Wolfram ID. See README.md."
)


def wolframscript_path() -> str:
    return os.environ.get("WOLFRAM_MCP_WOLFRAMSCRIPT", DEFAULT_WOLFRAMSCRIPT)


def _run(args, timeout_seconds):
    try:
        return subprocess.run(
            args,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout_seconds,
            stdin=subprocess.DEVNULL,
        )
    except subprocess.TimeoutExpired:
        return None
    except FileNotFoundError:
        return None


def _is_not_activated(err: str) -> bool:
    e = (err or "").lower()
    return "not activated" in e or "license-related problem" in e


def eval_wolfram(code: str, timeout_seconds: int = 120) -> dict:
    wls = wolframscript_path()
    proc = _run([wls, "-code", code], timeout_seconds)
    if proc is None:
        # Existenz prüfen, um "Datei fehlt" von "Timeout" zu trennen.
        if not os.path.isfile(wls):
            return {"ok": False, "error": "not_found", "path": wls}
        return {"ok": False, "error": f"timeout after {timeout_seconds}s"}
    out = (proc.stdout or "").strip()
    err = (proc.stderr or "").strip()
    if proc.returncode == 0 and out:
        return {"ok": True, "output": out}
    if _is_not_activated(err):
        return {
            "ok": False,
            "error": "not_activated",
            "hint": NOT_ACTIVATED_HINT,
            "stderr": err[-1000:],
        }
    return {
        "ok": False,
        "returncode": proc.returncode,
        "stderr": err[-2000:],
        "stdout": out[-2000:],
    }


def wolfram_status() -> dict:
    wls = wolframscript_path()
    if not os.path.isfile(wls):
        return {
            "ok": False,
            "status": "not_found",
            "path": wls,
            "hint": "Set WOLFRAM_MCP_WOLFRAMSCRIPT to the wolframscript.exe path.",
        }
    proc = _run([wls, "-version"], 30)
    if proc is None:
        return {"ok": False, "status": "timeout", "path": wls}
    out = (proc.stdout or "").strip()
    err = (proc.stderr or "").strip()
    if _is_not_activated(err):
        return {
            "ok": False,
            "status": "not_activated",
            "version": out or None,
            "hint": NOT_ACTIVATED_HINT,
        }
    return {"ok": True, "status": "ready", "version": out or err or None, "path": wls}


TOOLS = [
    {
        "name": "wolfram_eval",
        "description": (
            "Evaluate Wolfram Language code with the local Wolfram Engine "
            "(wolframscript). Returns stdout of the evaluation. Fails with "
            "'not_activated' if the engine has no license yet."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "code": {
                    "type": "string",
                    "description": "Wolfram Language code, e.g. 'N[Pi, 50]'",
                },
                "timeout_seconds": {
                    "type": "integer",
                    "description": "Timeout in seconds (default 120).",
                },
            },
            "required": ["code"],
        },
    },
    {
        "name": "wolfram_status",
        "description": (
            "Check whether wolframscript exists and whether the Wolfram "
            "Engine is activated. Cheap; runs 'wolframscript -version'."
        ),
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def send(obj: dict) -> None:
    sys.stdout.write(json.dumps(obj, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def handle(msg: dict) -> None:
    method = msg.get("method")
    rid = msg.get("id")
    if method == "initialize":
        requested = (msg.get("params") or {}).get("protocolVersion", "2024-11-05")
        send({
            "jsonrpc": "2.0",
            "id": rid,
            "result": {
                "protocolVersion": requested,
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "wolfram-mcp", "version": "0.2.0"},
            },
        })
    elif method == "tools/list":
        send({"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}})
    elif method == "tools/call":
        params = msg.get("params") or {}
        name = params.get("name")
        args = params.get("arguments") or {}
        if name == "wolfram_eval":
            res = eval_wolfram(
                args.get("code", ""), int(args.get("timeout_seconds", 120))
            )
        elif name == "wolfram_status":
            res = wolfram_status()
        else:
            res = {"ok": False, "error": f"unknown tool: {name}"}
        send({
            "jsonrpc": "2.0",
            "id": rid,
            "result": {
                "content": [{"type": "text", "text": json.dumps(res, ensure_ascii=False)}],
                "isError": not res.get("ok", False),
            },
        })
    elif method == "ping":
        send({"jsonrpc": "2.0", "id": rid, "result": {}})
    elif rid is not None:
        send({
            "jsonrpc": "2.0",
            "id": rid,
            "error": {"code": -32601, "message": f"method not found: {method}"},
        })


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        handle(msg)


if __name__ == "__main__":
    main()
