#!/usr/bin/env python3
r"""Minimaler Wolfram-MCP-Server (stdio, Newline-delimited JSON-RPC 2.0).

v0.3.0 (10.12.2026): API-Schiene fertig — die Wolfram|Alpha-APIs laufen mit
einem AppID (Benutzer-Umgebungsvariable WOLFRAM_APP_ID) und brauchen KEINE
lokale Aktivierung, keinen Container und keine Wolfram Cloud. Das ist der
erste voll funktionierende Wolfram-Weg des Projekts (Diagnose des lokalen
Blocks: README.md, Legacy-Auth von WolframScript 1.14.0/Engine 15.0).

Werkzeuge:

  wolfram_status    Lokaler Engine-Status + API-Key-Präsenz (Key wird nie
                    offengelegt, nur Länge und Fundort).
  wolfram_eval      Wolfram-Language-Code über lokales wolframscript
                    (BLOCKIERT bis zur Aktivierung; bleibt unverändert).
  wolfram_wa_query  Full Results API (v2/query): strukturierte Pods mit
                    plaintext, podstate (z. B. More+digits), units,
                    reinterpret, Timeouts, Assumptions.
  wolfram_wa_short  Short Answers API (v1/result): eine Zeile Antworttext.
  wolfram_wa_llm    LLM API (www.wolframalpha.com/api/v1/llm-api):
                    für LLM aufbereiteter Text mit Result und Website-Link.

Key-Handling: WOLFRAM_APP_ID aus der Prozess-Umgebung; fehlt sie (neue
Prozesse erben Benutzer-Env erst nach Neuanmeldung), wird der Wert per
PowerShell aus dem Benutzer-Scope gelesen. Der Key wird NIE ausgegeben,
nie in Antworten/URLs zurückgeschickt (recalculate-URLs werden redigiert).

PRÄZISIONSFALLE: W|A rundet N[expr, k] auf die signifikanten Stellen der
EINGABE — Konstanten immer als exakte Brüche senden (0.617530 -> 61753/100000).

Registrierung (Vibe, ~/.vibe/config.toml) und Codex siehe README.md.
Nur Standardbibliothek, kein SDK.
"""

import json
import os
import subprocess
import sys
import urllib.parse
import urllib.request

# =====================================================================
# Lokaler Engine-Teil (unverändert gegenüber v0.2.0)
# =====================================================================

DEFAULT_WOLFRAMSCRIPT = (
    r"C:\Program Files\Wolfram Research\Wolfram Engine\15.0\wolframscript.exe"
)

NOT_ACTIVATED_HINT = (
    "Wolfram Engine is NOT activated. Fix (one-time, interactive -- the "
    "Wolfram ID password and activation key are user secrets and must not "
    "be typed by an agent): run 'wolframscript -activate' (or "
    "'wolframscript -activate <activation-key>' with the key from "
    "https://user.wolfram.com) in a normal terminal as the same user. Free "
    "Engine allows only 2 activations per Wolfram ID. See README.md. "
    "NOTE: until then, use wolfram_wa_query / wolfram_wa_short / "
    "wolfram_wa_llm -- the Wolfram|Alpha API works without activation."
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


def local_status() -> dict:
    wls = wolframscript_path()
    if not os.path.isfile(wls):
        return {"status": "not_found", "path": wls}
    proc = _run([wls, "-version"], 30)
    if proc is None:
        return {"status": "timeout", "path": wls}
    out = (proc.stdout or "").strip()
    err = (proc.stderr or "").strip()
    if _is_not_activated(err):
        return {
            "status": "not_activated",
            "version": out or None,
            "hint": NOT_ACTIVATED_HINT,
        }
    return {"status": "ready", "version": out or err or None, "path": wls}


# =====================================================================
# API-Teil (Wolfram|Alpha mit AppID — seit 10.12.2026 verifiziert)
# =====================================================================

WA_BASE = "https://api.wolframalpha.com"
WA_LLM = "https://www.wolframalpha.com/api/v1/llm-api"

_KEY_CACHE = {"key": None, "source": None}


def read_appid() -> str:
    """AppID aus Prozess-Env; Fallback: PowerShell Benutzer-Scope.

    Der Key wird ausschließlich intern gehalten und niemals in Antworten
    oder Logs ausgegeben.
    """
    if _KEY_CACHE["key"]:
        return _KEY_CACHE["key"]
    key = os.environ.get("WOLFRAM_APP_ID", "").strip().strip("\"' ")
    source = "env"
    if not key:
        try:
            proc = subprocess.run(
                ["powershell.exe", "-NoProfile", "-Command",
                 "[Environment]::GetEnvironmentVariable("
                 "'WOLFRAM_APP_ID','User')"],
                capture_output=True, text=True, timeout=30,
                stdin=subprocess.DEVNULL,
            )
            key = (proc.stdout or "").strip().strip("\"' ")
            source = "user_registry"
        except Exception:
            key = ""
    _KEY_CACHE["key"] = key or ""
    _KEY_CACHE["source"] = source if key else None
    return _KEY_CACHE["key"]


def _redact(text: str, key: str) -> str:
    if key and text:
        return text.replace(key, "REDACTED")
    return text


def _http_get(url: str, timeout_seconds: float):
    req = urllib.request.Request(
        url, headers={"User-Agent": "wolfram-mcp/0.3.0 (project tool)"}
    )
    with urllib.request.urlopen(req, timeout=timeout_seconds) as r:
        return r.status, r.read().decode("utf-8", errors="replace")


def api_status() -> dict:
    key = read_appid()
    if not key:
        return {
            "status": "no_key",
            "hint": "Set the user environment variable WOLFRAM_APP_ID "
                    "(Wolfram|Alpha AppID from developer.wolframalpha.com).",
        }
    return {"status": "ready", "key_len": len(key), "key_source": _KEY_CACHE["source"]}


def _wa_error(http_code: int, body: str) -> dict:
    b = (body or "")[:500]
    if http_code in (401, 403):
        return {"ok": False, "error": "invalid_appid", "http": http_code, "body": b}
    if http_code == 501:
        return {"ok": False, "error": "cannot_interpret", "http": http_code, "body": b}
    return {"ok": False, "error": "http_error", "http": http_code, "body": b}


def wa_query(input_str: str, podstate=None, units=None, reinterpret=None,
             ignorecase=None, scan_timeout=None, pod_timeout=None,
             assumption=None, max_pods=None, timeout_seconds: float = 60.0) -> dict:
    """Full Results API (v2/query) — strukturierte Pods mit plaintext."""
    key = read_appid()
    if not key:
        return api_status() | {"ok": False}
    params = {"appid": key, "input": input_str, "output": "JSON"}
    if podstate:
        params["podstate"] = podstate
    if units:
        params["units"] = units
    if reinterpret is not None:
        params["reinterpret"] = "true" if reinterpret else "false"
    if ignorecase is not None:
        params["ignorecase"] = "true" if ignorecase else "false"
    if scan_timeout:
        params["scan_timeout"] = str(scan_timeout)
    if pod_timeout:
        params["pod_timeout"] = str(pod_timeout)
    if assumption:
        for i, a in enumerate(assumption):
            params[f"assumption_{i}"] = a if str(a).startswith("*") else f"*{a}"
    url = WA_BASE + "/v2/query?" + urllib.parse.urlencode(params)
    try:
        code, body = _http_get(url, timeout_seconds)
    except urllib.error.HTTPError as exc:
        return _wa_error(exc.code, exc.read().decode("utf-8", "replace"))
    except Exception as exc:
        return {"ok": False, "error": f"request_failed: {exc}"}

    if code != 200:
        return _wa_error(code, body)
    try:
        qr = json.loads(body)["queryresult"]
    except Exception as exc:
        return {"ok": False, "error": f"bad_json: {exc}", "body": body[:500]}
    if not qr.get("success"):
        return {
            "ok": False,
            "error": "query_failed",
            "detail": qr.get("error"),
            "msg": qr.get("msg"),
            "didyoumeans": qr.get("didyoumeans"),
        }

    pods = []
    for p in qr.get("pods", [])[: (max_pods or None) or len(qr.get("pods", []))]:
        texts, n_img = [], 0
        for sp in p.get("subpods", []):
            pt = (sp.get("plaintext") or "").strip()
            if pt:
                texts.append(pt)
            elif sp.get("img"):
                n_img += 1
        entry = {
            "title": p.get("title"),
            "scanner": p.get("scanner"),
            "plaintext": texts,
        }
        if n_img:
            entry["image_subpods"] = n_img
        pods.append(entry)
    out = {
        "ok": True,
        "input": input_str,
        "success": True,
        "numpods": qr.get("numpods"),
        "timing": qr.get("timing"),
        "pods": pods,
    }
    warns = qr.get("warnings") or []
    if warns:
        out["warnings"] = [
            w.get("text") or w.get("word") or str(w)[:200] for w in warns
        ]
    if qr.get("assumptions"):
        out["assumptions"] = [
            a.get("text") or str(a)[:200] for a in qr["assumptions"].values()
        ] if isinstance(qr["assumptions"], dict) else [
            a.get("text") or str(a)[:200] for a in qr["assumptions"]
        ]
    if qr.get("recalculate"):
        out["recalculate"] = _redact(qr["recalculate"], key)
    return out


def wa_short(input_str: str, timeout_seconds: float = 60.0) -> dict:
    """Short Answers API (v1/result) — eine Zeile Antworttext."""
    key = read_appid()
    if not key:
        return api_status() | {"ok": False}
    params = {"appid": key, "input": input_str}
    url = WA_BASE + "/v1/result?" + urllib.parse.urlencode(params)
    try:
        code, body = _http_get(url, timeout_seconds)
    except urllib.error.HTTPError as exc:
        return _wa_error(exc.code, exc.read().decode("utf-8", "replace"))
    except Exception as exc:
        return {"ok": False, "error": f"request_failed: {exc}"}
    if code != 200:
        return _wa_error(code, body)
    return {"ok": True, "input": input_str, "answer": body.strip()}


def wa_llm(input_str: str, timeout_seconds: float = 60.0) -> dict:
    """LLM API — für LLM-Ingestion aufbereiteter Text."""
    key = read_appid()
    if not key:
        return api_status() | {"ok": False}
    params = {"appid": key, "input": input_str}
    url = WA_LLM + "?" + urllib.parse.urlencode(params)
    try:
        code, body = _http_get(url, timeout_seconds)
    except urllib.error.HTTPError as exc:
        return _wa_error(exc.code, exc.read().decode("utf-8", "replace"))
    except Exception as exc:
        return {"ok": False, "error": f"request_failed: {exc}"}
    if code != 200:
        return _wa_error(code, body)
    return {"ok": True, "input": input_str, "text": _redact(body.strip(), key)}


# =====================================================================
# MCP-Grid
# =====================================================================

TOOLS = [
    {
        "name": "wolfram_status",
        "description": (
            "Status check: local Wolfram Engine (wolframscript, likely "
            "not activated) AND the Wolfram|Alpha API key (WOLFRAM_APP_ID). "
            "Cheap, no network call. If api.status is 'ready', prefer the "
            "wolfram_wa_* tools."
        ),
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "wolfram_eval",
        "description": (
            "Evaluate Wolfram Language code with the LOCAL Wolfram Engine "
            "(wolframscript). Requires activation; fails with 'not_activated' "
            "otherwise. Until activated, use wolfram_wa_query for "
            "computations. Returns stdout of the evaluation."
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
        "name": "wolfram_wa_query",
        "description": (
            "Full Wolfram|Alpha query (Full Results API, v2/query). Returns "
            "structured pods (title + plaintext) for a free-form input or "
            "math expression. TIP: send constants as EXACT rationals "
            "(61753/100000, not 0.617530) -- results are rounded to the "
            "input's significant digits; use podstate "
            "'2@DecimalApproximation__More+digits' for more digits."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "input": {"type": "string",
                          "description": "Query or math expression, e.g. "
                                         "'N[Cosh[2*61753/100000],15]'"},
                "podstate": {"type": "string",
                             "description": "Pod state change, e.g. "
                                            "'2@DecimalApproximation__More+digits'"},
                "units": {"type": "string",
                          "enum": ["metric", "nonmetric"]},
                "reinterpret": {"type": "boolean"},
                "ignorecase": {"type": "boolean"},
                "scan_timeout": {"type": "number",
                                 "description": "Scan stage seconds (default 3.0)"},
                "pod_timeout": {"type": "number",
                                "description": "Per-pod format seconds (default 4.0)"},
                "assumption": {"type": "array",
                               "items": {"type": "string"},
                               "description": "Assumption codes from a previous "
                                              "query, e.g. '*C.PI-_*NamedQuantity'"},
                "max_pods": {"type": "integer",
                             "description": "Client-side truncation of the pod list"},
            },
            "required": ["input"],
        },
    },
    {
        "name": "wolfram_wa_short",
        "description": (
            "Short Answers API (v1/result): returns ONE line of plain text "
            "answer, no pods. Best for quick numeric checks like '2+2' or "
            "'N[Sqrt[2],10]'."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "input": {"type": "string"},
            },
            "required": ["input"],
        },
    },
    {
        "name": "wolfram_wa_llm",
        "description": (
            "LLM API: Wolfram|Alpha answer pre-formatted for LLM ingestion "
            "(Input interpretation, Result, assumptions, website link). "
            "Good when the plain numeric result is not enough."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "input": {"type": "string"},
            },
            "required": ["input"],
        },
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
                "serverInfo": {"name": "wolfram-mcp", "version": "0.3.0"},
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
            res = {"ok": True, "local": local_status(), "api": api_status()}
        elif name == "wolfram_wa_query":
            res = wa_query(
                args.get("input", ""),
                podstate=args.get("podstate"),
                units=args.get("units"),
                reinterpret=args.get("reinterpret"),
                ignorecase=args.get("ignorecase"),
                scan_timeout=args.get("scan_timeout"),
                pod_timeout=args.get("pod_timeout"),
                assumption=args.get("assumption"),
                max_pods=args.get("max_pods"),
                timeout_seconds=float(args.get("timeout_seconds", 60)),
            )
        elif name == "wolfram_wa_short":
            res = wa_short(args.get("input", ""),
                           timeout_seconds=float(args.get("timeout_seconds", 60)))
        elif name == "wolfram_wa_llm":
            res = wa_llm(args.get("input", ""),
                         timeout_seconds=float(args.get("timeout_seconds", 60)))
        else:
            res = {"ok": False, "error": f"unknown tool: {name}"}
        send({
            "jsonrpc": "2.0",
            "id": rid,
            "result": {
                "content": [{"type": "text",
                             "text": json.dumps(res, ensure_ascii=False)}],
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
