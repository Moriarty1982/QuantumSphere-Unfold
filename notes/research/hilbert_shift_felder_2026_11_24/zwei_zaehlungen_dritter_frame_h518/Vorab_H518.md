# Vorab-Notiz H518: Zwei zulässige Zählungen über einen dritten Frame verbinden

**07.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, „was ist, wenn man zwei Frames baut, in denen man jeweils so zählt, wie es
zugelassen ist, und das über den dritten Frame versucht zu verbinden?“ (07.12.2026, 00:55 UTC), im Anschluss an die Literatur-Notiz
`notes/research/literatur_casimir_gewicht_2026_12_07/` (PR #831). Nummern gegen `origin/main` und offene PRs geprüft: H518 und k749 frei, keine offenen PRs.
Hauptrechnung `k749_zaehlungen_dritter_frame.py` (Python, Ausgabe `k749_out.txt`), Gegenprobe `k749b_gegenprobe.wl` (Wolfram, Ausgabe `k749b_out.txt`).
Werkzeugwahl: Die Zählgleichungen sind transzendente Summen mit einer Unbekannten; Python für den Katalog, Wolfram (FindRoot mit hoher Genauigkeit,
NSum) als unabhängige Kontrolle. Qiskit ist nicht geeignet (keine Schaltung, keine Messsimulation).

## Hintergrund
Im Modell ist γ_L = γ_M/γ_T = 1,8646998 das Verhältnis der Zählung von Domagala–Lewandowski/Meissner (Gewicht 2, γ = 0,237533) zur ABCK-Zählung
(nur j = ½, γ = ln 2/(π√3) = 0,127384), und β_sym = tanh η mit γ_L = cosh 2η. Die Literatur lässt die ABCK-Zählung nicht mehr zu (Meissner 2004:
Unterzählung) und kennt nur ein γ für alle Beobachter. Marcs Idee: Nur zulässige Zählungen verwenden, je Frame eine, und das Verhältnis als
Transformation über einen dritten Frame lesen statt als Verhältnis zweier konkurrierender Zählungen.

## Vorwissen geprüft
- `notes/research/op1_area_quantum_boost_2026_11_18/`: Ein unitärer Boost ändert das Flächenspektrum nicht (Rovelli–Speziale, gr-qc/0205108).
  Ein frame-abhängiges γ aus dem Spektrum ist damit ausgeschlossen. **H518 setzt deshalb nicht am Spektrum an, sondern an der Menge der gezählten
  Zustände je Frame** (Registerzustand).
- `notes/research/op1_entropy_count_2026_11_17/`: Aus dem Registerzustand folgt für R (rein) eine Zählung von 1 je Spin, für P (maximal gemischt)
  alle 2j + 1 Zustände, γ_P = 0,274067 (= Ghosh–Mitra bzw. SU(2)-Wert der Literatur). Für M folgt die Regel „2 je Spin“ nicht.
- `notes/research/op1_two_readings_2026_11_17/`: Lesart (B), Register φ = sech 2η, R bei η = 0, M bei tanh η = β_sym, P bei η → ∞.
- `notes/research/op1_one_number_2026_11_17/`: γ_L ist Lorentz-Faktor des Paars (M, M̄), nicht (M, T); T ist das J_B-Bild (Rapidität + iπ/2).
- `notes/research/op1_t_rule_2026_11_18/`: Die T-Regel (nur j = ½) hat keinen datenfreien Grund; ABCK ist die frühere Näherung der Literatur.
- r70 und H486: Auf der Höhenlinie t (R 0, M β, P 1, T 1/β) wirkt der Schub e^{sJ_B} als Einstein-Addition t ↦ (t + tanh s)/(1 + t tanh s);
  P (t = ±1) ist Fixpunkt jedes Schubs, J_B selbst ist t ↦ 1/t.
- H121 (r52): J_B lässt jedes Spektrum fest.
- H316: Nähe zu ½ ln 3 folgt nicht aus der Zählregel; Fensterbreite der W-Masse |Δβ| ≤ 3,5·10⁻⁴ (halbe Breite).
- Literatur-Notiz PR #831: zulässige Zählungen sind DL/Meissner (U(1), Gewicht 2), Ghosh–Mitra (2j + 1) und die SU(2)-Zählung von
  Engle–Noui–Perez bzw. Agulló u. a. (führend wie 2j + 1), Spektrum √(j(j+1)); j + ½ (Alekseev–Polychronakos–Smedbäck) ist umstritten (Corichi).
- Zurückgestellte Ideen (`v4_10_0_w1/Zurueckgestellte_Ideen.md`): I1 (mehrere LQG-Systeme mit String als Brücke) berührt die Frage, gibt aber keine Zählung vor.

## Hypothese H518
Es gibt zwei **zulässige** Zählungen A ≠ B (Katalog unten, ohne ABCK), die zwei Frames der Höhenlinie zugeordnet werden, so dass ihr Verhältnis
r = γ_A/γ_B ≥ 1 gleich dem Lorentz-Faktor einer Verbindung über einen dritten Frame ist und daraus β_sym im Fenster der W-Masse folgt.

### Katalog der zulässigen Zählungen (fest)
Unterscheidbare Durchstoßpunkte, alle Spins j = ½, 1, 3/2, …, Zählgleichung 1 = Σ_j g(j) exp(−2πγ a(j)).
- Spektrum a: (S) √(j(j+1)); (E) j + ½.
- Gewicht g: (1) eins je Spin (Register von R, m = +j); (2) zwei je Spin (DL/Meissner, m = ±j); (3) 2j + 1 (Ghosh–Mitra, Register von P).
Das sind 6 Regeln, 15 ungeordnete Paare. Kontrolle, nicht zulässig: ABCK (nur j = ½, g = 2, (S)).

### Verbindungen über einen dritten Frame (fest)
- **V1 (Spiegel über R):** A und B liegen bei Rapidität +η und −η, R in der Mitte; r = cosh 2η, β = tanh η. So ist γ_L im Bestand definiert.
- **V2 (Schub ab R):** Ein Frame ist R selbst (Rapidität 0), der andere liegt bei η; r = cosh η, β = tanh η.
- **V3 (über P):** P ist Fixpunkt aller Schübe; die einzige Bestandsabbildung durch P ist J_B (t ↦ 1/t, Rapidität + iπ/2). Analytisch: cosh(iπ/2) = 0
  und das Doppelverhältnis (A, J_B A; P, P̄) ist für jedes A gleich −1. V3 liefert also kein reelles Verhältnis > 0; wird nur als Satz festgehalten.

## Kriterien
- **K1 (Zahl):** Für mindestens ein zulässiges Paar und V1 oder V2 gilt |β_r − 0,5494056| ≤ 3,5·10⁻⁴.
- **K2 (Zuordnung):** Für ein Paar aus K1 ist die Zuordnung der beiden Regeln zu den Frames mit dem Bestand verträglich: R zählt (1), P zählt (3)
  (op1_entropy_count); durch eine Bestandssymmetrie verbundene Frames (Spiegel an R: M ↔ M̄; J_B: M ↔ T) zählen gleich (S1).
- **Urteil:** trägt, wenn K1 und K2 erfüllt sind; trägt teilweise, wenn K1 nur mit einer Zuordnung gegen K2 oder nur mit (E) erfüllt ist; widerlegt sonst.

## Was vorab feststeht (nicht blind)
- Bekannt sind γ für (S2) = 0,237533 und (S3) = 0,274067; ihr Verhältnis 1,1538 ist bekannt. Unter V2 gäbe es β = 0,4955, unter V1 β = 0,3802,
  beide außerhalb. Blind sind alle Paare mit (S1) und mit Spektrum (E).
- Unter V1 verlangt K2 (S1, Spiegel an R) gleiche Zählung für M und M̄, also r = 1. V1 kann K2 nur erfüllen, wenn die beiden gespiegelten Frames
  verschieden zählen; das widerspricht S1 für jede Zuordnung. Dass V1 an K2 scheitert, steht damit analytisch fest; V1 zählt nur für K1.
- Unter V2 ist ein Frame R; nach dem Register zählt R mit (1). Das blinde Paar ist damit vor allem (S2)/(S1) und (S3)/(S1): Gilt γ_(S2)/γ_(S1) = 1/√(1 − β_sym²)
  = 1,19654? Das wäre die Aussage „M zählt doppelt so viele Zustände wie R, und das Verhältnis ist der Lorentz-Faktor von M gegen R“.
- Look-elsewhere: 15 Paare × 2 Lesarten = 30 Versuche, Fenster 7·10⁻⁴ auf einem Bereich der Breite rund 0,9; Zufallserwartung rund 0,02 Treffer.
  Ein Einzeltreffer hätte etwa 2 % Zufallswahrscheinlichkeit.

## Seed-Liste
Senken könnte der Test Z1 (β_sym): Bei „trägt“ folgte β_sym aus S2 zusammen mit einer zulässigen zweiten Zählung und einer Bestandsabbildung, statt
aus der gesetzten T-Regel (ABCK). S2 selbst bleibt gesetzt. Stand vorher: 6 Zahlen, 1 Bit, 8 Setzungen.

## Ergänzung vor der Rechnung (07.12.2026, 00:57 UTC): Zählweise als Messbasis
Marc: „Wenn die Forscher anfangen, jeweils aktiv zu zählen, zwingen die dann die Quantensysteme nicht genau in den Zustand, der dann deren Ergebnis
gibt?“ Die Zählweise wirkt wie eine Messbasis: U(1) mit Gewicht 2 braucht eine Achse (Horizont-Normale), SU(2) mit 2j + 1 keine.

- **K3 (Erkundung, analytisch, kein Teil des Urteils):** Hat im Bestand jeder Frame „seine“ Zählbasis, also eine eigene Achse? Prüfung an H297
  (Konvention „Frames elektrisch bzw. magnetisch dominant“, Achse b_S): Liegen die Registerzustände der vier Frames auf verschiedenen Achsen oder
  auf derselben? Und welche der Katalog-Regeln (1), (2), (3) ist dann die Zählung „in der Basis des Frames“ (Messung im Eigenbasis-Sinn: gezählt
  wird, was der Frame mit Wahrscheinlichkeit > 0 findet; bzw. eine Achse festlegen = U(1)-Reduktion)?
- Erwartung (nicht blind, aus H297 Teil A): Alle vier Frames sind in **derselben** Achse b_S diagonal (Gewichte 1 : x auf den Ports von ½(1 + T)),
  der andere Projektor zeigt für alle ½ : ½. Die Frames unterscheiden sich dann nicht in der Achse, sondern in der Reinheit. Fällt das so aus,
  ist „jeder Frame hat seine Zählbasis“ im Bestand nicht gegeben; die Basis wäre eine gemeinsame Konvention (H297), und Unterschiede der Zählung
  kämen nur aus dem Gewicht (wie in `op1_entropy_count_2026_11_17/`).
