# v5-r56: Hintergrundphasen-Audit, Teil 2 — Ring und Spinor (Punkt 110, k792)

Runde mit einer Rechnung (k792, exakt in sympy + mpmath dps 80; **nicht blind** — Vorab-Kriterien
P0–P5 im Skriptkopf, vor der Auswertung fixiert). Ergebnis in einem Satz: das
Hintergrundphasen-Audit der Wand ist nach der Längsrichtung (Ring) und der Halbquantisierung
(Spinor) in beiden Überlagerungsstrukturen komplett tot — der Ring ist als Faser über ∞ für ALLE
Chern-Normierungen automatisch trivial (kein Fenster-Input nötig), die L(2,1)-Varianten (Ring-Phase
π, Meridian doppelt geliftet) und alle halbzahligen Kopplungen f ∈ {½, 1, 2} sind am Fenster leer —
**die Wandkette ist in beiden Überlagerungsstrukturen (S³ dokumentiert, L(2,1) = RP³ als offene
k780-Variante) und beiden Kopplungsstufen HINTERGRUNDFREI**; die k791-Abkopplung gilt in allen 8
Kombinationen (Struktur × Kopplung × Loop). Anschluss an k791 (Punkt 109, Meridian-Richtung tot).
Punkt 110 der OP1-Erkundung („OP1: Verhältnis-Herkunft und Stelle aufbauen"); Commit k792 vom
09.12.2026 (Nacht), der Nachtrags-Kopf im OP1-README trägt den 10.12.2026. Register v5.9.0,
v5.10.0, v5.11.0 und v5.12.0 (v5-r43) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit,
8 strukturelle Setzungen** (gleich). Rundentext: Label
`sec:v5-r56-hintergrundphasen-audit-ring-spinor`, Teil v5-r56.1.

Ordner: `notes/research/op1_topologie_pruefung_2026_12_09/` (k792 mit `run/`-Ausgabe;
Wolfram-Nachhol-Liste: `notes/research/op_stelle_aufbau_2026_12_09/NACHHOL_WOLFRAM.md`).

| Teil | Punkt | Inhalt | Urteil |
|---|---|---|---|
| r56.1 | 110 (k792) | **Audit Teil 2 (Ring + Spinor):** P1 (exakt) — der Ringkern ist die Faser über ∞ (k780 P1) und die globale Hopf-Verbindung α = Im(z̄₁dz₁ + z̄₂dz₂) ist auf ganz S³ glatt (F = ½ sin θ dθ∧dφ, ∫_{S²}F = 2π, Euler +1); Faser-Holonomie ∮α = 2π ≡ 0 (mod 2π), n·α ebenso (2πn ≡ 0 für alle n ∈ ℤ) — **der Ring ist für ALLE Chern-Normierungen automatisch trivial**; zweite unabhängige Route für die k791-Meridianphase: ∮_C α = 2π cos²χ ≡ ∓2π sin²χ (mod 2π, Identität cos²χ + sin²χ = 1 exakt) — deckungsgleich mit der Kappenfluss-Route; Annulus-Stokes ∮_C α − ∮_Faser α = −2π sin²χ exakt. P2 (exakt) — L(2,1)-Variante (k780 P3 = S³/{±1} = Chern-2-Bündel): Quotientenfaser hat halbe Länge (ψ ~ ψ+π) → Ring-Phase = π (nichttrivial); der Meridian liftet doppelt (k781 P1, Bestand) → Meridian-Phase ∓4π sin²χ ≈ 3,7933 rad (weder ≡ 0 noch ≡ π); sin²χ = β² = 0,301860 (Schichtanker h354 (i-a)). P3 (exakt) — Ring-Kopplung: additive Schließung K·L + φ_ring ≡ τ₀ (mod 2π) → β = 2/(k + c − φ/2π) → k-Intervall [4,49760; 4,50230] für φ = π (L(2,1)-Skalar UND S³-Spinor) und [4,24760; 4,25230] für φ = π/2 (L(2,1)-Spinor) — **kein ganzzahliges k** (Margins 0,4976 / 0,2476) → beide Ring-Kopplungen LEER. P4 (exakt) — Meridian-Kopplungs-Scans: gekoppelte Schließung K_perp·r ± f·sin²χ = z, f ∈ {½, 1, 2}, beide Quadratzweige (symbolisch via sympy verifiziert), K_perp ∈ {1,2}, k = 2…60, z = 1…80, Filter unverändert k790 (Fenster, Tiefe, z-/k-Minimalität, Grundbereich): **alle 6 Varianten LEER**; f = 1/σ = +1 reproduziert exakt das k791-P4b-Bild (genau 1 Roh-Fenstermitglied (K=2, k=18, z=10), tot an z-Minimalität — **Regression bestanden**); f = ½: Roh-Treffer (1,18,5) und (2,11,6), tot an z-Minimalität; f = 2: (1,20,6) und (2,12,7), tot an z-Minimalität; σ = −1: überall roh leer | Erkundung (exakt, P0–P5; **8er-Audit komplett tot, Wand hintergrundfrei**) |

Kern:
- **Exakt:** der Ring ist für alle Chern-Normierungen trivial (Faser!); zweite unabhängige Route für
  die k791-Meridianphase (∮_C α = 2π cos²χ ≡ ∓2π sin²χ); die L(2,1)-Ring-Phase π und die
  verdoppelte Meridian-Phase sterben am Fenster (kein ganzzahliges k, Margins 0,4976 / 0,2476);
  alle halbzahligen/verdoppelten Meridian-Kopplungen sind leer.
- **Urteil:** das 8er-Audit (Struktur × Kopplung × Loop) ist komplett tot — die Wandkette ist in
  beiden Überlagerungsstrukturen und beiden Kopplungsstufen **hintergrundfrei**; die Schließungen
  (Θ ≡ π am Meridian, K·L ≡ τ₀ längs des Rings) sind **rein wand-intern**; die k791-Abkopplung gilt
  in allen 8 Kombinationen.
- **Korollar:** die (1,1)-Kurve (Lichtlinie, h352) kombiniert beide Grundphasen — ihre
  Hintergrundanteile sind durch dieselben Ausschlüsse gedeckt.
- **Rest-Struktur unverändert (k791-Stand):** erzwungene Monodromie-Struktur + minimale Varianz
  (K_perp ≠ 0) + ausgangsinvariante Rate {1, 2} + Abkopplung der Hintergrundphase (jetzt
  vollständig: beide Loops, beide Kopplungen, beide Strukturen) + Träger-Lesart + Bit H540.
- **Grenzen:** L(2,1) ist die offene k780-Variante, nicht die dokumentierte Struktur; die
  Spinor-Halbphasen sind unter der natürlichen ½-Kopplung gerechnet; Wolfram-Gegenprobe stand bei
  Rundenende aus.

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.12.0 unverändert, Seed-Liste gleich
(6 Zahlen, 1 Bit, 8 Setzungen). Keine Veröffentlichung, kein Zenodo-Schritt.
Nächste Runde: v5-r57; nächste freie Nummern ab H541, k793, Punkt 111 (gegen main und offene
Zweige prüfen).
