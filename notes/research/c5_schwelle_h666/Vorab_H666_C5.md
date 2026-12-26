# Vorab H666: C5 — Detektorschwelle versus exaktes endliches Nullwerden von J

**26.12.2026, vor jeder Rechnung.** Autor-Wahl „weiter“ nach v5-r180; C5 = Issue #13 („Detektorschwelle versus exaktes
endliches Nullwerden prüfen“). Stand: OP5 global geschlossen (v5-r180, H665): Sperre gilt fast überall, Ausnahmen =
Satz-4-Familie (transversal, j_T≠0) und Satz-7-Familie (tangential, j_T=0, D_T>0), Maß null, lokal isoliert (v5-r179).
Frage: Ab welcher Detektorschwelle ε ist das Nullwerden von J physikalisch unsichtbar — und wie verhält sich die
Ausnahme-Minima min J(δ) gegen ε?

## Setup
System (S): T=1, λ=½, μ=1, γ=1, κ=1; n=2, C=σ_z, M=−σ_x, H_T=0. Drei Messreihen:
- **H666a (Monte-Carlo, blind):** N=64 zufällige Starts (Saat 666, je s∈{−1,0,+1}), t₀=0.98, u resampelt bis J(u)>0.05,
  H,P=0.1·zufällig hermitesch; (S) bis τ=1e-3. Kriterium: Anteil der Läufe mit min J < ε für ε ∈ {1e-1, 1e-2, 1e-4,
  1e-6, 1e-8}; erwartet: Anteil → 0 für ε → 0 (exaktes Nullwerden nur auf Maß-null-Familien, H665). Gemessen wird die
  empirische Verteilung von min J (kleinstes min J, Median, Anteil je ε).
- **H666b (Satz-4-Ausnahme gestört, blind):** u_T=(1,i)/√2 (j_T=−2), Störung δ wie in H664 (v=(0.7,0.3+0.2i),
  H=δ·diag(0.3,−0.2), P=δγρ), τ₀=0.02, bis τ=1e-4. Kriterium: min J(δ) > 0 für alle δ (wie H664), zusätzlich: ab
  welchem δ fällt min J unter ε (für ε = 1e-6, 1e-8) — dokumentieren.
- **H666c (Satz-7-Ausnahme gestört, blind):** u_T=(1,1)/√2 (D_T=+4), gleiche Störung. Dasselbe.
- **Kontrolle:** mpmath (30 Stellen) für 2 Monte-Carlo-Starts und 1 gestörten Satz-4-Lauf; Wolfram-MCP-Status
  protokollieren; QAM-Akte via vergleich.json.

## Urteil (vorab)
- **trägt:** a: Anteil(min J<ε) fällt mit ε gegen 0 (exaktes Nullwerden unsichtbar für ε>0 jenseits der Maß-null-
  Familien); b/c: min J(δ)>0 für alle δ, und der ε-Durchgriff erst bei dokumentierten δ. Dann ist C5 beantwortet:
  physikalisch zählt die Schwelle, das exakte Nullwerden ist nur auf den bekannten Familien exakt.
- **widerlegt:** a: positiver Anteil auch für ε→0 jenseits der Familien, oder b/c: min J = 0 für δ>0.
- Sonst nicht entschieden.

## Folge, vorab festgelegt
Bei „trägt“: C5 (Issue #13) beantwortet und OP1/C6 (Issues #10/#14) um die Abschlussbedingung „kein exaktes Nullwerden
fast überall, Schwelle ε>0 unsichtbar“ ergänzt. Seed-Liste (6/1/8) und Register v5.16.0 unverändert; append-only.

## Frame und Werkzeuge
Sonden-Raum des OP5-Vergleichslaufs, t = Eigenzeit X⁰. Python 3.12, numpy, eigener DOP853 mit wall-Check (SysS7 aus
k937 per Import), mpmath 30 Stellen; Wolfram-MCP-Status protokolliert.

## Seed-Liste
Kein Eintrag kann fallen.
