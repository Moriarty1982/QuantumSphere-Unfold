# v5-r53: Die k581-Drehbilanz von der Wandkette zurückgeholt (Punkt 107, k789)

Runde mit einer Rechnung (k789, exakt in sympy + mpmath; **nicht blind** — Vorab-Kriterien P1–P5 im
Skriptkopf, vor der Auswertung fixiert). Ergebnis in einem Satz: die k581-Drehbilanz
4π/β = 8π − 2·arctan(3/√2) (2.12.2026, „nachträglich, nicht als Befund") verlangte drei fehlende
Stücke — (i) die Einheit „Schlauchradius = Wandeinheit", (ii) die Kräuselung längs des Rings, (iii)
die Zahl 4 samt dem Vorzeichen von 2·arctan(3/√2) — und **alle drei sind inzwischen aus der
Wandkette abgeleitet**: die k581-Drehbilanz ist die exakte Schließgleichung der Wandkette, β hängt
nicht mehr an drei freien Stücken, sondern an Ganghöhe π (H283), Tiefe ½ ln 3 (H288), Minimalität,
Blatt-Zeile, Operator-Kern und EINEM Bit (H540). Anschluss an k788 (Punkt 106, H540). Punkt 107 der
OP1-Erkundung („OP1: Verhältnis-Herkunft und Stelle aufbauen"), am 09.12.2026. Register v5.9.0,
v5.10.0, v5.11.0 und v5.12.0 (v5-r43) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit,
8 strukturelle Setzungen** (gleich). Rundentext: Label `sec:v5-r53-k581-drehbilanz-rueckgeholt`,
Teil v5-r53.1.

Ordner: `notes/research/op1_topologie_pruefung_2026_12_09/` (k789 mit `run/`-Ausgabe; die
k581-Originalstelle liegt in
`notes/research/gedankenexperiment_proben_2026_11_26/hopf_schicht_h353/`;
Wolfram-Nachhol-Liste: `notes/research/op_stelle_aufbau_2026_12_09/NACHHOL_WOLFRAM.md`).

| Teil | Punkt | Inhalt | Urteil |
|---|---|---|---|
| r53.1 | 107 (k789) | **Rückholung der k581-Drehbilanz:** die drei k581-Stücke sind geliefert — (i) Einheit „Schlauchradius = Wandeinheit" durch k784 (r = 1 aus Ganghöhe π + Tiefe ½ ln 3 + Minimalität; Gitter k785), bedingt durch „Schlauch = Wandregion" (H352/H348, H-Bestand); (ii) Kräuselung längs des Rings durch k787 P1 (Kräuselung Ad_d(K·ℓ) und Monodromie Ad_d(π) dieselbe Operator-Familie — Operator-Kern getragen); (iii) Zahl 4 + Vorzeichen durch die Blatt-Zeile n = 2k = 8 (k782/k784/k785) und das Bit (k787; H540 registriert in k788). **P1 (exakt):** die k581-Gesamtdrehung 4π/β = 8π − 2a und die Wandkette-Anker-Identität 8π/β − 2τ₀ − 16π = 0 (τ₀ = −2a) sind **eine** Gleichung (symbolisch: β = −2π/(a − 4π) in beiden Formen). **P2:** beide k581-Tabellenwerte sind die Familienwerte — 0.549417509 (9 Stellen, im m_W-Fenster; relativ zu β_sym +2.17e−05) und 0.4587386 (7 Stellen, die k581-Variante „n = 4, +2ψ" — die später als Klebungs-Konjugation identifizierte β⁻, k787). **P4 (Status-Korrektheit):** kein blinder Upgrade — das m_W-Fenster ist das 2σ-DATENfenster (k358-Mapping), die Formel wurde nach Sicht der Zahl formuliert, das Fenster wählt das Bit; H354 bleibt widerlegt für die Linienbahn (0.676; der Treffer „hängt an der Seele" — jetzt abgeleitet: die Wandkette schließt längs der Wand, nicht entlang der Lichtlinie); Guards H271/H316 gelten weiter; die k581-Zufallskontrolle (0,95 % Treffer bei zufälligem Einlaufwinkel) bleibt Rauschgrenze — die Kette ist kein Scan (k = 4 kommt aus der Auswahlregel, r = 1 aus Tiefe + Minimalität). **P5 (Urteil):** die k581-Drehbilanz ist die exakte Schließgleichung der Wandkette | Erkundung (exakt, P1–P5; Rückholung ohne blinden Upgrade) |

Kern:
- **Geliefert (alle drei Stücke):** (i) die Wandeinheit aus k784/k785 (bedingt durch „Schlauch =
  Wandregion", H352/H348), (ii) die Kräuselungs-Richtung aus k787 P1 (getragener Operator-Kern),
  (iii) die Zahl 4 samt Vorzeichen aus Blatt-Zeile n = 8 und dem Bit (k787, H540).
- **Exakt:** k581-Gleichung und Anker-Identität 8π/β − 2τ₀ − 16π = 0 sind EINE Gleichung; beide
  k581-Tabellenwerte (0.549417509 im Fenster, +2.17e−05 relativ zu β_sym; 0.4587386 = β⁻, die
  Klebungs-Konjugation) sind die Familienwerte.
- **Status-Korrektheit:** kein blinder Upgrade — die Formel war nach Sicht der Zahl formuliert; das
  Fenster wählt das Bit. H354 bleibt widerlegt (Linienbahn, 0.676); H271/H316 gelten weiter; die
  k581-Zufallskontrolle (0,95 %) bleibt Rauschgrenze.
- **Nicht bewiesen:** die Wolfram-Gegenproben zu k771–k789 (Engine-Aktivierung steht aus).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.12.0 unverändert, Seed-Liste gleich
(6 Zahlen, 1 Bit, 8 Setzungen). Keine Veröffentlichung, kein Zenodo-Schritt.
Nächste Runde: v5-r54; nächste freie Nummern ab H541, k790, Punkt 108 (gegen main und offene
Zweige prüfen).
