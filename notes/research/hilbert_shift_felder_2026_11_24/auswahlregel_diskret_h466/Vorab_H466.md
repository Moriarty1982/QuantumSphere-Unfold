# Vorab H466 · Gibt es im Bestand eine Regel, die zwischen getrennten diskreten Wahlen auswählt?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k696 (Python), Gegenprobe k696b (Wolfram). Ordner `auswahlregel_diskret_h466/`.
Auftrag des Autors (Karte nach H465: „Auswahlregel für diskrete Wahlen suchen“).

## Frage
H465: Die beiden relativen Orientierungen σ_rel = ±1 sind getrennte Hamiltonoperatoren ohne verbindenden Fluss; die Energie wählt nicht
zwischen ihnen (wie Zeitrichtung und Hand in H324: getrennte Anfangsbedingungen). Die Seed-Liste führt mehrere solche diskreten Wahlen.
**Hypothese:** Der Bestand enthält einen Mechanismus, der zwischen getrennten diskreten Wahlen auswählt oder sie als gleichwertig (Konvention)
ausweist, ohne neue Regel, und er wirkt auf B4 (t ∈ ℤ₃ und σ_rel).

## Diskrete Wahlen (Testmenge)
- D1 σ_rel (relative Orientierung Re/Im, Teil von B4; H460–H465).
- D2 t ∈ ℤ₃ (Zuordnung Generation → Kopie, B4; H454–H459).
- D3 Vorzeichen von c bzw. i = sign(c)·… in S6 (Zeitrichtung, positive Frequenz).
- D4 Lage SÂ in S4 („keine Gerade“ gegen Gerade).
- D5 Zweig π/6 − φ (S11 mit S3, H245).
- D6 absolute Hand von G (nach H405 Konvention; Kontrolle).

## Mechanismen (aus dem Bestand, mit Fundstelle)
- M1 Symmetrie-Äquivalenz: Eine Symmetrie des Bestands bildet die Alternativen aufeinander ab (dann Konvention, keine Wahl; vgl. H405, H460).
- M2 Abschluss/Konsistenz: Prüfgleichung (H293), Bahn H430, Fano-Abschluss (F1 in H416) schließen Alternativen aus.
- M3 Topologie: ℤ₂-Holonomie exp(2πG) = −1 (H247), Windungszahlen, Hopf-Wert: legen diskrete Etiketten fest?
- M4 Entscheidung am HC (H324, S10): Ausgang ½ : ½, Martingal; Auswahl nur statistisch?
- M5 Energie/Stabilität (H440, H324, H465): nur innerhalb eines Hamiltonoperators; Kontrolle.
- M6 Selbstkonsistenz/Fixpunkt (H416 Selbststabilisierung widerlegt; Kontrolle).

## Teile
- A: Matrix Mechanismus × Wahl: wirkt M auf D (reduziert die Zahl zulässiger Alternativen oder weist sie als äquivalent aus)? Mit Fundstelle und
  Rechnung (Rest, Zahl der verbleibenden Alternativen). Unterscheiden: „schon bekannt und in der Seed-Liste verbucht“ gegen „neu“.
- B: Für D1 und D2 je Mechanismus: welche Alternativen bleiben? Stimmen sie mit den Daten (Z01, t = 0) überein?
- C: Gibt es einen Mechanismus, der zwei Wahlen koppelt (z. B. σ_rel an D3 oder D6), sodass eine Setzung die andere festlegt?
- D: Kontrollen: H460 (σ in einem Sektor Konvention), H454 (Bahn schließt ε = − aus), H405 (Hand Konvention), H324 (½ : ½).

## Kriterien
- K1: Mindestens ein Mechanismus aus dem Bestand reduziert die Alternativen einer Wahl D1 oder D2 (Unterschied exakt bzw. Rest < 1e-12), ohne neue
  Regel und ohne schon verbuchten Inhalt zu wiederholen.
- K2: Die verbleibende Alternative stimmt mit den Daten überein (σ_rel = +1, t = 0).
- K3: Kein anderer Mechanismus des Bestands verlangt eine andere Alternative.

## Urteilsregel
- trägt: K1–K3 ⇒ Vorschlag, B4 zu verkleinern (σ_rel oder t herleiten; Zahl sinkt nur, wenn beide fallen); Entscheidung beim Autor.
- trägt teilweise: K1–K3 nur über eine Kopplung an eine andere Setzung (Teil C), oder Mechanismus wirkt nur auf D3–D6 ⇒ Vermerk; Umbenennung zählt nicht.
- widerlegt: K1 nicht erfüllt ⇒ B4 bleibt getrennte Anfangsbedingung; Bilanz der diskreten Wahlen als Vermerk.
Seed-Eintrag, den der Test senken könnte: B4 (bei σ_rel und t zugleich); sonst Inhalt von B4.

## Vorwissen geprüft
H460–H465 (`psi_drehrichtung_h460/` … `positive_energie_h465/`), H454 (`z5_zuordnung_h454/`), H455–H459, H405/H406 (Hand Konvention, S5 entfallen), H404 (S7
folgt aus S6), H416 (Selbststabilisierung, F1-Abschluss), H324 (`stoss_entscheidung_h324/`), H359 (S10, Bornsche Regel), H247 (Holonomie), H293/H430
(Prüfgleichung, Bahn), H245/H378 (S11).

## Blindheit
Teilweise nicht blind: Für D1 haben H460–H465 sechs Mechanismen ohne Erfolg geprüft; für D2 H455–H459. Neu ist die Gesamtmatrix, insbesondere M3
(Topologie) und Kopplungen zwischen Wahlen (Teil C).
