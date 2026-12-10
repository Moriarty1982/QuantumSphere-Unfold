# v5-r54: „Schlauch = Wandregion" zerlegt (Punkt 108, k790)

Runde mit einer Rechnung (k790, exakt in sympy + mpmath dps 60 + Fraction; **nicht blind** —
Vorab-Kriterien P1–P5 im Skriptkopf; Diagnostik der Abhängigkeitsstruktur, keine Zahljagd).
Ergebnis in einem Satz: die letzte Struktur-Annahme „Schlauch = Wandregion" (H352/H348) zerfällt in
drei unabhängige Teile — (SA) der Träger (getragen), (SB) die Einheit (unter (SA) abgeleitet) und
(SC) die Meridianrate K_perp (die k785-Isotropie K_perp = K = 2 war gesetzt; ausgewaschen zu
ganzzahligen Punkten genau {1, 2}, beide liefern exakt denselben Ausgang r = 1, k = 4,
β = 0,549417509080936) — und ist damit als geschlossene Annahme **abgelöst**: die Wandkette hängt
an erzwungener Monodromie-Struktur + minimaler Varianz-Bedingung (K_perp ≠ 0 — ohne sie keine
Quantisierung) + ausgangsinvarianter ganzzahliger Rate + Träger-Lesart + dem Bit (H540).
Anschluss an k789 (Punkt 107). Punkt 108 der OP1-Erkundung („OP1: Verhältnis-Herkunft und Stelle
aufbauen"); Commits k790 vom 09.12.2026 (Abend), der Nachtrags-Kopf im OP1-README trägt den
10.12.2026. Register v5.9.0, v5.10.0, v5.11.0 und v5.12.0 (v5-r43) unverändert (eingefroren).
Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich). Rundentext: Label
`sec:v5-r54-schlauch-wandregion-zerlegt`, Teil v5-r54.1.

Ordner: `notes/research/op1_topologie_pruefung_2026_12_09/` (k790 mit `run/`-Ausgabe;
Wolfram-Nachhol-Liste: `notes/research/op_stelle_aufbau_2026_12_09/NACHHOL_WOLFRAM.md`).

| Teil | Punkt | Inhalt | Urteil |
|---|---|---|---|
| r54.1 | 108 (k790) | **Zerlegung der Annahme:** P1 (exakt) — Meridian-Schließung Θ = K_perp·2πr + π ≡ π (mod 2π) ⟺ **K_perp·r ∈ ℤ** (symbolisch gelöst); Zuordnung: k784-Tiefe-Schranke ← (SA)+(SB), k785-Θ-Formel ← (SC); die Schließbedingung selbst ist **kein** Teil der Annahme (erzwungene Monodromie-Struktur: Blattwechsel je Meridian-Loop k785 Q1, gedrehte Spiegel auf dem Flip-Blatt k785 Q2). P2 — (SA) Träger **getragen**: Familien-Identität k787 P1 (Kräuselung exp(K·ℓ·J) und Monodromie exp(π·J) Elemente EINER Einparameter-Gruppe, R(π)·j = −j exakt), Rang-Signatur k776 P1 (Rang 1 ⇔ AB = 0 — die Wand-Lesart B/A = 0 sitzt auf der Verzweigung), Monodromie-Domäne (Meridian ↦ 1, nicht im Index-2-Kern → trägt Monodromie, Halbverschiebung), Trennung π ≢ τ₀ (dist 0,881) — der einzige Ort mit Monodromie-Anteil der Familie ist die Tubenumgebung des Verzweigungskreises; die k776-Kandidaten-Lesart „Wand = Verzweigungsumgebung" erhält Operator-Unterstützung, kein Beweis der Identifikation selbst. P3 — (SB) Einheit **abgeleitet unter (SA)**: Dimensionsbuchhaltung exakt — nur die Dimensionen 1, ℓ, 1/ℓ mit EINER Längeneinheit (1/m); beide Schließgleichungen dimensionslos; eine Einheits-Abweichung bräuchte eine ZWEITE Länge im Wandsektor — H283 („die Wand hat keine eigene Länge, nur 1/m") + H348 (G/ℓ_P erzeugt keine Wandlänge) schließen sie aus; mit (SA) ist der Meridian ein Wandpfad → r in Wandeinheiten. P4 — (SC) Rate **ausgewaschen** (exakt): (a) K_perp = 0 → Bedingung leer → r frei ≥ d → β fit-bar — **die Quantisierung hängt an K_perp ≠ 0**; (b) k ≥ 5 unerreichbar (exakte Schranke k < 4,8543); (c) k = 1, 2 tot (r-Intervall ganz unter d); (d) k = 3, 4: exakte K_perp-Intervalle I(k,z) = [2z/(w₂(k+c)), 2z/(w₁(k+c))] mit Minimalitäts-Filter — **genau sechs schmale Intervalle** (Gesamtbreite 0,0217): k = 4 um 1 und 2, k = 3 um 1,378 / 2,756 / 4,134 / 5,511; ganzzahlige Punkte genau {1 (I(4,1)), 2 (I(4,2))}; Rationalen-Scan q ≤ 12: genau {1/1, 2/1}; q ≤ 40: 14 weitere (z. B. 51/37 → r = 37/51 = 0,7255, k = 3, β = 0,549568 im Fenster) — bestandsfremd (der Bestand kennt nur die Rate K = 2, H280), Fit-Status. P5 — Anker + Bilanz: BEIDE ganzzahligen Raten liefern exakt denselben Ausgang r = 1, k = 4, β = 0,549417509080936… (30 Stellen …4768, gegen k784b gesichert), Blatt-Zeile n = 8, Anker 8π/β − 2τ₀ − 16π = 0 exakt; konjugierte Familie kein Fenstermitglied für K_perp ∈ {1,2}, k = 1…30 (k787 P3 konsistent); relativ zu β_sym +2,168·10⁻⁵ | Erkundung (exakt, P1–P5; Annahme abgelöst, zerlegt in getragen + abgeleitet + ausgewaschen) |

Kern:
- **Zerlegt:** „Schlauch = Wandregion" in (SA) Träger (getragen), (SB) Einheit (abgeleitet unter SA)
  und (SC) Meridianrate (ausgewaschen) — die Schließbedingung selbst ist erzwungene
  Überlagerungsstruktur, kein Teil der Annahme.
- **Exakt:** ohne Meridianvarianz (K_perp = 0) keine Quantisierung (β fit-bar — die Vorhersagekraft
  hängt an K_perp ≠ 0); k ≥ 5 unerreichbar (Schranke k < 4,8543); k = 1, 2 tot; sechs schmale
  K_perp-Intervalle (Gesamtbreite 0,0217), ganzzahlige Punkte genau {1, 2}; beide Raten liefern
  denselben Ausgang (ausgangsinvariant).
- **Rest-Struktur:** erzwungene Monodromie-Struktur + minimale Varianz (K_perp ≠ 0) +
  ausgangsinvariante ganzzahlige Rate ∈ {1, 2} + Träger-Lesart (getragen) + das Bit (H540).
- **Grenzen:** (SA) bleibt Lesart (getragen, nicht bewiesen); die nicht-ganzzahligen Raten der sechs
  Intervalle sind nicht ausgeschlossen, sondern nur als bestandsfremd markiert; Wolfram-Gegenprobe
  stand bei Rundenende aus (Zweitimplementierung k790b geliefert: 13 Kontrollen C0–C12).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.12.0 unverändert, Seed-Liste gleich
(6 Zahlen, 1 Bit, 8 Setzungen). Keine Veröffentlichung, kein Zenodo-Schritt.
Nächste Runde: v5-r55; nächste freie Nummern ab H541, k791, Punkt 109 (gegen main und offene
Zweige prüfen).
