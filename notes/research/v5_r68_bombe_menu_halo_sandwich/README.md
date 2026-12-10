# v5-r68 — Bombe-Menü am Halo-Sandwich Stufe 1 (k805, Punkt 122)

## Ergebnis in einem Satz

Die Parität selektiert die Zwei-Flip-Konvention (Δφ = π/One-Flip ist im ganzen Fenster ausgeschlossen), der exakte ℤ₄-Viertelpunkt-Kanal (a = π/2) ist über das ganze Fenster zertifiziert, und der innere Stopp h = π·x_t/2 = 0.84239 liegt strukturell im H74-Fenster — ohne dass h gepinnt würde.

## Auftrag

Erste Bombe-Runde (10.12.2026): Nach dem Menü-Beschluss (Lesen+Speichern ersetzt durch Testen+Konsistenz, Turing-Bombe mit Reflektor) wurde das Halo-Sandwich am Ziel η_t als Loop-Konsistenztest behandelt — Ausschluss durch Widerspruch statt Extremum; die k771-Monotonie wird legal umgangen, weil nichts minimiert wird. Stufe 1: Flip-Konvention, Kanalbild, innere Stopps. Kein Pinning in Stufe 1.

## Methode/Skripte

- Skript: `notes/research/op_stelle_aufbau_2026_12_09/k805_bombe_menu.py`, Protokoll `run/k805_out.txt` (204 Zeilen).
- Vorab-Notiz: `notes/research/op_stelle_aufbau_2026_12_09/Vorab_k805_bombe_menu.md` — Protokoll D1–D10, **vor** dem ersten Lauf committed (Commit `b344b942`).
- Menü aus dokumentierten Teilen: Crib das Objekt mit Ausdehnung x_t = 0.5362790 (k799/H74-Konvention), Walzenkanten die Parität YY = XX ⊕ ZZ ⊕ 1, ungerade (H161), Hauptschleife der H309-Sechserzyklus (01)(12)(02)×2, Diagonalbrett das H161-K-e (antipodaler Möbius-Boost), Reflektor die fixpunktfreie Involution z → −z, Settings (h, ε) über die transponierte H310-Übergabeleichung 2·cos a = λ(π − 2a + Δφ + 2πn), Fenster das H74-Fenster λ ∈ (0.4330, 1].
- Zwei Flip-Konventionen vorab fixiert (Δφ = π: ein Flip pro Runde, nur am Cap; Δφ = 0: zwei Flips pro Runde, am Cap und am Objekt); keine dritte getestet. Zwei Lesungen der Figur (A: Abflussquotient λ = x_t/h; B: Phasensprung λ_B = 0.4873766).
- Kontrollen (V0, fünf Checks, kein FAIL): f(π/2) = 0 exakt für (Δφ = 0, n = 0) über 400 λ-Werte (max 8.5e-32); antipodale Symmetrie f(π − a) = −f(a) (8.9e-16); Triple-Merger bei λ = 1 (Wurzelzahl springt 3 → 1, äußere Wurzeln rücken mit ~√(1−λ) zusammen, 0.0775 bei λ = 0.999, und verschmelzen exakt, f′(π/2) = 0 bei λ = 1); Tangencies λ_crit(n) bei dps 30 (Bisektion), λ_b(n) = 1/(π(n+½)+Δφ/2); Flip-Arithmetik: zwei Flips ≡ Identität, zwei Runden = 4π, konsistent mit H309 (ℤ-Ordnung 4 zitiert, nicht neu gerechnet).

## Ergebnis

- **Q1 (Kernbefund):** Die Parität selektiert die Flip-Konvention. Über das ganze H74-Fenster hat Δφ = 0 (zwei Flips) durchgehend ungerade Kanalzahl (einer für λ < 2/π, drei für 2/π < λ < 1) — H161 mit c = 1 hält; Δφ = π (ein Flip) hat im ganzen Fenster null Kanäle (Tangency λ_crit(0) = 0.33651 < 0.4330) — Widerspruch, ausgeschlossen. Der Reflektor wirkt zweimal pro Runde: Cap und Objekt reflektieren beide; das Objekt ist ein Reflektor wie das Cap. Lesung B (λ_B = 0.4873766, im Fenster) bestätigt dasselbe Bild: ein Kanal (ungerade) gegen null.
- **Q2:** Der konsistente Treffpunkt liegt exakt am Viertelpunkt a = π/2 für jedes λ — eine exakte, λ-freie Wurzel, also unabhängig von jeder Halo-Größe: die ℤ₄-Position als struktureller Kanal. Das bei λ > 2/π geborene Wurzelpaar ist ein antipodales Paar {a, π − a}: der Reflektor im Kanalbild.
- **Q3:** Innerer Stopp im Fenster: Die Selbstverlinkungs-Geburt λ = 2/π transkribiert zu h = π·x_t/2 = 0.84239 — liegt im H74-Fenster; strukturell (Vierteldrehung mal Objekt-Ausdehnung, kein freier Parameter, kein η_t-Fit). Am Geburts-λ selbst sitzt die Wurzel exakt auf der Selbstverlinkung (a = 0, verboten; Zwilling a = π) — Maß-null-Punkt (das Profil zeigt dort N = 2 statt 1/3), die Einstellung als Ganzes verboten; für λ < 2/π (h > 0.8424) ist die innere Kanalzahl exakt eins (der π/2-Kanal).
- **Q4:** Merger an der Objektgrenze λ = 1 (h = x_t, die Halo-Größe fällt auf die Objekt-Ausdehnung): der Triple-Merger am Viertelpunkt, unabhängig von Lesung A (liegt in der Loop-Gleichung selbst) — struktureller Anker zu H310 „own track at 1 (exact)“.
- **Q5:** Alle weiteren Schwellen liegen außen: λ_b(n ≥ 1) ≤ 0.2122 (h ≥ 2.49, jenseits beider Caps); die Δφ = π-Tangency h = 1.6009 läge erst im breiteren Fenster unter dem Variant-b-Cap — moot, da die One-Flip-Lesung bereits paritätsmäßig ausgeschlossen ist.
- **Lesung und Grenzen:** Die Bombe entscheidet zum ersten Mal: Flip-Konvention selektiert, exakter ℤ₄-Viertelpunktkanal zertifiziert, innerer Stopp h = 0.84239 strukturell — aber kein Pinning von h in Stufe 1 (der π/2-Kanal ist λ-frei, das Fenster bleibt eine ruhige, ungerade Kanalzone). Look-elsewhere (D9): beide Fensterstopps sind exakte Kompositionen von x_t mit 2/π und 1; Treffer von η_t durch Stopps: 0. Restrisiko liegt in der Wahl der Struktur (D3–D5) selbst, nicht in Stichproben.
- Stufe 2 wäre die hydrostatische Waage (P_Objekt − P_Cap = W_Halo, die C_req von k774 als Druckwaage) plus Stationarität (Zufluss = Abfluss, die N_gate-Kaskade) → v5-r69.

## Buchführung

- Keine Vorhersage berührt, Register v5.12.0 unverändert.
- Seed-Liste unverändert: 6 Zahlen, 1 Bit, 8 Settings (maschineninterne Runde, kein Eintrag konnte fallen).
- OP1–OP5, C5, C6/T2 offen; OP1 offen (die Bombe klassifiziert, Stufe 1 pinnt nichts).
- Sch.REG.chk(v5-r68) = (1, 1, 0) — Status erfasst; Maschinenkonstanten später in SymPy (k807, 23/23 PASS) und Wolfram (check1–check3) gegenverifiziert; kein Datenvergleich.
- Guard-Bilanz: kein Guard verbraucht; R_glob^(v5-r68,+) = (0, 1, 1, 1, 1), Γ_guard = (1, 1, 1, 1, 1), β₄ = 1/256 unverbraucht.

## Guards

- Append-only: Diese Notiz schreibt keine frühere Notiz und keinen früheren Layer um.
- Quellen: llm/Uebergabe.md (Eintrag v5-r68), op_stelle-README (Nachtrag v5-r68), Vorab_k805 (Commit b344b942), Protokoll run/k805_out.txt.
- Keine Zahl übernommen, die nicht in Uebergabe, Vorab-Notiz oder Protokoll steht; keine neuen H-/k-/Punkt-Nummern.
- Die Bombe entscheidet, aber der Menü-Aufbau (D1–D10) ist eine Setzung: Das Restrisiko liegt in der Strukturwahl, nicht in Stichproben (Blindheit D9 betrifft nur die Stopp-Listen).
- Kein Vergleich mit Daten; der π/2-Kanal ist λ-frei, das Fenster bleibt eine ruhige, ungerade Kanalzone.
