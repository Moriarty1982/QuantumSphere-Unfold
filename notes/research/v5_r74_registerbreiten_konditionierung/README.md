# v5-r74 — Registerbreiten-Konditionierung (k811, Punkt 128)

## Ergebnis in einem Satz

Die Registerbreiten-Konditionierung am dokumentierten Leiterende — g(ε) = B(119, ε) − 1 — liefert genau EINEN Vorzeichenwechsel bei ε* = 0.240736559995722 (B(119, ε*) = 1.00000000000, g = 1.8e-15), g(ε) monoton wachsend; η_Ruhe(ε*) ∈ [1.325444403, 1.329695676), Mitte 1.327570040, am oberen Rand des k810-Ruhefensters — ein wohldefinierter ε-Kandidat ohne strukturelle Identifikation (keine dokumentierte Skala); OP1 bleibt offen, ε* als Menü-Kandidat gebucht.

## Auftrag

„Weiter“ nach k810 — dritte, strukturell andere Stufe-3-Route (nach k809 „Ruhen am Ziel“ = geleert und Z1/N_gate = offen): Konditionalisierung am dokumentierten Leiterende N_MAX = 120 statt am Ziel. Am 10.12.2026 gerechnet; Vorab-Notiz vor dem Lauf committed.

## Methode/Skripte

- Skript: `notes/research/op_stelle_aufbau_2026_12_09/k811_registerbreite.py`, Protokoll `run/k811_out.txt`.
- Vorab-Notiz: `notes/research/op_stelle_aufbau_2026_12_09/Vorab_k811_registerbreite.md` — **vor** dem Lauf committed (Commit `46e45982`).
- Setup: g(ε) = B(119, ε) − 1; EXAKT-Methode wie k808/k809/k810 (Spaltensummen an den Eintrittspunkten, A_b analytisch, dps 50, keine Imports); Scan 25 lineare ε-Punkte in [4γ_L/(120+τ), ε*_b] + Bisektion (tol ε 1e-12).
- Anker (6/6 PASS): V1a B(15, ½) = 0.943830104315, V1b B(8, 1) = 0.926750202388 (≤ 4.3e-9); V2 B(119, 0.2) = 0.999107511088 (k810-Link); V3 A_b-Identität ≤ 3.7e-26.

## Ergebnis

- **Hauptergebnis:** Genau EIN Vorzeichenwechsel, g(ε) monoton wachsend: **ε* = 0.240736559995722** (B(119) = 1.00000000000, g = 1.8e-15); η_Ruhe(ε*) ∈ [1.325444403, 1.329695676), Mitte **1.327570040** — am oberen Rand des k810-Ruhefensters.
- **Urteil:** Die Route „Leiterende“ ist anders als k809s Ziel-Route NICHT leer — wohldefinierter ε-Kandidat, aber ohne strukturelle Identifikation (nächste ε-Skala ½, |diff| 0.259; nächste η-Skala π·x_t/2, |diff| 0.485; Look-elsewhere 1 × 10 Skalen). OP1 bleibt offen; ε* als Menü-Kandidat gebucht.
- **Q3:** Schwellenfamilie ε_n = 4γ_L/(n+τ), bester n = 16: ε_16 = 0.4881276 (0.0119 zu ½).
- **Randnotiz:** k809 zitiert ε_lo als 0.062538, Formelwert 0.0625317 (Rundungsartefakt, kein Anker).
- **Wolfram-Schiene dieser Session** (separate Commits `1262ff23`, `3946032a`, `c0e407a8`, `5f0b53f0`): W|A-API-Durchbruch mit WOLFRAM_APP_ID (Benutzer-Env), MCP v0.3.0 fertig (5 Werkzeuge), Nachrechnungen 6/6 (k807-Konstanten) + 2/2 (B-Anker, 12-stellig exakt) + 12/12 (S1-Anker + beide Ruhekarte-Kreuzungen) PASS — Wolfram-Merkzettel k808–k810 vollständig nachgeholt; CAG (beliebiger WL-Code) weiterhin 401. Dazu die ε*-Querverifikation als check4 6/6 PASS (dreibeinige Klammer: B(119, 6/25) < 1 < B(119, 1/4), C4a B(119, 13/54) = 1.00000007538143 > 1 → ε* ∈ (6/25, 13/54); tools/wolfram-mcp/README.md „Vierte Runde“).

## Buchführung

- Keine Vorhersage berührt, Register v5.12.0 unverändert.
- Seed-Liste unverändert: 6 Zahlen, 1 Bit, 8 Settings (maschineninterne Runde).
- OP1–OP5, C5, C6/T2 offen; OP1 bleibt offen, ε* als Menü-Kandidat gebucht.
- Sch.REG.chk(v5-r74) = (1, 1, 0) — Status erfasst; exakte Methode SymPy dps 50, ε* dreibeinig (Python-Floats, SymPy, Wolfram-API); kein Datenvergleich.
- Guard-Bilanz: kein Guard verbraucht; R_glob^(v5-r74,+) = (0, 1, 1, 1, 1), Γ_guard = (1, 1, 1, 1, 1), β₄ = 1/256 unverbraucht.

## Guards

- Append-only: Diese Notiz schreibt keine frühere Notiz und keinen früheren Layer um.
- Quellen: llm/Uebergabe.md (Eintrag v5-r74), op_stelle-README (Nachtrag v5-r74), Vorab_k811 (Commit 46e45982), Protokoll run/k811_out.txt; tools/wolfram-mcp/README.md (erste bis vierte Runde).
- Keine Zahl übernommen, die nicht in Uebergabe, Vorab-Notiz oder Protokoll steht; keine neuen H-/k-/Punkt-Nummern. Die Randnotiz zur k809-Grenze ist als Rundungsartefakt gekennzeichnet (kein Anker).
- Konditionalisierung am Leiterende, kein Fit; ε* ist ein Kandidat ohne strukturelle Identifikation (Look-elsewhere 1 × 10 Skalen).
- Kein Vergleich mit Daten.
