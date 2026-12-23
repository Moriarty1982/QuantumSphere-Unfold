# Vorab-Notiz H643: Wo weicht Wilmots Ergebnis für die Sedenionen vom Satz aus H642 ab?

**Stand:** 23.12.2026, vor jeder Rechnung und vor der Gegenprobe festgelegt. Wahl des Autors vom 23.12.2026 (20:50 UTC) auf
der Karte nach H642: „Wilmots Widerspruch klären“ (Wilmots Preprint von 2025 lesen und die Stelle suchen, an der sein Ergebnis
für die Sedenionen von unserem Beweis abweicht). Nummern: H643, k918 (gegen main ecf7321 geprüft, keine offenen PRs), Runde
voraussichtlich v5-r160. Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Rechnung in Python,
Gegenprobe in Wolfram, Buchführung durch Subagenten (Sonnet).

**Blindheit (offen gesagt): teilweise.** Der Preprint (arXiv:2512.07210v4, Volltext als Textauszug) ist **vor dieser Notiz
gelesen**; ohne das wäre kein Kriterium formulierbar. Gerechnet ist noch nichts. **Nicht blind:** Kriterium b (die Dimension 14
der Derivationen der Sedenionen steht seit H642 im Bestand, exakt gerechnet) und Kriterium d im Kern (ψ ist in H640/H642 als
Automorphismus bewiesen und exakt nachgerechnet; neu ist nur die Übertragung in Wilmots Darstellung). **Blind:** Kriterium a
(ob Wilmots Tafel zu unseren Sedenionen isomorph ist), alle Zahlen in c (welche und wie viele seiner Erzeuger Derivationen
sind) und alles in e (was seine übrigen Erzeuger mit der Multiplikation machen). Die Erwartungen unten sind Handüberlegungen,
keine Rechnung.

**Angehaltener Strang:** keiner berührt. Reine Algebra hinter H638 bis H642.

## Frage

H642 (Runde v5-r159) beweist: Aut(A₄) ≅ Aut(𝕆) × S₃ = G₂ × S₃. Die Lie-Algebra dieser Gruppe ist g₂, Dimension 14.
Wilmot („Automorphisms of Sedenions“, arXiv:2512.07210v4) behauptet in Theorem 8: Die Automorphismen der Sedenionen sind
Φ^{C(1+2)}_{O+P}, mit unabhängiger Basis Φ^{U(1)} + Φ^W, eine „rank 49 algebra“; Browns ψ wird verworfen („Brown's use of
the pseudoscalar is rejected“), Browns Ergebnis Aut(A_N) ≅ Aut(A_{N−1}) × S₃ wird bestritten. Eine Lie-Algebra von
Automorphismen der Dimension 49 ist mit dim Der(A₄) = 14 unverträglich. Gesucht ist die Stelle, an der die zwei Ergebnisse
auseinanderlaufen, als nachrechenbare Aussage.

## Vorwissen geprüft

- **H642** (`notes/research/automorphismen_turm_h642/`, Runde v5-r159): Satz v5-r159.3; Derivationen der Stufen 3 bis 6 haben
  exakt Dimension 14; 2688 Automorphismen der Sedenionen, die die Basis bis auf Vorzeichen permutieren. Grenze dort: „Wo sein
  Argument abweicht, ist nicht geklärt (nur Auszüge gelesen).“ Gegenleser 2, Punkt W4: Wilmot nennt dieselbe Bedingung
  φ(xy) = φ(x)φ(y), behauptet aber Rang 49; nicht untersucht.
- **H640** (`notes/research/kopien_turm_sorten_h640/`, `Literatur_H640.md`, Fragen 3, 4, 6): Wilmot widerspricht Brown für
  die Sedenionen; Brown S. 417 und Eakin–Sathaye nicht gelesen.
- **Bestand sonst:** Suchmuster „Wilmot“ in `notes/`, `sources/`, `wiki/`: nur die genannten Stellen. Keine frühere Rechnung in
  Wilmots Darstellung (Clifford-Algebra Cl(15), „Kalibrierungen“).
- **Seed-Liste:** kein Eintrag betroffen. Der Test kann keinen Eintrag senken.

## Was Wilmot tut (aus dem gelesenen Text, Abschnitte 3 bis 5 und Anhang)

1. Die Sedenionen stehen bei ihm als 3-Form Θ auf ℝ¹⁵ (Gleichung (9), 35 Terme mit Vorzeichen, Indizes 1 bis F hexadezimal);
   e₈ entspricht der neuen Einheit o₄. Die 35 Terme sind die 35 Quaternionen-Tripel; Θ legt das Produkt der imaginären
   Einheiten fest.
2. Kandidaten für Automorphismen sind Elemente von spin(15) der Form ½(±e_ij ± e_kl ± e_mn ± e_op), „vier 90°-Drehungen“
   (Theorem 4; Tabellen 11 bis 15 im Anhang, je in vier Vorzeichenvarianten (+,+,+,+), (+,+,−,−), (+,−,+,−), (+,−,−,+)).
3. Als Automorphismus-Bedingung nennt er (15): φ(xy) = φ(x)φ(y) und Abschluss unter Komposition. Er stellt fest, dass jede
   Konjugation mit Pin(n) die erste Bedingung erfüllt, „due to transformations being conjugations when acting on Cl(n)“. Das
   ist die Multiplikativität im **Clifford-Produkt**, nicht im Produkt der Sedenionen.
4. Er nennt eine Abbildung, die die Kalibrierung in eine **andere** Kalibrierung überführt, „weak isomorphism“ („just a change
   of labels“), und nimmt in Theorem 8 solche schwachen Stücke in Aut(S) auf („weak internal definition“).
5. Browns ψ liest er mit β = √3 · e_{1…F} (Pseudoskalar von Cl(15)) und verwirft es, weil der Pseudoskalar die Kalibrierung
   negiert. Bei Brown ist β für die reellen Sedenionen die reelle Zahl √3.
6. Theorem 8: Aut(S) = Φ^{C(1+2)}_{O+P} mit Basis Φ^{U(1)} (die 14 Elemente aus Tabelle 7, G₂ diagonal auf den Indizes 1 bis 7
   und 9 bis F) und Φ^W (35 Elemente: sieben aus Tabelle 12 in Variante 2, 16 aus Tabelle 13 in Variante 1, 12 aus Tabelle 13
   in Variante 2).

## Hypothese H643

Der Widerspruch ist ein Unterschied der **Definition**, kein Gegenbeispiel zum Satz v5-r159.3:

- (i) Im üblichen Sinn (lineare Bijektion φ von S mit φ(xy) = φ(x)φ(y) für das **Sedenionen**-Produkt; infinitesimal: X ∈ so(15)
  mit X·Θ = 0) sind von Wilmots 49 Basiselementen genau die 14 aus Φ^{U(1)} Derivationen; kein Element aus Φ^W ist eine
  Derivation, und der Schnitt von span(Φ^{U(1)} + Φ^W) mit Der(S) hat Dimension 14.
- (ii) Die Elemente aus Φ^W überführen Θ in eine andere 3-Form (eine andere Multiplikationstafel), das ist Wilmots „weak
  isomorphism“; seine Bedingung (15) ist für sie nur im Clifford-Produkt erfüllt.
- (iii) Browns ψ mit reellem β = √3 lässt Wilmots Θ exakt fest, ist also auch in Wilmots Darstellung ein Automorphismus im
  üblichen Sinn; die Verwerfung beruht auf der Lesung von β als Pseudoskalar.

## Festlegungen für die Rechnung (k918)

- **Algebra W:** ℝ¹⁶ mit Basis 1, e₁, …, e_F; für i ≠ j ist e_i e_j = Σ_k c_ijk e_k mit c_ijk = Koeffizient von Θ aus (9)
  (ohne den Faktor ⅓, total antisymmetrisch fortgesetzt), e_i² = −1. Θ wörtlich aus (9):
  +123 +145 −167 +189 −1AB −1CD +1EF +246 +257 +28A +29B −2CE −2DF +347 −356 +38B −39A −3CF +3DE +48C +49D +4AE +4BF +58D
  −59C +5AF −5BE +68E −69F −6AC +6BD +78F +79E −7AD −7BC.
- **Unsere Sedenionen A₄:** Verdopplung (a, b)(c, d) = (ac − d̄ b, da + b c̄) wie in H638 bis H642.
- **Wirkung von spin(15):** ½ e_ij wirkt auf Vektoren als Erzeuger der Drehung in der Ebene (i, j) (E_ij − E_ji, bis auf eine
  gemeinsame Konstante und ein gemeinsames Vorzeichen, die für „X·Θ = 0“ und für Lie-Abschluss keine Rolle spielen). Ein
  Element ½(s₁e_ij + s₂e_kl + s₃e_mn + s₄e_op) wird zu X = s₁R_ij + s₂R_kl + s₃R_mn + s₄R_op. Die zugehörige „Vierfach-
  90°-Drehung“ ist g = exp((π/2)X), eine vorzeichenbehaftete Permutation; beide Drehrichtungen (±π/2) werden geprüft.
- **Kandidatenmenge K84:** alle 21 Elemente aus Tabelle 12 (Φ^{C(1)}_O) und alle 21 aus Tabelle 13 (Φ^{C(1)}_P), je in
  Variante 1 (wie gedruckt) und Variante 2 (Vorzeichen des dritten und vierten Summanden umgekehrt). Das ist Wilmots
  Φ^{C(1+2)}_{O+P} mit 84 Elementen.
- **Wilmots Basis B49:** die ersten 14 Elemente von Tabelle 12 in Variante 1 (= Tabelle 7, Namen A bis N) und Φ^W. Die Namen
  der Elemente stehen im Textauszug nicht bei den Tabellen. **Annahme N:** die Namen folgen der Reihenfolge in den Tabellen
  (Tabelle 12: A, B, …, U; Tabelle 13: a, b, …, u). Unter Annahme N ist Φ^W = {A, B, C, D, H, K, M}⁽²⁾ aus Tabelle 12,
  {a, b, c, d, e, f, g, j, m, o, p, q, r, s, t, u}⁽¹⁾ und {a, b, c, e, f, g, h, i, k, l, m, n}⁽²⁾ aus Tabelle 13. Die
  Kriterien c1 und c2 hängen nicht an Annahme N, nur c3.
- **ψ in Wilmots Darstellung:** f_i = e_i e₈ (Produkt in W, ein ±e_j); ψ_± ist die Drehung um ±120° in jeder der sieben
  Ebenen (e_i, f_i), i = 1…7, und die Identität auf e₈. Geprüft wird ψ_±·Θ = Θ exakt (Rechnung in ℚ(√3)).
- **Exaktheit:** Ränge über ℚ (sympy oder Bruchrechnung), ψ in ℚ(√3). Keine Gleitkomma-Schwellen in den Kriterien.

## Kriterien (vor der Rechnung festgelegt)

- **a (Wilmots Algebra ist unsere):** Es gibt eine vorzeichenbehaftete Permutation der 15 imaginären Einheiten, die W
  isomorph auf A₄ abbildet (explizit angegeben und auf allen 225 Produkten geprüft). Erwartung: ja.
- **b (Derivationen, nicht blind):** {X ∈ so(15) : X·Θ = 0} hat Dimension genau 14. Erwartung: 14.
- **c (Wilmots Erzeuger):**
  - c1: Von den 84 Elementen aus K84 erfüllen genau die X·Θ = 0, die in der diagonalen g₂ liegen. Angesagt: genau 21 der 84
    (die 21 aus Tabelle 12 in Variante 1, die zusammen g₂ mit Dimension 14 aufspannen); kein Element der Tabelle 13 und kein
    Element in Variante 2.
  - c2: dim(span(K84) ∩ Der(W)) = 14.
  - c3 (unter Annahme N): dim span(B49) = 49; kein Element von Φ^W erfüllt X·Θ = 0; dim(span(B49) ∩ Der(W)) = 14.
- **d (Browns ψ):** ψ₊ und ψ₋ lassen Θ exakt fest. Erwartung: ja.
- **e (was die übrigen Erzeuger tun):** Für jedes Element von K84 mit X·Θ ≠ 0 wird g·Θ für g = exp(±(π/2)X) bestimmt und
  eingeteilt: (e1) g·Θ = Θ (g ist ein Automorphismus, obwohl X keine Derivation ist), (e2) g·Θ ≠ Θ, aber mit denselben 35
  Tripeln und anderen Vorzeichen, (e3) andere Tripel. Erfüllt, wenn für jedes Element von Φ^W (Annahme N) mindestens eine
  der zwei Drehrichtungen in e2 oder e3 fällt und die Tafel von g·Θ wieder zu A₄ isomorph ist (das wäre genau „change of
  labels“) oder nicht (dann ist es nicht einmal ein Isomorphismus auf eine Kopie). Die Verteilung auf e1, e2, e3 ist nicht
  angesagt (blind). Fälle in e1 werden einzeln gegen die Liste der 2688 aus H642 gehalten.

## Urteilsregel

- **trägt:** a, b, c1, c2, c3 und d erfüllt, und e liefert für jedes Element von Φ^W die Einordnung (der Ort der Abweichung
  ist dann benannt: Bedingung (15) im Clifford-Produkt, „weak isomorphism“ als Automorphismus gezählt, β als Pseudoskalar
  gelesen).
- **trägt teilweise:** a, b, c1 und c2 erfüllt, aber c3 scheitert nur an Annahme N (Namen nicht zuordenbar) oder d oder e
  lässt sich nicht entscheiden.
- **widerlegt:** b gibt mehr als 14, oder ein Element außerhalb der diagonalen g₂ erfüllt X·Θ = 0, oder a scheitert (dann
  redet Wilmot über eine andere Algebra und die Hypothese „Unterschied der Definition“ ist falsch gestellt). Gibt b mehr als
  14 bei erfülltem a, ist der Satz v5-r159.3 falsch und H642 wird in einer neuen Runde berichtigt.
- Scheitert die Ansage „genau 21“ in c1, während c2 hält, heißt das Urteil „trägt“ mit vermerkter falscher Ansage.

## Werkzeuge und Frame

- Hauptrechnung Python (sympy bzw. exakte Brüche), `k918_wilmot_widerspruch.py`, Ausgabe `k918_out.txt`. Gegenprobe Wolfram
  Language (`k918b_gegenprobe.wl`, Ausgabe `k918b_out.txt`), unabhängig geschrieben: eigene Eingabe von Θ und der Tabellen,
  eigener Aufbau der Wirkung auf 3-Formen. Qiskit ist ungeeignet (keine Schaltung, kein Zustand).
- Frame-Werkzeug-Matrix: reine Algebra der Sedenionen, kein Frame (R, M, T, P) beteiligt, keine Abbildung zwischen Frames,
  nichts zu übersetzen.
- Seed-Liste: kein Eintrag kann sinken; erwartet „gleich geblieben“ (6 Zahlen, 1 Bit, 8 Setzungen).

## Grenzen (vorab)

- Gelesen ist ein Textauszug des PDF; Indizes und Vorzeichen der Tabellen können Lesefehler der Extraktion enthalten. Probe
  dagegen: Tabelle 12 muss in ihren ersten 14 Zeilen mit Tabelle 7 übereinstimmen, und jede Zeile muss vier disjunkte
  Indexpaare haben. Zeilen, die das nicht erfüllen, werden gemeldet und getrennt gezählt.
- Die Rechnung prüft Wilmots **Aussage** im üblichen Sinn des Wortes Automorphismus. Sie widerlegt nicht seine Sätze über
  Kalibrierungen in Cl(15) in seinem eigenen Sinn; diese werden nicht geprüft.
- Kein Mensch prüft. Wilmot ist nicht gefragt worden.
