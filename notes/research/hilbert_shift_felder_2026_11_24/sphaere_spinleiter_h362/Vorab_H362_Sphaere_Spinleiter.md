# Vorab-Notiz H362: Trägt die Sphäre des Modells die Spin-Leiter der Zählregel, und zählt sie Betrag oder Komponente?

Datum: 2026-12-02. Nummern: H362, k590 (gegen `main`, offene PRs und Zweige geprüft; mit dem Thread zu δ_CP abgestimmt).
Auftrag des Autors nach H361: „was müsste das modell denn haben um höhere spinstufen zu ermöglichen und brauchen wir die
überhaupt?“, dann „dann mach das“. Hinweis der Koordination (Lesart, keine Vorgabe): Felder als Funktionen auf der Sphäre
tragen alle Spins, auf S² die ganzen, auf S³ (Hopf) auch die halbzahligen; Vergleich mit „viele Quanten“ (symmetrische
Produkte von Spin ½).

## Frage

H361: Die Algebra des Turms trägt Spins nur bis 3. H47: Die Zählregel stammt aus der Zählung von Durchstoßpunkten einer
Horizontfläche (ABCK nur j = ½; Domagala–Lewandowski/Meissner Gewicht 2 je Spin; Ghosh–Mitra 2j + 1), nicht aus dem
Bestand. Liefert die Sphäre des Modells (HS(2): Hopf-Sphäre S³ = SU(2) mit Basis S²) als Raum von Feldmoden die Leiter
aller Spins mit der Casimir-Fläche und dem Gewicht 2?

## Seed-Liste

Betroffen: **S2** (Zählregel: Gewicht 2 je Spin, Casimir-Fläche, alle Spins) und über sie Z1. Der Test könnte S2 nur
senken, wenn die Sphäre Leiter, Fläche **und** Gewicht ohne neue Wahl liefert und die Kontrolle getroffen wird (Urteil
„trägt“). Wird nur ein Teil hergeleitet, bleibt die Zahl gleich (S2 wird enger gefasst).

## Vorwissen geprüft

- H47 (`notes/research/v4_10_0_r63_r64/llm/Ergebnis_H47_Zaehlregel_beta_sym.md`): Herkunft der drei Zählungen; OP1 dort
  umformuliert zu „warum zählt T nur j = ½ und M alle Spins mit Gewicht 2 (m = ±j)“.
- r67 (`notes/research/v4_10_0_r67_zaehlpostulat/`): C1–C3; r67.3 Spin j als 2j symmetrisierte Qubits (Überlapp-Schluss
  gibt den Hopf-Wert); r67.4b: 1/√3 als Kegelwinkel des Spins ½.
- k253 (Wiki Forschungsstand): HS(2) = ℍ, Zustände auf der Hopf-Sphäre, SU(2).
- H355 (Gewicht 2), H356 (glatte Regel = faire HC-Kette), H358, H360 (Casimir = Betrag von ½ + (j+½)J), H361 (Turm nur bis
  Spin 3; Bit-Spin ohne Träger).
- Lehrbuchwissen (nicht blind): Laplace-Operator auf S³ hat Eigenwerte k(k+2) mit Vielfachheit (k+1)², auf S² l(l+1) mit
  2l+1; −Δ + 1 auf S³ hat (k+1)².
- Kein früherer Test liest die Zählregel als Modenzählung auf der Sphäre des Modells.

## Teile und Kriterien (vor der Rechnung festgelegt)

**Teil A (nicht blind, exakt).** Mit harmonischen Polynomen nachrechnen: auf S³ −Δ = k(k+2), Vielfachheit (k+1)²,
k = 2j = 1, 2, 3, …; also √(λ_k/λ_1) = √(k(k+2)/3) = c_k, die Casimir-Fläche des Registers. −Δ + 1 = (k+1)²: die glatte
Fläche. Auf S² −Δ = l(l+1), −Δ + ¼ = (l+½)². Kriterium A: Reste 0, Dimensionen stimmen. Folge: Auf S³ ist „Casimir oder
glatt“ die Wahl „Laplace-Operator ohne oder mit Krümmungsterm +1“.

**Teil B (blind außer B1): Welche Modenzählung trifft das Fenster [0,549074; 0,549784]?** Zählregel Σ w_k·2^(−γ c_k) = 1,
Fläche auf die tiefste Mode normiert, T zählt nur die tiefste Mode mit demselben Gewichtstyp (ein Bit je Zustand):

- B1 S³, Laplace, Gewicht 2 (= Register, nicht blind).
- B2 S³, Laplace, Gewicht (k+1)² (alle Moden); B3 Gewicht k+1; B4 Gewicht 2(k+1) (beide Faser-Extremalräume); B5 Gewicht 4.
- B6 S³, −Δ + 1, Gewicht 2 (= glatt, Hopf-Wert; nicht blind); B7 Gewicht (k+1)²; B8 Gewicht k+1.
- B9 S², Laplace, l ≥ 1, Gewicht 2; B10 Gewicht 2l+1.
- B11 S² mit Monopol q = ½ (Schnitte des Hopf-Bündels, j = ½, 3/2, …; Eigenwert j(j+1) − ¼), Gewicht 2; B12 Gewicht 2j+1.
- B13 „viele Quanten“: Summe der Einzelflächen, c_k = k, Gewicht 2; B14 c_k = k, Gewicht k+1.

Für Gewichte w_k, die bei der tiefsten Mode nicht 2 sind, wird die Regel als Σ w_k·w₁^(−γ c_k) = 1 gelesen (T: w₁ Zustände
= log₂ w₁ Bit; Verallgemeinerung wie in H355). Kriterium B: im Fenster oder nicht.

**Teil C (Kontrolle, blind): das Gewicht 2 auf S³.** Auf Stufe k die Zahl der Moden, die (i) unter der Faser-U(1) extremal
sind (Ladung ±k) und (ii) zusätzlich unter der zweiten SU(2) extremal (Gewicht ±j): explizit auszählen (harmonische
Polynome in z₁, z₂, z̄₁, z̄₂). Kriterium C: Eine der zwei natürlichen Auswahlen „Faser-extremal“ oder „Faser- und
Lage-extremal, als komplex konjugierte Paare“ gibt für jedes k genau 2 ⇒ Gewicht 2 hat einen Träger auf S³. Zusätzlich
(eine Zahl, blind): der Überlapp zweier Moden z₁^k an Punkten im Winkel θ ist cos^k(θ/2)-artig; geprüft wird, ob der
Überlapp-Schluss aus r67.3 (Σ 2β^(2k)) mit dem Modenbild verträglich ist, also bei welchem γ er schließt (erwartet: Hopf).

**Teil D (Einordnung): Vergleich der zwei Wege.** S³-Moden gegen symmetrische Produkte von k Spin ½: gleiche Darstellung
(Spin k/2), gleiche Casimir-Fläche; Unterschied nur in der Vielfachheit ((k+1)² gegen k+1). Auszählen und benennen.

## Urteil nach Regel

- trägt: A erfüllt, C liefert das Gewicht 2 ohne Wahl, und in B liegt genau die so bestimmte Zählung im Fenster.
- trägt teilweise: A erfüllt (Leiter und Casimir-Fläche aus S³), Gewicht oder Operatorwahl bleiben gesetzt.
- widerlegt: A fällt oder eine andere natürliche Zählung als B1 liegt ebenfalls im Fenster (dann wählt das Fenster nicht).

Erwartung: trägt teilweise. Register bleibt Zählpostulat, OP1 offen, unabhängig vom Ausgang.

## Werkzeugwahl

sympy (harmonische Polynome, Laplace-Operator), mpmath (Zählungen); Wolfram Language als Gegenprobe (Eigenwerte,
Dimensionen, Zählungen). Qiskit nicht einschlägig.
