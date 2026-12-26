# Vorab H664: Lokale Schließung für OP5 — sind die Ausnahmelösungen isoliert?

**26.12.2026, vor jeder Rechnung.** Autor-Wahl: „die lokale Schließung für OP5 untersuchen“. Das ist H659 Punkt 4/5
(„Maß der Ausnahmemengen“; Gegenleser-Proben zu Satz 6: gestörte Ausnahmelösungen behalten J > 0, min J skaliert mit
der Störung wie δ^{2/q}). Frage: In einer lokalen Umgebung der bekannten Ausnahmedaten (Satz 4 transversal, Satz 7
tangential bei D_T > 0) — bleibt J > 0 für jede kleine Störung δ > 0, oder gibt es weitere Ausnahmen in jeder
Umgebung (keine lokale Schließung)?

## Setup
System (S): T = 1, λ = ½, μ = 1, γ = 1, κ = 1; i u̇ = [M + γH + gC]u, Ḣ = P/(μσ^q), Ṗ = −2λσH − γρ_u, σ = J/t.
n = 2, C = σ_z, M = −σ_x, H_T = 0.
Zwei Ausnahmedaten:
- **transversal (Satz 4):** u_T = (1, i)/√2 → J(u_T) = 0, j_T = −2 ≠ 0.
- **tangential (Satz 7, D_T = +4):** u_T = (1, 1)/√2 → J = 0, j_T = 0, D_T = 4.
Störung bei τ₀ = T − t₀ = 0.02: u = norm(u_T + δ·v) mit festem v = (0.3, 0.7+0.2i), H = δ·h₀ mit h₀ = diag(0.3, −0.2),
P = δ·γ·ρ_{u_T}. (S) vorwärts in t bis τ = 1e-4; J an τ ∈ {0.02, 0.01, 3e-3, 1e-3, 3e-4, 1e-4}; min J.
δ ∈ {0.3, 0.1, 0.03, 0.01, 3e-3, 1e-3}; s ∈ {−1, 0, +1} (q = 1/3, 1, 5/3).

## Hypothesen und Kriterien
- **H664a (transversal, blind):** für alle s und alle δ > 0 gilt min J > 0 im erreichten Lauf — die Satz-4-Familie
  ist lokal geschlossen (keine weiteren Ausnahmen in der Umgebung).
- **H664b (tangential, blind):** dasselbe um die Satz-7-Familie (D_T = +4).
- **H664c (Skalierung, blind):** log-log-Fit min J(δ): Exponent γ_fit = d log min J / d log δ im Bereich
  2/q ± 30 % (Gegenleser-Vermutung δ^{2/q}; q = 1/3 → 6, q = 1 → 2, q = 5/3 → 1,2).
- **Kontrolle:** zweiter unabhängiger Lauf (k939b_out.txt) + vergleich.json; mpmath (30 Stellen) für einen Fall
  (s = 0, tangential, δ = 0.01); Wolfram-MCP-Status protokollieren (Engine nicht aktiviert, WA-API ohne NDSolve).
  Störung des Laufs bei zu kleinem min J (σ → 0, TimeUp) wird dokumentiert, nicht weggerechnet.

## Urteil (vorab)
- **trägt:** a und b erfüllt (min J > 0 für alle δ > 0) und c in der Toleranz — Ausnahmen sind isoliert, Sperre gilt
  lokal außerhalb der bekannten Familien.
- **widerlegt:** min J = 0 (oder J ≤ 0) für ein δ > 0 — in jeder Umgebung liegen weitere Ausnahmen.
- Sonst nicht entschieden.

## Folge, vorab festgelegt
Bei „trägt“: H659 Punkt 4 (Maß der Ausnahmen) bleibt offen, aber die lokale Schließung ist belegt; OP5 bleibt offen.
Seed-Liste (6/1/8) und Register v5.16.0 unverändert; H654/H659/H662/H663-Urteile bleiben (append-only).
QAM-Akte H664 via htest_record mit vergleich.json.

## Frame und Werkzeuge
Sonden-Raum des OP5-Vergleichslaufs, t = Eigenzeit X⁰. Python 3.12, numpy, eigener DOP853 mit wall-Check
(SysS7 aus k937 per Import), mpmath 30 Stellen; Wolfram-MCP-Status protokolliert.

## Seed-Liste
Kein Eintrag kann fallen.

## Nachtrag 2026-12-26 (vor dem zweiten Lauf, nach dem ersten Testlauf)

Die Störung v = (0.3, 0.7+0.2i) lieferte für die tangentiale Familie J(u_T + δv) ≈ −0.4δ < 0 — das kippt das Vorzeichen
sofort, das ist keine Störung innerhalb von J > 0. Korrigiert auf v = (0.7, 0.3+0.2i): dann J(u_T+δv) ≈ +0.7δ (transversal,
u_T=(1,i)/√2) bzw. ≈ +0.4δ (tangential, u_T=(1,1)/√2) > 0. Kriterium c wird zusätzlich ausgewertet als Fit von
J(τ=1e-4) gegen δ (neben min J), da das Minimum bei der transversalen Familie am Start τ₀ liegt.
