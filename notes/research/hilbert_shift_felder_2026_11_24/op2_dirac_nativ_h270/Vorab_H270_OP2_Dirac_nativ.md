# Vorab H270 (k487): OP2 ohne Riemann – Dirac-Operator auf dem J-antisymmetrischen Sektor aus der Feldgleichung der Kopien

**Datum:** 2026-11-29, vor der Rechnung committet. **Anlass:** Marc „probiere erst ob du bei einem der 5 OP's weiter kommst mit dem jetzigen wissen“
(09:46 MEZ). Einschätzung je OP im Thread: OP2 ist das OP, an dem H237/H247/H266/H267 am direktesten ansetzen. Mit Opus. Nummern H270/k487 gegen
`origin/main` (1522d20) geprüft.

**Status: Erkundung mit festgeschriebenen Kriterien.** P0, P1 und P5 folgen vorab aus H237/H247/H266 (nicht blind). P3 und P4 sind vorab analytisch
abgeschätzt (siehe unten), also ebenfalls nicht blind im strengen Sinn; die Zahlen werden trotzdem vor der Rechnung festgeschrieben.

## OP2 in der alten Form
`18_op1_op2_mathematics.tex`, `def:dirac-op-Hplusminus`: Gesucht ist D₋ auf H⁺₋ = im A, A = ½(1 − J), mit (D1) Erhalt des Sektors, (D2) D₋² = L₀|_{H₋}
+ Korrektur, (D3) β_sym als ausgezeichneter Spektralwert oder Versatz, (D4) Kaskadenverträglichkeit. Die alte Schließung von (T1) Existenz und (T2)
Selbstadjungiertheit setzte [J, L₀] = 0 und ein L₀ mit GUE-Spektrum aus der Riemann-Arbeit voraus; seit v4.8.0-r04 ist das keine Beweisquelle (Wiki OP2).

## Vorwissen geprüft
- **k452/H237:** Feldgleichung erster Ordnung D_θ = ∂₀ + Σᵢ L(u_θ(eᵢ))∂ᵢ + L(e₈)∂₈ auf 𝕊-wertigen Feldern, D̄D = Δ (volle 8er-Clifford-Menge mit e₈);
  Kern span{1, e₈}.
- **H247:** S(θ) = exp(θG), G = −½L(e₈) − R(e₈), D_θ = S D₀ Sᵀ; Ladungen 3/2 (Kern) und ½ (sieben Ebenen (eᵢ, e₈₊ᵢ)); Holonomie S(2π) = −1.
- **H266/H267:** L(e₈) = R(e₈) auf dem Kern, = −R(e₈) auf den Richtungen; G = −(3/2)L(e₈) auf dem Kern, +(1/2)L(e₈) auf den Richtungen.
- **k394–k396:** HC-Schleife hat den Fixpunkt ½, nicht β_sym. **H234:** β_sym − ½ nicht aus einer gemeinsamen Feinstufe.
- **r67:** β_sym = 0,5494056410 folgt aus dem Zählpostulat (gesetzt).
- **Zurückgestellte Ideen I1–I6:** kein Auslöser (I1 berührt OP1/OP3, nicht den Operator).

## Setzungen (vor der Rechnung)
- **S1 (J):** J := −L(e₈)R(e₈). Begründung: einzige aus e₈ gebaute Abbildung, die nach H266 auf dem Kern und auf den Richtungen jeweils skalar wirkt; i ↦ e₈ (H242).
  Andere Involutionen (z. B. Konjugation des e₈-Teils, Zeitumkehr z ↦ z̄) sind nicht gemeint.
- **S2 (L₀):** L₀ := Dirac-Hamiltonian der Feldgleichung, Symbol H_θ(k) = Σ_{μ=1..8} k_μ · iΓ_μ mit Γᵢ = L(u_θ(eᵢ)), Γ₈ = L(e₈), auf L²(ℝ⁸, ℂ ⊗ 𝕊).
- **S3 (D₋):** Da [J, L₀] ≠ 0 erwartet wird (P3), ist D₋ die Kompression A·L₀·A auf H₋ (nicht die Einschränkung).

## Vorhersagen
- **P0 (nicht blind, H237):** {Γ_μ, Γ_ν} = −2δ_μν, Γ_μ reell antisymmetrisch ⇒ H_θ(k) hermitesch, H_θ(k)² = |k|². L₀ ist selbstadjungiert (konstante
  Koeffizienten, Fourier), ohne Riemann-Quelle.
- **P1 (nicht blind, H266):** J² = 1; J = +1 auf span{1, e₈}, −1 auf den 14 Richtungen; [J, G] = 0, [J, S(θ)] = 0, [J, L(e₈)] = 0.
- **P2:** C = ½(1 + J) hat Rang 2, A = ½(1 − J) Rang 14.
- **P3 (analytisch abgeschätzt):** [J, L₀] ≠ 0. Γ₈ ist J-gerade; jedes Γᵢ (i = 1..7) hat einen J-ungeraden Teil (Kern ↔ Richtungen). Anteil des ungeraden Teils
  an Σ_μ ‖Γ_μ‖²_F: **7/32 = 0,21875**. Die alte Route (T1) „Einschränkung von L₀“ ist damit nativ nicht gangbar.
- **P4 (analytisch abgeschätzt):** D₋(k) := A H_θ(k) A ist hermitesch auf H₋ und erfüllt **D₋² = |k|²·A − K(k)** mit K = A H C H A, **Rang K(k) = 2** für jedes
  k ≠ 0 mit nichtverschwindendem Richtungsanteil. Spektrum von D₋(k): **±|k| je sechsfach** (zusammen 12) und **±|k₈| einfach** (zwei Moden, die sich nur entlang
  e₈ ausbreiten). Die Zweier-Moden liegen in der Ebene span{u_θ(k̂), u_{θ+π/2}(k̂)} der Richtung k̂ des räumlichen Impulses. Unabhängig von θ (über S(θ)).
- **P5 (nicht blind):** Auf dem Kopien-Kreis (Feld mit S(θ) gekoppelt) trägt H₋ die Ladung ½, der Kern 3/2 ⇒ Spektralversatz auf H₋ = **½** (antiperiodisch),
  nicht β_sym. Liste der parameterfreien Kandidatenzahlen: ½, 3/2, 1/3, 1/7, 6/7, 1/8, 7/8, 3/4, 7/32, 25/32 und ihre Wurzeln. Erwartet: keine liegt innerhalb
  1 % bei β_sym = 0,5494056.

## Urteil (fest)
- **Trägt teilweise**, wenn P0–P4 exakt gelten und P5 keinen Treffer gibt: (T1) und (T2) sind ohne Riemann nativ erfüllt (über die Kompression, mit der
  Korrektur K aus (D2) explizit), (D3) β_sym als Spektralwert folgt nicht; der Versatz ist ½. OP2 rückt dann auf denselben Rest wie OP1.
- **Trägt**, wenn zusätzlich ein Kandidat aus P5 β_sym innerhalb 1 % trifft (dann gesondert prüfen, ob Zufall).
- **Widerlegt**, wenn P3 oder P4 scheitern (z. B. Rang K ≠ 2, kein hermitesches D₋, Spektrum anders) oder J nicht wie in P1 wirkt.

## Werkzeuge
Python `k487_test_h270.py` → `k487_out.txt` (Sedenionen per Cayley–Dickson, eigenständig, Zufallsimpulse). Wolfram `k487b_gegenprobe.wl` → `k487b_out.txt`
(exakt: Clifford, J, Rang von K und charakteristisches Polynom von D₋² für symbolisches k). Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung, kein RUN_TAPE).
