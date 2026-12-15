# Vorab H611 (k884): Die Dimension der Julia-Menge bei γ = 0 als Zählung (OP1)

15.12.2026, vor der Rechnung festgeschrieben. Hinweis des Autors: „btw. selbstähnliche strukturen gibt es im bestand, julia mengen“;
Wahl auf der Karte: „Julia-Dimension bei γ = 0 zählen“. Anschluss an H609/H610 (Koch-Lesarten, nur umbenannt).

## Vorwissen geprüft
- `notes/research/licht_vermittler_zeit_2026_11_24/` (k249, Runde v4.10.0-r59.3): Julia-Abbildung F_c(w) = 1/conj(w² + c), c = −1 + iγ.
  Bei γ = 0 läuft der Zyklus −1 → ∞ → 0 auf der Achse (Fläche 0), bei γ ≠ 0 ein anziehender 3-Zyklus mit Fläche vom Vorzeichen von γ.
  Unter w ↦ iw hat T dasselbe Julia-Bild.
- `notes/research/op5_pairing_readout_2026_11_18/Julia_Frames.md`, `Julia_Vorab.md`: Kristall–Julia-Auslesung in Konvention F, M und T punktweise
  gleich nach Rücktransport R(w) = iw; P braucht eine eigene Karte; Route als Koordinatenübertragung ausgeschöpft.
- `sources/research/parts/v470/14_local_crystal.tex`, `15_hc_repair_and_transport.tex` (`def:holographic-julia-boundary-readout`,
  `prop:holographic-julia-boundary-principle`, legacy.20.0): Julia-Bilder als holografische Randauslese, ausdrücklich nur Diagnose,
  kein Schließungs-Erzeuger. `thm:fractal` (K̂(L_n) = L_{n−1}): selbstähnliche Kaskade der Schichten.
- Keine Fundstelle berechnet die Hausdorff-Dimension einer Julia-Menge des Bestands (git grep „hausdorff“: nur Moran-Erkundung, H609, H610).
- `op1_moran_geometry_2026_11_17/`: Dimension als Zählung, γ_L = D_M, β² = (D − 1)/(D + 1). H610: Fenster A in D [1,86318; 1,86636].

## Berichtigung zu H609 und H610 (vorab, ohne Kriterium)
H609 c („keine Koch- oder Moran-Struktur … im Bestand“) und H610 c („keine Bestandsstelle liest … als fraktal gekräuselt“) übersahen die
Julia-Mengen (k249, Julia_Frames, v470/14–15) und die selbstähnliche Kaskade `thm:fractal`. Präzise Fassung: selbstähnliche Strukturen stehen im
Bestand, aber als Randauslese bzw. Diagnose, nicht als Zählregel. Die Urteile (nur umbenannt) hängen an b1/b2 und bleiben.

## Handrechnung (vor der Rechnung)
F(w) = conj(h(w)) mit h(w) = 1/(w² − 1) (reelle Koeffizienten). Daher F∘F = h∘h, J(F) = J(h). Kritische Punkte von h: 0 und ∞; beide liegen
im superanziehenden Zyklus 0 → −1 → ∞ → 0 ⇒ F ist hyperbolisch, die Julia-Menge kompakt in ℂ, ihre Hausdorff-Dimension δ ist wohldefiniert und
über den Druck P(t) = lim (1/n) log Σ_{z ∈ F^{−n}(y₀)} |(F^n)′(z)|^{−t}, P(δ) = 0 (Bowen) berechenbar. Urbilder: z = ±√(1 + 1/ȳ), |F′| = |h′|.

## Frame
Rechnung in der Ebene der Abbildung (Konvention F, Karte M; T gleich nach Julia_Frames). Der Vergleich mit dem Fenster geht wie in H610 über die
Dimension als Zählung, β² = (D − 1)/(D + 1) (Moran-Erkundung, Frame M). Dieser Übergang „Julia-Dimension = Zähldimension“ ist gesetzt.

## Lesarten (vorab fest)
J1 D = δ; J2 D = 1 + δ (Randfläche, wie Koch-Fläche in H610); J3 D = 2δ (Doppelschritt F∘F); J4 D = 2/δ.

## Kriterien (vorab)
- **a (Rechnung):** Hyperbolie exakt bestätigt (Zyklus und kritische Punkte); δ aus dem Druck (n bis 20, Verhältnis Z_{n+1}/Z_n) und aus
  Kastenzählung stimmen auf 0,02 überein; Wolfram reproduziert den Druck-Wert auf 10⁻³.
- **b1:** Mindestens eine Lesart J1–J4 legt D ins Fenster A, und unter 2000 zufälligen δ ∈ [1, 2] (Saat 611, dieselben vier Lesarten,
  Toleranz 0) trifft höchstens ein Anteil p ≤ 0,05 mindestens einmal.
- **b2:** Eine Lesart gibt D = γ_L (1,8646998) oder D(½ ln 3) im Rahmen der Rechengenauigkeit (Abstand < 10⁻⁴).
- **c:** Eine Bestandsstelle nutzt eine Julia-Menge als Zählung oder ihre Dimension als Größe (nicht nur als Diagnose-Bild).
- **Urteil:** trägt = b1, b2 und c; trägt teilweise = b1; widerlegt = b1 nicht erfüllt (bei erfülltem a); a nicht erfüllt ⇒ kein Urteil, Rechnung nachbessern.

## Erwartung (vor der Rechnung)
δ etwa 1,2–1,4 (ähnlich der Basilika von z² − 1, 1,268), keine Lesart im Fenster ⇒ widerlegt.

## Seed-Liste
Könnte senken: die Zählregel (Gewicht 2, Casimir-Fläche, hinter Z1/β_sym). Wahrscheinlich gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Werkzeuge
Python (numpy, mpmath) `k884_test_h611.py` → `k884_out.txt` (Druck über Urbildbaum, Kastenzählung über Rückwärtsiteration);
Wolfram-Gegenprobe `k884b_gegenprobe.wl` (Hyperbolie exakt, Druck bei kleinerem n, Nullstelle mit FindRoot).
