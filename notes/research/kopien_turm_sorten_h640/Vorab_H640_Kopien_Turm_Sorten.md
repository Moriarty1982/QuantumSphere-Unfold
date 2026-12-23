# Vorab-Notiz H640: Die Sorten von Kopien je Stufe als Satz, mit Ansage für Stufe 7

**Stand:** 23.12.2026, vor jeder Rechnung auf Stufe 7, vor der Gegenprobe, vor dem Gegenlesen des Beweises und vor der
Literatursuche festgelegt. Wahl des Autors vom 23.12.2026 (07:59 UTC) auf der Karte nach H639: „Sorten von Kopien je Stufe als
Satz“ (herleiten, wie viele Sorten von Kopien es je Stufe unter den Symmetrien des Turms gibt, die Zahl für Stufe 7 vorab
ansagen und dann nachrechnen). Nummern: H640, k915 (gegen main b91bd2b und alle entfernten Zweige geprüft, keine offenen PRs),
Runde voraussichtlich v5-r157. Modell: Claude Fable 5.2 (Cloud-Thread) für Satz, Beweis, Ansage, Kriterien und Urteil;
Rechnung, Gegenprobe, Gegenlesen, Literatursuche und Buchführung durch Subagenten (Sonnet, das Gegenlesen mit Opus) und Wolfram.

**Blindheit (offen gesagt): teilweise blind.** Nicht blind: die Zahlen der Stufen 4 bis 6 (1, 2, 7 Bahnen mit ihren Längen, aus
k913c), die Ordnung der Gruppe auf diesen Stufen (6, 36, 216) und die Form der erzeugenden Automorphismen (Brown 1967, in k913c
exakt geprüft). Der Satz, die Zählformel und alle Zahlen für Stufe 7 und 8 unten sind **vor dieser Notiz von Hand hergeleitet**,
ohne Rechner; die Formel enthält keinen freien Parameter und gibt für die Stufen 4 bis 6 die bekannten Zahlen wieder (das war
die Probe der Handrechnung, also nicht blind). **Blind ist alles auf Stufe 7:** Dort wurde noch nie eine Bahn gerechnet (k913c
endet bei Stufe 6). Blind sind auch die Zahl für Stufe 8 und das Ergebnis der Literatursuche.

**Angehaltener Strang:** keiner berührt. Der Test betrifft die reine Algebra hinter der Zahl der Kopien (H138, H637 bis H639),
nicht die angehaltene „Lage der Generationen“.

## Frage

H638 hat gezählt, wie viele Kopien O_v es auf der Stufe HS(n) gibt (4^R − 1, R = 2^(n−4)), und nachträglich (k913c) für die
Stufen 4, 5, 6 gerechnet, in wie viele Bahnen sie unter Browns Automorphismen zerfallen: 1, 2, 7. Zwei Kopien derselben Bahn
gehen durch eine Symmetrie der ganzen Algebra ineinander über; sie sind dieselbe **Sorte**. Offen blieben die allgemeine
Aussage und die Stufe 7. Hier soll die Zahl der Sorten ein Satz für alle n ≥ 4 werden, und die Zahl für Stufe 7 wird vor der
Rechnung angesagt.

## Vorwissen geprüft

- **H638, Nachtrag k913c** (`notes/research/kopien_turm_satz_h638/k913c_alternative_elemente.py`, `k913c_out.txt`): ε_t und ψ_t
  (t = 4 bis n) erhalten für n = 4, 5, 6 alle Basisprodukte exakt, Ordnungen 2 und 3; die erzeugte Gruppe wirkt auf den Geraden
  mit Ordnung 6, 36, 216; Bahnen: n = 4: (r = 1: 3); n = 5: (1: 6), (2: 9); n = 6: (1: 12), (2: 18, 18, 18), (3: 108),
  (4: 27 und 54). Keine Bahn mischt r. Auf Stufe 6 bestehen genau 27 der 81 oktonionischen Kopien aus alternativen Elementen
  (Phasenregel k₊₊ + k₋₋ ≡ k₊₋ + k₋₊ mod 3). Stufe 7 und eine allgemeine Aussage fehlen (Ergebnis H638, Folgetest 1).
- **H638** (Runde v5-r155): Satz mit sieben Teilen, darunter Richtungsalgebra M_n(x, y) = (xy)† in ℂ_(n−3), Charaktere χ_σ,
  Kopien ↔ Tupel in {0, 1, ω, ω̄}^R ohne das Nulltupel, Typ nur von r abhängig. **H639** (Runde v5-r156): Teile 1 bis 6 für alle
  n ≥ 4 in Lean. Die Symmetriegruppe der Zählung war in beiden Vorab-Notizen ausdrücklich ausgenommen.
- **Literatur aus H638** (`Literatur_H638.md`): Brown 1967 (Theorem 1: Aut(A_t) = Aut(A_{t−1}) × S₃ für t = 4, 5, 6; Formeln für
  ε und ψ; Vermutung für alle t), Eakin und Sathaye 1990 (Beweis für alle t, hier nur aus Sekundärquellen bekannt, nicht
  gelesen), Chan und Đoković 2006 (für n = 4 bilden 𝕆, μ(𝕆), μ²(𝕆) eine Konjugationsklasse), Moreno 2004 (Theorem 3.3 zu
  alternativen Elementen), Wilmot arXiv:2512.07210 (widerspricht Brown, nicht ausgewertet). Eine Zerlegung der Kopien in Bahnen
  für n ≥ 5 wurde dort in 19 Quellen nicht gefunden.
- **Bestand zu den Symmetrien:** k254b (genau sechs Automorphismen von 𝕊 vertauschen mit G₂ und vertauschen die drei Kopien),
  H241 (ℤ₃-Regel), H466 (B4 ist die Wahl eines relativen S₃-Elements der Zuordnung Generation → Kopie).
- **Kein Fund:** Suchmuster „Burnside“, „Bahnen der Kopien“, „Sorten“, „orbits of copies“ über `notes/`, `wiki/`, `sources/`,
  `llm/` geben nur die Stellen oben. Die Zahl der Bahnen für n ≥ 7 und eine Formel stehen nirgends im Bestand.
- **Seed-Liste:** P3 „Kopie = Generation“ (gesetzt, ungezählt), B4. Die Zahl der Sorten ist kein Eintrag.

## Bezeichnungen (gesetzt, wie in H638)

Cayley–Dickson: A₀ = ℝ, A_{t} = A_{t−1} ⊕ A_{t−1} u_t, (a, b)(c, d) = (ac − d̄ b, da + b c̄). A₃ = 𝕆, HS(n) = A_n. k = n − 3,
m = 2^k Blöcke, R = 2^(k−1), d = k − 1. A_n = 𝕆 ⊗ ℝ^m, e_{8a+i} = e_i ⊗ f_a. ℂ_k = ℝ[i₁, …, i_k] (multikomplexe Zahlen),
f_a ≙ Produkt der i_{j+1} über die gesetzten Bits j von a; † kehrt alle Einheiten um; M_n(x, y) = (xy)†. Q = {±1}^d mit
Koordinaten σ = (σ₂, …, σ_k); χ_σ : ℂ_k → ℂ ist der Homomorphismus mit i₁ ↦ i, i_b ↦ σ_b i (b ≥ 2). ω = e^{2πi/3}.

Nach H638 entspricht jede Kopie genau einem Tupel z = (z_σ) ∈ {0, 1, ω, ω̄}^Q, z ≠ 0. **Träger** S = {σ : z_σ ≠ 0}, r = |S|,
**Phasenfunktion** t : S → ℤ₃ mit z_σ = ω^{t(σ)}. Eine Funktion A : Q → ℤ₃ heißt **affin**, wenn
A(σ) = a₁ + a₂σ₂ + … + a_kσ_k (mod 3) mit a_b ∈ ℤ₃. Eine **Verschiebung** τ des Würfels kehrt eine feste Menge von Koordinaten um.

**Browns Automorphismen** (Brown 1967, S. 417): auf A_t, mit a = Re a + Im a,
ε_t(a + b u_t) = a − b u_t,
ψ_t(a + b u_t) = (Re a − ½ Im a + (√3/2) Im b) + (Re b − (√3/2) Im a − ½ Im b) u_t,
auf A_n mit n > t komponentenweise gehoben. Σ_n ist die von allen ε_t, ψ_t mit 4 ≤ t ≤ n erzeugte Gruppe. Eine **Sorte** ist
eine Bahn von Σ_n auf den Kopien.

## Satz (zu beweisen, für alle n ≥ 4)

1. **Symmetrien.** Für jedes t ≥ 2 sind ε_t und ψ_t Automorphismen von A_t (Ordnungen 2 und 3, ε_t ψ_t ε_t = ψ_t⁻¹), und ihre
   Hebungen sind Automorphismen von A_n. Für 4 ≤ t ≤ n vertauschen sie mit G₂ und wirken auf den Richtungen ℝ^m ≅ ℂ_k so:
   ε_t ist die Konjugation i_b ↦ −i_b, ψ_t ist die Multiplikation mit −½ − (√3/2) i_b, jeweils mit b = t − 3.
2. **Wirkung auf den Tupeln.** ψ₄: z_σ ↦ ω̄ z_σ. ψ_{b+3} (b ≥ 2): z_σ ↦ ω^{−σ_b} z_σ. ε_{b+3} (b ≥ 2): z_σ ↦ z_{σ′}, σ′ = σ mit
   umgekehrtem σ_b. ε₄: z_σ ↦ conj(z_{−σ}). Σ_n wirkt also als die Gruppe Γ_k aller Abbildungen
   (S, t) ↦ (τ(S), s·(t∘τ⁻¹) + A|_{τ(S)}) mit einer Verschiebung τ, einem Vorzeichen s = ±1 und einer affinen Funktion A.
   Γ_k hat die Ordnung 2 · 2^d · 3^k = 6^k, Σ_n ≅ S₃^k, und die Wirkung auf den Kopien ist treu.
3. **Kriterium.** Zwei Kopien (S, t) und (S′, t′) sind genau dann dieselbe Sorte, wenn es eine Verschiebung τ und ein
   Vorzeichen s gibt mit S′ = τ(S) und t′ − s·(t∘τ⁻¹) ist auf S′ Einschränkung einer affinen Funktion. Die Sorte ist also
   bestimmt durch die Lage des Trägers bis auf Verschiebung und durch den nicht affinen Anteil der Phasen bis auf das
   Vorzeichen und die Verschiebungen, die den Träger festlassen. Keine Sorte mischt r.
4. **Zahl der Sorten.** Mit N_ν(v) = Zahl der Vorzeichenlisten in {±1}^ν mit Summe ≡ v (mod 3) und
   U(d′, x) = Σ_{ν=0}^{d′} (d′ über ν) 2^ν Σ_{v ∈ ℤ₃} x^(2^(d′−ν) N_ν(v)) ist die Zahl der Sorten
   N(n) = 6^(−k) · [T₁ + T₂ + S₊ + S₋] − 1 mit
   T₁ = U(d, 4), T₂ = 3^k · 2^R,
   S₊ = Σ_{β=1}^{d} (d über β) 3^β U(d − β, 4^(2^(β−1))),
   S₋ = Σ_{β=1}^{d} (d über β) 3^(d+1−β) Σ_{κ=0}^{β} (β über κ) 2^κ 4^(2^(d−κ−1) N_κ(0)).
   Die Aufteilung nach r entsteht, wenn man in T₁ die 4 durch 1 + 3u ersetzt, in T₂ die 2 durch 1 + u und in S₊, S₋ die 4 durch
   1 + 3u²; der Koeffizient von u^r, geteilt durch 6^k, ist die Zahl der Sorten mit r belegten Komponenten.
5. **Besondere Sorten.** Die Kopien mit r = 1 bilden eine Sorte (3R Kopien). Für d ≥ 1 bilden die Kopien mit r = 2 genau
   2^d − 1 Sorten der Länge 9 · 2^(d−1) (eine je Unterschied der zwei belegten Stellen). Die Sorte der Standard-Kopie besteht aus
   den 3^k Kopien mit vollem Träger und affiner Phasenfunktion. Mit Morenos Theorem 3.3 (zitiert) sind das genau die Kopien,
   die aus alternativen Elementen von A_n bestehen.
6. **Folgerung mit zitiertem Satz.** Gilt Aut(A_n) = G₂ × Σ_n (Brown 1967 für n = 4, 5, 6; Eakin und Sathaye 1990 für alle
   n ≥ 4, hier nicht gelesen), dann sind die Sorten genau die Bahnen der Kopien unter allen Automorphismen von A_n.

**Zugelassen:** der Satz aus H638 (Teile 1 bis 6, mit F1 und F2) und elementare Rechnung. Teil 1 wird ausgeschrieben, nicht
zitiert. Zitiert werden nur Morenos Theorem 3.3 (letzter Satz von Teil 5) und der Satz über die volle Automorphismengruppe
(Teil 6).

## Ansage (von Hand hergeleitet, vor jeder Rechnung)

| Stufe | k | Kopien | Sorten N(n) | davon oktonionisch (r = R) | Status |
|---|---|---|---|---|---|
| HS(4) | 1 | 3 | 1 | 1 | bekannt (k913c) |
| HS(5) | 2 | 15 | 2 | 1 | bekannt (k913c) |
| HS(6) | 3 | 255 | 7 | 2 | bekannt (k913c) |
| **HS(7)** | 4 | 65 535 | **111** | **16** | **Ansage, blind** |
| HS(8) | 5 | 4 294 967 295 | 561 431 | 6194 | Ansage, nur über die Formel prüfbar |

Zwischenwerte der Formel für Stufe 7 (d = 3, R = 8, 6^k = 1296): T₁ = 73 224, T₂ = 20 736, S₊ = 20 088, S₋ = 31 104, Summe
145 152 = 112 · 1296. Für Stufe 8 (6^k = 7776): T₁ = 4 297 969 674, T₂ = 15 925 248, S₊ = 17 088 246, S₋ = 34 712 064, Summe
4 365 695 232 = 561 432 · 7776.

**Stufe 7 nach r, mit allen Bahnlängen** (zweite Handrechnung über das Kriterium aus Teil 3, unabhängig von der Formel aus
Teil 4; beide geben dieselben Anzahlen):

| r | Kopien | Sorten | Bahnlängen (Länge × Anzahl) |
|---|---|---|---|
| 1 | 24 | 1 | 24 × 1 |
| 2 | 252 | 7 | 36 × 7 |
| 3 | 1512 | 7 | 216 × 7 |
| 4 | 5670 | 20 | 54 × 6, 108 × 6, 162 × 1, 648 × 7 |
| 5 | 13 608 | 14 | 648 × 7, 1296 × 7 |
| 6 | 20 412 | 32 | 324 × 7, 648 × 22, 1296 × 3 |
| 7 | 17 496 | 14 | 648 × 1, 1296 × 13 |
| 8 | 6561 | 16 | 81 × 1, 162 × 4, 324 × 6, 648 × 4, 1296 × 1 |
| Summe | 65 535 | 111 | 24 × 1, 36 × 7, 54 × 6, 81 × 1, 108 × 6, 162 × 5, 216 × 7, 324 × 13, 648 × 41, 1296 × 24 |

Dazu: Die Gruppe wirkt auf den Kopien der Stufe 7 mit Ordnung 1296. Die Bahn der Standard-Kopie hat die Länge 81 und besteht
aus den Kopien mit affiner Phasenfunktion; genau diese 81 der 65 535 Kopien bestehen aus alternativen Elementen von A₇.

## Beweisplan

- **L1** (eine Verdopplung): Für reine p, q ∈ A_{t−1} und z, w ∈ ℂ_u = span{1, u_t} gilt
  (p z)(q w) = −⟨p, q⟩ · z̄ w + (p ∧ q) · conj(z w), z (q w) = q (z̄ w), (p z) w = p (z w), mit p ∧ q = (pq − qp)/2.
- **L2** (Teil 1): ψ_t ist die Identität auf ℂ_u und die Rechtsmultiplikation mit ζ̄ = −½ − (√3/2) u_t auf dem Komplement; mit
  L1 und ζ² = ζ̄ ist ψ_t ein Automorphismus. Hebungen: Jeder Automorphismus vertauscht mit der Konjugation (die reinen Elemente
  sind die x mit x² ∈ ℝ_{≤0}). Auf e_i ⊗ f_a (i ≥ 1) ist die Rechtsmultiplikation mit u_t die Multiplikation mit i_b in ℂ_k.
- **L3** (Teil 2): χ_σ ∘ κ_b = χ_{σ′} für b ≥ 2, χ_σ ∘ κ₁ = conj ∘ χ_{−σ}, χ_σ(−½ − (√3/2) i_b) = ω^{−σ_b} (σ₁ := 1). Abschluss der
  Menge der (s, τ, A) unter Verkettung; Treue auf den Kopien mit r = 1.
- **L4** (Teil 3): direkt aus Teil 2.
- **L5** (Teil 4): Lemma von Burnside. Fixpunkte von (s, τ, A): τ = id, s = +1: 4^(Zahl der Nullstellen von A); τ = id,
  s = −1: 2^R; τ ≠ id kehrt die Koordinatenmenge B um (β = |B|) und paart die Stellen: je Paar 1 oder 4 Fixpunkte, die 4
  genau wenn (s = +1) A außerhalb von B gelesen auf dem Paar verschwindet bzw. (s = −1) der Anteil von A in B auf dem Paar
  verschwindet.
- **L6** (Teil 5): r = 1 und r = 2 aus Teil 3 (zwei verschiedene Stellen des Würfels tragen jede Funktion als Einschränkung
  einer affinen). Standard-Kopie: Bahn von t ≡ 0. Alternative Elemente: mit Moreno ist p ⊗ v genau für reine Tensoren v
  alternativ; die Idempotente unter den reinen Tensoren sind genau die mit vollem Träger und affiner Phase.
- **Zweite Handrechnung für Stufe 7** (Teil 3 je r): Klassen der Träger unter Verschiebung, Rang der affinen Funktionen auf dem
  Träger, Bahnen des Rests unter Vorzeichen und Stabilisator. Sie gibt je r dieselbe Zahl wie die Formel und dazu die Längen.

## Aufbau der Prüfung

**k915 (Python, Hauptrechnung, exakt in ℚ(√3) oder ganzzahlig skaliert, eigenes Produkt):**

- A₇ (Dimension 128) über die Verdopplungsformel. ε_t, ψ_t (t = 4 bis 7) **aus Browns Formel auf der Algebra**, nicht aus der
  Tupel-Rechnung von Teil 2. Prüfung aller 128² Basisprodukte je Erzeuger, Ordnungen.
- Die 65 535 Kopien über χ⁻¹ aus den Tupeln (wie k913c). Jeder Erzeuger wird auf e₁ ⊗ u angewandt, das Bild als Richtung
  abgelesen und in der Liste gesucht. Bahnen, Bahnlängen je r, Ordnung der Permutationsgruppe.
- Vergleich der gerechneten Wirkung mit Teil 2 (für alle 65 535 Kopien und alle acht Erzeuger).
- Alternative Elemente: für jede Kopie (xx)y = x(xy) mit x = e₁ ⊗ u gegen alle 128 Basisvektoren y (bei Verletzung genügt ein
  Zeuge); für die 81 erwarteten zusätzlich alle sieben Einheiten e_i ⊗ u.
- Dieselbe Bahnrechnung für n = 4, 5, 6 (nicht blind, Vergleich mit k913c).
- Zählformel aus Teil 4 für k = 1 bis 5 und nach r für k = 1 bis 4, ausgewertet nach dem Wortlaut oben.

**k915b (Wolfram, Gegenprobe, eigene Umsetzung):**

- Eigenes Produkt, ψ_t aus Browns Formel in der Schreibweise mit Konjugation, Automorphismus-Prüfung auf A₇, Bahnen der 65 535
  Richtungen, Bahnlängen je r.
- Abstrakt: Γ_k als Permutationen der Tupel nach Teil 2, Bahnen für k = 1 bis 4; Fixpunktsumme von Burnside für k = 1 bis 5
  durch direktes Zählen der Fixpunkte je Gruppenelement (nicht über die geschlossene Formel).
- Zusatz für Stufe 8: Zahl der Sorten nach dem Kriterium aus Teil 3 (Träger bis auf Verschiebung, Rest unter Stabilisator),
  als zweiter Weg neben der Formel.

Wertevergleich Python ↔ Wolfram in `vergleich.json` (höchstens 64 Paare). Große Ausgaben in Dateien.

**Gegenlesen:** Eine weitere Modell-Instanz (Claude Opus) bekommt nur den Rundentext mit Satz und Beweis und diese Vorab-Notiz,
ohne die eigenen Prüfungen, mit dem Auftrag, den Beweis zu brechen (eigene exakte Skripte erlaubt). Nach Änderungen am Beweis
liest eine neue Instanz die geänderten Stellen.

**Literatur (kein Kriterium):** Suche nach Bahnen oder Konjugationsklassen von Oktonion-Unteralgebren in Cayley–Dickson-Algebren
ab Dimension 32 und nach den Zahlen 111 und 561 431 in diesem Zusammenhang; erneuter Versuch, Eakin und Sathaye 1990 zu lesen.
Ergebnisklassen: bekannt, Teilresultate, kein Fund.

## Frame und Versatz (Frame-Werkzeug-Matrix)

Reine Algebra im festen Blockrahmen der Verdopplung. Kein Werkzeug der Matrix wird benutzt, keine Frame-Abbildung, keine
Messwerte, keine Größe der Frames M, T, P; es gibt nichts nach M zu übersetzen. Python für die Rechnung in der Algebra, Wolfram
für die unabhängige Gegenprobe und das abstrakte Zählen. Qiskit nicht eingesetzt (keine Schaltung, keine Messung). Lean nicht
vorgesehen.

## Kriterien

**a (Beweis; nicht blind, weil vor dieser Notiz von Hand geführt).** Erfüllt, wenn der Rundentext die Teile 1 bis 5 für alle
n ≥ 4 beweist, jeder Schritt ausgeschrieben oder dem Satz aus H638 bzw. (nur letzter Satz von Teil 5) Moreno zugeordnet ist,
und der Gegenleser keinen Fehler findet. Fehlende Schritte, die sich schließen lassen, ohne dass sich eine Aussage des Satzes
oder eine angesagte Zahl ändert, werden geschlossen und in der Ergebnis-Notiz einzeln genannt; a gilt dann als erfüllt „mit
geschlossenen Lücken“. Ändert sich eine Aussage oder eine Zahl, ist a nicht erfüllt.

**b (Stufe 7 direkt in der Algebra; blind).**
- b1: Alle acht Erzeuger erhalten alle Basisprodukte von A₇ (0 Verletzungen), haben die Ordnungen 2 und 3 und bilden jede
  Kopie auf eine Kopie ab.
- b2: Die Zahl der Bahnen ist 111.
- b3: Nach r = 1 bis 8: 1, 7, 7, 20, 14, 32, 14, 16.
- b4: Die Bahnlängen je r sind genau die der Tabelle oben.
- b5: Die Gruppe wirkt auf den Kopien mit Ordnung 1296, und die gerechnete Wirkung jedes Erzeugers auf jeder Kopie ist die aus
  Teil 2.
- b6: Die Bahn der Standard-Kopie hat 81 Elemente, es sind die mit affiner Phasenfunktion, und genau diese 81 Kopien bestehen
  aus alternativen Elementen.

**c (zweites Werkzeug).** Erfüllt, wenn Wolfram mit eigener Umsetzung b1 bis b4 reproduziert, die abstrakte Bahnzählung für
k = 1 bis 4 die Zahlen 1, 2, 7, 111 gibt, die Fixpunktsummen 12, 108, 1728, 145 152 und 4 365 695 232 sind und Python und Wolfram
in allen Wertepaaren übereinstimmen.

**d (Stufe 8, kein Kriterium des Urteils).** Berichtet wird, ob der zweite Weg (Kriterium aus Teil 3) 561 431 Sorten gibt,
davon 6194 oktonionische. Eine direkte Rechnung in A₈ ist nicht vorgesehen (4 294 967 295 Kopien).

**e (Literatur, kein Kriterium).** Ergebnisklasse mit Quellenliste.

## Urteil nach Wortlaut

- **trägt:** a, b (b1 bis b6) und c erfüllt.
- **trägt teilweise:** b2 und b3 erfüllt, aber b4, b5 oder b6 weicht in einem Punkt ab, oder a hat eine Lücke, die sich nicht
  schließen lässt, oder c ist nur teilweise ausgeführt. Der abweichende Punkt wird genannt und als Berichtigung geführt.
- **widerlegt:** Die direkt gerechnete Zahl der Bahnen auf Stufe 7 ist nicht 111, oder die Aufteilung nach r weicht ab, oder
  ein Erzeuger ist kein Automorphismus, oder der Satz enthält einen Fehler, der eine Aussage ändert.

Schwellen gibt es nicht: Alle Größen sind ganze Zahlen aus exakter Rechnung. Nichts wird nachträglich angepasst; weicht eine
Zahl ab, bleibt die Ansage oben stehen und die Abweichung wird berichtet.

**Erwartung:** trägt. Die Ansage ruht auf zwei Handrechnungen, die je r übereinstimmen. Literatur: Teilresultate.

## Folge, vorab festgelegt

- Trägt der Satz, ist die Frage „wie viele Sorten von Kopien gibt es“ für alle Stufen beantwortet. Für die Stufe des Modells
  (Sedenionen) heißt das nur, was schon bekannt ist: eine Sorte, keine der drei Kopien ist durch die Algebra ausgezeichnet. Das
  passt zu B4 (die Zuordnung Generation → Kopie bleibt eine Wahl) und leitet nichts davon her.
- Der Satz sagt nichts dazu, warum „Kopie“ die Setzung aus H138 sein soll, warum Stufe 4 die richtige ist und warum eine Kopie
  eine Generation sein soll (P3 bleibt gesetzt).
- Wird die Ansage widerlegt, ist die Handrechnung falsch; dann wird der Fehler gesucht und als Berichtigung geführt, die Zahl
  aus der direkten Rechnung gilt.

## Grenzen (vorab)

- „Sorte“ ist die Bahn unter Σ_n. Dass Σ_n zusammen mit G₂ die ganze Automorphismengruppe ist, ist für n ≥ 7 ein zitierter
  Satz (Eakin und Sathaye), der hier nicht gelesen und nicht nachgerechnet ist; ein Vorabdruck (Wilmot) widerspricht Brown.
  Gäbe es weitere Automorphismen, könnten Sorten verschmelzen; mehr Sorten können es nicht werden.
- Stufe 8 und höher werden nicht direkt in der Algebra gerechnet.
- Der letzte Satz von Teil 5 hängt an Morenos Theorem 3.3, das hier zitiert und auf Stufe 7 nachgerechnet, aber nicht neu
  bewiesen wird.
- Kein Mensch prüft den Beweis. Der Beweis stammt von dem Modell, das auch die Kriterien setzt; dagegen stehen der Gegenleser
  und die blinde Rechnung auf Stufe 7.
- Lean ist nicht vorgesehen.

## Seed-Liste

Kein Eintrag kann durch diesen Test fallen. Die Zahl der Sorten ist kein Eintrag; berührt sind nur die ungezählte Prämisse P3
(Kopie = Generation) und das Bit B4, beide bleiben gesetzt.

## Werkzeuge

Python (exakte Arithmetik, numpy nur für Permutationen), Wolfram Language. Freier Arbeitsspeicher vor dem Lauf geprüft (15 GB).
Große Ausgaben in Dateien.
