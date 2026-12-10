# v5-r76 — Asymptotik des Ziel-Füllstands (k813, Punkt 130)

## Ergebnis in einem Satz

Über die Leitergrenze hinaus (g_n = B(n, 4γ_L/(n+τ)) für n = 119..1250, maschinenintern) fällt das Defizit als 1 − g_n ≈ 1.010408·n^(−0.9332) mit R² = 0.999851 (42 Punkte), g_n steigt monoton weiter (0.990549 bei n = 150, 0.997521 bei n = 630, 0.998724 bei n = 1250, Abstand zu 1 noch 1.28e-3) — Urteil Alternative (i): g_n → 1 nur asymptotisch, k812s strukturelle Leere wird asymptotisch begründet (die Schranke 0.9885 ist ein Endlichkeits-Effekt von N_MAX = 120); OP1 bleibt offen.

## Auftrag

„Weiter“ nach k812 (`2cd17e29`) — Öffnen der dort notierten Grenze n > N_MAX: g_n = B(n, 4γ_L/(n+τ)) für n = 119..1250 (maschinenintern, keine physikalische Behauptung über Rungs > 120). Am 10.12.2026 gerechnet; Vorab-Notiz vor dem Lauf committed.

## Methode/Skripte

- Skript: `notes/research/op_stelle_aufbau_2026_12_09/k813_zielfuellung_asymptotik.py`, Protokoll `run/k813_zielfuellung_asymptotik_out.txt`.
- Vorab-Notiz: `notes/research/op_stelle_aufbau_2026_12_09/Vorab_k813_zielfuellung_asymptotik.md` — **vor** dem Lauf committed (Commit `38ca7e50`).
- Setup: An ε_n = 4γ_L/(n+τ) gilt exakt x_n = γ_L (η_e(n) = η_t, m_n = γ_L) — die Zielfüllung genau am k812-Zweigrand, kein freier Parameter. EXAKT-Methode wie k808–k812 (dps 50, keine Imports); Brücke n = 119..150 + geometrische Stichprobe {160 … 1250}.
- Anker (11/11 PASS): V1a g_119 = 0.988402570270 (k812, ≤ 5e-9), V1b g_5 = 0.904131071, V2 B(119, 0.2) (k811-Link), V3 A_b-Identität ≤ 1e-20, V4 Eintrittsfähigkeit bis n = 1250.

## Ergebnis

- **Hauptergebnis:** **1 − g_n ≈ 1.010408 · n^(−0.9332)**, R² = 0.999851 (42 Punkte); g_n monoton weiter: 0.990549 (n = 150), 0.997521 (n = 630), 0.998724 (n = 1250, Abstand zu 1 noch 1.28e-3). Lokale Steigungen 0.878 → 0.975 — effektives α nähert sich 1 von unten, kein reines 1/n.
- **Q3:** c = 1.010408 nächst bei Skala 1 (|diff| 0.0104), aber α-Bias macht c ill-defined (n(1 − g_n) wächst 1.38 → 1.59) — **keine Skalen-Identifikation**.
- **Urteil (Alternative (i)):** **g_n → 1** — k812s strukturelle Leere wird asymptotisch begründet: für jede ENDLICHE dokumentierte Leiter bleibt „Ruhen am Ziel“ unerreichbar; die Schranke 0.9885 ist ein Endlichkeits-Effekt von N_MAX = 120. OP1 bleibt offen.

## Buchführung

- Keine Vorhersage berührt, Register v5.12.0 unverändert.
- Seed-Liste unverändert: 6 Zahlen, 1 Bit, 8 Settings (maschineninterne Runde).
- OP1–OP5, C5, C6/T2 offen; OP1 bleibt offen.
- Sch.REG.chk(v5-r76) = (1, 1, 0) — Status erfasst; exakte Methode SymPy dps 50, später in Wolfram nachverifiziert (check5); kein Datenvergleich.
- Guard-Bilanz: kein Guard verbraucht; R_glob^(v5-r76,+) = (0, 1, 1, 1, 1), Γ_guard = (1, 1, 1, 1, 1), β₄ = 1/256 unverbraucht.

## Guards

- Append-only: Diese Notiz schreibt keine frühere Notiz und keinen früheren Layer um.
- Quellen: llm/Uebergabe.md (Eintrag v5-r76), op_stelle-README (Nachtrag v5-r76), Vorab_k813 (Commit 38ca7e50), Protokoll run/k813_zielfuellung_asymptotik_out.txt.
- Keine Zahl übernommen, die nicht in Uebergabe, Vorab-Notiz oder Protokoll steht; keine neuen H-/k-/Punkt-Nummern.
- Maschinenintern, keine physikalische Behauptung über Rungs > 120; der Rate-Fit ist über 42 Punkte gelegt (R² = 0.999851), α = 0.9332 ist Fit-Wert, keine geschlossene Form; Q3: keine Skalen-Identifikation (c ill-defined).
- Kein Vergleich mit Daten.
