# Vorab-Notiz H636: Gibt es unter den zulässigen winkelabhängigen Termen eine Bedingung, deren Lösung der gemessene Versatz ist?

**Stand:** 22.12.2026, vor der Rechnung festgelegt. Wahl des Autors vom 22.12.2026 (Karte nach H635: „Gleichung für den Versatz
suchen“; dazu seine Frage „wieso ist die Gleichung für den Versatz so schwer zu bestimmen?“).
Nummern: H636, k911 (gegen main d36c66f und offene Zweige geprüft, keine offen), Runde voraussichtlich v5-r153.
Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche durch zwei Subagenten (Sonnet, nur
lesend); Rechnung, Gegenprobe und Notizen durch Subagenten (Sonnet) und Wolfram.

**Blindheit (offen gesagt):** teilweise blind. Nicht blind: Teil a (die ausgezeichneten Punkte einzelner Terme stehen analytisch
fest), die Kontrollen (H167: 0,0793204104 und 0,0852479), die Zielwerte und die Erwartung zu Teil e (H631 d, H634 e: keine
Bestandsstelle). Blind: Teil b (Größen des vollen Modells entlang des Versatzes), die Zahlen und die Zufallskontrolle in Teil c
und die offene Suche in Teil d.

**Ruhender Strang:** Der Strang φ ruht (Entscheidung des Autors vom 28.11.2026). Der Autor hat diesen Test am 22.12.2026 selbst
gewählt; die Karte nannte, dass er φ berührt.

## Frage

Der Versatz x (Seed-Eintrag Z3, φ) verschiebt beide Lepton-Phasen gemeinsam (S3): δ_e = π/12 − x (Im-Sektor), δ_ν = π/6 − x
(Re-Sektor). Bisher ist x reine Messzahl. Gesucht ist keine Formel für den Zahlenwert, sondern eine Bedingung: ein Term, der nach
den Regeln des Bestands vom Winkel abhängen darf, und dessen ausgezeichneter Punkt (Nullstelle, Extremum, Gleichgewicht mit einem
zweiten Term, Fixpunkt) der gemessene Versatz ist. Fällt eine solche Bedingung ohne neue freie Zahl, fiele Z3 aus der Seed-Liste.

## Vorwissen geprüft

Zwei Bestandssuchen (musterbasiert, nicht erschöpfend) fanden rund 60 frühere Versuche. Maßgeblich:

- H166: unter Z2 ist das Ziel δ* = 0,2222220471 (nicht 2/9, 442σ); kein Polynom-Potential mit algebraischen Koeffizienten gibt
  exakt 2/9; offen blieb „ein Mechanismus, in dem der Winkel linear entsteht“.
- H167–H171: Konjugationsterm, nötiges Verhältnis tan 2x = 0,0793204104; Term sechster Ordnung, nötig q/α′ = −0,0852479;
  42 Kandidaten, 0 Treffer. Die Sektoren unterscheiden sich um π/12 (Paritätstausch), der Versatz ist gemeinsam.
- H221–H226, H232: universelle Koeffizienten geben ungleiche Versätze (0 bzw. das 1,59-Fache); als gemeinsamer Drehwinkel ist
  der Versatz eine flache Richtung (Modulus); ein symmetrisches Potential stellt ihn auf π/8; kein einfacher Brecher; Wigner-Drehung
  ohne Treffer.
- H494–H496, H630, H631: ρ² = (16 cos x − 7)/9 gilt für jedes x; x_A, x_C, x_S sind Lesarten derselben Zahl, der Fixpunkt x_S
  braucht die Massen; keine Bestandsstelle sagt, an welcher Größe der Versatz gelesen wird.
- H102, H633, H634: x = γ_M/6 mit Zählwert oder ½ ln 3 ausgeschlossen (−29 607σ, −5065σ unter Z2); Katalog aus 267 Versuchen.
- H635: die Kanäle des Kerns erzeugen den Versatz nicht.

Nicht geprüft wurde bisher: (1) ob eine Größe des vollen Modells M = C + P, als Funktion des einen Versatzes gelesen, am Messwert
einen ausgezeichneten Punkt hat; (2) eine einheitliche Tabelle der nötigen Verhältnisse für alle Zweier-Gleichgewichte der
zulässigen Terme an allen drei Lesarten, mit Katalog und Zufallskontrolle; (3) eine offene Rückwärtssuche mit ganzzahligen
Relationen.

## Aufbau (gesetzt)

**Eingaben.** m_e = 0,51099895000(15), m_μ = 105,6583755(23), m_τ = 1776,93(9) MeV. Modell und Funktionen unverändert aus
`abhaengigkeiten_modellgroessen_k525/k525_modell.py` (Cmat, E1, E2, Nhat, eig_sorted, angles, phi_from_masses) und k906.

**Zielwerte Klasse I** (Z2 gilt, nur m_μ/m_e geht ein; σ aus m_e und m_μ quadratisch, je Ziel einmal festgelegt):
- x_A: ungestörte Form mit K = ⅔ (= Z3). Erwartet 0,03957734070128 ± 3,878·10⁻¹⁰.
- x_C: Versatz der Kernphase, wenn P und ρ² = 1 − κ²/3 mit x_A gebaut sind und m_μ/m_e getroffen wird. Erwartet 0,041232286515.
- x_S: derselbe Versatz in P, ρ und Kernphase (δ = π/12 − x + 2π/3), m_μ/m_e getroffen. Erwartet etwa 0,0413878.

**Klasse II** (ohne Z2, drei Massen, σ ≈ 6·10⁻⁶; nur Bericht): 0,03957462589512; 0,04122956198630; 0,04138481673048.

**Liste L der zulässigen Terme** (22 Funktionen U_i(x); Bestandsbezug in Klammern):
- Ordnung 1: cos x, sin x, cos(x + π/4), sin(x + π/4) (ungefaltet), cos(π/12 − x), sin(π/12 − x), cos(π/6 − x), sin(π/6 − x)
  (Albert-Zyklus H158; b² in N̂).
- Ordnung 2: cos 2x, sin 2x (Spin-1- und Konjugationsterm am ungefalteten Feld, H167, H221), cos(π/6 − 2x), sin(π/6 − 2x),
  cos(π/3 − 2x), sin(π/3 − 2x).
- Ordnung 3: cos(π/4 − 3x), sin(π/4 − 3x) (cos 3δ_e: Determinante, Zweigwahl H222), sin 3x, cos 3x (cos 3δ_ν; Rest der
  Prüfgleichung im Re-Sektor).
- Ordnung 6: sin 6x, cos 6x (cos 6δ in beiden Sektoren: H225, H232, H260, H451; Prüfgleichung).
- Ordnung 12: sin 12x, cos 12x (Quadrate der Ordnung 6, Leck).

**Größen des vollen Modells (Teil b).** Familie ohne Massen: κ(x) = 4√(2/3) sin(x/2), a(x) = −π/6 − x/2,
P(x) = κ(cos a·E1 + sin a·E2), ρ(x) = √(1 − κ²/3), M(x) = Cmat(ρ, π/12 − x + 2π/3) + P(x), N̂(x) = Nhat(π/6 − x, +1, ⅔),
U = U_e†U_ν. Funktionale: g₁ = sin²θ₁₂, g₂ = sin²θ₁₃, g₃ = sin²θ₂₃, g₄ = sin δ_CP, g₅ = Jarlskog-Invariante, g₆ = λ₀/λ̄
(kleinster Eigenwertbetrag von M durch das Mittel), g₇ = det M/(Tr M/3)³, g₈ = (1 + ρ²)/3, g₉ = (λ₂/λ₁)², g₁₀ = Δm²₂₁/Δm²₃₁
aus N̂(x). Ausgezeichnete Punkte auf 0 < x < π/12: innere stationäre Punkte, dazu die Schnitte g₃ = ½, g₁ = ⅓, |g₄| = 1,
g₂ = 0, g₅ = 0. Nicht zugelassen ist (λ₁/λ₀)², weil es x_S definiert (nur Kontrolle). Raster 10⁻⁴, Verfeinerung auf 10⁻¹²;
Sprünge durch Astwechsel werden gemeldet und nicht gezählt.

**Gleichgewichte (Teil c).** Für jedes der 231 Paare i < j und jedes Klasse-I-Ziel T: q*_ij(T) = −U_i′(T)/U_j′(T), also das
Verhältnis, bei dem U_i + q U_j bei T stationär ist; σ_q aus T ± σ_T. Dazu c2: die 36 Verhältnisse der neun modelleigenen
kleinen Größen x, κ(x), 1 − ρ(x), 1 − cos x + sin x, g₆(x), tan 2x, tan 3x, sin 3x, sin 6x.

**Katalog der Bestandszahlen** (keine Zahl aus Lepton-Massen, aus x oder aus Neutrino-Daten). Atome: für b ∈ {β_sym =
0,549405640974529; ½ ln 3; β_S = 0,549417509080936} je b, artanh b, arctan b, (1 + b²)/(1 − b²), 1/√(1 − b²),
γ_T·(1 + b²)/(1 − b²); dazu γ_T = ln 2/(π√3), γ_P = 0,274066858232830, τ₀ = 2 arctan(3/√2), τ₀/2π, π, ln 2, ln 3, √2, √3,
2 − √3, √2 − 1, cos(π/12), sin(π/12), cos(π/8), sin(π/8) (33 Atome).
- T0: Brüche p/q mit 1 ≤ p, q ≤ 36.
- T1: A^(±1)·p/q mit 1 ≤ p, q ≤ 6.
- T2 (nur Bericht): A^(±1)·p/q bis 12; A^(±1)B^(±1)·p/q bis 4; A²·p/q und √A·p/q bis 4.

**Treffer (streng):** | |q*| − k | ≤ 3σ_q für eine Katalogzahl k (das Vorzeichen bleibt frei und wird berichtet).
**Zufallskontrolle:** 2000 Zufallsziele gleichverteilt in [0,035; 0,045] (Saat 636), σ wie x_A; je Stufe p = Anteil der
Zufallsziele mit mindestens einem strengen Treffer; für die drei echten Ziele zusammen p_fam = 1 − (1 − p)³. Grob (nur Bericht):
Katalogzahlen innerhalb 1 %, mit Erwartung aus den Zufallszielen.

**Offene Rückwärtssuche (Teil d, Ergänzung).** Für jedes Klasse-I-Ziel und die Umformungen x, 2 sin(x/2), tan x, tan 2x, tan 3x,
tan 6x, 1 − cos x + sin x: (d1) ganzzahlige Relationen a₀g + Σ a_i b_i = 0 mit Höhe ≤ 12 gegen die Basen {1, π}, {1, π, ln 2,
ln 3}, {1, √2, √3, √6}, {1, β, β²}, {1, α, ε, τ₀}, {1, γ_T, γ_M, γ_P}, {1, π, α, τ₀} (β = β_sym), streng innerhalb 3σ; Maß ist
die kleinste Höhe, verglichen mit denselben 2000 Zufallszielen; Wolfram unabhängig mit LatticeReduce. (d2) g(T) direkt gegen
T0, T1, T2. Auffällig heißt: kleinere Höhe als bei allen Zufallszielen in allen Kombinationen zusammen.

## Frame und Werkzeuge (Frame-Werkzeug-Matrix)

Brannen-Form, Koide-Wert und volle Matrix: Rechen-Frame ist der Materie-Frame (Polmassen). Invariant sind Φ = 3δ und K unter der
Ähnlichkeitsform (H166 c, d); es wird keine Größe eines anderen Frames als Frame-Größe benutzt. Die Katalogzahlen (β, ε, α, γ_L,
γ_M, γ_T, γ_P, τ₀) stammen aus Schub, Zählung und Wand; sie gehen nur als reine Zahlen ein. Ein Treffer wäre ohne erklärte
Abbildung „rückwärts bestimmt“. Mischung wie im Register-Modell (k525), keine weitere Maske.

## Kriterien

**a (Einzelterme, nicht blind).** Erfüllt, wenn ein Term aus L eine Nullstelle oder einen stationären Punkt innerhalb 3σ eines
Klasse-I-Ziels hat. Erwartung: nein. Die Punkte liegen bei 0, π/24 und π/12; mit Phasen in Schritten von π/12 ist der nächste
glatte Punkt π/72 = 0,04363 (5,4 % über x_S, 10,2 % über x_A).

**b (volles Modell, blind).** Erfüllt, wenn ein ausgezeichneter Punkt von g₁ bis g₁₀ innerhalb 3σ eines Klasse-I-Ziels liegt.
Grob (nur Bericht): innerhalb 1 %.

**c (Gleichgewicht, blind).** Erfüllt, wenn für ein Paar aus L (oder ein Verhältnis aus c2) und ein Klasse-I-Ziel ein strenger
Treffer in T0 oder T1 vorliegt und p_fam ≤ 0,01 ist. Kontrollen (nicht blind): Paar (cos 2x, sin 2x) gibt |q*(x_A)| =
0,0793204104; Paar (cos 2x, cos(π/4 − 3x)) gibt 0,0852479.

**d (offene Suche).** Kein Kriterium. Auffälliges wird als nachträglich und rückwärts bestimmt berichtet.

**e (Bestand).** Erfüllt, wenn für einen Treffer aus a bis c eine Bestandsstelle die Bedingung trägt (Terme und Verhältnis).
Erwartung: nein (H631 d, H634 e).

## Urteil nach Wortlaut

- **trägt:** a, b oder c erfüllt und e erfüllt.
- **trägt teilweise:** a, b oder c erfüllt, e nicht (Bedingung gefunden, rückwärts bestimmt).
- **widerlegt:** a, b und c nicht erfüllt. Dann bleibt als Ergebnis die Tabelle der nötigen Verhältnisse q* je Paar und Lesart.
- **nur umbenannt:** ein Treffer beruht auf einer Zahl, die selbst aus den Massen oder dem Versatz gebildet ist.

Klasse II, Stufe T2, die groben Zählungen und Teil d gehen nicht in das Urteil ein.

**Erwartung:** widerlegt. Jeder einzelne Term hat seine ausgezeichneten Punkte bei glatten Winkeln; ein Punkt dazwischen braucht
das Stärkeverhältnis zweier Terme, also genau eine Zahl. Ob eine Bestandszahl passt, ist offen (blind).

## Grenzen (vorab)

Nur Gleichgewichte zweier Terme; mit drei Termen sind zwei Verhältnisse frei und jede Lage erreichbar. Nur Stationarität, kein
globales Minimum (für Treffer wird die Krümmung berichtet). Nur Polmassen und λ = ⅔. Die Liste L und der Katalog sind gesetzt.
Die Lesarten x_C und x_S setzen Z2 an der vollen Matrix voraus.

## Seed-Liste

Der Test könnte Z3 (φ) senken, aber nur mit dem Urteil „trägt“; die Streichung bliebe Entscheidung des Autors. Bei „trägt
teilweise“ oder „widerlegt“ bleibt die Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Werkzeuge

Hauptrechnung Python (`k911_test_h636.py`, Ausgabe `k911_out.txt`, Tabelle `k911_qstar.csv`). Wolfram unabhängig
(`k911b_gegenprobe.wl`, `k911b_out.txt`): Zielwerte, Teil a exakt, alle q* an den drei Zielen, die ausgezeichneten Punkte aus
Teil b mit FindRoot, Teil d1 mit LatticeReduce. Qiskit nicht einschlägig (keine Schaltung). `vergleich.json` für die QAM-Akte.
