"""Check ask_qam over MCP stdio with a loopback Ollama stub, or use --live."""

import argparse
import asyncio
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

HERE = Path(__file__).resolve().parent
QUESTION = "Was sagt H227-sum-mnu über die Neutrinomassen?"
STUB_ANSWER = "Die Quelle H227 nennt eine bedingte Vorhersage."


class OllamaStub(BaseHTTPRequestHandler):
    requests = []

    def log_message(self, format, *args):
        pass

    def do_POST(self):
        request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.requests.append((self.path, request))
        if request["model"] == "missing":
            self.send_error(404)
            return
        answer = json.dumps({"answer": STUB_ANSWER})
        reason = "length" if request["model"] == "partial" else "stop"
        response = json.dumps({"done": True, "done_reason": reason, "message": {"content": answer}}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(response)


async def ask(session, question, version="v5.8.0"):
    response = await session.call_tool("ask_qam", {"question": question, "companion_version": version})
    assert not getattr(response, "is_error", getattr(response, "isError", False)), response
    data = getattr(response, "structured_content", getattr(response, "structuredContent", None))
    data = data or json.loads(response.content[0].text)
    return data.get("result", data)


async def check(env, *, live=False, missing=False):
    with TemporaryDirectory() as cwd:
        params = StdioServerParameters(
            command=sys.executable, args=["-B", str(HERE / "qam_local_llm_server.py")], cwd=cwd, env=env
        )
        async with stdio_client(params) as (reader, writer):
            async with ClientSession(reader, writer) as session:
                await session.initialize()
                assert {tool.name for tool in (await session.list_tools()).tools} == {"ask_qam"}
                answer = await ask(session, QUESTION)
                assert answer["status"] == ("model_unavailable" if missing else "answered"), answer
                assert answer["boot"]["status"] == "register_only", answer
                assert answer["boot"]["kernel"] == "kernel-v5", answer
                assert len(answer["boot"]["kernel_hash"]) == 64, answer
                assert answer["sources"][0]["id"] == "H227-sum-mnu", answer
                assert answer["sources"][0]["qam_claim_hash"] == "DCB1D57D1BAD516D438940385D3DD782", answer
                if missing:
                    return
                if live:
                    print(json.dumps(answer, ensure_ascii=True))
                    return
                assert answer["answer"] == STUB_ANSWER, answer
                old = await ask(session, "r67.P", "v5.6.0")
                assert old["status"] == "answered" and "r67.P" in old["kernel_entries"], old
                assert old["boot"]["kernel"] == "kernel-v1" and old["boot"]["status"] == "verified", old
                traced = await ask(session, QUESTION, "v5.7.0")
                assert "H227-sum-mnu" in traced["boot"]["traces"], traced
                assert (await ask(session, "zxqvvunmatched"))["status"] == "no_evidence"
                assert (await ask(session, QUESTION, "v5.1.0"))["status"] == "verification_failed"
                assert (await ask(session, " " * 10))["status"] == "invalid_request"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="use the configured local Ollama server")
    if parser.parse_args().live:
        env = {key: os.environ[key] for key in ("QSC_OLLAMA_MODEL", "QSC_OLLAMA_PORT") if key in os.environ}
        asyncio.run(check(env, live=True))
        return
    with ThreadingHTTPServer(("127.0.0.1", 0), OllamaStub) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        env = {"QSC_OLLAMA_PORT": str(server.server_port), "QSC_OLLAMA_MODEL": "qwen3:4b"}
        try:
            asyncio.run(check(env))
            asyncio.run(check({**env, "QSC_OLLAMA_MODEL": "missing"}, missing=True))
            asyncio.run(check({**env, "QSC_OLLAMA_MODEL": "partial"}, missing=True))
        finally:
            server.shutdown()
            thread.join()
    assert len(OllamaStub.requests) == 5, OllamaStub.requests
    path, request = OllamaStub.requests[0]
    context = json.loads(request["messages"][1]["content"])
    assert path == "/api/chat" and request["stream"] is False
    assert request["format"]["required"] == ["answer"]
    assert context["boot"]["status"] == "register_only", context["boot"]
    assert context["sources"][0]["id"] == "H227-sum-mnu"
    assert request["options"]["num_predict"] == 220
    print("ask_qam stdio: evidence, version pin, unavailable model, and truncated answer checks passed")


if __name__ == "__main__":
    main()
