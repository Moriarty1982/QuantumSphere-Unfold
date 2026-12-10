# v5-r55: Faserphasen-Alternative für die Meridianrate widerlegt (Punkt 109, k791)

Runde mit einer Rechnung (k791, exakt in sympy + mpmath dps 80 + Fraction; **nicht blind** —
Vorab-Kriterien P0–P5 im Skriptkopf, vor der Auswertung fixiert). Ergebnis in einem Satz: die
Hintergrund-Faserphase (Hopf-Verbindung der Faserung S³ → S²) kann die Meridianrate K_perp nicht
tragen — am dokumentierten Ausgang Θ_H = 2π·β² = 1,896640 rad verletzt sie die gekoppelte
Schließung K_perp·r + β² ∈ ℤ um 0,3019 (beide Bestandsraten), die Fenster unter reiner
Hintergrund-Schließung sind exakt leer (β ∈ {0, ½, 1/√2, √3/2, 1} — keiner im Fenster; exakt über
Fraction), die selbstkonsistente gekoppelte Kette ist LEER — **die Abkopplung der
Hintergrund-Faserphase vom Meridian ist vom Fenster + dokumentiertem Ausgang ERZWUNGEN** (bisher
implizit in k785 Q1, jetzt explizit); die Meridianrate ist wand-intern. Anschluss an k790 (Punkt
108, dort P2/SC). Punkt 109 der OP1-Erkundung („OP1: Verhältnis-Herkunft und Stelle aufbauen");
Commit k791 vom 09.12.2026 (Nacht), der Nachtrags-Kopf im OP1-README trägt den 10.12.2026.
Register v5.9.0, v5.10.0, v5.11.0 und v5.12.0 (v5-r43) unverändert (eingefroren). Seed-Liste:
**6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich). Rundentext: Label
`sec:v5-r55-faserphase-meridianrate-widerlegt`, Teil v5-r55.1.

Ordner: `notes/research/op1_topologie_pruefung_2026_12_09/` (k791 mit `run/`-Ausgabe;
Wolfram-Nachhol-Liste: `notes/research/op_stelle_aufbau_2026_12_09/NACHHOL_WOLFRAM.md`).

| Teil | Punkt | Inhalt | Urteil |
|---|---|---|---|
| r55.1 | 109 (k791) | **Faserphasen-Alternative widerlegt:** P1 — Holonomie hergeleitet (exakt): Basisbild des Meridians = Breitenkreis mit Öffnungswinkel 2χ (\|h\| = cot χ, tan(θ₀/2) = tan χ); Meridian-Scheibe → Kugelkappe um ∞ vom Grad 1, Ω = 2π(1−cos 2χ) = 4π sin²χ; Holonomie-Phase = Kappenfluss (Stokes, dA = h*F global): **Θ_H = 2π·sin²χ** (Euler-1-Normierung; Normierung ×2: 4π·sin²χ) — **die Formel ist neu** (nicht Bestand), das Urteil normalisierungsunabhängig; Schichtanker sin χ = β aus h354 (i-a)/h353. P2 — dokumentierter Ausgang: sin χ = β⁺ → Θ_H = 2π·β² = **1,896640 rad** — weder kongruent 0 noch π (mod 2π; Abstände 1,897 / 1,245; Norm. 2: 2,490 / 0,652), auch nicht τ₀ (Abstand 2,126); die gekoppelte Schließung K_perp·r + β² ∈ ℤ verletzt der Ausgang für **beide** Bestandsraten um **0,3019**. P3 — reine Hintergrund-Schließung (exakt, Fraction): Θ_H ≡ 0 ⇔ β ∈ {0, 1}; Θ_H ≡ π ⇔ sin²χ = ½ ⇔ β = 1/√2 (**die Auswahlgrenze**, h354 (iii-b) — der einzige Degenerationspunkt mit dem Blattwechsel, 0,157 über dem Fenster); Norm. 2 zusätzlich β ∈ {½, √3/2}; exakt [w₁², w₂²] = [0,30148; 0,30226] enthält keinen Kandidaten → **das Fenster ist unter Hintergrund-Schließung leer**. P4 — selbstkonsistente gekoppelte Kette: β² + (K_perp(k+c)/2)·β − z = 0, β = (−A+√(A²+4z))/2 (symbolisch gelöst); Scan k = 2…60, z = 1…80, K_perp ∈ {1,2}, k790-Filter (Fenster, Tiefe r ≥ d, z-Minimalität, k-Minimalität, Grundbereich): (a) unkoppelte Kontrolle reproduziert exakt (K_perp, k, z, r) = (1,4,1) und (2,4,2), β = 0,549417509080936… (30 Stellen …4768); (b) gekoppelt **LEER** — genau ein Roh-Fenstermitglied (K_perp = 2, k = 18, z = 10, β = 0,549753447, Fenster-Margin 2,7·10⁻⁵) scheitert an z- UND k-Minimalität; (c) Auswahl-Logik (z-minimal je (K_perp, k)): alle tot, engster Fehlschlag K_perp = 1, k = 3, z = 1: β = 0,538141, **0,0109 unterhalb des Fensters** | Erkundung (exakt, P0–P5; **widerlegt unter Bestand + Fenster**) |

Kern:
- **Hergeleitet (neu, exakt):** die Holonomie-Formel Θ_H = 2π·sin²χ (Kappenfluss, Stokes, dA = h*F
  global; Normierung ×2: 4π·sin²χ) — das Urteil ist normalisierungsunabhängig (beide Normierungen
  geprüft).
- **Widerlegt:** die Faserphasen-Alternative für die Meridianrate — am Ausgang verletzt sie die
  Kopplung um 0,3019, das Fenster unter Hintergrund-Schließung ist exakt leer, die gekoppelte Kette
  ist leer; das einzige Roh-Fenstermitglied (2, 18, 10) stirbt an z-/k-Minimalität; engster
  Fehlschlag der Auswahl-Logik: β = 0,538141, 0,0109 unter dem Fenster.
- **Erzwungen (jetzt explizit):** die Abkopplung „die Hintergrund-Faserphase koppelt nicht an den
  Meridian" (bisher stillschweigend in k785 Q1); strukturfreundlich paradoxfrei — die Hintergrundphase
  könnte global weiterexistieren, nur ihre Kopplung AN DEN MERIDIAN schließt das Fenster aus (am
  Auswahlgrenzen-Punkt β = 1/√2 degeneriert sie mit dem Blattwechsel).
- **Rest-Struktur:** erzwungene Monodromie-Struktur + minimale Varianz (K_perp ≠ 0) +
  ausgangsinvariante Rate {1, 2} + Abkopplung der Hintergrundphase (explizit + erzwungen) +
  Träger-Lesart (getragen) + Bit H540.
- **Grenzen:** Wolfram-Gegenprobe stand bei Rundenende aus.

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.12.0 unverändert, Seed-Liste gleich
(6 Zahlen, 1 Bit, 8 Setzungen). Keine Veröffentlichung, kein Zenodo-Schritt.
Nächste Runde: v5-r56; nächste freie Nummern ab H541, k792, Punkt 110 (gegen main und offene
Zweige prüfen).
