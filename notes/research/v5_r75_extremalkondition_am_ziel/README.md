# v5-r75 — Extremalkondition am Ziel (k812, Punkt 129)

## Ergebnis in einem Satz

Die vierte Stufe-3-Route (Supremum statt Gleichheit) zeigt: g_n = B(n, 4γ_L/(n+τ)) ist streng monoton in n von 0.904131 (n = 5) bis 0.988402570 (n = 119), das Supremum inklusive Einzelpunkt liegt bei f(ε_lo) = B(120, ε_lo) = 0.988487155135 — beides < 1 (Abstand ≥ 0.0115) — damit ist k809s Route „Ruhen am Ziel“ strukturell leer, die Ziel-Routen-Familie (k809 Gleichheit + k812 Supremum) geschlossen, OP1 bleibt offen, und die ε*-Klammer von k811 erweist sich als kanonisch.

## Auftrag

„Weiter“ nach dem k811-Abschluss (ε* dreibeinig, Wolfram-Commit `c9a42b8b`) — vierte, strukturell andere Stufe-3-Route: Supremum statt Gleichheit. Am 10.12.2026 gerechnet; Vorab-Notiz vor dem Lauf committed.

## Methode/Skripte

- Skript: `notes/research/op_stelle_aufbau_2026_12_09/k812_extremum_am_ziel.py`, Protokoll `run/k812_extremum_am_ziel_out.txt`.
- Vorab-Notiz: `notes/research/op_stelle_aufbau_2026_12_09/Vorab_k812_extremum_am_ziel.md` — **vor** dem Lauf committed (Commit `4604273f`).
- Setup: f(ε) = B(n_z(ε), ε), n_z(ε) = floor(4γ_L/ε + 0.719562) (k809-Ziel-Intervall); Zweigzerlegung — k811-Monotonie pro Zweig bestätigt (0 Verletzungen über 115 Zweige × 4 Stützpunkte); jeder Zweig enthält seinen rechten Rand (η_t exakt am Eintritt, x_n = γ_L) → Zweig-Supremum = g_n = B(n, 4γ_L/(n+τ)); Zweig 5 trunkiert bei ε*_b; Einzelpunkt ε_lo. EXAKT-Methode wie k808–k811 (dps 50, keine Imports).
- Anker (10/10 PASS): V1a/V1b/V2 (k808–k810), V3 A_b-Identität, V4 Zweiggrenzen (n_z(½) = 15, n_z(1) = 8, n_z(ε*_b) = 5), V5 k811-Monotonie.
- **Randnotiz:** ε_lo liegt exakt auf der Zweiggrenze 119/120 — floor-Float liefert 119.999… → 119 (Kantenartefakt dokumentiert; Zuordnung des Einzelpunkts über x_120 = γ_L).

## Ergebnis

- **Hauptergebnis:** g_n streng monoton in n: 0.904131 (n = 5) → 0.988402570 (n = 119); Supremum inkl. Einzelpunkt: f(ε_lo) = B(120, ε_lo) = **0.988487155135**. Beide < 1, Abstand ≥ 0.0115.
- **Urteil:** k809s Route „Ruhen am Ziel“ ist **strukturell leer** — der Füllstand am Ziel erreicht 1 nirgends in der Domain; die Ziel-Routen-Familie (k809 Gleichheit + k812 Supremum) ist geschlossen. OP1 bleibt offen.
- **Q4 (Kreuzprobe):** Am k811-Kandidaten ε* ist das Ziel-Intervall (n_z = 31) zu 96,5 % voll: B(31, ε*) = 0.965125264008 — verträglich, aber unabhängig.
- **Q3′ (k811-Nachtrag):** Kettenbruch von ε* = [0; 4, 6, 2, 81, …] — 6/25 und 13/54 sind exakt die benachbarten Konvergenten; die k811/Wolfram-Klammer war kanonisch. Nächste Konvergenten 1059/4399 (2.9e-8), 1072/4453 (2.2e-8).
- **Grenze notiert:** Die Leitergrenze n > N_MAX bleibt in k812 offen und wird in k813 geöffnet → v5-r76.

## Buchführung

- Keine Vorhersage berührt, Register v5.12.0 unverändert.
- Seed-Liste unverändert: 6 Zahlen, 1 Bit, 8 Settings (maschineninterne Runde).
- OP1–OP5, C5, C6/T2 offen; OP1 bleibt offen (die Ziel-Routen-Familie ist geschlossen, ε* bleibt Menü-Kandidat).
- Sch.REG.chk(v5-r75) = (1, 1, 0) — Status erfasst; exakte Methode SymPy dps 50; kein Datenvergleich.
- Guard-Bilanz: kein Guard verbraucht; R_glob^(v5-r75,+) = (0, 1, 1, 1, 1), Γ_guard = (1, 1, 1, 1, 1), β₄ = 1/256 unverbraucht.

## Guards

- Append-only: Diese Notiz schreibt keine frühere Notiz und keinen früheren Layer um.
- Quellen: llm/Uebergabe.md (Eintrag v5-r75), op_stelle-README (Nachtrag v5-r75), Vorab_k812_extremum_am_ziel (Commit 4604273f), Protokoll run/k812_extremum_am_ziel_out.txt.
- Keine Zahl übernommen, die nicht in Uebergabe, Vorab-Notiz oder Protokoll steht; keine neuen H-/k-/Punkt-Nummern.
- Das Kantenartefakt an ε_lo (Zweiggrenze 119/120, floor-Float) ist als solches dokumentiert; die Zuordnung des Einzelpunkts läuft über x_120 = γ_L.
- Kein Vergleich mit Daten.
