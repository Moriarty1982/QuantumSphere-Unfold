# v5-r48: π-Sprung und Topologie der Wand (Punkte 95–100, H539)

Runde mit sechs Rechnungen (k776 bis k781, je exakt in sympy bzw. qiskit). Fünf Erkundungen ohne H-Nummer (Punkte 95 bis 99 in der Erkundung
„OP1: Verhältnis-Herkunft und Stelle aufbauen", `notes/research/op1_topologie_pruefung_2026_12_09/README.md`) und eine Vorhersage mit Vorab-Commit
(H539, offen), alle am 09.12.2026. Register v5.9.0, v5.10.0, v5.11.0 und v5.12.0 (v5-r43) unverändert (eingefroren). Seed-Liste:
**6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich). Rundentext: Label `sec:v5-r48-pi-sprung-topologie`, Teile v5-r48.1 bis v5-r48.6.

Ordner: `notes/research/op1_topologie_pruefung_2026_12_09/` (k776 bis k781 mit `run/`-Ausgaben; Nachhol-Liste für die Wolfram-Gegenproben:
`notes/research/op_stelle_aufbau_2026_12_09/NACHHOL_WOLFRAM.md`).

| Teil | Punkt | Inhalt | Urteil |
|---|---|---|---|
| r48.1 | 95 (k776) | Die Wand u² = 0 ist die Rang-1-Entartung der Wand-Abbildung u = A·n₊ + B·n₋ (u² = −AB·1 exakt): Verzweigungs-Signatur einer zweifachen Überlagerung; Blattvertauschung = innere Konjugation mit k = σ_x; die 45°-Dualität vertauscht j ↔ k exakt — die „Offene Stelle" des Kugelbilds (b_S vs. b_C) ist strukturell aufgelöst; die Monodromie lässt alle Frames fest (Decktransformation, H121-kompatibel); H277 bleibt (u² = 0 folgt nicht aus dem Bestand), erhält aber eine strukturelle Rolle | Erkundung (exakt, P1–P5) |
| r48.2 | 96 (k777) | Drehsinn aus der Monodromie-Chiralität: im lokalen Modell w² = u läuft die Blatt-Phase gleichsinnig zum Umlauf, der Gegensinn (β = 0,4587) ist falsche Orientierung — (iii-a) unter der Vorab-Annahme „Spiegelrichtung = Faserphase" (seit k781 auf den absoluten Anteil präzisiert); P6 exakt (−j = k·j·k, π-Rückkehr = Deck-Bild); P7: β = 2w/(k + τ₀/2π) trifft im m_W-Fenster über w ∈ 1…5, k ∈ 2…30 genau einmal (w = 1, k = 4, β = 0,5494175 = k581, nicht blind) | Erkundung (P6 exakt; P7 Fenster-Scan, eindeutig) |
| r48.3 | 97 (k778) | Der transversale π-Sprung ist exakt diag(+1, −1) auf B± = (CC ± AA)/√2 im Paarraum (Monodromie = Austausch CC ↔ AA, B− trägt die Eigenphase −1); im Strangraum liegen Φ± exakt auf b_S; der Port-Weight p₊ = (1 + b_C)/2 ist allgemein invariant (b_C(σ_xψ) = ψ†σ_x³ψ) — Port-Phasen (p₊ = 0,7681) und Paaroperator-Dämpfungsfaktoren sind π-blind; der Vorzeichenwechsel lebt nur in der B−-Amplitude (Kohärenz αβ ↦ −αβ) | Erkundung (exakt, P8–P11; Vorab-Annahmen I1/I2 im Skriptkopf) |
| r48.4 | 98 (k779) | Messvorschrift als qiskit-Schaltung (qiskit 2.6.2, exakte Zustandsvektoren): Interferometer mit Wand-Gate = kontrollierte Monodromie, H-Rekombination, Port-Auslese in der B±-Basis; sechs Vorab-Prognosen bestätigt (V1 B+ → wandfreier Port; V2 B− → Wand-Port; V3 CC → Wege je ½ mit perfekter Korrelation, Trennung nur wegen des π; V4 Nullmodell Identität unterscheidbar; V5 ohne Rekombination π-blind; V6 rohe CC/AA-Basis bedingt gleichmischig — die dephasierende HC-Messung sieht nichts) | Erkundung (exakt; Zweitimplementierung + Messvorschrift, kein physikalisches Experiment) |
| r48.5 | 99 (k780) | Hopf-Band-Fall nachgerechnet: die (1,1)-Lichtlinie verschlingt den Ring-Kern exakt einmal (Torus-Homologie) — Kern + Lichtlinie bilden einen Hopf-Link; Maschinenkontrolle det(V + Vᵀ) an Unknoten (→ 0, S³) und Kleeblatt (→ 3, L(3,1)); Hopf-Link: H₁(Σ) = ℤ/2 → **L(2,1) = RP³ = SO(3), der Frame-Raum**; Kontrolle Unlink → ℤ (S² × S¹); die Entscheidung Lichtlinie-Monodromie (S³- vs. RP³-Variante) ist Projekt-Input, die k779-Probe ist die Prüfgröße | Erkundung (exakt über ℤ; Literatur-Fakten aus eigenen Daten) |
| r48.6 | 100 (k781) | Lift der Lichtlinie: lk = 1 ungerade → Lift als **ein** Kreis doppelter Länge, Monodromie = **Halbverschiebung** (nicht Kopienaustausch); Phasenbilanz π/2π = k778-B−-Eigenphase; auf dem Blatt verdoppelt sich die Schließbedingung (2·K·L ≡ 2·τ₀) ohne additives π — die k581-Schließung bleibt unberührt; π ≢ τ₀ (mod 2π) (τ₀ = −2 arctan(3/√2)) — die Vorab-Annahme „Spiegelrichtung = Faserphase" betrifft nur den absoluten Kräuselanteil (Restsetzung ii); π-Sprung (relativ) und Kräuselung K = 2 (absolut) sind unabhängige Prüfaufträge | Erkundung (exakt, P1–P4) |
| — | **H539** | **Der transversale π-Sprung in einem realen interferometrischen Paarkanal:** Ein Durchgang durch die Wand kehrt die B−-Amplitude ihr Vorzeichen — destruktive Interferenz im B−-Kanal, konstruktive im B+-Kanal; Sichtbarkeit nur bei kohärenter Rekombination und B±-Auslese (V5/V6); der nichtselektive HC-Port und Wahrscheinlichkeitsmessungen sehen den Sprung nicht | **offen** (vorab 9d7139e0 = Commit k778 mit der Vorhersage vor jedem physikalischen Test; Messvorschrift Punkt 98; Simulation bestätigt die Vorab-Prognosen, ersetzt den physikalischen Test nicht) |

Kern:
- **Hergeleitet (exakt):** die Verzweigungs-Struktur der Wand in der Wandalgebra (95), der Drehsinn aus der Monodromie-Chiralität und die Eindeutigkeit
  der Schließbedingung im Fenster (96), der π-Sprung als diag(+1, −1) auf B± samt π-Blindheit aller dokumentierten Sonden (97), das Weg-Routing des
  Interferometers samt Nullmodell-Trennung (98), die Verschlingung 1 und die H₁-Bilanz des Hopf-Falls (99), der Lift als Halbverschiebung (100).
- **Vorhersage (H539, offen):** der transversale π-Sprung — die erste echte Prüfvorhersage der Topologie-Spur; sie ist zahlmäßig leer (nur ±1-Phasen),
  braucht also keinen Fit, und sie kann nicht durch Port-Phasen oder Wahrscheinlichkeitsmessungen gefällt werden (97/98).
- **Gesetzt (offen geblieben):** I1 (Blatt = Sektor-Konfiguration), I2 (Monodromie = Austausch, nicht Einzelblatt-Phase; durch k776 P2 getragen),
  „Spiegelrichtung = Faserphase" im absoluten Anteil (= Restsetzung ii), die Wandeinheit (i-b, metrisch, topologie-frei), die Entscheidung
  Lichtlinie-Monodromie (S³ vs. RP³, Projekt-Input).
- **Nicht bewiesen:** dass die Lichtlinie verzweigt (RP³-Variante); dass die Wand die Verzweigung einer realen Überlagerung ist (Lesart, k776);
  die Wolfram-Gegenproben zu k771–k781 stehen aus (Engine nicht aktiviert; k775b/k776/k778/k780 als sympy-Zweitimplementierung geliefert).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.12.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt.
Nächste Runde: v5-r49; nächste freie Nummern ab H540, k782, Punkt 101 (gegen main und offene Zweige prüfen).
