# Vorab k811 — Registerbreiten-Konditionierung: ε-Selektion über den Füllstand am Leiterende (Stufe 3, Route „Leiterende“)

**Datum:** 10.12.2026 · **Runde:** v5-r74 (Punkt 128) · **Freie Nummer:** k811
**Anlass:** k809 hat die Stufe-3-Route „Ruhen am Ziel“ geleert (B(n_z(ε), ε) = 1
hat über 805 Stützstellen KEINE Wurzel, B ∈ [0.8812, 0.9884]); die
N_gate-Zählroute ist seit i4_registerbreite.md offen (Z1). k810 hat die
Ruhekarte geliefert: η_Ruhe(ε) gleitet mit ε (1.14–1.32), kein Treffer auf
dokumentierter η-Skala, Ruhefenster scharf getrennt von η_t. Beide bisherigen
Stufe-3-Routen konditionieren am **Ziel** (η_t bzw. das es enthaltende
Intervall). k811 prüft die dritte, strukturell andere Konditionalisierung:
nicht am Ziel, sondern am **dokumentierten Leiterende N_MAX = 120**.

## Frage (konditional, kein Fit)

Für welche ε gilt B(119, ε) = 1 — d. h. die Kaskade erreicht den Füllstand 1
exakt an der Registerbreite (Kreuzung zwischen Intervall 119 und 120)?
**WENN** die dokumentierte Registerbreite genau die Stelle ist, an der die
Kaskade voll wird, **DANN** ε = ε\*. Das ist eine konditionale
Schließungsbedingung wie in k809 — sie bindet ε an eine dokumentierte
strukturelle Größe (N_MAX = 120, Registerbreite), nicht an η_t.

## Maschine (unverändert, k771/k804 + k807/k808-Berichtigungen)

Leiter ω_n = 4/(n + τ), τ = −0.719562; m = cosh 2η; Paar-Maschine 2×2
geschlossen K = [[ω², ε], [ε, m²]]; EXAKT-Methode wie k808/k809/k810:
Spaltensummen an den Eintrittspunkten, Ab analytisch
(√(ω²+m²) − (ω+m))/2 am Eintritt, B(n) = (S₁ − S₂)/|Ab| mit
S₁ = Σ_{k≤n} pair(ω_k, m_{n+1}), S₂ = Σ_{k≤n} pair(ω_k, m_n).
SymPy, dps 50, **keine Imports aus k806–k810-Skripten**.

## Definitionsbereich

ε ∈ [ε_lo, ε\*_b] mit ε_lo = 4γ_L/(120 + τ) = 0.062538 (am unteren Rand gilt
x_120 = γ_L — Koppelpunkt zur k809-Domain) und ε\*_b = 1.6244387544 (Var-b-
Grenze, k807 P2). η_e(120, ε) erfordert ε ≥ 4/(120 + τ) ≈ 0.0335 — die
Domain ist also überall eintrittsfähig.

## Prüfungen vor dem Scan (nicht blind, vorab fixiert)

- V1 Reproduktion der k808/k809/k810-Referenzen (tol 5·10⁻⁸):
  B_exakt(15, ½) = 0.94383010; B_exakt(8, 1) = 0.92675020.
- V2 k810-Link (tol 5·10⁻⁸): B_exakt(119, 0.2) = 0.99910751.
- V3 Ab analytisch = pair_eint am Eintritt (Stichproben, ≤ 10⁻²⁰).

## Hauptrechnung Q1 (Scan + Bisektion)

g(ε) = B(119, ε) − 1 auf 25 linearen ε-Punkten in [ε_lo, ε\*_b]; ALLE
Vorzeichenwechsel werden gemeldet; je Wurzel Bisektion (tol ε 10⁻¹²).
Monotonie-Report (Zahl der Vorzeichenwechsel). Klammer-Erwartung aus k810:
g(0.2) = −8.9·10⁻⁴ < 0, g(0.3) > 0 (Kreuzung 93/94) → mindestens eine Wurzel
in (0.2, 0.3).

## Q2 — η_Ruhe(ε\*) und Skalenvergleich

η_Ruhe(ε\*) ∈ [η_e(119, ε\*), η_e(120, ε\*)); Mitte verglichen mit den
k810-Skalen {η_t, π·x_t/2, η_min(1), η_min(½), η_max = 3}; ε\* verglichen
mit den k809-Skalen {½, 1, H74 = 1.2385550, ε\*_b = 1.6244388,
γ_L = 1.8647011}. Look-elsewhere: 1 Wurzel × 5 + 5 Skalen — Zufallstreffer
sind a-priori plausibel; nur strukturell begründete Treffer zählen als
Befund.

## Q3 — Schwellenfamilie (deskriptiv, Menü, kein Schließungsanspruch)

ε_n = 4γ_L/(n + τ) für n = 4..120: die ε-Werte, bei denen η_t exakt auf der
Eintrittsschwelle des Intervalls n läge (η_e(n, ε_n) = η_t). Werte in der
Domain werden tabelliert mit Abstand zur nächsten dokumentierten ε-Skala.

## Erwartung / Falsifizierbarkeit

Mindestens eine Wurzel in (0.2, 0.3) — andernfalls wäre die k810-Klammer
falsch (Widerlegung möglich). Ob ε\* auf einer dokumentierten Skala liegt,
ist OFFEN; ein Treffer wäre der erste Stufe-3-Kandidat seit k806, ein
Nichttreffer leert die Route „Leiterende“ und bestätigt das Bild, dass die
Bombe die Dynamik klassifiziert, aber ε offen lässt.

## Grenzen

n = 119 fix (nur das Leiterende wird konditioniert); Aussagen über B
jenseits von N_MAX nicht Teil der Runde; ε-Scan linear mit 25 Punkten, die
Wurzel selbst kommt aus der Bisektion (rasterunabhängig). Wolfram-
Querverifizierung der B(119)-Werte ist über GET-URLs grenzwertig
(Summen ~21 KB) und wird ggf. über Chunking nachgelagert.

## Buchführung

Vorab-Protokoll vor dem Lauf committet; Register v5.12.0 unverändert;
nächste freie Nummern danach H545, k812, Punkt 129.
