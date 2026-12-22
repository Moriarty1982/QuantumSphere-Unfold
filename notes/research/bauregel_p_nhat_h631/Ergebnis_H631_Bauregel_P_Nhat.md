---
test: H631
blind: partial
not_blind: ["Teil a1 und a2 (Bauregel aus H261/H451, c aus H263; Gleichheit vor der Rechnung sichtbar)", "Teil b3 (der Fixpunkt ist die H496-Zahl 0,0413848, die als dieser Fixpunkt definiert ist)", "Teil c (Zahlen aus H630, Fassung b2)", "Erwartung zu Teil d (H630 e)"]
---

# Ergebnis H631 (k906): P und N̂ tragen nach der Bauregel dieselbe Zahl; ihren Wert legt die Regel nicht fest

**Stand:** 22.12.2026. Vorab-Notiz: `Vorab_H631_Bauregel_P_Nhat.md` (Commit 197b18c, vor der Rechnung, unverändert). Rechnung
`k906_test_h631.py` (Ausgabe `k906_out.txt`: 5 PASS, 1 FAIL), Bestandssuche `k906_bestand.txt`, Gegenprobe `k906b_gegenprobe.wl`
(Ausgabe `k906b_out.txt`), Commit cf13b08.
Modell: Hypothese, Kriterien und Urteil Claude Fable 5.2 (Cloud-Thread); Bestandssuche, Rechnung und Gegenprobe Subagenten
(Claude Sonnet 5.6) und Wolfram Language (MCP).

## Urteil

**Trägt teilweise nach Wortlaut der Vorab-Regel (a erfüllt, b erfüllt, d nicht erfüllt). In der Sache nur umbenannt.**
Die Gleichheit „dieselbe Zahl in P und N̂“ ist die Bauregel selbst (H261/H451), keine neue Herleitung. Kriterium b ist nur
erfüllt, weil b3 die H496-Zahl zuließ, die als genau dieser Fixpunkt definiert ist (Mangel der Vorab-Notiz, siehe unten). Keine
Bestandsstelle sagt, an welcher Größe des Im-Sektors der gemeinsame Versatz gelesen wird.

## Befunde

**a (Gleichheit, exakt, zwei Werkzeuge).** Δo(x) = o(π/6 − x) − o(π/6) = 2 sin(x/2)·o(−π/3 − x/2), ‖Δo‖ = √6·sin(x/2),
κ = 4√(2/3)·sin(x/2) (= λ·6√(2/3)·sin(x/2) mit λ = ⅔). ⅔·L(Δo(x)) ist exakt das P aus k525 (symbolischer Rest 0). N̂(π/6 − x)
hat c = √2·o₁ und b² = ((o₂ − o₀)² − o₁²)/4 aus demselben Vektor o(π/6 − x). Also P = P[o_ν − o_Baum] und N̂ = N̂[o_ν] mit einem
o_ν. Konvention und nicht gefolgert: die Zuordnung Z01, das Gesamtvorzeichen (Bit SÂ), die Basis E1/E2 mit a₀ = 30°, der Drehsinn.
Folge: Fassungen mit verschiedenen Zahlen in P und N̂ (H630 b1) sind keine Stellungen der Bauregel. Die gemischte Fassung
„P mit x_A, N̂ mit x_C“ verletzt sie um ‖ΔP‖/‖P‖ = 0,04175 (Winkel 0,047°). Die nachträgliche Beobachtung aus H630 (θ₁₃-Zug
−0,06 in dieser gemischten Fassung) gehört damit zu keiner zulässigen Stellung.

**b (Wert aus dem Im-Sektor).** Die Abbildung F: x ↦ x_C(x) hat in [0; 0,2] genau einen Fixpunkt x_S = 0,041384816730 mit
F′(x_S) = 0,0878 (anziehend). F(x_A) = x_C = 0,041229561986, x_S − x_A = 0,00180748. x_S ist die Selbstkonsistenz-Zahl aus H496
(Abstand 3·10⁻¹¹), nicht x_A. Neu und blind sind nur Eindeutigkeit und Stabilität. F(x) − x_A ist kein Polynom α κ² + β κ⁴
(Rest 9,4·10⁻⁵); cos δ_e ist Wurzel einer Kubik in κ (nachträglich).
Grenze: Der Fit mit festem Startwert springt zwischen x = 0,1680 und 0,1685 auf das andere Vorzeichen von √m_e; auf dem stetigen
Ast ist F streng monoton, der Fixpunkt ist derselbe.

**c (Daten, nicht blind, FAIL).** Ein-Zahl-Fassungen:

| Zahl | x | χ² | z_R |
|---|---|---|---|
| x_A (Register) | 0,0395773 | 6,72 | +1,78 |
| x_C | 0,0412296 | 3,44 | +1,00 |
| x_S (Fixpunkt) | 0,0413848 | 3,56 | +0,93 |
| M_Z | 0,0407617 | 3,54 | +1,22 |

Abstand 3,28 < 4. Rückwärts bestimmt, keine Herleitung: Minimum x* = 0,04106 mit 1σ-Bereich [0,04025; 0,04187], χ² = 3,40;
x_A liegt außerhalb (Δχ² = 3,32, rund 1,8σ), x_C, x_S und M_Z liegen innerhalb.

**d (Bestand, nicht erfüllt).** `v5-research-layers.tex:17805`: „No passage says whether, with P present, the phase of C or that
of the eigenvalues of M is meant“. H496 (`k727_fundstellen.md:30`): „Keine Quelle sagt, ob Z2 für C (ρ = 1) oder für M = C + P
gelesen wird.“ H496 Ergebnis Z. 25 setzt das Vorgehen „φ aus m_e/m_μ und K = ⅔ an der ungestörten Form, P aus φ“. H273: der
gemeinsame Versatz ist Setzung. Die Suche war gezielt, nicht vollständig.

## Hergeleitet, gesetzt, nachträglich

- Hergeleitet (exakt): die Identitäten in a; Eindeutigkeit und Stabilität des Fixpunkts (numerisch, zwei Werkzeuge).
- Gesetzt: die Bauregel selbst (H261, H451, mit P(o_Baum) = 0 = S3), λ = ⅔ (Z4), Vorzeichen und Basis, die Lesart, an welcher
  Größe der Versatz gelesen wird (Register: x_A).
- Nur umbenannt: „gemeinsamer Versatz“ in S3 heißt „P und N̂ sind aus demselben o_ν gebaut“.
- Rückwärts bestimmt: x*.
- Nachträglich, kein Befund: die Kubik für cos δ_e in κ.

## Mängel der Vorab-Notiz

- b3 ließ eine Zahl zu, die als der gesuchte Fixpunkt definiert ist; damit war b bei jedem eindeutigen, anziehenden Fixpunkt
  erfüllbar. Künftig nur Zahlen zulassen, die unabhängig vom Prüfgegenstand definiert sind.
- Der Astwechsel des Fits war nicht vorgesehen; F′ ohne Schrittweite angegeben (verwendet 10⁻⁵).

## Grenzen

Im Wolfram-χ² stammen σ_x (Monte Carlo) und die Messwerte aus der Python-Rechnung, dieser Teil ist nicht unabhängig. Messwerte wie
in k905 (NuFIT 6.1), nicht neu am Original geprüft. Ob die Mischungswinkel die Übertragung H45 enthalten, ist wie in H630 nicht
geprüft. Python gegen Wolfram: 26 Werte, größte relative Abweichung 7,1·10⁻⁸ (χ²_min, Druckgenauigkeit), sonst ≤ 10⁻⁸.

## Seed-Liste

Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). S3 bleibt; der Zusatz „gemeinsam“ ist auf die Bauregel umgeschrieben, nicht
hergeleitet. Offen bleibt, an welcher Größe Z3 gelesen wird. Register v5.16.0 unverändert, OP1–OP5 offen.

## Mögliche Folgetests

- Vorhersage für JUNO vorab festschreiben: R aus x_A (Register) gegen R aus dem Fixpunkt x_S, beide in der Ein-Zahl-Fassung.
- Prüfen, ob eine Wirkung oder Abschlussbedingung den Fixpunkt verlangt (dann fiele die Lesart „x an der ungestörten Form“).
