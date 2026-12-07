# Ergebnis H522: Negative Register-Temperatur des Dual-Frames T und Phantom-Anfang (w < −1)

**07.12.2026.** Vorab-Notiz `Vorab_H522.md` (Commit 9ebdf41a, vor der Rechnung). Hauptrechnung `k753_negative_temperatur.py` (Python),
Ausgabe `k753_out.txt`; Gegenprobe `k753b_gegenprobe.wl` (Wolfram-Kernel), Ausgabe `k753b_out.txt`. Beide stimmen überein; keine
Warnungen (ein erster Wolfram-Lauf lief in die Zeitgrenze und wurde mit kompiliertem Gitter wiederholt).

## Urteil
**Widerlegt (nur Umbenennung von k182).** K1 und K2 (a) gelten, K2 (b), K2 (c), K3 und K4 nicht. Seed-Liste: **Zahl gleich
(6 Zahlen, 1 Bit, 8 Setzungen).** Register unverändert, OP1 und OP5 offen.

## Befund
**K1 (exakt, nicht blind): erfüllt.** Auf der Höhenlinie ist Δ/Θ = ln(p₊/p₋) = −2 ln t. M hat +1,1978, P 0, T −1,1978. Der
Frame-Tausch J_B (t ↦ 1/t) ist die Umkehr der Register-Temperatur.

**K2 (Gibbs-Beziehung Θ·s = ρ + p gegen die Mischung aus k182).**
- (a) Vorzeichen: erfüllt. Mit den Gewichten von M ist die Mischung Staub, ρ + p = m/cosh η > 0; mit vertauschten Gewichten (T-Lesart)
  reine Spannung, ρ + p = p_T < 0, für jedes η. Negative Register-Temperatur und verletzte Null-Energie-Bedingung fallen zusammen.
  Das ist der Inhalt von k182 in thermodynamischer Sprache (nicht blind, ein Vorzeichen).
- (b) Betrag: nicht erfüllt. Gleiche Entropie und umgekehrte Temperatur verlangen (ρ + p)_T/(ρ + p)_M = −1; die Mischung gibt in allen
  neun Zeilen −1/3 (p_T = −ρ_M/3, die Drei ist die Raumdimension der isotropen Mittelung).
- (c) Feste Lücke: nicht erfüllt. Δ(η) = −2 ln tanh η/(cosh η · s(η)) · m läuft von 83 m (η = 0,1) über 1,85 m (η_sym) bis 0,028 m (η = 2).
  Die Gewichte sind also kein thermischer Zustand der Mischung mit fester Energielücke.
Die Register-Temperatur ist damit ein Etikett für die Reihenfolge der Gewichte. Eine Zustandsgleichung folgt aus ihr nicht.

**K3 (OP5-Familie, blind): nicht erfüllt.** Kontrolle: Die M-Lesart gibt 2,60 % beschleunigte Daten und davon 92,47 % mit w < −1, wie
Punkt 48. Die T-Lesart als Besetzungsumkehr (χ ∈ (π/4, π/2), Ablesung a³ = −J/t) gibt in beiden Varianten **genau dieselben** Anteile
(2,60 %, 92,47 %; Differenz 0,00 Punkte). Wolfram zeigt den Grund exakt: (H, Ḣ) der Variante T2 (Ablesung und Dynamik vertauscht) sind
die der M-Lesart unter χ ↦ π/2 − χ, φ ↦ π − φ; die der Variante T1 (nur Ablesung vertauscht) unter χ ↦ π/2 − χ, φ ↦ φ + π. Die
Besetzungsumkehr ist im Lauf eine Symmetrie der Ablesung. Sie erzeugt keinen einzigen zusätzlichen Phantom-Anfang.

**K4 (Trend, blind): nicht erfüllt, Richtung umgekehrt.** In der M-Lesart liegen die beschleunigten Daten nur in den drei heißeren
Abschnitten von χ, und der Phantom-Anteil **fällt** zum heißen Ende: 99,1 %, 95,6 %, 88,8 %. Je näher am Lichtpunkt (gleiche Besetzung),
desto seltener ist der Anfang Phantom.

## Was hergeleitet, gesetzt, umbenannt ist
- **Hergeleitet (exakt):** J_B = Umkehr der Register-Temperatur; die Besetzungsumkehr ist im OP5-Drei-Moden-Lauf eine exakte Symmetrie
  von (H, Ḣ); Δ(η) nicht konstant.
- **Nur umbenannt:** „T hat negative Temperatur“ für „T-Lesart = vertauschte Gewichte“ (k182). Das gemeinsame Vorzeichen von Θ und ρ + p
  ist dort schon enthalten.
- **Gesetzt (vom Test übernommen):** Register als Zwei-Niveau-System, die zwei Varianten der T-Lesart im Lauf, die Lesart
  w_eff = −1 − 2Ḣ/(3H²) wie in H516.
- **Nachträglich:** nichts.

## Grenzen
Nur die Drei-Moden-Familie von Punkt 48 bei t₀ = ½, nicht der Sonden-Raum aus H516 (dort gibt es keine eindeutige Besetzungsumkehr).
Gitter 799 × 1600, zwei unabhängige Rechnungen. k182 ist eine Erkundung mit isotroper Mittelung und Feldnorm; K2 übernimmt ihre Zahlen.

## Einordnung
Die Beobachtung aus H519 stimmt, trägt aber nichts Neues: Dass der Dual-Frame die Gewichte von M vertauscht und dabei aus Staub reine
Spannung wird, steht seit k182 im Bestand. Als Temperatur gelesen passt nur das Vorzeichen. Der Phantom-Anfang im OP5-Lauf hat mit der
Besetzung nichts zu tun: Er ist für normale und umgekehrte Besetzung exakt gleich häufig und nimmt zum Lichtpunkt hin ab. Er hängt an
der Phase φ der Anfangsdaten (Punkt 48: Ḣ > 0 ⇔ tan 2χ < 2 sin φ/cos²φ), nicht an der Temperatur.
