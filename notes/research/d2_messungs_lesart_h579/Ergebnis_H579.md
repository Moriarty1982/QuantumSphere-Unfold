# H579 (k852) · Folgt D2 aus der Messungs-Lesart des Heisenberg-Kompensators? Ergebnis

11.12.2026. Vorab `Vorab_H579.md` (Commit 9594402e, vor der Rechnung). Hauptrechnung k852 (Python, `k852_test_h579.py` → `k852_out.txt`),
Gegenprobe k852b (Wolfram exakt über den Evaluator, `k852b_gegenprobe.wl` → `k852b_out.txt`), Nachtrag k852c (Erkundung ohne Vorab-Notiz,
`k852c_nachtrag.py` → `k852c_out.txt`). Hypothese, Kriterium, Rechnung, Durchsicht und Urteil: Claude Fable 5.2. Python und Wolfram
stimmen überein. Qiskit nicht eingesetzt (keine Schaltung). Teil a, die Zahlen von Teil b und Teil c waren nicht blind (Erwartung in der
Vorab-Notiz, eingetroffen); blind war nur die Durchsicht der festen Quellenliste. Freier Arbeitsspeicher vor dem Lauf 15 GB.
Der erste Lauf hatte γ_L falsch eingesetzt (1/√(1 − β²) statt cosh 2ε); er liegt als `k852_out_lauf1_fehlerhaft.txt` bei, betroffen war
nur die Tabelle von Teil b.

**Urteil nach Vorab-Regel: trägt teilweise** (a erfüllt, b nur mit gesetzten Zutaten, c nicht erfüllt). In der Sache ist D2 **umbenannt,
nicht hergeleitet**: D2 heißt „der Kern-Zustand ist ein Ausgang der HC-Messung im J_B-Kanal“. Seed-Liste: **gleich** (6 Zahlen, 1 Bit,
8 Setzungen). Z2 bleibt gesetzt.

## Teil a · D2 ist die Gleichung „die Messung stört nicht“ (exakt, nicht blind; erfüllt)
- Für g ∈ {J_B, X, J_L} ist der nicht selektive Schritt Φ_g(ρ) = CρC + AρA = ½(ρ + gρg). Φ_g(ρ) = ρ ⇔ [g, ρ] = 0. Für einen reinen
  Zustand ist ‖P_ψ − Φ_g(P_ψ)‖² = ½(|ψ|⁴ − ⟨ψ, gψ⟩²) = ¼‖[g, P_ψ]‖², also die Hälfte des Defekts aus H570 (Python 7·10⁻¹⁶, Wolfram
  mit symbolischem ψ exakt 0).
- Die Mittelung über die Klein-Gruppe ist Φ_B∘Φ_X = Φ_X∘Φ_B und idempotent. Ihre reinen Fixpunkte auf dem Kern sind genau die Strahlen
  bei 45° und 135°. Vektoren in jedem der vier Charakter-Sektoren sind Fixpunkte, Mischungen zweier Sektoren nicht.
- Auf dem Kern: Φ_B(P_θ) = p₊P₄₅ + p₋P₋₄₅ mit p± = (1 ± sin 2θ)/2, Höhe ⟨J_B⟩ = sin 2θ, Störung² = ½ cos² 2θ. Der Ausgang hat für
  jeden Eingang die Gewichte ½ und ½ auf e₀ und e₈. Φ_L lässt jeden Kern-Zustand stehen (der Kern-Projektor misst auf dem Kern nichts).
- Selektiv: Das behaltene Stück ½(1 + J_B)ψ hat für jedes ψ seinen Kern-Anteil auf dem 45°-Strahl.
Damit sind „Abschluss am Strahl des Zustands“ (D2) und „der Zustand ist ein reiner Fixpunkt der HC-Messung“ dieselbe Aussage.

## Teil b · Verlangt der Bestand das für den Kern der Massen? (Durchsicht blind; nur mit gesetzten Zutaten)
Zahlen (nicht blind), Kern als reeller reiner Zustand auf den Höhen der Frames aus r70.1, K = 1/(3 cos² θ):

| Frame | b_C | p₊ | θ | K | Störung² |
|---|---|---|---|---|---|
| R | 1 | 1 | 45° | ⅔ | 0 |
| M | 1/γ_L = 0,536279 | 0,7681 | 16,2154° bzw. 73,7846° | 0,361525 bzw. 4,274614 | 0,356202 |
| P | 0 | ½ | 0° bzw. 90° | ⅓ bzw. ∞ | ½ |
| T | −0,536279 | 0,2319 | −16,2154° bzw. 106,2154° | 0,361525 bzw. 4,274614 | 0,356202 |

Ein reeller reiner Kern-Zustand auf der Höhe von M gäbe K = 0,36 oder 4,27, gegen den Messwert ⅔. D2 legt den Kern also auf den Pol R der
HC-Achse, obwohl die Massen im Materie-Frame abgelesen werden.

Durchsicht der festen Liste:
- v4.9.0-r04.3, r27.1, v4.10.0-r23.2, r70.1, r70.2: Der HC ist die Messung längs σ_x auf dem Feld-Dublett (E, B). Nach dem ersten nicht
  selektiven Schritt liegt jeder Zustand auf der HC-Achse (r27.1(c)), die Kaskade endet bei R (r23.2), und r27.1(b) liest die Höhe von M
  selbst als Ausgang eines nicht selektiven Schritts (Kickwinkel 28,78°). Das sind Aussagen über das Feld-Dublett, nicht über den Kern
  der Massen.
- `thm:hc-spectral-projector`: C ist der Spektralprojektor auf den abschlussstabilen Eigenraum, ohne Rang und ohne Bezug zum Kern-Zustand
  (dazu der Vorbehalt in `premise-audit.tex`). `prop:compensator`: C(f) = ½(f + Jf) als Abbildung, keine Aussage über einen Zustand.
- v5-r02.3 (H336): betrifft den farbigen Block. H297: der Kompensator bildet den gemeinsamen Teil von M und T. H359: Gewichte des HC aus
  der Stromerhaltung, setzt das Spalten voraus, nennt den Kern nicht. H386: K = ⅔ aus S1 und einem gesetzten Vorzeichen. H388: die Stellen
  des Frame-Kompensators rechnen mit J_B, auf dem Kern σ_x; 𝓗_C endet bei einem abstrakten J² = 1. H547: T1, nur umbenannt.
Befund: Keine Stelle legt den Kern-Zustand der Massen als Ausgang oder Fixpunkt der HC-Messung fest. Die Stellen zum Feld-Dublett tun es
für jeden Dublett-Zustand, und H388 gibt die Übereinstimmung der Operatoren (σ_x ↔ J_B auf dem Kern). Es fehlt das Wörterbuch der
**Zustände** (Kern-Dublett (e₀, e₈) ↔ Feld-Dublett (E, B)), und der Kanal J_B statt J_L bleibt Wahl (D1). Mit diesen zwei gesetzten
Zutaten folgt die Aussage; ohne sie nicht. Nach der Vorab-Regel ist b damit „nur mit einer gesetzten Zutat“ erfüllt.

## Teil c · Messgrößen der Generationsfelder (Erwartung notiert; nicht erfüllt)
- ⟨U_k, J_B U_k⟩ = sin(2δ − 4πk/3) in (N) und (G) (Wolfram exakt), Σ p₊,k = 3/2 für jedes δ. Am Im-Baum δ = π/12 ist genau ein Feld
  ungestört (k = 2, Defekte ¾, ¾, 0), bei der gemessenen Phase keines (kleinster Defekt 0,006252 = sin² 2φ), am Re-Baum keines.
- Ablesungen: A2 und A4 geben K = ½ für jedes δ (Wolfram exakt), A1 und A3 liegen in [0,375; 0,5]. Kleinster Abstand zu ⅔: 0,1667.
  Keine Ablesung der Anteile gibt K = ⅔ ohne gesetzten Kern.

## Nachtrag k852c (nachträglich, Erkundung, kein Befund der Vorab-Regel)
- Koide-K eines zirkulanten Kerns hängt nur von den Gewichten ab: K = 1/(3 w₀), unabhängig von der Phase. K = ⅔ ⇔ w₀ = w₈ ⇔ b_S = 0 auf
  der Kugel des Kern-Dubletts. Das ist die bekannte Fassung „Kern fair“ (H380, H386) in der Sprache der Messung.
- Der Ausgang des nicht selektiven J_B-Schritts hat für **jeden** Eingang (reell, komplex, gemischt, je 1000 Stichproben) b_S = 0, also
  K = ⅔. Z2 braucht deshalb nicht den reinen Eigenzustand: es genügt, dass der Kern-Zustand einmal durch den HC-Schritt gegangen ist.
  Der gemischte Fall ρ = ½·(Kern-Projektor), in H570 der „leere“ Fall, ist die faire Mischung der zwei Strahlen ±45°.
- Alle vier Frames der Kugel aus r70.1 haben b_S = 0. Als Kern-Zustände gelesen sind sie (1, e^{iχ})/√2 mit cos χ = b_C: R der 45°-Strahl,
  P die Nullzustände 1 ± i·e₈ (Eigenzustände von G auf dem Kern, H489), M bei χ = 57,5693° = 2α (r70.3). Jeder hat die Gewichte ½, ½.
  In dieser Lesart ist Z2 die Aussage „der Kern liegt auf dem Meridian der Frames“, für jede Frame-Höhe; sie braucht den komplexen Kern.
- Gegenlesart (Frames auf der Achse b_S, H296, H297): ein reeller Kern-Zustand mit b_S = 1/γ_L hätte K = 0,4339 oder 1,4376. Welche Achse
  die Frames trägt, ist im Bestand Konvention (H297); für den Kern entscheidet sie über K.

## Hergeleitet / gesetzt / umbenannt / nachträglich
| Aussage | Status |
|---|---|
| D2 ⇔ der Zustand ist reiner Fixpunkt der nicht selektiven HC-Messung; Störung² = ½·Defekt | hergeleitet (exakt, zwei Werkzeuge) |
| Ausgang des J_B-Schritts hat auf dem Kern stets die Gewichte ½, ½ | hergeleitet (exakt) |
| „Der Kern-Zustand der Massen ist ein Ausgang der HC-Messung“ | **gesetzt** (kein Bestandssatz) |
| Wörterbuch der Zustände Kern-Dublett ↔ Feld-Dublett; Kanal J_B statt J_L | **gesetzt** |
| D2 | umbenannt in „Ausgang der HC-Messung“; die Reinheit wird nicht gebraucht |
| Z2 ⇔ b_S = 0; alle Frames aus r70.1 haben b_S = 0; Meridian-Lesart | nachträglich, Erkundung |
| nichts | rückwärts bestimmt |

## Bilanz zur offenen Voraussetzung (Z2)
… → Sektor = Strahl des Zustands (H570) → **Kern-Zustand ist Ausgang der HC-Messung im J_B-Kanal (H579)**. Das ist die achte Fassung
desselben Bits. Gegenüber H570 entfällt die Rangwahl (kleinster Projektor); neu gesetzt ist das Wörterbuch der Zustände.

## Grenzen
- Die Quellenliste ist endlich; Stellen außerhalb der Liste sind nicht geprüft.
- K = 1/(3 cos² θ) setzt den Kern-Winkel als Koide-Winkel (H379); für gemischte Zustände ist K je Zweig gelesen.
- Der Nachtrag ist nicht in Wolfram nachgerechnet und hat keine Vorab-Notiz. Die Meridian-Lesart braucht den komplexifizierten Kern und
  die Wahl der Achse (H297); beides ist nicht aus dem Bestand hergeleitet.
- Frames: Rechnung in der Algebra; die Höhen b_C stammen aus r70.1, der Vergleich mit K (Materie-Frame) läuft über das gesetzte Wörterbuch.

## Folgen
- **Seed-Liste:** Zahl gleich, Zeile ergänzt. Register v5.13.0 unverändert. OP3 offen. Wandkette und OP1 nicht berührt.
- **Möglicher Folgetest (Entscheidung des Autors):** das Wörterbuch der Zustände prüfen: Trägt der komplexe Kern (1, e^{iχ})/√2 die
  Frames R, M, P, T so, dass die Frame-Abbildungen des Bestands (Schub, Dualitätsdrehung, J_B, Zeitumkehr) auf ihm die bekannten
  Wirkungen haben? Dann wäre Z2 an die Frame-Kugel gebunden statt an ein eigenes Bit.
