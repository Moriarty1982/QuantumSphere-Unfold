# Vorab H693 (k968, v5-r208) — OP1 global: Restdefekt-Elimination der 7 load-bearing set-Items der β-Kette

**Zeitpunkt:** vor der Rechnung, 29.12.2026 (Commit dieses Vorabs).
**Autor:** „OP1 global schließen“ (nach H692/v5-r207, 28.12.2026).
**Blindheit:** teilweise blind — H692-Restdefekt-Graph (7 LB set-Items), v5-r184-Inventur (21 model-state, 44 set-Items), H683 (Zählregel-Zwang: Casimir + Modenpaarung + Bit j₀=½ trifft β_sym_voll auf 2,5e-11), H684 (Versatz ½ = Bit j₀=½), H689 (D3-Rest-Scan negativ), H475/H476 (S2 bleibt gesetzt), H386 (K=⅔ aus S1 auf dem Kern, Vorzeichen gesetzt) lagen vor; blind ist der Eliminations-Scan selbst. Kein Mensch hat geprüft.

## Vorwissen geprüft
- `notes/research/op1_restdefekt_graph_h692/` (Ergebnis H692, k967/k967b): 27/27 entries, 11 β-relevant, **7 load-bearing set-Items**: (1) „beta_sym from the counting postulate“ (S2), (2) „gamma_M from the counting rule“, (3) „gamma_BI from the counting equation“, (4) „K=2/3 (postulate J)“, (5) „postulate J“, (6) „H46: epsilon=artanh(beta_sym) (counting postulate)“, (7) „reading |U_e2|²=beta_sym²“.
- `notes/research/v5_r184_op1_restdefekt/`: 21 model_state (14 set, 3 measured, 3 derived, 1 derived unter S6/S8/B4), 13 set standalone + 1 β-Kette.
- `notes/research/op1_zaehlregel_zwang_h683/` (H683, trägt): Zählregel gezwungen (a: Casimir J²; b: Gewicht 2 aus Modenpaarung auf dem 2-dim Kern; c: nur j₀=½ trifft β_sym_voll mit |d|=2,547e-11). K1: 0/83 Register-Werte nahe dem Treffer.
- `notes/research/op2_d3_spektral_h684/` (H684, trägt teilweise): Versatz ½ gezwungen (R(2π)=−I, halbzahlige Ladungen) und identisch mit Zähl-Bit j₀=½; Spektralauslesung β_pair/β_sym negativ (min 5,96e-4).
- `notes/research/op1_restdefekt_h669/`, v5-r204/H689: „½ + Register-Rest = β_sym“ widerlegt (0 Treffer bei 5e-8, min 5,94e-4).
- `notes/research/Seed_Liste.md`: Maßstab seit H347 — ein Eintrag fällt nur weg, wenn er aus den übrigen hergeleitet ist (Test mit Vorab-Notiz, Urteil „trägt“); Umbenennen zählt nicht. Stand 6 Zahlen, 1 Bit, 8 Setzungen.
- Seed Z1/Z2: β_sym = 0,5494056 hängt an S2 (Zählregel); K = ⅔ hängt an S1 auf dem Kern (H386), Vorzeichen gesetzt. H475/H476: „nur Kern zählt“ bleibt gesetzt (als Wahl der Seite des Lichtrands bzw. „nur größte Ladung je Grad“).

## Frame und Versatz (Pflicht)
- Werkzeuge: Register-Parsing (JSON, register_v5_16_0) — kein Frame-Faktor, Rohdaten.
- β-Readings: |U_e2|² = β_sym² und ε = artanh β_sym sind **M-Ablesungen** (Frame-Werkzeug-Matrix, Zeile „Ruhemassen/Polmassen: im Modell aus der Zählregel in M gelesen, m_W aus β_sym; Ablesung = Zählpostulat“ — belegt (Register); sowie Zeile „η = ε = artanh β_sym = 0,6175295, Rapidität R → M, Maske D = exp(εW)“ — belegt (H45, H134)). Kein kinematischer Faktor cosh η = 1,1968082 in Spiel; γ_L = cosh 2η nur unter der Lesart Z1 (gesetzt). Vergleich in M.
- γ_M, γ_BI: aus der counting rule/equation (S2) gelesen, ebenfalls M-Werte.

## Aufbau (k968)
- **K0:** Register v5.16.0 + Seed-Liste laden; die 7 LB set-Items aus H692b reproduzieren (k967-Logik), 83 reine Floats + Tokens extrahieren. PASS wenn 7/7 LB-Items vorhanden.
- **H693a (Kandidaten-Elimination):** Für jedes der 7 LB-Items: Scan über alle 83 Floats + Tokens + Ketten-Kombis (β_pair_voll, γ_L, γ_T, γ_M, γ_P, ln3, 2/3, π/4 …) mit Shifts {0, ±½} auf Treffer des Item-Werts bei Schranke 5e-8 (wie H689/H691). Ein Item „fällt“, nur wenn ein Kandidat aus den übrigen LB-freien Größen trifft UND die Herleitung strukturell (nicht nur numerisch) aus dem Bestand folgt.
- **H693b (Struktur-Scan K=2/3 / postulate J):** Prüfen, ob K=2/3 aus der gezwungenen Zählregel (H683a–c: Casimir, Gewicht 2, j₀=½) + S1 (Frame-Tausch auf dem Kern, H386) ohne gesetztes Vorzeichen folgt; dazu H475/H476-Argumente (Symmetrien J_L, J_B, C, Kern-Stabilisator) systematisch gegen K=2/3.
- **H693c (β-Readings):** Prüfen, ob ε = artanh β_sym (H46) und |U_e2|² = β_sym² aus der Zählregel + H45-Maske (D = exp(εW)) ohne Zusatzannahme folgen; Kandidaten-Scan gegen 83 Floats + Tokens.
- **H693d (negative Kontrolle):** nur der β_sym-Token selbst innerhalb 5e-8 von β_pair_voll/β_sym; Zähl der LB-Items, die gefallen sind.

## Hypothesen und Kriterien
- **H693a:** ≤ 5e-8 Treffer-Suche — Kriterium: Item fällt nur bei Herleitung aus übrigen mit Urteil „trägt“ (Seed-Regel). Bericht: Zahl der gefallenen LB-Items.
- **H693b:** K=2/3 erzwungen ohne gesetztes Vorzeichen: ja/nein (binär, mit Begründung aus H683/H386/H475/H476).
- **H693c:** β-Readings erzwungen: ja/nein.
- **Kontrolle K0:** 7/7 LB-Items extrahiert; Gegenprobe k968b (andere Traversale/Regex, wie k967b) — 100 % Übereinstimmung in Toleranz.
- **Schranke:** 5e-8, nicht unter den numerischen Boden (~1e-11), nicht nachträglich lockern.

## Folge, vorab festgelegt
- Fällt keines der 7 LB-Items: OP1 bleibt global offen, lokal geschlossen (v5-r184); Seed-Liste gleich (6/1/8); Restdefekt = 7 LB + 13 standalone set explizit. → nächster Kandidat wäre Review/menschliches Gegenlesen (Issue #10) oder #1137-Vorbereitung.
- Fällt mindestens ein LB-Item mit Urteil „trägt“: Seed-Liste wird im selben PR fortgeschrieben (Eintrag gestrichen), OP1 global entsprechend neu bewertet — aber: kein OP wird als geschlossen dargestellt, solange nicht alle LB-Items gefallen sind.

## Guard
Register v5.16.0 und Seed-Liste unverändert (bis auf mögliches Streichen bei „trägt“, dann im selben PR); veröffentlichte TeX/PDF eingefroren; nichts veröffentlicht; Zenodo nur mit Freigabe des Autors.
