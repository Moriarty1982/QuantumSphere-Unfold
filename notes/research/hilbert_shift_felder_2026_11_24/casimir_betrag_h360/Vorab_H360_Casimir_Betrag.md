# Vorab-Notiz H360: Warum zählt M mit der Casimir-Fläche statt mit der glatten?

Datum: 2026-12-02. Nummern: H360, k588 (H357/k585 und H359 gehören dem Thread zu δ_CP; gegen `main`, offene PRs und Zweige
geprüft, mit dem Thread abgestimmt). Auftrag des Autors: „dann kläre die nächste frage, wenn es geht“. Der Strang
„Grund für K = 2“ ist damit abgeschlossen (H284 bis H358); offen blieb allein diese Frage (Bilanz in H356, H358).

## Frage und Hypothese

Zählpostulat r67.P (C2): Fläche ∝ √(j(j+1)) (Casimir). Mit der glatten Fläche j + ½ käme der Hopf-Wert (β = 1/√3, außerhalb
des Fensters). H288: G = −L(e₈)·g mit g = ½ + J, J² = 1, in der Ebene (1, J) g = (√3/2)·J·exp(p₀J), p₀ = ½ ln 3;
nachträglich −G² = 2C + ¼.

**Hypothese H360:** Die Casimir-Fläche ist der invariante Betrag (Minkowski-Betrag in der Ebene (1, J)) von
g_j = ½ + (j + ½)·J; die glatte Fläche ist dessen J-Komponente in dem Rahmen, in dem der 1-Anteil die Spinor-Hälfte ½ ist.
M zählt den Betrag, weil er vom Rahmen nicht abhängt.

## Vorwissen geprüft

- r67 (`notes/research/v4_10_0_r67_zaehlpostulat/`): C2 „postulated; j + ½ would give 1/√3“; kein Grund angegeben.
- H47 (`v4_10_0_r63_r64/llm/Ergebnis_H47_Zaehlregel_beta_sym.md`): Herkunft der Zählregel aus der U(1)-Zählung; Fläche übernommen.
- H288 (`eingabe_halb_h288/`): g = ½ + J, Betrag √3/2, Rapidität ½ ln 3; −G² = 2C + ¼ mit C = (1 + J)/2 (Projektor, kein
  so(3)-Casimir; „j = 1 auf dem Kern, j = 0 auf den Richtungen“ ist ein Etikett); „glatt oder Casimir = Dirac- oder
  Laplace-artig“ als Lesart, keine Herleitung. Paarbindung: nur „Casimir + Regel des Bestands“ und „glatt + Null-Fluss“ im Fenster.
- H316 (`naehe_casimir_h316/`): Nähe der zwei Fassungen hängt am Gewicht 2.
- H355, H356, H358: Gewicht 2; glatte Regel = faire HC-Kette; erster Term = Rückwirkung der höheren Spins über
  c_k² − a_k² = (k − 1)(k + 3)/12.
- Kein früherer Test liest die Casimir-Fläche als Betrag von g_j für alle Spins oder prüft „eine Wand fester Tiefe für alle Spins“.

## Teile und Kriterien (vor der Rechnung festgelegt)

**Teil A (nicht blind, exakt; auf Papier gesehen).** j(j+1) = (j+½)² − (½)². Also g_j = √(j(j+1))·J·exp(η_j J) mit
tanh η_j = ½/(j+½) = 1/(2j+1) = 1/(k+1), η_j = ½ ln((k+2)/k). Bei j = ½ ist g_j das g aus H288, Betrag √3/2 (die
Casimir-Fläche des Spins ½), η = ½ ln 3 (die Wandtiefe). Kriterium A: Reste symbolisch 0 (sympy, Wolfram); zusätzlich
Matrixprobe mit J = diag(1, −1) und Invarianz des Betrags unter exp(pJ).

**Teil B (blind): Wie kommt man im Bestand von der glatten zur M-Fläche bei höheren Spins?** Feste Liste; je Kandidat Fläche
auf c₁ = 1 normiert, Zählregel mit Gewicht 2, β gegen das Fenster [0,549074; 0,549784]:

- B1 eine Wand fester Tiefe p₀ = ½ ln 3 für alle Spins: J-Anteil von exp(−p₀J)·g_j, also c′_k = (2k + 1)/3.
  (Überschlag vor der Rechnung: β ≈ 0,539, außerhalb erwartet.)
- B2 Summe über k Qubits (Lie-Wirkung, g = ½ + J je Qubit, Extremalzustand): g = (k/2)(1 + 2J), Betrag ∝ k, c_k = k.
- B3 invarianter Betrag von g_j (eine Spinor-Hälfte je Durchstoßpunkt): Casimir. Nicht blind (das Register).
- B4 Spinor-Hälfte je Qubit, J-Anteil j + ½: Betrag² = (2k + 1)/4, c_k = √((2k + 1)/3).
- B5 Rapidität additiv je Qubit: Fläche a_k/cosh(k·p₀), normiert.

Kriterium B: Kandidat liegt im Fenster ⇒ „trägt als Weg“. Erwartet: nur B3.

**Teil C (blind, Kontrollgröße, bisher unbenutzt).** Wenn die Lesart mehr ist als eine Schreibweise, muss die Rapidität von M,
ε = artanh β_sym = 0,6175296, aus den η_k folgen. Feste Liste von Aggregaten mit der Zählverteilung p_k = 2^(1 − γ_L c_k):
(i) ⟨η⟩ = Σ p_k η_k; (ii) artanh⟨tanh η⟩; (iii) arcosh(⟨A⟩/⟨F⟩) mit den echten Flächen A_k = (k+1)/2 (glatt)
und F_k = √(k(k+2))/2 (Casimir), also A_k/F_k = cosh η_k; (iv) arcosh(⟨A/F⟩); (v) Σ_k p_k·k·η_k; (vi) η₁ + ⟨η⟩. Vergleich mit ε, zusätzlich mit p₀ und mit artanh(1/γ_L).
Kriterium C: relativer Abstand ≤ 10⁻³ zu ε ⇒ Kontrolle getroffen. Offenlegung: (i) und (ii) wurden beim Entwurf grob
überschlagen (etwa 0,43 und artanh 0,40); sie zählen deshalb nicht als blind. Blind sind (iii) bis (vi).

**Teil D (Einordnung, exakt).** Dimensionsargument: Trägt der Kern (zwei reelle Dimensionen) einen so(3)-Spin 1? Wenn nein,
ist das „j“ aus H288 ein Etikett, und die höheren Spins der Zählregel kommen nicht aus dem Spektrum von G.

## Urteil nach Regel

- trägt: A erfüllt und C getroffen (durch einen blinden Eintrag).
- trägt teilweise: A erfüllt, C nicht getroffen (Lesart exakt, aber Wahl „Betrag“ bleibt gesetzt).
- widerlegt: A fällt.

Erwartung: trägt teilweise. Kein Vergleich mit Messwerten außer dem festen Fenster; kein φ. Register bleibt Zählpostulat, OP1 offen.

## Werkzeugwahl

sympy/mpmath/numpy; Wolfram Language als Gegenprobe (symbolische Reste, Zahlen). Qiskit nicht einschlägig (keine Schaltung).
