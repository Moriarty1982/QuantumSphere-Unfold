# v5-r60: Fall-Audit und Wand-Bedingungsprofil an der Stelle (Punkt 114, k796 + k797)

Runde mit zwei Rechnungen (k796: Der Fall-Audit, sympy exakt + mpmath dps 30,
Vorab-Kriterien V1–V5, **5/5 PASS**; k797: Das Wand-Bedingungsprofil, mpmath
dps 30, Vorab-Kriterien W1–W5, **5/5 PASS**; beide **nicht blind** — η_target =
0,617530 und alle Wand-Konstanten vor dem Lauf bekannt; Klassifikations- und
Verträglichkeitsprüfungen, keine Blindvorhersagen), am 10.12.2026
(Commit 10b9a6b5). Anschluss an k771–k775: die Oszillator-Klasse ist fünffach
widerlegt, es stehen zwei scharfe Alternativen — **(α) „es fehlt eine Größe, die
mit η fällt“** und **(β) „die Wand u² = 0 als Bedingung statt Moden-Tripel“** —
die Runde bearbeitet beide. Register v5.9.0, v5.10.0, v5.11.0 und v5.12.0
(v5-r43) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle
Setzungen** (gleich).

Ordner: `notes/research/op_stelle_aufbau_2026_12_09/` (k796/k797 mit
`run/`-Ausgaben; Wolfram-Gegenprobe `run/k796_k797_wolfram_out.txt` —
nachgeholt am 10.12.2026, PR #899).

| Teil | Inhalt | Urteil |
|---|---|---|
| k796 V2/V3 (Inventar) | 17 dokumentierte η-Abhängigkeiten des Bestands klassifiziert (mit Quellen, Monotonie sympy-exakt): **GENAU EINE fallende Funktion im Bestand — sech 2η, in zwei dokumentierten Rollen** (\|b\| = Frame-Versatz, r24.3; φ = Registerbreite/Beobachtergröße, r29); beide Rollen **NICHT** in der Stellen-Bilanz (k771–k775 nutzen nur cosh/sinh — Quelltext-Scan); alle übrigen η-Größen steigen (cosh 2η als ω_M/D_M/cot θ_W/κ, sinh 2η als ω_V², tanh η, e^{2η}, …), β_sym und die Wand-Größen (k776–k795) sind η-blind | erfüllt (exakt) |
| k796 V4 (Existenz-Probe) | d/dη [C·sech 2η] = −2C·sinh 2η/cosh² 2η < 0 auf η > 0 (sympy-exakt) — ein φ-Term kann die positive Steigung von E_int prinzipiell kompensieren | erfüllt (exakt) |
| k796 V5 (Anforderung) | C_req(η_target) = E_int′/(2·sech 2η·tanh 2η), positiv und endlich: **Variante a (direkt): 0,0379 (ε = ½), 0,1814 (ε = 1); Variante b (Vermittler): 0,0708 (ε = ½), 0,4699 (ε = 1)** — in Einheiten ω_T² | erfüllt |
| k797 W2 (exakt) | **ω_T = 1 ist exakt nicht-resonant** mit dem Blatt-Gitter: 4w/(n + τ₀/π) = 1 ⟺ τ₀/π = 4w − n ∈ ℤ — Widerspruch zur Irrationalität von τ₀/π = 2c (Irrationalitäts-Lemma, k793); kein (w, n) | erfüllt (beweisartig) |
| k797 W3 (Blatt-Scan γ_L) | 1190 Versuche (w ≤ 10, n ≤ 120); bester Nah-Treffer (w, n) = (9, 20): Abstand 0,00248; **lokales Nullmodell** (70 Gitterpunkte in [γ_L ± 0,5], ρ = 70/Einheit — das Gitter ist nicht uniform, die Zeilen sind Skalierungen voneinander): erwarteter Nachbarabstand 0,00714, **Poisson-p = 0,293 — rauschkompatibel, kein Signal** (das naive Uniform-Fenster hätte falsch alarmiert) | erfüllt (Verträglichkeit) |
| k797 W4 (Quantisierungs-Profil) | keine der vorab festgelegten Umlauf-Lesarten (4π/β = 8π + τ₀; 2π/β; 8π; π; \|τ₀\|; 1/β; β; d) trifft γ_L·T_U ≡ τ₀ (mod 2π): bester Abstand 0,1927 rad bei T_U = \|τ₀\|; Anforderungsprofil T_U,req(m) = (τ₀ + 2πm)/γ_L liegt für m = 1 bei **2,1572** — **der Wörterbuch-Posten T_U fehlt im Bestand** | erfüllt (Verträglichkeit) |
| k797 W5 (k796-Koeffizient) | C_req (direkte Variante a, ε = ½ und 1) trifft keine der 12 dokumentierten Wand-Konstanten {c, c/2, 2c, d, d/2, β, β/2, β², 1/(2β), τ₀/π, ½, ¼} — nächster Kandidat jeweils ¼ (rel 5,6 bzw. 0,38); Look-elsewhere: 24 Vergleiche | erfüllt (Verträglichkeit) |

Kern:
- **Hergeleitet (exakt):** die Existenz-Probe d/dη [C·sech 2η] < 0 auf η > 0 (V4)
  und W2 — ω_T = 1 ist exakt nicht-resonant mit dem Blatt-Gitter
  (Irrationalität von τ₀/π = 2c, k793).
- **Befund (Audit):** Alternative (α) ist nicht tot — die fehlende gegenläufige
  Größe **existiert im Bestand** (sech 2η als \|b\| und φ), sie wurde nur nie in
  die Stellen-Bilanz eingesetzt; der Preis ist quantifiziert: ein Term C·sech 2η
  mit C = C_req würde E_int′ genau am Zielwert kompensieren (C_req =
  0,0379/0,1814 bzw. 0,0708/0,4699 ω_T² — nach der k771-konformen Kopplung
  M–T + M–V stattdessen **0,06504/0,33483 ω_T²**, siehe Nachtrag unten).
- **Urteil der Runde:** Die Wand kann η im Bestandsstand **nicht** festlegen —
  weder per Quantisierung (der Wörterbuch-Posten T_U fehlt) noch per Resonanz
  (exakt leer für ω_T, rauschkompatibel für γ_L) noch per Koeffizient (C_req
  trifft keine Wand-Konstante). Das ist **keine Widerlegung von Alternative (β),
  sondern ihre Schärfung**: eine Wand-Bedingung für η wäre ein **neuer
  Bestands-Posten** (T_U oder ein Wand-Mod bei γ_L), nicht eine Folgerung. Die
  Stelle braucht entweder einen **Bestands-Grund für C** (Kondensat/
  Registerbreite — der I4-Kanal, jetzt mit der Zahl C_req = 0,04–0,47 ω_T²) oder
  einen **neuen Wörterbuch-Posten T_U** an der Wand; der I4-Kanal ist der engere.
- **Nicht bewiesen / Grenzen:** das Inventar (k796) erfasst nur die
  dokumentierten η-Nennungen; eine undokumentierte η-Abhängigkeit im
  Companion-Textkörper wäre nicht gefunden. Kanal (iii) (Wand-Energie-Extrem)
  ist benannt, ohne Wand-Dynamik aber nicht rechenbar. Die T_U-Liste ist die
  vorab festgelegte Menge dokumentierter Wand-Phasen/-Längen; ein Posten
  außerhalb der Liste wäre neu.
- **Skript-Fix (dokumentiert):** in der Vermittler-Variante von k796 war
  versehentlich Σλ statt Σ√λ gerechnet — die Spur ist ε-unabhängig, der Bug
  machte sich als ε-identische Werte bemerkbar und wurde vor der Auswertung
  behoben.
- **Nachtrag (10.12.2026, PR #899 + Commit 47362b00):** Variante b koppelte in
  der Erstfassung die Kette M–T–V; die k771-Minimalkonstruktion koppelt M–T und
  M–V. Wolfram reproduziert beide: C_req ≈ 0,0708/0,4699 (Kette, wie kodiert)
  bzw. **0,06504/0,33483 (k771-konform)**. Die k796-Schlussfolgerung ist von der
  Korrektur nicht berührt; der k797-W5-Vergleich nutzt die direkte Variante a.
  Blinde ChatGPT-Wolfram-Gegenprobe (ohne Nennung von Erwartungswerten)
  bestätigt die k771-konformen Werte.

Guards unverändert; OP1–OP5, C5, C6/T2 offen (OP1 bleibt offen — Guards stehen).
Register v5.12.0 unverändert, Seed-Liste gleich.
Keine Veröffentlichung, kein Zenodo-Schritt.
Nächste Runde: v5-r61; nächste freie Nummern ab H543, k798, Punkt 115 (gegen main
und offene Zweige prüfen).
