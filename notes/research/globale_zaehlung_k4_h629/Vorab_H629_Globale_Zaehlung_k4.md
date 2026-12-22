# Vorab-Notiz H629: Wählt eine globale Bedingung auf dem geschlossenen Ring die Windung k = 4 oder den Drehsinn, ohne das m_W-Fenster?

**Stand:** 22.12.2026, vor der Rechnung festgelegt. Wahl des Autors vom 22.12.2026 (Karte „Globale Zählung wählt k = 4“,
Vorschlag T-a der Bestandsaufnahme vom 21.12.2026).
Nummern: H629, k904 (gegen main 0deb111 geprüft), Runde voraussichtlich v5-r146.
Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche durch einen Subagenten (Sonnet, nur lesend);
Rechnung, Gegenprobe und Notizen durch Subagenten (Sonnet) und Wolfram.

**Blindheit (offen gesagt):** teilweise blind. Nicht blind: Teil a (die Leiter β_k = 2/(k + s·c) und β < 1 ⇒ k ≥ 3 für s = +1 stehen im
Bestand, H548/H549) und der Kern von Teil b (d(2πk) = (−1)^(2jk) in Spin j, also höchstens die Parität von k; H551 fand für Spin ½ schon
„keine Abhängigkeit von k“). Blind: die Zahlen von Teil c (Zählgleichung auf dem Ring, 72 Gleichungen, Zufallskontrolle) und Teil d.

## Frage

Die Wandkette hinter β (OP1) schließt mit K·L = 2πk + s·τ₀, K = 2, cos τ₀ = −7/11, τ₀ = −2 arctan(3/√2), c = τ₀/2π = −0,35978…,
und gibt β_k = 2/(k + s·c). Die Windung k = 4 und der Drehsinn s = +1 (H540) wählt bisher nur das 2σ-Fenster von m_W (rückwärts
bestimmt) bzw. ein gesetztes Minimalitätsprinzip (k793, k795). Alle bisherigen Gründe waren lokal am Ring gesucht (H549–H553, H563,
H572, H573). Frage: Legt eine Bedingung an das **ganze** geschlossene Objekt k = 4 oder s fest, entweder (i) als Eindeutigkeit von
Zuständen über den geschlossenen Ring auf der Überlagerung (S³ oder L(2,1) aus k780), oder (ii) als Zählung (Zustandssumme) der Moden
des ganzen Rings mit der Zählgleichung des Zählpostulats?

## Vorwissen geprüft

- **Auswahl von k:** H549 (k818) widerlegt, Grundbereich ist Wahl; H551 (k820): die Monodromie wirkt als d(±π), Strangvektor nach
  1 Umlauf anderer Strang, nach 2 Umläufen −ψ₀, nach 4 Umläufen ψ₀, für k = 1…8 und beide s gleich; H553 nur umbenannt; H563 (Ring hat
  k + s·c Zellen, Versatz unabhängig von k und s); H572, H573 (Köpfe, Automat) negativ; H590 (k_eff = 2/β_sym − c = 4,0000786, 0,19σ
  von 4, Konsistenz). Erkundungen k777, k782, k784, k790, k793, k795: Auswahl immer mit Fenster und/oder Minimalität.
- **Drehsinn:** H540 registriertes Bit (β⁻_k = 2/(k − c), k = 4: 0,4587386); H550 widerlegt (s relational); H557 widerlegt.
- **Global bisher:** k780 (Kern und Lichtlinie verschlingen einmal, Σ = L(2,1)), k791/k792 (Hintergrund-Holonomien koppeln ab, kein
  k), H555, H619. Keine Fundstelle wendet die Zählgleichung oder eine Zustandssumme auf den Ring an (Stichwortsuche).
- **Zählgleichung:** Σ_j g(j)·exp(−2πγ·a(j)) = 1, a(j) = √(j(j + 1)); M: g = 2, alle j; T: nur j = ½; P: g = 2j + 1
  (γ_T = 0,127384023140948, γ_M = 0,237532957965921, γ_P = 0,274066858232830; r67/H165, H616–H618; Skript
  `zwei_naehen_leiter_h617/k890_test_h617.py`, Funktion `gam`).
- **Ringmoden:** das Ringspektrum ist das freie ±|p| mit verdrehter Randbedingung (H545, H553); mit L = π(k + s·c) sind die Impulse
  p_n = 2(n + s·c)/(k + s·c), n ∈ ℤ.
- **Kandidat „Ordnung 4“:** Klein-Gruppe {1, J_B, X, J_L} (H570), in der Bestandsaufnahme nur benannt. Sie hat Exponent 2.
- **Ruhender Strang:** „Grund für β aus dem Ring“ ruht seit 02.12.2026 (H354); die Wandkette wird seit 09.12. als eigener Strang
  geführt, die Karte vom 22.12. ist die Wahl des Autors für diesen Test.

## Aufbau (gesetzt, mit Herkunft)

- Wandalgebra und d(θ) wie in `wandkette_monodromie_meridian_h551_h552/k820_test_h551.py` (Spin ½: d(θ) = exp(θ·i/2), Ad_d(θ) dreht
  die (j, k)-Ebene um θ). Höhere Spins: d_j(θ) = exp(−iθ·J_z) mit 2j ∈ {1, 2, 3, 4}.
- Gesamte Holonomie eines Ringumlaufs: H_k,s = M·N·d(2πk + s·τ₀), mit Naht N ∈ {1, d(−s·τ₀)} (Klebung nimmt τ₀ auf, k786) und
  Monodromie M ∈ {1, d(+π), d(−π)}. Auf S³: Schließung nach dem geschlossenen Lift (2 Umläufe); auf L(2,1): halbe Faser, 1 Umlauf
  bzw. Blatt-Zeile n = 2k (k782).
- Ring-Zählgleichung (neu gesetzt, als Familie): Σ_n g·exp(−2πγ·a_n) = 1 über die Moden des Rings mit ν_n = |n + s·c|/(k + s·c).
  Flächen: A1 a = ν, A2 a = √(ν(ν + 1)), A3 a = ν + ½. Gewichte g ∈ {1, 2}. Bereich n ∈ ℤ oder n ∈ ℕ₀. Ziel γ ∈ {γ_T, γ_M, γ_P}.
  Das sind 3 · 2 · 2 · 3 = 36 Gleichungen je Drehsinn, 72 zusammen. Unbekannte ist k als reelle Zahl in (0,5; 12].

## Frame und Versatz

Die Wandalgebra ist rahmenfrei. β_k < 1 ist in jedem Frame dieselbe Schranke. Das m_W-Fenster geht in kein Kriterium ein. Die Zählungen
tragen die Frames (γ_M zu M, γ_T zu T, γ_P zu P); dass der Ring in einem anderen Frame zählt als gedacht, wird nicht behauptet, sondern
gerechnet: alle drei Zielwerte stehen in der Familie. Ein Vergleich der Ring-Zählung mit β_sym selbst findet nicht statt (das wäre H590).

## Kriterien

- **a (nicht blind, exakt):** β_k,s < 1 lässt für s = +1 genau k ≥ 3, für s = −1 genau k ≥ 2 zu. Tabelle β_k,s für k = 1…8.
  Erfüllt, wenn das exakt gilt (c irrational, Schranken über exakte Ungleichungen in τ₀).
- **b (Holonomie, Kern nicht blind):** Für Spin 2j = 1…4, N und M wie oben, S³ und L(2,1): hängt die Bedingung „H (bzw. der
  geschlossene Lift) wirkt als Einheit, als Einheit bis auf Phase, oder liegt in der von d(π) erzeugten Gruppe“ von k ab, und wenn ja,
  nur über die Parität? b ist **erfüllt**, wenn mindestens eine Bedingung eine echte Teilmenge der k ≥ 3 auswählt, deren kleinstes
  Element 4 ist (zum Beispiel „k gerade“ oder „k ≡ 0 mod 4“), **und** diese Auswahl nicht durch eine der freien Wahlen (Vorzeichen von
  M, Wahl von N) in ihr Gegenteil übergeht. b ist **bedingt erfüllt**, wenn die Auswahl nur bei einer bestimmten dieser Wahlen gilt.
  Sonst nicht erfüllt. Zusatz: Bild der Klein-Gruppe (Exponent 2) auf den Paarraum, hängt es von k ab?
- **c (Zählung, blind):** Für jede der 72 Gleichungen alle Wurzeln k* in (0,5; 12] bestimmen. Treffer: |k* − 4| ≤ 10⁻³ (die
  Unsicherheit von k_eff ist 4·10⁻⁴). Kontrolle 1: Zahl der Wurzeln innerhalb 10⁻³ einer ganzen Zahl 1…11 (Schau-woanders-Effekt).
  Kontrolle 2: 2000 zufällige c ∈ (−½, ½) (Saat 629), Anteil der Sätze mit mindestens einem Treffer bei 4. c ist **erfüllt**, wenn es
  für s = +1 mindestens einen Treffer bei 4 gibt, keinen bei einer anderen ganzen Zahl in derselben Gleichung, und der Zufallsanteil
  unter 0,01 liegt.
- **d (Drehsinn, blind):** Unterscheidet eine Bedingung aus b oder c die zwei Drehsinne (τ₀ ↦ −τ₀)? Erfüllt, wenn eine Bedingung für
  s = +1 gilt und für s = −1 bei keinem zulässigen k, oder umgekehrt.
- **e (Bestand):** Steht im Bestand eine Stelle, die (e1) die Eindeutigkeit eines Strang- oder Paarzustands nach **einem** Ringumlauf
  verlangt, (e2) eine Zählgleichung oder Zustandssumme über Ringmoden setzt, oder (e3) „kleinstes zulässiges k“ begründet? Erfüllt,
  wenn die in b oder c tragende Bedingung so im Bestand steht.

## Urteil nach Wortlaut

- **trägt:** a erfüllt, und b oder c erfüllt, und e für diese Bedingung erfüllt, und die Auswahl gibt genau k = 4 ohne Fenster und ohne
  gesetzte Minimalität.
- **trägt teilweise:** a erfüllt und (b erfüllt oder c erfüllt), aber e nicht erfüllt oder die Auswahl braucht „kleinstes k“.
- **nur umbenannt:** a erfüllt, b nur bedingt erfüllt (die Auswahl ist eine der freien Wahlen unter anderem Namen), c nicht erfüllt.
- **widerlegt:** b und c nicht erfüllt (keine globale Bedingung der Liste schränkt k ein).
- d wird getrennt berichtet; H540 gilt nur bei erfülltem d und e als berührt.

**Erwartung (offen gesagt):** b nicht oder nur bedingt erfüllt (d(4πk) = 1 in jedem Spin, d(2πk) = ±1 geht im freien Vorzeichen der
Monodromie auf), c ohne Treffer, d nicht erfüllt. Erwartetes Urteil: widerlegt oder nur umbenannt.

## Seed-Liste

k = 4 und H540 haben keine eigene Zeile in den Tabellen; sie stehen als Restannahmen der Wandkette. Der Test könnte bei „trägt“ die
Restannahme „Auswahl k = 4 (Fenster)“ senken und Z1 (β_sym) an die Kette binden; die gezählte Zahl (6 Zahlen, 1 Bit, 8 Setzungen)
ändert sich nur, wenn der Autor das so entscheidet. Die Ring-Zählgleichung ist in diesem Test eine neu gesetzte Lesart.

## Werkzeuge

Python (sympy exakt für a und b, mpmath dps 30 für c, numpy für die Zufallskontrolle), Ausgabe `k904_out.txt`. Gegenprobe in Wolfram
(`k904b_gegenprobe.wl`): a und b exakt, die Wurzeln von c mit FindRoot von mehreren Startwerten; die Zufallskontrolle nur in Python.
Frame-Werkzeug-Matrix: Rechen-Frame keiner (rahmenfreie Algebra und Zahlen), invariant β < 1 und die Holonomien, übersetzt nichts.
Qiskit bringt hier nichts (keine Schaltung). Arbeitsspeicher vor dem Lauf prüfen.
