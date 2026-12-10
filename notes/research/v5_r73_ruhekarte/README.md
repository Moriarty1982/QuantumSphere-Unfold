# v5-r73 — Ruhekarte (k810, Punkt 127)

## Ergebnis in einem Satz

Die Maschine hat ein Ruhe-Fenster bei η ≈ 1.14–1.32, scharf getrennt vom Ziel η_t = 0.6175 (Abstand mindestens 0.52) und an keiner dokumentierten η-Skala; η_rest(ε) gleitet mit ε glatt ab (Mittel 1.3139 → 1.1571, Spreizung 0.157), und für ε ≤ 0.2 ruht die Kaskade in der dokumentierten Leiter nirgends.

## Auftrag

Abschluss der hydrostatischen Bombe-Runden mit einer deskriptiven Karte: Wo ruht die Kaskade als Funktion von ε? Für ein Raster von zehn ε-Werten wurde am 10.12.2026 der erste Durchgang B(n, ε) = 1 entlang der Leiter gesucht (kein Fit, keine Schließungsbehauptung). Vorab-Notiz vor dem Lauf committed.

## Methode/Skripte

- Skript: `notes/research/op_stelle_aufbau_2026_12_09/k810_ruhekarte.py`, Protokoll `run/k810_out.txt`.
- Vorab-Notiz: `notes/research/op_stelle_aufbau_2026_12_09/Vorab_k810_ruhekarte.md` — **vor** dem Lauf committed (Commit `57fba849`).
- Erster Durchgang B(n, ε) = 1 entlang der Leiter für das ε-Raster 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.7, 1, 1.3, 1.6; deskriptiv, kein Fit, keine Schließungsbehauptung.
- EXACT-Methode wie k808/k809 (Spaltensummen an den Eintrittspunkten, fallender Schritt analytisch, dps 50), keine Imports aus k806–k809.
- Anker (9/9 PASS): die k808-Profil-Anker B(48, ½) = 0.9988, B(61, ½) = 1.001, B(19, 1) = 0.994, B(33, 1) = 1.004 (halbe ULP); die k809-Referenzen 0.94383010/0.92675020 (≤ 4.3e-9); A_b analytisch ≤ 4.1e-25.

## Ergebnis

- Für ε ≤ 0.2 kein Ruhen in der dokumentierten Leiter (B(119) = 0.9940/0.9974/0.9991; der Füllstand erreicht 1 bis n = 119 nicht).
- Für ε = 0.3 bis 1.6 gleitet der Durchgang glatt von Intervall 93/94 (η_rest ∈ [1.3112, 1.3167)) hinab zu Intervall 13/14 (η_rest ∈ [1.1372, 1.1771)); Mittel 1.3139 → 1.1571, Spreizung 0.157.
- **Lesung und Grenzen:** Die Maschine hat ein Ruhe-Fenster bei η ≈ 1.14–1.32, scharf getrennt vom Ziel η_t = 0.6175 (Abstand mindestens 0.52) und an keiner dokumentierten η-Skala (die nächste ist π·x_t/2 = 0.8424, k805, noch 0.31 entfernt; Look-elsewhere bis 10 ε-Werte × 5 Skalen). η_rest(ε) ist nicht unabhängig von ε, sondern gleitet mit ihm ab: die Ruhe-Skala ist ein glatter Zug, kein gepinnter Wert. Damit schließt sich das Bild der Hydrostatik-Runden: Die Bombe klassifiziert die Dynamik vollständig (Druckrichtung, Kontakt, Füllzustand, Ruhe-Fenster), aber weder η noch ε wird von ihr fixiert, OP1 bleibt offen (k809: beide dokumentierten Stufe-3-Routen geleert bzw. offen).
- Grenzen: Der Durchgang wird als Intervallpaar berichtet (B ist im Intervallindex diskret); das ε-Raster hat zehn Werte; N_MAX = 120; ε ≤ ε_b*; die Karte ist deskriptiv, keine Schließungsbehauptung.

## Buchführung

- Keine Vorhersage berührt, Register v5.12.0 unverändert.
- Seed-Liste unverändert: 6 Zahlen, 1 Bit, 8 Settings (maschineninterne Runde).
- OP1–OP5, C5, C6/T2 offen; OP1 offen (weder η noch ε fixiert).
- Sch.REG.chk(v5-r73) = (1, 1, 0) — Status erfasst; exakte Methode SymPy dps 50, später in Wolfram nachverifiziert (check3, 12/12 PASS mit den k809-Ankern); kein Datenvergleich.
- Guard-Bilanz: kein Guard verbraucht; R_glob^(v5-r73,+) = (0, 1, 1, 1, 1), Γ_guard = (1, 1, 1, 1, 1), β₄ = 1/256 unverbraucht.

## Guards

- Append-only: Diese Notiz schreibt keine frühere Notiz und keinen früheren Layer um.
- Quellen: llm/Uebergabe.md (Eintrag v5-r73), op_stelle-README (Nachtrag v5-r73), Vorab_k810 (Commit 57fba849), Protokoll run/k810_out.txt.
- Keine Zahl übernommen, die nicht in Uebergabe, Vorab-Notiz oder Protokoll steht; keine neuen H-/k-/Punkt-Nummern.
- Die Karte ist deskriptiv (kein Fit, keine Schließungsbehauptung); der Durchgang wird als Intervallpaar berichtet, weil B im Intervallindex diskret ist.
- Kein Vergleich mit Daten.
