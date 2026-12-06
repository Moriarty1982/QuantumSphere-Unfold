# Vorab-Notiz H493 · Ist die lineare Fläche dieselbe Größe wie die einseitige Rate aus H486?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Überwiegend nicht blind (je Kriterium vermerkt). Anlass: Der Autor wählte am 06.12.2026
um 03:39 MEZ auf der Entscheidungskarte „Fläche = einseitige Rate? (H493)“. Hypothese, Kriterien, Vorwissen und Urteil: Fable. Rechnung,
Gegenprobe und Fundstellen: kleines Modell (Sonnet-Subagent), Python `k724_flaeche_rate_h493.py` → `k724_out.txt`, Wolfram
`k724b_gegenprobe.wl` → `k724b_out.txt`, Fundstellen `k724_fundstellen.md`.

## Frage
In H492 war die Ergänzung E1 (lineare Fläche a = j) die einzige, in der die Zählung der Kette H485 bis H490 stimmig bleibt; sie gibt für M
die Flächenstufe 4 ln 3. Die lineare Fläche war dort eingesetzt, nicht begründet. Frage: Ist a = j dieselbe Größe wie die einseitige Rate k
aus H486 (k = 2j), sodass 4 ln 3 aus den Setzungen der Kette folgt, ohne eine weitere Setzung? Und was ist dann die Fläche der gezählten
Zustände im Sinn des Bestands?

## Vorwissen geprüft
- H471, H480: Fläche² = (j + ½)² − ((1 − w)/2)²; mit den Exponenten a_in = k + w (innen) und a_out = k + 2 − w (außen) ist die Fläche
  √(a_in·a_out)/2, die glatte Fläche (a_in + a_out)/4. Eine Seite allein gibt bei w = 0 die Werte j und j + 1. w ↦ 2 − w ist die
  Tiefen-Spiegelung (H472), unter ihr ist die Fläche fest.
- H485 (K4b, nachträglich): Die Raten ∓k sind die Exponenten innen bei w = 0 und außen bei w = 2; für beide Zustände ist die Fläche der
  Casimir. Geprüft war nur die Gleichheit der Exponenten.
- H486: Zählung mit Abklingraten; „eine Seite (Rate k statt Casimir)“, „Summe = 1“, „Intensität“ und „β = η“ sind dort als gesetzt geführt.
  T wird vom Schub nur mit s − iπ/2 erreicht.
- r29 (`notes/research/op1_readout_frequency_2026_11_17/`, Erkundung): Mit linearem Spektrum und Gewicht 2 ist γ_M = ln 3/π, das kleinste
  M-Quant 4 ln 3 (Dreyers Quasinormal-Quant), Fläche n·4 ln 3 mit Entartung 2 gibt Bekenstein–Hawking (β_c = ¼); „Quasinormal-Auslesung ⇔
  γ_L = log₂ 3“; Preis dort: β² = 0,226 über die Registerbeziehung. Identität ω_T = ln 2·T_H, ω_M = γ_L ln 2·T_H.
- H104: Zählregel mit anderen Flächenspektren, (L, A, 2) gibt 0,3497.
- H492: In (A) ersetzt „β = Tiefe“ die Beziehung zwischen β und γ_L; E1 erfüllt B1 bis B3, H102 fällt dort.
- r67.P, H47: Die Zählregel hat die Form Σ 2·exp(−2πγ·a(j)) = 1 mit A = 8πγ·a(j) l_P², der Exponent ist also A/4.
Nicht im Bestand gefunden: ein Vergleich der Rate k mit den einseitigen Exponenten für beide gezählten Zustände, und die Lage des
Dual-Frames T der Kette in der Größe e^{2s}.

## Aufbau
Zustände der Kette je Grad k: der getragene Zustand der zugelassenen Mode und sein Partner (H490), in der Spiegel-Lesart die zwei
abklingenden Frame-Zustände je Seite (H485), beide mit Intensität e^{−2kη} = 3^{−k}. Exponenten nach H480: a_in = k + w, a_out = k + 2 − w.
Zählgleichung Σ_k (x^{p₁(k)} + x^{p₂(k)}) = 1 mit x = e^{−2η}.

## Kriterien
- **K0 (Kontrolle):** p₁ = p₂ = k gibt x = 1/3, η = ½ ln 3; p₁ = p₂ = √(k(k + 2)) mit Basis 2^(−γ_L/…) reproduziert γ_L = 1,8646997646 und
  β = 0,5494056410; p₁ = p₂ = k + 1 gibt γ_L = 2, β = 1/√3.
- **K1 (nicht blind): Gleichheit der Größen.** Für beide gezählten Zustände ist die Rate k genau ein einseitiger Exponent nach H480 (innen
  bei w = 0 bzw. außen bei w = 2), und a = j ist die Hälfte davon. Exakt für k = 1 … 8.
- **K2 (blind): ein Gewicht, zwei Seiten.** Liest man das Paar als „innen und außen bei demselben w“, sind die Exponenten k + w und
  k + 2 − w. Lösung der Zählgleichung für w = 0 (k und k + 2), w = ½, w = 1 (k + 1 zweimal), w = 3/2, w = 2, je mit η = −½ ln x, den Lesungen
  β = η und β = tanh η und dem Fenster [0,549074; 0,549784]. Frage: Liegt außer „beide k“ eine Variante im Fenster?
- **K3 (nicht blind): Fläche der Zustände.** Nach der Formel aus H471/H480 ist die Fläche beider gezählten Zustände √(k(k + 2))/2
  (Casimir). Fundstellen: Führt der Bestand irgendwo eine Fläche, die als einseitiger Exponent definiert ist?
- **K4 (nicht blind): Bekenstein–Hawking.** Mit A_k = 4k ln 3 l_P² und zwei Zuständen je Stufe gilt Σ_k 2·e^{−A_k/4} = 1 exakt; kleinste
  Stufe 4 ln 3; T (ein Term, Gewicht 2) bleibt bei 4 ln 2. Bohr-Frequenzen ω_M = ln 3·T_H und ω_T = ln 2·T_H.
- **K5 (blind, Erkundung mit Literatur): Lage von T.** Auf der Höhenlinie liegt M der Kette bei t = tanh η = ½ und T bei t = 2. Gerechnet
  wird e^{2s} für R, M, P, T (für T mit s − iπ/2). Vergleich mit der Bedingung für die stark gedämpften Quasinormalmoden des
  Schwarzschild-Lochs aus der Literatur (Motl, Motl–Neitzke; Formel und Quelle per Websuche belegen, sonst als „aus Vorwissen, ungeprüft“
  kennzeichnen), samt ihrer Abhängigkeit vom Spin des Feldes. Für das Register (Casimir) dieselbe Größe zum Vergleich. Zufallscheck: Zahl
  der verglichenen Größen nennen.
- **K6 (Fundstellen):** Steht im Register v5.11.0 oder im Bestand eine Zeile zur Flächenstufe oder Auslesefrequenz von M (im Unterschied
  zu H105 für T)?

## Entscheidung, vorab
- **trägt:** K1 und K4 gelten exakt, in K2 liegt nur „beide k“ im Fenster, und nach K3 lässt der Bestand die einseitige Lesung als Fläche
  zu (eine Fundstelle mit dieser Definition). Dann folgt 4 ln 3 für M aus den Setzungen der Kette ohne weitere Setzung.
- **trägt teilweise:** K1 und K4 gelten, aber nach K3 ist die Fläche der gezählten Zustände im Bestand der Casimir. Dann ist „Exponent der
  Zählung = einseitige Rate“ die schon in H486 gezählte Setzung, und 4 ln 3 ist die Stufe des Exponenten; als Fläche gilt sie nur mit der
  Lesung „Fläche = vierfacher Exponent der Zählung“, die C2 ersetzt.
- **widerlegt:** K1 scheitert (die zwei Zustände haben in jeder Zuordnung verschiedene Exponenten), oder K4 scheitert, oder in K2 liegt
  eine zweite Variante im Fenster (dann ist die Zuordnung nicht eindeutig).
K5 und K6 gehen nicht in das Urteil ein.

## Folge, vorab festgelegt
Das Register bleibt unverändert. Bei „trägt“ oder „trägt teilweise“ hat (A) neben m_W eine zweite eigene Aussage (Stufe 4 ln 3 und
Auslesefrequenz ln 3·T_H für M), bedingt auf die Setzungen der Kette; ob sie je registriert wird, entscheidet der Autor. Ein Grund für
(A) folgt daraus nicht; OP1 bleibt offen.

## Seed-Liste
Der Test kann keinen Eintrag senken (Stand 6 Zahlen, 1 Bit, 8 Setzungen). Er klärt nur, ob (A) für die Fläche eine weitere Setzung braucht.
