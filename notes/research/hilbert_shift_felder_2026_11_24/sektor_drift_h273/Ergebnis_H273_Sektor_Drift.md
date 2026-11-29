# Ergebnis H273 (k490): Lässt man die Sektoren frei, laufen ihre Winkel auseinander und ihre Spektren werden gleich. Heute darf höchstens der Re-Sektor driften

**Datum:** 2026-11-29. **Vorab:** `Vorab_H273_Sektor_Drift.md` (Commit 381edfd, vor der Rechnung). **Urteil: trägt** (Teil A, führende Ordnung
q → 0⁻; Endpunkte nicht blind, siehe unten). **Werkzeuge:** Python (`k490_test_h273.py` → `k490_out.txt`) und Wolfram unabhängig
(`k490b_gegenprobe.wl` → `k490b_out.txt`). Alle gemeinsamen Zahlen stimmen auf die gezeigten Stellen überein. Qiskit ist nicht einschlägig.

## Frage
Der Autor fragte: „was passiert wenn die sektoren auseinanderdriften?“ Gelesen (gesetzt, dem Autor mitgeteilt): Im-Sektor (geladene Leptonen)
und Re-Sektor (Neutrinos) bekommen statt des gemeinsamen Drehwinkels φ (H168) je einen eigenen Winkel φ_Im, φ_Re. Wohin treibt die
Vakuumenergie die beiden? Was wäre heute beobachtbar? Ergänzend die Lesart aus H271: Was folgt, wenn die Rapidität zwischen den Stufen driftet?

## Abweichung von der Vorab-Notiz (offen gesagt)
Die Vorab-Notiz definiert den Datenpunkt bei endlichem q = −0,0852 über die Versätze off_Im = x_ℓ und off_Re = x_ν. Bei der Rechnung zeigte sich,
dass off_Re(φ) für alle φ mindestens 0,0629 ist. x_ν = 0,0434 ist in diesem Modell im Re-Sektor also nicht erreichbar (−9,2σ). Das ist die
Doppelzählung aus H236: Trägt q den Versatz, liegt der Neutrino-Versatz bei +9,2σ. Nach H236 trägt φ den Versatz, und q ist nur das Vorzeichen
der Zweigwahl (q → 0⁻). Teil A wird deshalb in führender Ordnung ausgewertet, wie H225a und H228B. Dort gilt off_S = φ_S exakt, und
e_Im(φ) = −1 + q|cos(π/4 − 3φ)|, e_Re(φ) = −1 + q|sin 3φ|. Kontrolle gegen exakte Minimierung bei q = −10⁻⁴: Abweichung ≤ 10⁻⁸. Das endliche
q steht als Bericht daneben. Die Kräfte skalieren mit |q|. Unabhängig von q sind ihre Richtung, ihr Verhältnis und die Endpunkte.

## Ergebnis

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| A1 Kräfte am Datenpunkt (φ_Im = x_ℓ, φ_Re = x_ν) | F_Im = 1,855·\|q\|, F_Re = 2,975·\|q\| (bei q = −0,0852: 0,158 und 0,253); F_Δ = −0,560·\|q\| = −0,0477; d(φ_Re − φ_Im)/dt > 0 | \|F_Δ\| > 10⁻³ | ja (für \|q\| > 1,8·10⁻³) |
| A2 getrennte Minima | φ_Im* = π/12, φ_Re* = π/6 (je mod π/3), Mittelwert genau π/8; Abstand π/12 = 0,2618 (heute 0,0038, Faktor 69); beide Sektoren δ = 0, Spektrum m₁ = m₂ = 0,0147·m₃ | Abstand > heute | ja |
| A2b endliches q (Bericht) | globale Minima bei denselben Winkeln, e = −1 + q je Sektor; Summe −2,1704 tiefer als das gemeinsame Minimum π/8 (−2,1595) | — | — |
| A3 Stabilität | Hesse in (Σ, Δ) an den Endpunkten: e″ = −9q je Sektor, Eigenwerte 0,383 und 1,534 (q = −0,0852) → stabil. Am gemeinsamen Minimum π/8 ist bei freiem Δ F_Δ = −1,148·\|q\| ≠ 0: π/8 ist nur bei gebundenem Winkel ein Gleichgewicht | — | — |

**Gesamturteil nach Vorab: trägt.** Die Bindung „gemeinsamer Versatz“ ist im Vakuumbild kein Gleichgewicht. Frei gelassen laufen die Winkel
auseinander, bis zu π/12.

| Teil B (Bericht) | Wert |
|---|---|
| Empfindlichkeiten am Datenpunkt | d ln m_e/dφ_Im = +51,49; d ln(m_μ/m_e)/dφ_Im = −56,14; d ln R/dφ_Re = −7,16; d ln Δm²₂₁/dφ_Re = −6,00; d ln Σm_ν/dφ_Re = 0 exakt bei fester Skala (Brannen-Summe = 6μ², K = ⅔), −0,580 bei festem Δm²₃₁ |
| erlaubte Rate Im | \|dφ_Im/dt\| < 1,9·10⁻¹⁸ pro Jahr (Atomuhren 10⁻¹⁶ pro Jahr, gesetzt) |
| erlaubte Rate Re | Kosmologie bei festem Δm²₃₁: < 2,4·10⁻¹¹ pro Jahr; bei fester Skala greift nur das Labor: < 5,8·10⁻⁴ pro Jahr |
| Verhältnis Re/Im | 1,25·10⁷ (strengere Re-Schranke) → **Marke „Re-Drift frei“** |
| sichtbar für JUNO? | bei kosmologischer Schranke nein (Änderung von x_ν in 10 Jahren 2·10⁻¹⁰); bei fester Skala bis 6·10⁻³ in 10 Jahren, also sichtbar (σ ≈ 6·10⁻⁴) |
| Σm_ν entlang des Wegs (fest Δm²₃₁) | heute 59,17 meV; bei φ_Re = π/8 52,11 meV; am Endpunkt π/6 51,59 meV (dort R = 0) |

| Teil C (Bericht, nicht blind) | Wert |
|---|---|
| heute | v = ½, β = artanh ½ = 0,549306, dβ/dv = 4/3, m_W = 80,3572 GeV, dm_W/dv = 57,87 GeV |
| erlaubte Abweichung | \|Δv\| < 2,7·10⁻⁴ (m_W 2σ) |
| Grenzfälle | v → tanh 1 = 0,76159: β → 1, γ_L → ∞, m_W → m_Z (W und Z entartet); v → 0: m_W → m_Z/√2. Für v > tanh 1 wäre γ_L < 0: keine Lesart mehr |

## Lesart
- **Die Winkel laufen auseinander, die Spektren laufen zusammen.** Ohne Bindung sucht jeder Sektor sein eigenes Minimum. Das liegt im Im-Sektor
  bei φ = π/12 und im Re-Sektor bei π/6. In beiden Fällen ist dann δ = 0, und die zwei leichten Massen sind gleich. Wegen des Tauschs (H225) ist
  der Mittelwert der beiden Endpunkte genau das alte gemeinsame Minimum π/8. Die Vakuumenergie will also, wie schon in H225, gleiche Spektren.
  Sie erreicht sie bei freien Winkeln nur tiefer und mit größerem Abstand. Die Daten zeigen das Gegenteil: verschiedene, nicht entartete Spektren.
- **Wer schneller läuft.** Am Datenpunkt zieht die Vakuumenergie am Re-Winkel 1,6-mal stärker als am Im-Winkel (Verhältnis unabhängig von q).
  Der Abstand φ_Re − φ_Im wächst also zuerst. Der heutige Abstand x_ν − x_ℓ (1,78σ, H213) hat damit eine Richtung, die zu einer Drift passen würde.
  Ein Beleg ist das nicht: Bei fester Bindung hält eine Zwangskraft von 0,57·|q| die beiden zusammen.
- **Heute ist der Im-Sektor eingefroren, der Re-Sektor nicht festgelegt.** Wegen m_e erlauben die Atomuhren im Im-Sektor nur 2·10⁻¹⁸ pro Jahr.
  Über das ganze Weltalter wären das 3·10⁻⁸. Der Re-Sektor darf um den Faktor 10⁷ schneller laufen. Das ist der Fall „Massen wandernder
  Neutrinos“: Gemessene Neutrinogrößen sind zeitlich nur schwach geprüft. Fest steht nur: Wenn die Sektoren heute auseinanderlaufen, dann
  über den Neutrino-Winkel.
- **Wie streng die Re-Schranke ist, hängt an einer Setzung.** Bleibt die Massenskala des Re-Sektors fest, ändert die Drift Σm_ν gar nicht, denn die
  Brannen-Summe ist bei K = ⅔ konstant. Dann gilt nur die Laborschranke, und JUNO könnte eine Drift in R innerhalb von zehn Jahren sehen. Bleibt
  stattdessen Δm²₃₁ fest, schränkt die Kosmologie (Σm_ν bei z ≈ 1100) die Drift in Kraftrichtung auf 2·10⁻¹¹ pro Jahr ein. Eine Drift in
  Gegenrichtung (früher leichter) beschränkt sie nicht.
- **Rapiditäts-Drift (H271).** Ein Wachsen der Stufengeschwindigkeit v über ½ hinaus würde W und Z angleichen. Die harte Grenze ist v = tanh 1, dort
  wird γ_L unendlich. Heute ist v auf 3·10⁻⁴ festgelegt. Das gilt nur unter der gesetzten Lesart aus H271.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet/gerechnet:** Lage der getrennten Minima (π/12, π/6), Mittelwert π/8, Entartung δ = 0 an den Endpunkten, Kräfte und ihr Verhältnis,
  Stabilität, die Instabilität von π/8 bei freiem Δ, Empfindlichkeiten, Konstanz von Σm_ν bei fester Skala (symbolisch), Grenzfall v → tanh 1.
- **Gesetzt:** die Lesart „eigener Winkel je Sektor“; Modell H225 ohne weitere Kopplung zwischen den Sektoren; q → 0⁻ nach H236 (Betrag nur als
  Maß der Kräfte); Gradientenfluss als Dynamik; alle Schranken als Größenordnung (Atomuhren 10⁻¹⁶ pro Jahr, Labor 3,5·10⁻³ pro Jahr,
  Σm_ν(z ≈ 1100) < 72 meV, linearisiert über 13,8·10⁹ Jahre); feste Skala oder festes Δm²₃₁ als zwei Lesarten; Teil C mit der H271-Lesart.
- **Nicht blind:** Dass die Endpunkte Spiegelbilder mit Mittelwert π/8 sind, war wegen des Tauschs vorab bekannt. Die Lage π/12 und π/6 folgt in
  führender Ordnung sofort aus |cos| = 1 und |sin| = 1. Teil C ist Standardmathematik.
- **Nachträglich:** Die Auswertung in führender Ordnung (siehe oben). Die Feststellung, dass π/8 bei freiem Δ nicht stationär ist. Die Konstanz
  von Σm_ν bei fester Skala. Die Richtungsabhängigkeit der kosmologischen Schranke.

## Grenzen
Baumniveau, Zirkulantensektor, keine Kopplung zwischen den Sektoren außer der Setzung φ_Im = φ_Re. Eine solche Kopplung (etwa ein Term in
cos 2(φ_Im − φ_Re)) würde den Abstand binden. Sie steht nicht im Modell und wäre ein neues Prinzip (für einen Fable-Thread notiert: Was hält die
Sektoren zusammen?). Keine Hubble-Dynamik gerechnet (H231 gilt für den Im-Sektor unverändert). Mischungswinkel nicht untersucht. Kein Guard
berührt; OP3 und OP4 offen. φ wurde nicht angepasst.

## Folgerung
Die Kopplung der beiden Lepton-Sektoren über einen gemeinsamen Versatz ist eine Setzung, kein Gleichgewicht. Gibt man sie frei, laufen die
Winkel bis π/12 auseinander und die Spektren werden gleich und entartet. Heute kann das höchstens im Neutrino-Sektor geschehen, und je nach
Skalenlesart nur sehr langsam (Kosmologie) oder in einer für JUNO prüfbaren Größe (Labor). Im Sektor der geladenen Leptonen schließen die
Atomuhren jede Drift aus. Was die Sektoren zusammenhält, ist damit eine neue offene Frage neben φ selbst.

## Dateien
`Vorab_H273_Sektor_Drift.md`, `k490_test_h273.py`/`k490_out.txt`, `k490b_gegenprobe.wl`/`k490b_out.txt`, `README.md`.

Vergeben: H273, k490. Nächste frei: H274, k491 (vor Vergabe gegen `main` prüfen; H272/k489 im Thread zum Vorzeichenbit).
