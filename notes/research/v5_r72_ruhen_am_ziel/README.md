# v5-r72 — Ruhen am Ziel (k809, Punkt 126)

## Ergebnis in einem Satz

Die konditionale Ruhe-Bedingung B(n_z(ε), ε) = 1 im Zielintervall wird für kein ε des dokumentierten Bereichs erfüllt — kein Vorzeichenwechsel von B − 1 über 115 Zweige und 7 Stützstellen (805 Punkte), B(n_z(ε), ε) ∈ [0.8812, 0.9884] — die Ruhe-Route von Stufe 3 leeret, ε wird durchs Ruhen nicht bestimmt.

## Auftrag

Stufe 3 des k806-Urteils, Route „Ruhen“: die Bestimmung von ε über die konditionale Schließungsbedingung B(n_z(ε), ε) = 1 im Zielintervall (kein Fit, η_t geht nur als Ort der Bedingung ein). Am 10.12.2026 gescannt; Vorab-Notiz vor dem Lauf committed. Hauptergebnis negativ.

## Methode/Skripte

- Skript: `notes/research/op_stelle_aufbau_2026_12_09/k809_ruhen_am_ziel.py`, Protokoll `run/k809_out.txt`.
- Vorab-Notiz: `notes/research/op_stelle_aufbau_2026_12_09/Vorab_k809_ruhen_am_ziel.md` — **vor** dem Lauf committed (Commit `b9802ec7`).
- Konditionale Frage (kein Fit): für welches ε gilt B(n_z(ε), ε) = 1 im Zielintervall; Zweige n = 5 bis 119, ε ∈ (0.062538, ε_b*], mit n_z(ε) = ⌊4·γ_L/ε − τ⌋, τ = τ₀/π = −0.719562; 7 Stützstellen pro Zweig, Bisektion, wo ein Vorzeichenwechsel erscheint.
- EXACT-Methode wie k808 (Spaltensummen an den Eintrittspunkten, fallender Schritt analytisch, dps 50), SymPy, keine Imports aus k806–k808.
- Anker (9/9 PASS): die k808-korrigierten Referenzen B(15, ½) = 0.94383010 und B(8, 1) = 0.92675020 reproduziert (≤ 4.3e-9); die Zweig-Kanten n_z(½) = 15, n_z(1) = 8, n_z(ε_b*) = 5; A_b analytisch = Paar-Term am Eintritt (≤ 4.1e-25).

## Ergebnis

- **Hauptergebnis negativ:** Kein Vorzeichenwechsel von B − 1 über 115 Zweige × 7 Stützstellen (805 Punkte; die Bisektionen bleiben leer). B(n_z(ε), ε) ∈ [0.8812, 0.9884]: die Kaskade ruht für kein ε des dokumentierten Bereichs am Ziel; der Füllzustand am Ziel ist unabhängig von ε.
- **Lesung und Grenzen:** Die Ruhe-Route von Stufe 3 selektiert kein ε; die Bombe ruht zuerst bei η ≈ 1.2–1.4 (k808), nie am Ziel. OP1 bleibt über beide dokumentierten Stufe-3-Routen offen: die N_gate-Zählung gegen die I4-Leiter x·u = u_R (Z1 offen, `i4_registerbreite.md`) und das Ruhen (hier geleert). Die Bestimmung von ε braucht eine andere Bedingung.
- Grenzen: Doppel-Treffer unterhalb der Zellauflösung (Zellbreiten ca. 2e-6 bis 3.5e-2 in ε) sind nicht ausgeschlossen, aber ohne strukturellen Grund; die Zweige n = 3, 4 (ε > ε_b*) liegen außerhalb des dokumentierten Variant-b-Kontexts; N_MAX = 120.
- Randnotiz (in k811 dokumentiert): Die untere Bereichsgrenze ist in k809 als 0.062538 zitiert, der Formelwert 4γ_L/(120 + τ) = 0.0625317 weicht um 6e-6 ab (Rundungsartefakt im k809-Text, kein Anker betroffen).

## Buchführung

- Keine Vorhersage berührt, Register v5.12.0 unverändert.
- Seed-Liste unverändert: 6 Zahlen, 1 Bit, 8 Settings (maschineninterne Runde).
- OP1–OP5, C5, C6/T2 offen; OP1 offen über beide dokumentierten Stufe-3-Routen (N_gate/Z1 offen, Ruhen geleert).
- Sch.REG.chk(v5-r72) = (1, 1, 0) — Status erfasst; exakte Methode SymPy dps 50, später in Wolfram nachverifiziert (check3); kein Datenvergleich.
- Guard-Bilanz: kein Guard verbraucht; R_glob^(v5-r72,+) = (0, 1, 1, 1, 1), Γ_guard = (1, 1, 1, 1, 1), β₄ = 1/256 unverbraucht.

## Guards

- Append-only: Diese Notiz schreibt keine frühere Notiz und keinen früheren Layer um.
- Quellen: llm/Uebergabe.md (Eintrag v5-r72), op_stelle-README (Nachtrag v5-r72), Vorab_k809 (Commit b9802ec7), Protokoll run/k809_out.txt.
- Keine Zahl übernommen, die nicht in Uebergabe, Vorab-Notiz oder Protokoll steht; keine neuen H-/k-/Punkt-Nummern. Die Randnotiz zur unteren Bereichsgrenze ist als solche gekennzeichnet (k811-dokumentiert, kein Anker betroffen).
- Konditionaler Scan ohne Fit; η_t geht nur als Ort der Bedingung ein; 7 Stützstellen pro Zweig, Bisektion nur bei Vorzeichenwechsel (keiner erschienen).
- Kein Vergleich mit Daten.
