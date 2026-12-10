"""diag_llm_api.py — S2@13/54 (9-stelliger Bruch) ueber den LLM-API-Endpunkt
(anderer Interpreter als v2/query). Wenn er WL-Code vollstaendig ausfuehrt,
bekommen wir 30-stelligen Output und C4b bleibt bei tol 1e-12.
"""
import sys
from wolfram_check4_registerbreite import q_sum
from wolfram_mcp_server import wa_llm

def main():
    code = q_sum(119, "768822847/108000000", "169/2916")
    print(f"Query ({len(code)} Zeichen)")
    r = wa_llm(code)
    if not r.get("ok"):
        print(f"FEHLER: {r.get('error')}")
        return 1
    text = r["text"]
    print(text[:600])
    return 0

if __name__ == "__main__":
    sys.exit(main())
