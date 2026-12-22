---
test: H636
blind: partial
not_blind: [Teil a (ausgezeichnete Punkte einzelner Terme stehen analytisch fest), Kontrollen (H167: 0,0793204104 und 0,0852479), Zielwerte x_A, x_C, x_S (H496, H630, H631, H634), Erwartung zu Teil e (H631 d, H634 e), Erwartung zum Urteil („widerlegt“ stand in der Vorab-Notiz)]
---
# Ergebnis H636 (k911): Gibt es unter den zulässigen winkelabhängigen Termen eine Bedingung, deren Lösung der gemessene Versatz ist?

**Stand:** 22.12.2026. Vorab-Notiz `Vorab_H636_Gleichung_Versatz.md` (Commit a293977, vor der Rechnung). Rechnung und
Gegenprobe Commit cec74f1. Wahl des Autors vom 22.12.2026 (Karte nach H635), dazu seine Frage, warum die Gleichung für den
Versatz so schwer zu bestimmen ist.

## Urteil

**Widerlegt nach Wortlaut der Vorab-Regel** (a, b und c nicht erfüllt; e entfällt, weil es keinen Treffer gibt). Kein
einzelner Term, keine Größe des vollen Modells und keines der 231 Gleichgewichte zweier Terme legt den Versatz mit einer
Bestandszahl fest. Die offene Rückwärtssuche (Teil d, ohne Gewicht für das Urteil) findet nichts Auffälliges. Die Erwartung der
Vorab-Notiz ist eingetreten. Als Ergebnis bleibt die Tabelle der nötigen Verhältnisse: Jede Zweier-Kombination braucht genau
eine Zahl, und diese Zahl ist jetzt je Lesart auf neun Stellen bekannt.

## Zahlen

**Zielwerte (Klasse I, Python und Wolfram gleich auf 2·10⁻¹⁴).**

| Lesart | Versatz (rad) | Grad | σ |
|---|---|---|---|
| x_A (ungestörte Form, = Z3) | 0,03957734070128 | 2,2676° | 3,88·10⁻¹⁰ |
| x_C (Kernphase, P mit x_A gebaut) | 0,04123228651530 | 2,3624° | 4,23·10⁻¹⁰ |
| x_S (derselbe Versatz in P, ρ und Kernphase) | 0,04138780466724 | 2,3713° | 4,29·10⁻¹⁰ |

**a, einzelne Terme (nicht blind).** Die 22 Terme der Liste haben ihre Nullstellen und stationären Punkte in [0°; 15°] nur
bei 0°, 7,5° und 15° (Python exakt, Wolfram mit Reduce gleich). Der nächste Punkt zu jedem Ziel ist 0°, also 100 % oder rund
10⁸ σ entfernt. Der glatte Gitterpunkt π/72 = 2,5° liegt 10,2 % über x_A, 5,8 % über x_C und 5,4 % über x_S; er gehört zu keinem
Term der Liste.

**b, Größen des vollen Modells entlang des Versatzes (blind).** Auf 0° < x < 15° gibt es vier ausgezeichnete Punkte:

| Größe | Art | x | Abstand zu x_A / x_C / x_S |
|---|---|---|---|
| sin δ_CP | Minimum (0,93943) | 7,403° | 226 % / 213 % / 212 % |
| Jarlskog-Invariante | Maximum (0,056629) | 8,308° | 266 % / 252 % / 250 % |
| det M (ebenso λ₀/λ̄ und (λ₂/λ₁)²) | Maximum | 10,372° | 357 % / 339 % / 337 % |
| sin δ_CP = 1 | Maximum und Schnitt | 12,278° | 441 % / 420 % / 418 % |

sin²θ₁₂, sin²θ₁₃, sin²θ₂₃, (1 + ρ²)/3 und das Verhältnis der Massenquadrat-Differenzen laufen ohne ausgezeichneten Punkt durch;
sin²θ₁₂ und sin²θ₂₃ gehen für x → 0 gegen ⅓ und ½, ohne diese Werte innen zu schneiden. Kein Punkt liegt innerhalb 3σ oder
innerhalb 1 % eines Ziels. Keine Sprünge durch Astwechsel. Bild: `k911_punkte.png`.

**c, Gleichgewichte zweier Terme (blind).** 231 Paare, drei Ziele, 693 nötige Verhältnisse q*. Katalog: T0 791 Brüche, T1 1440
Zahlen (ein Atom mal Bruch), T2 25 252 (nur Bericht).

| Stufe | strenge Treffer (x_A / x_C / x_S) | Zufall: Anteil der Zufallsziele mit Treffer | p_fam | grob 1 %: gezählt / erwartet |
|---|---|---|---|---|
| T0 | 0 / 0 / 0 | 0,0015 | 0,0045 | 699, 674, 671 / 693 |
| T1 | 0 / 0 / 0 | 0,0010 | 0,0030 | 1224, 1190, 1173 / 1193 |
| T2 | 0 / 0 / 0 | 0,0245 | 0,0717 | 19 936, 20 271, 20 412 / 20 114 |

Nächste Kandidaten: in T0 das Paar (sin(π/6 − x), cos 3x) bei x_S mit 31/13 (710 σ_q daneben); in T1 das Paar
(cos(π/3 − 2x), sin 12x) bei x_A mit artanh(β_sym)/4 (relativ 5,6·10⁻⁷, 300 σ_q daneben). Beide sind als Gleichung
ausgeschlossen. c2 (36 Verhältnisse modelleigener kleiner Größen): keine strengen Treffer, nächster Kandidat 4·10⁴ σ entfernt.
Kontrollen erfüllt: (cos 2x, sin 2x) gibt 0,0793204104 und (cos 2x, cos(π/4 − 3x)) gibt 0,0852479136 (beide H167).

**Nötige Verhältnisse für sechs Paare mit Bestandsbezug** (rückwärts bestimmt, volle Tabelle in `k911_qstar.csv`):

| Paar | Bezug | bei x_A | bei x_C | bei x_S |
|---|---|---|---|---|
| (cos 2x, sin 2x) | Konjugationsterm gegen Spin-1-Term (H167) | 0,079320410 | 0,082652014 | 0,082965183 |
| (cos 2x, cos(π/4 − 3x)) | Term sechster Ordnung im Im-Sektor (H167) | 0,085247914 | 0,089369682 | 0,089759773 |
| (cos 2x, sin 3x) | derselbe Term im Re-Sektor (H221) | 0,053088463 | 0,055336906 | 0,055548376 |
| (cos 2x, sin 6x) | cos 6δ gegen Spin-1-Term | 0,027118355 | 0,028319256 | 0,028432539 |
| (cos(π/4 − 3x), sin 3x) | kubische Invariante, Im gegen Re (H225) | −0,622753807 | −0,619191038 | −0,618856015 |
| (sin 6x, cos 6x) | cos 6δ, Im gegen Re | 4,131710003 | 3,959336785 | 3,943833210 |

**d, offene Rückwärtssuche (Ergänzung).** In 146 von 147 Kombinationen (3 Ziele, 7 Umformungen, 7 Basen) gibt es keine
ganzzahlige Relation bis Höhe 12. Die eine Ausnahme: x_S, tan 6x, Basis {1, γ_T, γ_M, γ_P}, Höhe 12 (Rest 1,4σ). Unter den
Zufallszielen kommt schon Höhe 3 vor, die Relation ist also nicht auffällig. Wolfram findet mit LatticeReduce dieselbe eine
Relation. Direkter Abgleich der Umformungen mit dem Katalog: keine strengen Treffer; der nächste Kandidat ist der bekannte
aus H634 (x_A gegen γ(½ ln 3)/6, 5065σ).

## Was das heißt

- **Warum die Gleichung schwer zu finden ist, in drei Schritten.** (1) x = 0 ist der symmetrische Punkt des Modells: masseloses
  Elektron, sin²θ₁₂ = ⅓, sin²θ₂₃ = ½. Jeder einzelne zulässige Term hat seine besonderen Punkte dort oder bei 7,5° und 15°.
  Der gemessene Versatz (2,27° bis 2,37°) liegt im Inneren, wo kein Term allein etwas auszeichnet. (2) Ein Punkt im Inneren
  entsteht erst, wenn zwei Terme gegeneinander stehen. Dann ist die Gleichung nicht gefunden, sondern verschoben: An die Stelle
  der unbekannten Zahl x tritt das unbekannte Stärkeverhältnis der beiden Terme. (3) Dieses Verhältnis müsste eine Zahl des
  Bestands sein. Der Test hat das für 231 Paare, drei Lesarten und 2231 Bestandszahlen geprüft: kein Treffer, und die Zahl der
  groben Nähen entspricht genau dem Zufall (699 gegen 693 erwartet).
- **Das volle Modell läuft glatt durch den Messwert.** Liest man das Modell als Funktion des einen Versatzes, ändern sich
  Mischungswinkel, CP-Phase und Massenverhältnisse am Messwert monoton. Die ersten eigenen besonderen Punkte liegen bei 7,4°,
  8,3°, 10,4° und 12,3°. Das Modell enthält also keine Größe, die den Messwert von sich aus auswählt.
- **Der Versatz ist der eine kleine Brechungsparameter des Lepton-Sektors.** Alles, was vom symmetrischen Punkt abweicht
  (Elektronmasse, θ₁₃, Abstand von ⅓ und ½), hängt an ihm. Eine Bedingung für ihn kann deshalb nicht aus den symmetrischen
  Termen allein kommen; sie braucht einen Term mit festgelegter Stärke, also eine Dynamik für die gemeinsame Drehung (H221: der
  Versatz ist dort eine flache Richtung).
- **Was die Tabelle nützt.** Jeder künftige Mechanismus, der die Stärke eines zweiten Terms vorhersagt, lässt sich sofort
  prüfen: Der Konjugationsterm müsste 0,079320410 (Lesart x_A) oder 0,082965183 (Lesart x_S) liefern. Die Lesarten liegen
  4,6 % auseinander, die Genauigkeit je Lesart ist 10⁻⁸. Welche Lesart gilt, ist weiter offen (H631 d).

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet (exakt):** die ausgezeichneten Punkte der einzelnen Terme (0°, 7,5°, 15°).
- **Gesetzt:** die Liste der 22 Terme, der Katalog aus 33 Atomen, die drei Lesarten, Z2 an der vollen Matrix, λ = ⅔.
- **Rückwärts bestimmt:** alle nötigen Verhältnisse q* (aus dem gemessenen Versatz gerechnet; sie sind keine Vorhersage).
- **Nachträglich, kein Befund:** Entlang der Familie sind Tr M = 3 und Tr M² = 6 fest, das Spektrum hängt nur über det M vom
  Versatz ab. Deshalb haben λ₀/λ̄, det M und (λ₂/λ₁)² dasselbe Maximum bei 10,372°.

## Mängel der Vorab-Notiz

- Drei der zehn Größen in Teil b (g₆, g₇, g₉) sind wegen fester Spuren dieselbe Funktion. Das stand mit Tr M² = 3 + 3ρ² + κ²
  vorab fest und hätte auffallen müssen; unabhängig waren acht Größen.
- Teil d hatte wenig Kraft: Weil unter den Zufallszielen schon Höhe 3 vorkommt, hätte die Regel nur Relationen der Höhe 1
  oder 2 als auffällig erkannt. Ein Vergleich je Kombination wäre schärfer gewesen.
- Die Liste mischt gefaltete und ungefaltete Formen, ohne je Term zu sagen, welches Potential des Bestands welche Form
  benutzt. Für das Urteil ist das unschädlich (Obermenge), die Zuordnung in der Tabelle oben ist eine Auswahl.
- „|g₄| = 1“ und „A^(±1)B^(±1)“ waren nicht eindeutig gefasst (gerechnet als cos δ = 0 und einschließlich A = B).

## Prüfungen und Grenzen

- Python und Wolfram unabhängig: Zielwerte (2·10⁻¹⁴), alle 693 q* (3·10⁻¹⁴), Punkte aus Teil b (10⁻¹⁰), Teil a exakt, die
  Relation aus Teil d. Ein erster Wolfram-Lauf mit falschen Wurzeln ist verworfen und in `k911b_out.txt` offengelegt.
- Nicht in Wolfram nachgerechnet: Katalog, Trefferzahlen, Zufallskontrollen, die Werte der g an den Zielen. Dass der Treffer-
  Zähler anspricht, zeigen die Zufallsziele (T0: 3 von 2000 mit Treffer, wie aus Fensterbreite und Katalogdichte erwartet).
- Verfeinerung in Python nur auf 10⁻¹⁰ statt 10⁻¹²; ohne Belang, die Punkte liegen über 200 % von den Zielen entfernt.
- Grenzen: nur Gleichgewichte zweier Terme (mit drei Termen ist jede Lage erreichbar); nur Stationarität; nur harmonische
  Terme der Ordnungen 1, 2, 3, 6, 12; nur Polmassen und λ = ⅔; ein Mechanismus, in dem der Winkel linear entsteht (Fluss,
  Holonomie; H166), ist nur über den Zahlenabgleich in Teil d erfasst.

## Seed-Liste

Gleich geblieben: 6 Zahlen, 1 Bit, 8 Setzungen. Z3 (φ) bleibt reine Messzahl. Register v5.16.0 unverändert, OP1 bis OP5 offen.

## Mögliche Folgetests

- Die Stärke des Konjugationsterms aus der Feldgleichung in zweiter Ordnung rechnen und gegen 0,079320410 bzw. 0,082965183
  halten (eine Vorhersage statt einer Suche).
- Zuerst die Lesart entscheiden (x_A oder x_S), weil jede Bedingung für den Versatz auf 10⁻⁸ an genau einer hängt.
- Einen Mechanismus prüfen, in dem der Winkel linear entsteht (Holonomie der Wandkette oder Fluss der Uhr), mit vorab
  festgelegter einzelner Vorhersage.
