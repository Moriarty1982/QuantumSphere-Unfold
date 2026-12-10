# v5-r51: Das letzte Bit (Punkt 105, k787)

Runde mit einer Rechnung (k787, exakt in sympy + mpmath; **nicht blind** — Vorab-Kriterien P1–P5 im
Skriptkopf, vor der Auswertung fixiert). Ergebnis in einem Satz: „Spiegelrichtung = Faserphase"
entfällt als selbstständige Annahme — der Identifikations-Kern ist GETRAGEN (Ad_d(θ) ist der einzige
Dreh-Operator der (j,k)-Ebene; Kräuselung und Monodromie sind dieselbe Operator-Familie), und der
Sinn ist das **eine freie Bit** (Sektorfolge/Klebungs-Orientierung): die konjugierte Buchhaltung
(τ₀⁻ = −τ₀) erfüllt alle diskreten Identitäten exakt, β⁺(k=4) = 0,549417509080936… liegt im
m_W-Fenster, β⁻(k=4) = 0,458738627850603… für kein k — **die Wandkette ist bis auf ein Bit
geschlossen**. Anschluss an k785/k786 (Punkte 103/104): dort standen als Rest-Annahmen
„Spiegelrichtung = Faserphase", „Schlauch = Wandregion" und I1/I2 aus. Punkt 105 der OP1-Erkundung
(„OP1: Verhältnis-Herkunft und Stelle aufbauen"), am 09.12.2026. Register v5.9.0, v5.10.0, v5.11.0
und v5.12.0 (v5-r43) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle
Setzungen** (gleich). Rundentext: Label `sec:v5-r51-letztes-bit`, Teil v5-r51.1.

Ordner: `notes/research/op1_topologie_pruefung_2026_12_09/` (k787 mit `run/`-Ausgabe;
Wolfram-Nachhol-Liste: `notes/research/op_stelle_aufbau_2026_12_09/NACHHOL_WOLFRAM.md`).

| Teil | Punkt | Inhalt | Urteil |
|---|---|---|---|
| r51.1 | 105 (k787) | **Das letzte Bit:** P1 — Ad_d(θ) ist DER Dreh-Operator der (j,k)-Ebene (Ad_d(θ)·j = cos θ·j + sin θ·k, Ad_d(θ)·k = −sin θ·j + cos θ·k, symbolisch für allgemeines θ); Kräuselung (Ad_d(K·ℓ), H276/H280) und Monodromie (Ad_d(π), k777 P6) sind **dieselbe Operator-Familie** — der Identifikations-Kern von „Spiegelrichtung = Faserphase" ist Wandalgebra-Eigenschaft, keine selbstständige Annahme. P2 — die konjugierte Buchhaltung (entgegengesetzte Sektorfolge, τ₀⁻ = −τ₀) erfüllt **alle diskreten Identitäten exakt** (Schließung, Blatt-Zeile n = 2k = 8, Anker 8π/β⁻ − 2τ₀⁻ − 16π = 0) — das Bit ist unsichtbar für die diskrete Maschine. P3 — β⁺(k=4) = 0,549417509080936… (im m_W-Fenster, 30 Stellen …4768); β⁻(k=4) = 0,458738627850603… — der dokumentierte k777-Gegensinn-Wert „0,4587" ist exakt die Klebungs-Konjugation; die konjugierte Familie trifft das Fenster für **kein** k (nötig: k + a/π ∈ [3,6378; 3,6425], Breite 0,0047, a/π = 0,3597811… — kein ganzzahliges k); das Fenster (Bestand) entscheidet das Bit, keine diskrete Identität tut es. P4 — Konjugations-Invarianz: Gitter r ∈ ½ℤ, Naht-Klasse (0,±1) (nur das Vorzeichen von J kippt), B/C-Ausschlüsse — alles invariant; das Bit ist die **letzte freie Wahl**. P5 — Buchführung: „Spiegelrichtung = Faserphase" **entfällt als selbstständige Annahme**, zerlegt in (a) den getragenen Operator-Kern und (b) den Sinn — der IST das eine Bit, identisch mit der I1-Face (Blatt/Sektor-Zuordnung) | Erkundung (exakt, P1–P5; **Wandkette bis auf ein Bit geschlossen**) |

Kern:
- **Getragen (exakt):** der Operator-Kern der Identifikation „Spiegelrichtung = Faserphase" —
  Kräuselung und Monodromie sind dieselbe Einparameter-Familie (P1).
- **Das eine Bit:** die Klebungs-Orientierung (Sektorfolge) — beide Seiten exakt gerechnet
  (β⁺ = 0,549417509080936… im Fenster; β⁻ = 0,458738627850603…, für kein k im Fenster), alle
  diskreten Identitäten halten auf beiden Seiten (P2/P4).
- **Entscheidung:** vorläufig durch das m_W-Fenster (Bestand, k787 P3); operativ durch die k779-Probe
  (H539) — die kohärenten Paarkanäle lesen genau das Vorzeichen der relativen Phase zwischen den
  Blättern (k778 P11).
- **Rest-Annahmen:** „Schlauch = Wandregion" (H352/H348), I2 (durch k776 P2 getragen).
- **Nicht bewiesen:** die H539-Entscheidung (interferometrisch); die Wolfram-Gegenproben zu
  k771–k787 (Zweitimplementierungen k775b/k776/k778/k780/k784b/k787b geliefert).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.12.0 unverändert, Seed-Liste gleich
(6 Zahlen, 1 Bit, 8 Setzungen). Keine Veröffentlichung, kein Zenodo-Schritt.
Nächste Runde: v5-r52; nächste freie Nummern ab H540, k788, Punkt 106 (gegen main und offene
Zweige prüfen).
