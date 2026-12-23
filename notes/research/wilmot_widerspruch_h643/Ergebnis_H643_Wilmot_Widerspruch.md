---
test: H643
blind: partial
not_blind: [der Preprint war vor der Vorab-Notiz gelesen, Kriterium b (Dimension 14 steht seit H642 im Bestand), Kriterium d im Kern (ψ ist in H640 und H642 als Automorphismus bewiesen), der Nachtrag k918c (nach dem Lauf k918, ohne Vorab-Notiz)]
---
# Ergebnis H643 (k918): Wo Wilmots Ergebnis für die Sedenionen vom Satz aus H642 abweicht

**Stand:** 23.12.2026. Vorab-Notiz `Vorab_H643_Wilmot_Widerspruch.md` (Commit 9b6a7b5, vor jeder Rechnung). Wahl des Autors
vom 23.12.2026 auf der Karte nach H642: „Wilmots Widerspruch klären“. Gelesen: G. P. Wilmot, „Automorphisms of Sedenions“,
arXiv:2512.07210v4, als Textauszug des PDF (Abschnitte 1 bis 5 und Anhang).

## Urteil

**Trägt teilweise nach Wortlaut der Vorab-Regel** (a, b, c1, c2, d und e erfüllt; c3 nur zum Teil: zwei der drei Aussagen
halten, „dim span(B49) = 49“ nicht). In der Sache ist der Ort der Abweichung benannt, und der Satz v5-r159.3 aus H642 wird
von Wilmots Material nicht berührt. Keine Berichtigung zu H642.

- **a (dieselbe Algebra): erfüllt.** Wilmots 3-Form Θ (Gleichung (9), 35 Terme) definiert auf den Einheiten e₁ … e_F genau
  unsere Sedenionen A₄: Die Abbildung e_i ↦ e_i (ohne Umordnung, ohne Vorzeichen) erhält alle 256 Produkte der Basis. Blind
  war, dass es die Identität ist.
- **b (Derivationen, nicht blind): erfüllt.** {X ∈ so(15) : X·Θ = 0} hat Dimension 14 (exakt über ℚ, Rang 91 von 105).
- **c1: erfüllt, Ansage getroffen.** Von den 84 Elementen aus Tabelle 12 und 13 in den Varianten 1 und 2 erfüllen genau 21
  die Bedingung X·Θ = 0, und zwar die 21 der Tabelle 12 in Variante 1. Sie spannen einen Raum der Dimension 14 auf (g₂,
  diagonal auf den Indizes 1 bis 7 und 9 bis F).
- **c2: erfüllt.** span(K84) hat Dimension 42, sein Schnitt mit den Derivationen Dimension 14.
- **c3 (unter Annahme N): zum Teil.** Kein Element von Φ^W ist eine Derivation (0 von 35), und der Schnitt von span(B49) mit
  den Derivationen hat Dimension 14. Aber span(B49) hat Dimension **42, nicht 49**. Meine Lesung „Variante 2 = (+,+,−,−)“
  zusammen mit der Zuordnung der Namen nach Tabellenreihenfolge trifft Wilmots Basis also nicht: Aus den Varianten 1 und 2 in
  dieser Lesung lassen sich überhaupt nur 42 unabhängige Elemente bilden. Wilmot schreibt selbst, die Vorzeichenvarianten
  seien „juggled“; welche Variante bei ihm die Nummer 2 trägt, steht im Textauszug nicht.
- **d (Browns ψ): erfüllt.** Die Drehung um +120° und um −120° in den sieben Ebenen (e_i, e_i e₈), mit der reellen Zahl √3,
  lässt Θ exakt fest (Rechnung in ℚ(√3)). ψ ist also auch in Wilmots Darstellung ein Automorphismus der Sedenionen.
- **e (was die übrigen Erzeuger tun): erfüllt.** Für jedes der 35 Elemente von Φ^W (Annahme N) und für jedes der 63 Elemente
  von K84, die keine Derivation sind, führt die Vierfach-90°-Drehung in beiden Drehrichtungen Θ in eine **andere** 3-Form
  mit denselben 35 Tripeln und anderen Vorzeichen über (Fall e2; kein Fall e3, kein gemischter Fall). Die 21 Derivationen
  geben in beiden Richtungen Θ zurück (Fall e1) und haben die Gestalt h ⊕ h mit e₈ fest.

## Wo die zwei Ergebnisse auseinanderlaufen

1. **Bedingung (15) wird im falschen Produkt geprüft.** Wilmot verlangt φ(xy) = φ(x)φ(y) und stellt fest, dass jede
   Konjugation mit einem Element von Pin(n) das erfüllt. Das stimmt für das Clifford-Produkt von Cl(15) und gilt dort für
   jedes Element. Für das Produkt der Sedenionen sagt es nichts. Die Sedenionen-Bedingung ist g·Θ = Θ, infinitesimal X·Θ = 0.
2. **„Weak isomorphisms“ werden als Automorphismen gezählt.** Wilmot nennt eine Abbildung, die die Kalibrierung in eine
   andere Kalibrierung überführt, „weak isomorphism“ („just a change of labels“), und nimmt in Theorem 8 solche Stücke in
   Aut(S) auf. Die Rechnung zeigt, was das heißt: Diese Drehungen kehren bei 8 oder 16 der 35 Quaternionen-Tripel das
   Vorzeichen um. Das Ergebnis ist eine andere Multiplikationstafel auf denselben Tripeln. Sie ist zu den Sedenionen isomorph
   (jede Drehung von Θ gibt eine isomorphe Algebra, siehe „Mangel der Vorab-Notiz“), aber die Abbildung ist kein
   Automorphismus der festen Algebra.
3. **Browns β wird als Pseudoskalar gelesen.** Wilmot setzt β = √3 · e_{1…F} und verwirft ψ, weil der Pseudoskalar die
   Kalibrierung negiert. Für die reellen Sedenionen ist β bei Brown die reelle Zahl √3. Mit ihr ist ψ ein Automorphismus
   (Kriterium d).

## Nachtrag k918c (nachträglich, ohne Vorab-Notiz)

Anlass war das Scheitern von „dim span(B49) = 49“. Ohne Namen und ohne Wahl der Variante gerechnet, mit allen vier
Vorzeichenvarianten der Tabellen 12 und 13 (168 Elemente):

- Alle 168 Elemente liegen in so(7) ⊕ so(8) (Paare nur innerhalb der Indizes 1 bis 7 oder innerhalb 8 bis F). Sie spannen
  genau diesen Raum auf: Dimension **49 = 21 + 28**. Varianten 1 und 2: 42; 1 und 3: 42; 1 und 4: 48; 1, 2 und 3: 49.
- Jede Wahl von 49 unabhängigen Elementen aus diesen Tabellen spannt deshalb so(7) ⊕ so(8) auf. Wilmots „rank 49 algebra“
  ist, soweit sie aus diesen Tabellen gebildet ist, die Lie-Algebra der Drehungen, die die Zerlegung
  Im 𝕆 ⊕ 𝕆·e₈ erhalten. Das ist meine Deutung, Wilmot schreibt das nicht.
- Darin liegen die Derivationen der Sedenionen mit Dimension 14. Unter den 168 Elementen sind genau 21 Derivationen
  (dieselben wie in c1). 35 der 49 Dimensionen ändern die Multiplikation.
- Vierfach-90°-Drehungen: 21 Elemente lassen Θ fest, 42 kehren 8 Tripel um, 105 kehren 16 Tripel um. Kein Element ändert die
  Menge der Tripel.

Diese Fassung hängt nicht an Annahme N und nicht an der Lesung der Varianten. Sie ersetzt c3 nicht (c3 bleibt „zum Teil“),
sie beantwortet aber die Frage des Tests ohne die Zuordnung der Namen.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet (exakt gerechnet, zwei Werkzeuge):** a, b, c1, c2, die zwei haltenden Teile von c3, d, e und alle Zahlen des
  Nachtrags.
- **Gesetzt (Lesung):** dass „Automorphismus der Sedenionen“ die übliche Bedeutung hat; die Wirkung von ½ e_ij als Drehung
  in der Ebene (i, j); Annahme N; „Variante 2 = (+,+,−,−)“ (trifft Wilmots Basis nicht, siehe c3).
- **Nachträglich:** Nachtrag k918c, die Deutung von 49 als dim(so(7) ⊕ so(8)), die Zahlen 8 und 16.
- **Nur umbenannt:** nichts.
- **Mangel der Vorab-Notiz:** Kriterium e fragt, ob die Tafel von g·Θ „wieder zu A₄ isomorph ist oder nicht“. Das ist für
  jede orthogonale Abbildung g von selbst wahr (g ist der Isomorphismus) und unterscheidet nichts. Die Einteilung e1, e2, e3
  bleibt aussagekräftig. Außerdem hätte die Probe „K84 spannt höchstens 42 Dimensionen auf“ vor der Vorab-Notiz von Hand
  auffallen können (Tabelle 12 nutzt nur 42 Paare, Tabelle 13 in Variante 1 und 2 zusammen 21 Dimensionen).

## Rechnung

- Python, exakt (ganze Zahlen, Brüche, ℚ(√3) über sympy): `k918_wilmot_widerspruch.py`, Ausgabe `k918_out.txt`, 17 PASS,
  1 FAIL (der FAIL ist „c3: dim span(B49) = 49“, ein echtes Scheitern der Lesung, keine Rundungsschwelle), Laufzeit 2 s.
  Nachtrag `k918c_alle_varianten.py`, Ausgabe `k918c_out.txt`. Zusatz im Hauptlauf (nicht in der Vorab-Notiz): der
  Lie-Abschluss von Φ^{U(1)} hat Dimension 14, der von B49 (in meiner Lesung) 42.
- Wolfram Language, unabhängig geschrieben (eigene Eingabe von Θ und der Tabellen, Wirkung auf 3-Formen über
  Tensor-Kontraktion): `k918b_gegenprobe.wl`, Ausgabe `k918b_out.txt`. **31 von 31 Wertepaaren gleich** (`vergleich.json`).
- Proben gegen Lesefehler des Textauszugs: Θ hat 35 Terme und jedes Indexpaar liegt in genau einem Tripel; jede Tabellenzeile
  hat vier disjunkte Indexpaare; Tabelle 12, Zeilen 1 bis 14, stimmt mit Tabelle 7 überein. Dass Θ ohne Umordnung unsere
  Sedenionen gibt und Tabelle 12 genau g₂ aufspannt, spricht gegen Lesefehler in diesen Teilen.
- Qiskit nicht eingesetzt (keine Schaltung, kein Zustand). Frame: reine Algebra, kein Frame beteiligt.

## Seed-Liste

Gleich geblieben (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag betroffen. Register v5.16.0 unverändert, OP1 bis OP5 offen.

## Grenzen

- Gelesen ist ein Textauszug des PDF, nicht das gesetzte PDF. Die Namen der Tabellenelemente und die Nummern der
  Vorzeichenvarianten fehlen im Auszug; Wilmots genaue Basis Φ^W ist deshalb nicht rekonstruiert (c3).
- Geprüft ist Wilmots **Aussage über Automorphismen** im üblichen Sinn. Seine Sätze über Kalibrierungen, Ideale und die 92
  Darstellungen in Cl(15) sind nicht geprüft und werden hier nicht bestritten. In seinem eigenen Sinn („Abbildungen, die
  Kalibrierungen in Kalibrierungen überführen“) kann seine Zählung richtig sein.
- Die Deutung „49 = so(7) ⊕ so(8)“ gilt für die Elemente der Tabellen 12 und 13. Ob Wilmot die 49 so meint, ist nicht
  gesichert.
- Ob das gesetzte PDF bei den Relationen von ε und ψ etwas anderes schreibt als der Auszug, ist nicht geprüft.
- Kein Mensch hat geprüft. Wilmot ist nicht gefragt worden. Die Beweise von Brown und von Eakin und Sathaye sind weiterhin
  nicht gelesen.

## Folgetests (nur genannt)

- Die drei Sätze (Sorten, Moreno, Automorphismen) in Lean.
- Die Schranken von ρ je Stufe als Satz.
