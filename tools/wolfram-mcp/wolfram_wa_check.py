# -*- coding: utf-8 -*-
"""wolfram_wa_check.py — Wolfram|Alpha-Full-Results-API als Verifikationsschiene.

Läuft seit 10.12.2026 und ist der ERSTE funktionierende Wolfram-Weg des
Projekts — ohne lokale Aktivierung, ohne Container, ohne Wolfram Cloud.
Die lokale Engine (15.0/1.14.0) bleibt blockiert (Legacy-Auth, siehe
README.md "AKTUELLER BLOCKER"); dieser Weg umgeht sie vollständig.

Funktionsweise:
  - AppID aus Umgebungsvariable WOLFRAM_APP_ID (Benutzer-Scope). Ist sie im
    Prozess nicht sichtbar (neue Prozesse erben sie erst nach Neuanmeldung),
    wird sie per PowerShell aus dem Benutzer-Profil gelesen. Der Key wird
    NIEMALS ausgegeben oder geschrieben.
  - Je Check: GET api.wolframalpha.com/v2/query (output=JSON), Result-Pod
    plaintext parsen, gegen dokumentierten Sollwert + Toleranz prüfen.

PRÄZISIONSFALLE (gemessen 10.12.2026): W|A rundet N[expr, k] auf die
signifikanten Stellen der EINGABE. 0.617530 (6 s.f.) liefert deshalb nur
"1.8647". Konstanten deshalb immer als EXAKTE BRÜCHE senden (61753/100000).

Grenzen gegenüber beliebiger Wolfram-Language-Code-Ausführung (CAG):
keine eigenen Funktionsdefinitionen über mehrere Statements, keine
Spaltensummen-Protokolle — dafür Exaktwerte, geschlossene Formen, Summen,
Differentialgleichungen. Die CAG-API
(POST https://services.wolfram.com/api/cag/v1/WolframLanguageCompute)
lehnt diesen AppID bisher ab (401, getestet: raw, Bearer, Query-Param) —
vermutlich Produkt-Freischaltung im Developer Portal nötig.

Quelle der Sollwerte: notes/research/op_stelle_aufbau_2026_12_09/
k807_sympy_gegenprobe.py (dokumentierte k800-k806-Konstanten, dort 23/23
PASS gegen SymPy). Wolfram ist hier die DRITT unabhängige Implementierung.
"""

import json
import subprocess
import sys
import urllib.parse
import urllib.request

ETA = "61753/100000"  # eta_t = 0.617530 als exakter Bruch (Praezisionsfalle!)

CHECKS = [
    ("P1a gamma_L = cosh 2eta_t",
     f"N[Cosh[2*{ETA}],15]", "1.8647011", 5e-7),
    ("P1b sinh 2eta_t",
     f"N[Sinh[2*{ETA}],15]", "1.5738837584", 1e-9),
    ("P1c x_t = sech 2eta_t",
     f"N[1/Cosh[2*{ETA}],15]", "0.5362789862", 1e-9),
    ("P2 eps*_b (geschlossene Form)",
     f"N[Sqrt[2*Sinh[2*{ETA}]*Cosh[2*{ETA}]^2/(2*Sinh[2*{ETA}]+1)],20]",
     "1.6244387544037189413", 1e-9),
    ("P3a eta_min(eps=1/2) = asinh(1)/2",
     "N[ArcSinh[1]/2,15]", "0.44069", 5e-6),
    ("P3b eta_min(eps=1) = asinh(sqrt(2))/2",
     "N[ArcSinh[Sqrt[2]]/2,15]", "0.57311", 5e-6),
]


def read_appid():
    key = None
    try:
        key = subprocess.run(
            ["powershell.exe", "-NoProfile", "-Command",
             "[Environment]::GetEnvironmentVariable('WOLFRAM_APP_ID','User')"],
            capture_output=True, text=True, timeout=30).stdout.strip().strip("\"' ")
    except Exception as exc:
        print(f"Key-Lesefehler: {exc}", file=sys.stderr)
    return key or ""


def query_wa(key, code):
    q = urllib.parse.urlencode({"appid": key, "input": code, "output": "JSON"})
    with urllib.request.urlopen(
            "https://api.wolframalpha.com/v2/query?" + q, timeout=60) as r:
        return json.load(r)["queryresult"]


def result_plaintext(qr):
    for pod in qr.get("pods", []):
        if pod.get("title") == "Result":
            for sub in pod.get("subpods", []):
                if sub.get("plaintext"):
                    return sub["plaintext"]
    return None


def main():
    key = read_appid()
    if not key:
        print("KEIN KEY: WOLFRAM_APP_ID (Benutzer-Scope) nicht gefunden.")
        return 2
    print(f"key_len={len(key)} (nur Laenge, Key bleibt verborgen)")
    npass = 0
    for name, code, expected, tol in CHECKS:
        try:
            qr = query_wa(key, code)
        except Exception as exc:
            print(f"{name}: HTTP-FEHLER {exc}")
            continue
        if not qr.get("success"):
            print(f"{name}: API success=false {qr.get('error')}")
            continue
        res = result_plaintext(qr)
        if res is None:
            print(f"{name}: kein Result-Pod")
            continue
        try:
            x = float(res)
        except ValueError:
            print(f"{name}: unlesbar '{res}'")
            continue
        diff = abs(x - float(expected))
        ok = diff <= tol
        npass += ok
        print(f"{name}: wolfram={res}  erwartet={expected}  "
              f"diff={diff:.3e}  -> {'PASS' if ok else 'FAIL'} (tol {tol:.0e})")
    print(f"Ergebnis: {npass}/{len(CHECKS)} PASS")
    return 0 if npass == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
