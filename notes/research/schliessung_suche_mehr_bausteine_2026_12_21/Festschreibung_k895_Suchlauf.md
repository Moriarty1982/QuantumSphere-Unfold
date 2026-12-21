# Festschreibung k895: Suchlauf mit mehr Bausteinen (Erkundung, vor dem Lauf)

Stand 21.12.2026, vor jeder Rechnung dieser Erkundung. Anschluss an k894 (keine Schließung; Grund: alle 16 Bausteine
rational bis auf einen Faktor, tan 60° = √3). Auftrag des Autors (Karte vom 21.12.2026, „Suche mit mehr Bausteinen“).
Erkundung ohne Urteil, keine H-Nummer. Frame: reeller 16-dimensionaler Modenraum der I9-Sonden (H512-Basis), keine
Übertragung. Seed-Liste: kein Eintrag kann durch eine Erkundung fallen; ein Treffer wäre nur eine Vermutung für H621.

## Frage

Gibt es im Bestand einen Baustein ohne den Kopienschritt U, der die Zahl √3 selbst mitbringt, sodass zwei Alternativen
sich auf dem Paar (f, l) um 60° oder 120° unterscheiden?

## Vorab analytisch (nicht blind, wird nicht gesucht)

- Schub um die Wandtiefe d = ½ ln 3 längs einer rationalen Involution S: exp(dS) = cosh d + sinh d·S = (2 + S)/√3,
  rational bis auf einen Faktor. Nach dem Grund aus k894 kann das nie 60° geben. Vermutung V1 schließt als Schub nicht.
- Tiefe als Winkel gelesen (Gudermann: sin θ = tanh d = ½, θ = 30°), Drehung mit sin θ = Casimir-Fläche √3/2 und
  Flussabschnitte exp(tG) mit t ∈ (π/3)ℤ schließen nach Definition (sie sind U oder eine Wurzel von U). Das wäre keine
  Suche, sondern eine Setzung. Diese Buchstaben kommen nicht in die Suche.

## Stufe A: Zahlkörper-Sieb

Lehre aus k894: zuerst prüfen, welche Zahlkörper die Bausteine überhaupt erreichen.

- Grundmenge: die 16 Buchstaben aus k894 (mit T statt T̂, also rational bis auf feste Faktoren), dazu G und L.
- Kandidaten-Operatoren: alle Wörter X der Länge 1 und 2 über diesen 18 Matrizen; je X der symmetrische Teil X + Xᵀ und
  der antisymmetrische Teil X − Xᵀ (Nullmatrizen und Dubletten bis auf Faktor entfallen).
- Für jeden Kandidaten: charakteristisches Polynom über ℚ faktorisieren. Für jeden quadratischen Faktor den
  quadratfreien Kern m der Diskriminante notieren (Körper ℚ(√m)); Faktoren höheren Grads zusätzlich über ℚ(√3)
  faktorisieren. Beim antisymmetrischen Teil zählen die Eigenwerte iμ, notiert wird der Körper von μ.
- „Trägt √3“ heißt: ein Faktor zerfällt über ℚ(√3), aber nicht über ℚ. Die Spektralprojektoren hängen nicht von den
  Vorfaktoren (½, ⅛, 1/√15) ab.
- Kontrolle: dieselbe Zählung für m = 2, 5, 6, 7, 15, 105 und mit einer ganzzahligen Zufallsmatrix (Einträge −2…2,
  Saaten 895–899) anstelle von T. Ist √3 nicht häufiger als die falschen m oder kommt es auch mit Zufallsmatrix, ist
  das Vorkommen kein Hinweis.

## Stufe B: Suche mit den neuen Bausteinen

- Neue Buchstaben: zu jedem Kandidaten, der √3 trägt, die Spektralprojektoren Π auf die Eigenräume mit Eigenwert in
  ℚ(√3) \ ℚ (bei antisymmetrischen Kandidaten auf die reellen Ebenen-Eigenräume) und die Spiegelung 2Π − 1.
  Höchstens 24 verschiedene neue Buchstaben, kürzeste Herkunftswörter zuerst; mehr werden gezählt, aber nicht gesucht.
- Suche wie k894: Alternativen = Wörter bis Länge 3 über 16 alten und den neuen Buchstaben, nach Bild auf (f, l)
  entdoppelt; Ziel S: W₂(f, l) = c·W₁(f, l)·R(θ) mit θ = 60° oder 120°. Ziel W (|r₁₂| = ½) wird nicht mehr gewertet
  (trennt nicht, k894).
- Jeder neue Buchstabe wird vorab daraufhin geprüft, ob er mit G vertauscht und ob er auf der Ebene (f, l) selbst
  schon eine Drehung um ein Vielfaches von 30° ist („U in Verkleidung“); solche Treffer werden getrennt gezählt.
- Kontrollen: (1) dieselben falschen Winkel wie in k894; (2) Buchstaben aus den Kandidaten zu den falschen m
  (höchstens 24 je m) anstelle der √3-Buchstaben: geben sie ebenso oft 60°, ist √3 nicht die Ursache; (3) die 49
  anderen Paare; (4) Abbau: ohne Wand-Buchstaben, ohne T.

## Was als auffällig gilt

Ein Kandidat für H621 ist ein Treffer in Ziel S, dessen neuer Buchstabe (a) kein U in Verkleidung ist, (b) aus einem
Wort mit Wand-Buchstaben stammt oder nur zusammen mit ihnen trifft und (c) in den Kontrollen 2 und 3 nicht ebenso
auftritt. Alles andere wird berichtet, aber nicht als Kandidat. Treffer sind Vermutungen, kein Befund.

## Vorwissen geprüft

k894 (dieser Strang), H620 (Kopienschritt, U-freie Wörter geben nie ½), H571/k842 (Kopienschritt mit Kernladung),
H589 (½ ln 3 = artanh ½), H582 (cos 2α = sech 2ε), H598/H609 (Eigenwerte ½ und 3/2 von H_S), Punkt 49 der
Frame-Erkundung (Spektrum der Zeitmatrix exakt, √105). Kein Vorbefund zu Zahlkörpern der Spektralprojektoren.

## Werkzeuge

Python/sympy exakt für Stufe A, numpy für Stufe B; Wolfram-Gegenprobe nur, wenn es einen Kandidaten gibt.
Qiskit nicht geeignet (keine Schaltung).
