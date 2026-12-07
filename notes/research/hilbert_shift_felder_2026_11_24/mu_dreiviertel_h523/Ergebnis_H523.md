# Ergebnis H523 (k755): Gibt der Bestand μ = ¾ her? Urteil: widerlegt

Stand 07.12.2026. Vorab-Notiz `Vorab_H523.md` (vor der Rechnung committet). Rechnung `k755_mu_selbstkonsistenz.py` → `k755_out.txt`
(Python, mpmath), Gegenprobe und K2 symbolisch `k755b_gegenprobe.wl` → `k755b_out.txt` (Wolfram). Beide Rechnungen stimmen in allen
gezeigten Stellen überein.

## Urteil
**Widerlegt.** Kein Paar aus Masse und Lesart gibt β im m_W-Fenster (K1: 0 von 12), μ = ¾ ist in Schwarzschild–de Sitter durch nichts
ausgezeichnet (K2), und der Bestand hat keine Abbildung der zwei Horizonte auf zwei Frames (K3). μ ≈ ¾ bleibt ein nachträglicher
Zahlentreffer, rückwärts bestimmt.

**Seed-Liste:** gleich (6 Zahlen, 1 Bit, 8 Setzungen). Z1 und S2 unberührt. Register v5.11.0 unverändert, OP1 offen.

## K1: Selbstkonsistenz (0 Treffer von 12)
Am Registerwert geben die Massen μ = 0,784 (M1), 0,655 (M2 = M3), 0,602 (M4) statt 0,750. Fixpunkte β* der Gleichung
„Lesart(μ(β)) = γ_L(β)“:

| Masse | L_T | L_u | L_A |
|---|---|---|---|
| M1 (de-Sitter-Augenblick) | 0,54147 (−44σ) | 0,61059 | 0,60387 |
| M2 (heute, H96) | 0,57735 (+154σ) | 0,72007; 0,96846 | 0,69562 |
| M3 (Materie innerhalb r_c) | wie M2 | wie M2 | wie M2 |
| M4 (Portgewicht B) | 0,59476 | 0,74316 | 0,72002 |

Fenster: |β* − 0,5494056| ≤ 3,6·10⁻⁴. Der nächste Fixpunkt (M1 mit L_T) liegt 7,9·10⁻³ daneben, das sind 44σ in m_W.

## K2: nichts zeichnet μ = ¾ aus
- Die Horizonte bei μ = ¾ sind Wurzeln von 2x³ − 6x + 3 (x = √3·r), irreduzibel; r_b/r_c = 0,40298, A_b/A_c = 0,16239,
  (S_b + S_c)/S_dS = r_b² + r_c² = 0,74257, T_b/T_c = 1,86498: keine rationale Zahl.
- Kein Extremum: T_b/T_c und A_b/A_c sind monoton in μ; die Loch-Temperatur in Bousso–Hawking-Normierung fällt bis zum Rand, die des
  kosmologischen Horizonts steigt durchgehend (0,325; 0,437; 0,523 bei μ = 0,01; 0,75; 0,99).

## K3: keine Zuordnung Horizonte ↔ Frames
- Register-Temperaturen (H519): R hat Θ = 0, M und T haben ±1,1978. Ein Verhältnis M : R ist nicht endlich, M : T ist −1. Ein
  Temperaturverhältnis γ_L kommt dort nicht vor.
- γ_L = u_M/u_R (H296) ist ein Verhältnis von Energiedichten desselben Feldes für zwei Beobachter. Die Lesart L_u (T⁴) setzt das um und
  gibt mit keiner Masse einen Fixpunkt im Fenster.
- In Schwarzschild–de Sitter ist T_b/T_c kein Lorentz-Faktor: Für ruhende Beobachter gilt Tolman (Rotverschiebung), und das Verhältnis
  hängt nicht vom Beobachter ab. Isolierte Horizonte zählen beide mit demselben γ (H519, KB1).

## Nachträglich gesehen (zählt nicht)
- **M3 ≡ M2 exakt:** Mit M = Ω_m·H₀²·r_c³/2 und Λ = 3H₀²(1 − Ω_m) ist der kosmologische Horizont genau der Hubble-Radius, r_c = 1/H₀.
  M3 ist also kein eigener Kandidat; unabhängig sind 9 Paare, nicht 12.
- **T_b/T_c = 2 exakt bei μ = 1/√2** (Wolfram, FullSimplify). Der Fixpunkt M2 mit L_T liegt genau dort: Ω_m = ⅓, β = 1/√3, γ_L = 2.
  Das ist eine Eigenschaft der Lösung, kein Befund für das Modell (154σ außerhalb in m_W).

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (zwei Rechnungen):** die Fixpunkte, die Aussagen zu K2, die Identitäten M3 ≡ M2 und T_b/T_c(1/√2) = 2.
- **Gesetzt (Vorab-Notiz):** Katalog der Massen, die drei Lesarten, das Fenster.
- **Nicht blind:** Ziel μ ≈ ¾ war bekannt; M1 mit L_T und M2 waren vorab überschlagen (in der Vorab-Notiz offengelegt).
- **Grenzen:** Geprüft ist nur der feste Katalog. Eine Masse, die der Bestand später am de-Sitter-Augenblick definiert, wäre ein neuer Test.

## Berichtigungen
Keine.
