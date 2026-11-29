# Ergebnis H279 (k496): Die HC-Schleife vergisst φ, eine Messung kann den Sektortausch nur mit positiven Gewichten brechen, und die Kohärenz bindet die Sektoren nicht

Stand 29.11.2026. Vorab-Notiz `Vorab_H279_phi_durch_HC_Schleife.md` (Commit 2410b8a, vor der Rechnung). Hauptrechnung `k496_test_h279.py` → `k496_out.txt`
(Python mit Qiskit 2.x für die Runde), Gegenprobe in Wolfram `k496b_gegenprobe.wl` → `k496b_out.txt`. Alle gemeinsamen Zahlen stimmen auf die gezeigten
Stellen überein. Teile A1/A2, B0, B1 und die Form des Überlapps in C1 sind ausdrücklich nicht blind; A3, B2 und die Zahlen in C waren blind.

## Urteil
- **φ aus dem HC: widerlegt.** Kein Fixpunkt der Winkel-Schleifen liegt in W₂ (nächster 117 000σ). Keine der sechs Störvarianten erreicht den
  m_W-Korridor oder das weite 1-%-Fenster. Kein HC-Gewicht legt das globale Minimum in die Nähe von x.
- **Bindung (Frage 3): widerlegt.** Der hergeleitete Überlapp (C1) bindet nicht, er verstärkt die Drift. Der gesetzte Bindeterm cos 2Δ (C2) bindet
  im vorab festgelegten Bereich λ ≤ 10|q| nicht. Erst ab etwa 35|q| bindet er, und dann liegt der gemeinsame Winkel wieder bei π/8.

## Teil A: φ in der HC-Schleife

**A1/A2 (nicht blind).** Die Schleife L2 (Stärke regelt sich nach x = (1 − b)/(1 + b), Drehwinkel α fest) hat den Fixpunkt

  b*(α) = 1/(1 + 2 sin α)  (Wolfram exakt; zieht an, solange cos 2α > 0).

Liest man daraus wieder einen Winkel ab (R1: tan²α′ = x, R2: cos 2α′ = b*), dann ist der einzige Fixpunkt in (0, π/2) bei beiden Auslesungen
**α = π/6** (Wolfram: Reduce). Er hängt nicht davon ab, wie φ eingespeist wird. Die 24 Schleifen geben deshalb nur φ* = s(π/6 − a₀), also π/24,
π/12, π/8 und π/6 (Steigung ¼, anziehend), dazu Randpunkte mit α = 0. Startet man bei φ₀ = x, ist der Versatz nach sechs Runden auf 9·10⁻⁶
geschrumpft. Die Schleife vergisst φ, wie sie in k395 jeden Startwert vergisst.

**A3 (blind): φ als Störung von L3.**

| Variante | b*(φ = x) | β(b*) | Abstand zu β_sym |
|---|---|---|---|
| V1 Reservoir um φ gedreht | 0,4989556 | 0,578154 | +5,23 % |
| V2+ Drehwinkel + φ | 0,4788964 | 0,593599 | +8,04 % |
| V2− Drehwinkel − φ | 0,5249793 | 0,558116 | +1,59 % |
| V3 HC-Achse um φ gekippt | 0,4841750 | 0,589534 | +7,30 % |
| V4+ Austauschwinkel + φ | 0,5283692 | 0,555504 | +1,11 % |
| V4− Austauschwinkel − φ | 0,4724130 | 0,598594 | +8,95 % |

Ohne Störung liegen alle bei b* = ½ (β = 1/√3). Kein Treffer im Korridor (±0,06 %), keiner im weiten Fenster. Die Qiskit-Runde (Dichtematrix,
Drehung, Messung als Kraus-Kanal, Teil-SWAP) stimmt mit der Bloch-Abbildung auf 1·10⁻¹⁶ überein.

**Look-elsewhere:** Bei 2000 zufälligen φ ∈ [0,02; 0,06] treffen 6,2 % mindestens einmal den Korridor und 48 % das weite Fenster. Selbst ein Treffer
wäre also nicht signifikant gewesen (Kriterium p < 1 %). Angepasst (kein Test) träfen V2− und V4+ β_sym bei φ = 0,0553 bzw. 0,0504, also beim 1,40-
bzw. 1,27-fachen des Messwerts.

## Teil B: Bricht der HC den Sektortausch?

**B0 (nicht blind, Satz).** Der Tausch Im ↔ Re wirkt auf dem Sektor-Dublett als S = σ_x. Für eine Messung entlang n gilt S P₊ S = P₊ genau dann,
wenn n ∥ x̂ (numerisch: Abweichung 0 für x̂, √2 für ẑ, 1 für (x̂ + ẑ)/√2). Folgerungen:
- Ein HC entlang der Sektor-Achse X (so in k395) erhält den Tausch, selektiv wie nicht selektiv. Das Minimum bleibt bei π/8.
- Ein nicht selektiver HC auf einer anderen Achse vertauscht die Projektoren nur. Er bricht den Tausch nicht.
- Nur ein **selektiver** Kollaps auf einer Achse mit z-Anteil bricht ihn, und zwar über Gewichte p_Im ≠ p_Re. Diese sind Wahrscheinlichkeiten, also ≥ 0.

**B1 (nicht blind, führende Ordnung).** Mit w = p_Im/p_Re gilt tan 3φ* = 1 + √2/w (H225). φ* läuft von π/6 (w → 0) bis π/12 (w → ∞) und bleibt für
jedes w > 0 dazwischen. Die beiden Grenzen sind genau die freien Endpunkte aus H273. Für φ* = x bräuchte es **w = −1,6058**, also ein negatives
Gewicht. Eine Messung liefert das nicht.

**B2 (blind, endliches q).** Globale Minima für die HC-Gewichte:

| w | q = −0,01 | q = −0,0852 |
|---|---|---|
| 1 (nicht selektiv) | 0,392699 (π/8) | 0,392699 (π/8) |
| (γ_L + 1)/(γ_L − 1) = 3,31 | 0,320005 | 0,320913 |
| (γ_L − 1)/(γ_L + 1) | 0,465393 | 0,464486 |
| 3 (b = ½) | 0,324792 | 0,325688 |
| ⅓ | 0,460606 | 0,459710 |
| 10⁻⁶ / 10⁶ (fast ganz selektiv) | π/6 / π/12 | π/6 / π/12 |

Kein Minimum liegt näher als +561 % an x.

**Antwort auf Frage 2:** Ja, ein selektiver Kollaps kann den Tausch brechen und das Minimum von π/8 wegschieben, aber nur in das Intervall
(π/12, π/6). Unter π/12 kommt eine Messung nicht. Der Messwert φ = 0,0396 liegt weit darunter.

## Teil C: Bindet der HC die Sektoren?

- **C1 (hergeleitet):** Der Überlapp zweier Brannen-Vektoren ist O = cos²((δ_Im − δ_Re)/2) (Wolfram symbolisch, Python 4·10⁻¹⁶). Er ist am größten bei
  gleichen Spektren, δ_Im = δ_Re, also bei φ_Re − φ_Im = π/12. Das ist genau der Abstand der freien Endpunkte aus H273. Am Datenpunkt ist
  dO/dφ_Re = +0,128: Ein Kohärenzterm −λ·O zieht φ_Re weiter weg. Für kein λ ∈ (0; 10|q|] entsteht ein gebundenes Gleichgewicht. Das globale
  Minimum bleibt bei (π/12, π/6). **Die Kohärenz, die der HC übrig lässt, verstärkt die Drift, statt sie zu bremsen.**
- **C2 (gesetzt, H273-Vorschlag):** −λ cos 2(φ_Im − φ_Re) zieht die Winkel zusammen. Bei λ = 10|q| bleibt noch Δ = 0,026 (Wolfram 0,02599). Gebunden
  (|Δ| < 0,01) erst ab etwa λ ≈ 35|q|, außerhalb des vorab festgelegten Bereichs (Bericht). Der Mittelwert liegt dann bei 0,3926991 = π/8
  (Wolfram auf 10 Stellen). Mit Bindung kehrt also H225 zurück.

**Antwort auf Frage 3:** Nein. Die HC-Kohärenz bindet nicht. Ein Bindeterm müsste eigens gesetzt werden und sehr stark sein, und auch dann landet der
gemeinsame Winkel auf π/8, nicht auf x.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** b*(α) = 1/(1 + 2 sin α); α = π/6 als einziger Winkel-Fixpunkt (beide Auslesungen); Satz B0; Grenzen π/12 und π/6 für positive
  Gewichte und w = −1,6058 für x; O = cos²((δ_Im − δ_Re)/2); Lage aller Minima (Python und Wolfram).
- **Gesetzt:** die Runde aus k395 (Drehung, HC, Teil-SWAP mit |+⟩) und ihre Regeln (Stärke, Drehwinkel); die Art, wie φ eingespeist wird (24 Schleifen,
  sechs Störvarianten); Lesart „Gewichte = Kollaps-Wahrscheinlichkeiten auf dem Sektor-Dublett“; Kohärenz als Vorfaktor eines Überlappterms; Brannen-Phasen
  δ_Im = π/12 − φ_Im, δ_Re = π/6 − φ_Re (H228); Modell H225 (q → 0⁻ nach H236, Bericht bei q = −0,0852).
- **Nicht blind:** A1/A2, B0, B1 und die Form von O in C1 (in der Vorab-Notiz so benannt).
- **Nachträglich:** Dass die B1-Grenzen genau die H273-Endpunkte sind, und die Bindeschwelle λ ≈ 35|q| für C2 (Bericht außerhalb des Kriteriums).

## Abgrenzung
- H228 enthielt statische Frame-Abbildungen (Maske, Kontraktion mit β_sym, γ_L), aber keine Messung und keine selbstjustierenden Regeln. Die HC-Schleife ist
  hier zum ersten Mal mit φ gerechnet. Das Ergebnis passt zu H228: Auch die HC-Schleife zieht algebraische Winkel an (π/6), nicht φ.
- k396 sagte, Unvollkommenheiten ziehen den Fixpunkt unter ½. Hier gilt das für V1, V2+, V3 und V4−. V2− und V4+ schieben ihn über ½, für β_sym aber erst
  bei einem rund 30–40 % größeren Winkel.

## Für Fable festgehalten (neues Prinzip nötig)
Eine Messung mischt die Sektoren mit Wahrscheinlichkeiten. Der Messwert φ verlangt in führender Ordnung ein **negatives** relatives Gewicht
(w = −1,6058), also eine Überlagerung auf Amplitudenebene mit Gegenphase statt eines Kollapses. Offene Frage: Gibt es im Rahmen einen Grund für eine
Interferenz der beiden Sektor-Vakua mit Gegenvorzeichen, und was wäre ihr Gewicht? Ohne ein solches Prinzip bleibt φ die eine Messzahl des Leptonbilds.

## Grenzen
Ein Qubit je Sektor; Baumniveau; Zirkulantensektor; nur die k395-Runde und ihre Regeln. Kein Guard berührt. OP3 (φ) und OP1 bleiben offen.

Vergeben: H279, k496. Nächste frei: H281, k498 (H280/k497 vergeben in PR #479) (vor Vergabe gegen `main` und offene Zweige prüfen).
