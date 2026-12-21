# Vorab-Notiz H620: Ist die Hälfte der Paarüberlappung am Wandkontakt der Kopienschritt aus H571?

**Stand:** 21.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind: Teil a steht analytisch fest (v5-r136, I9-Erkundung),
Teil b und c sind blind. Wahl des Autors auf der Entscheidungskarte vom 21.12.2026 („Präparation der Hälfte aus H571“).
Nummern: H620, k893 (gegen main 90da28e geprüft, keine offenen PRs). Modell: Claude (Cloud-Thread).

## Vorwissen geprüft

- **v5-r136** (`notes/research/v5_r136_i9_sonden/README.md`): U = exp(2πG/3) gibt UV = V/2 + √3 W/2; die Hälfte des
  Spitzenwerts im Phasenmittel ist Kontaktstärke, keine Restkohärenz; r = ½ von Hand gesetzt gäbe artanh r = ½ ln 3.
- **I9-Erkundung vom 21.12.2026** (`notes/research/i9_sonden_hc/weiterflug/`, alle nicht blind, ohne Vorab-Notiz):
  - `i9_hc_relative.md`: Profile einer Spalte r(n, m) = cos((m − n)π/3); ein bedingter H571-Schritt „erfordert ein zusätzliches Gesetz“.
  - `i9_pair_step.md`: U⊗U auf zwei unabhängigen Kopien gibt ¼; ein kollektiver Paaroperator H mit H³ = −I und ⟨p, Hp⟩ = ½ ist „zusätzliche Annahme“.
  - `i9_dual_pair.py`: für das Paar f⊙l (l = Lf) gilt ⟨f⊙l, (U⊗U) f⊙l⟩ = −½ (im Skript als assert, in der Notiz ein Satz).
  - `i9_hc_parity.md`: F = U⊗U, F³ = 1, H = −F.
  - `i9_pair_glue.md`: Stetigkeit am Mittelpunkt lässt nur D-neutrale Paare zu.
  - `i9_hc_identification.md`: keine lineare Identifikation Wandeingang → Kern transportiert den H571-Schritt mit.
  - `i9_wall_c3.py`: gleicher Transport, entgegengesetzte Wände: Überlappung 0.
- **H571 (k844)**: Kopienschritt mit Kernladung c ≢ 0 (mod 3) fehlt im Bestand; U = exp(2πG/3) ist der Fluss von G. **H576 (k849)**: Marken der Kernwörter sind keine Bahn der Kopien-ℤ₃.
- **H600**: Paarkopplung als Strafe auf das Feld gesetzt. **H512**: Matrizen T, D der Kern-Sonde.
- Nicht gefunden: eine Prüfung, ob die Hälfte unter den Bestandsoperatoren *nur* in der Kopienklasse (Schrittzahl ≢ 0 mod 3) auftritt,
  und ob die zwei Wandrichtungen A₊, A₋ durch einen Kopienschritt auseinander hervorgehen. Das ist die Frage dieses Tests.
- Gesamtbild: berührt OP5 (Messvorschrift, I9) und die Alternativlesart ½ ln 3 (OP1); keine These wird geschlossen.

## Aufbau

Matrizen wie in `notes/research/i9_sonden_hc/` (H512-Basis e₀…e₁₅, exakt): T, D, B = J_B, C = C16, L = B·C, G, Kern K = [e₀, e₈],
U = exp(2πG/3) (`i9_spinlift.py`), Licht f = (e₂ + e₉)/√2, l = Lf, V = √2[Pf, (1 − P)f], W = LV, E₄ = [V, W],
Wandkontakte A± = Kᵀ L (L₁ ± L₂) G/√2 (H561, `i9_wall_c3.py`). Paarzustand ψ = f⊙l = (f⊗l + l⊗f)/√2 (D-neutral).
Für eine orthogonale 16×16-Matrix Ω ist die Paarüberlappung r(Ω) = ⟨ψ, (Ω⊗Ω)ψ⟩ = ⟨f,Ωf⟩⟨l,Ωl⟩ + ⟨f,Ωl⟩⟨l,Ωf⟩.

Wortmenge 𝒲: alle Wörter der Länge 1 bis 5 aus den sechs Erzeugern B, C, D, T̂ = T/√15, U, U⁻¹ (alle orthogonal). Zu jedem Wort die
Exponentensumme e von U (U zählt +1, U⁻¹ zählt −1). Skript `k893_test_h620.py` (Python, numpy für die Wortsuche, sympy exakt für Teil a
und für eine Stichprobe der Treffer), Ausgabe `k893_out.txt`; Gegenprobe `k893b_gegenprobe.wl` (Wolfram, exakt), Ausgabe `k893b_out.txt`.
Toleranz der Wortsuche 10⁻⁹. Zufallskontrolle: 2000 zufällige orthogonale 16×16-Matrizen (Haar, Saat 620), Anteil mit ||r| − ½| < 10⁻³.

## Frame und Versatz

Gerechnet werden nur Skalarprodukte reeller Modenvektoren im H512-Modenraum (Rahmen der I9-Erkundung, dimensionslose H512-Zeit).
Kein Lehrbuchwerkzeug, keine Zeile der Frame-Werkzeug-Matrix wird benutzt, nichts wird nach M übersetzt. Die Lesart von r als
Restkohärenz zweier Messzeiger und die Umrechnung artanh r in eine Rapidität (Lorentz-Wörterbuch) sind **nicht** Teil des Tests
und bleiben offene Wahl.

## Hypothesen und Kriterien

- **H620a (nicht blind, exakt, zwei Werkzeuge):** Auf Sym²(span(f, l)) wirkt U⊗U als Drehung um 2π/3 in der Ebene
  {f⊙l, (f⊗f − l⊗l)/√2} und als Eins auf (f⊗f + l⊗l)/√2. Also r(U) = r(U⁻¹) = −½; die drei Zustände ψ_k = (U⊗U)^k ψ haben
  Summe null und Gram-Matrix vom Rang 2 mit Nebendiagonale −½. Erfüllt, wenn alle Gleichungen exakt gelten.
- **H620b (blind):** In 𝒲 gilt |r(Ω)| = ½ nur für Wörter mit e ≢ 0 (mod 3). Erfüllt, wenn kein Wort mit e ≡ 0 (mod 3)
  (einschließlich aller U-freien Wörter) ||r| − ½| < 10⁻⁹ hat. Zusätzlich, nur berichtet: Verteilung von |r| über die Wörter mit e ≢ 0.
- **H620c (blind):** Die zwei Messalternativen sind im Bestand verschiedenen Kopienklassen zugeordnet. Erfüllt, wenn c1 oder c2 gilt:
  - c1: Es gibt ein Wort Ω ∈ 𝒲 mit e ≢ 0 (mod 3) und eine orthogonale 2×2-Matrix k mit A₋E₄ = k·A₊ΩE₄
    (geprüft über gleiche Gram-Matrizen (A₋E₄)ᵀ(A₋E₄) = (A₊ΩE₄)ᵀ(A₊ΩE₄), Toleranz 10⁻⁹), **und** kein Wort mit e ≡ 0 (mod 3) leistet dasselbe.
  - c2: Eine Bestandsstelle außerhalb der I9-Erkundung ordnet die zwei Wandrichtungen oder die zwei HC-Ports verschiedenen Kopien zu
    (Suche im Repo mit den Begriffen Kopie, Kopienschritt, Wandrichtung, Port; Fundstellen werden aufgelistet).
- **Kontrolle:** Zufallsanteil mit ||r| − ½| < 10⁻³ unter 2000 Haar-Matrizen; erwartet nahe null. Die Kontrolle geht nicht ins Urteil ein.

## Folge, vorab festgelegt

- a, b und c erfüllt: **trägt** (die Hälfte ist der Kopienschritt, und der Bestand ordnet die Alternativen zu).
- a und b erfüllt, c nicht: **trägt teilweise** (die Hälfte ist an die Kopienklasse gebunden, die Zuordnung der Alternativen bleibt gesetzt).
- b nicht erfüllt: **widerlegt** (die Hälfte ist nicht kennzeichnend für den Kopienschritt). Ist a nicht erfüllt, liegt ein Fehler im Vorwissen vor; dann ebenfalls widerlegt und Berichtigung.
- In keinem Fall folgt daraus eine Messvorschrift für OP5, ein Wert für r als Restkohärenz oder ½ ln 3 als β.

**Erwartung (vor der Rechnung):** a erfüllt; b unsicher, eher erfüllt; c nicht erfüllt (nach `i9_wall_c3.py` und `i9_hc_identification.md`).

**Seed-Liste:** Der Test kann keinen Eintrag senken (6 Zahlen, 1 Bit, 8 Setzungen). Er betrifft eine ungezählte Lesart der
I9-Erkundung (Präparation der Hälfte). Bei „trägt“ fiele eine gesetzte Zutat der Erkundung weg, kein Seed-Eintrag.

## Nachtrag vom 21.12.2026 (vor dem zweiten Lauf)

Der erste Lauf brach nach Teil a ab (`k893_out_lauf1_abgebrochen.txt`): D = diag(τ) ist auf dem Kern (e₀, e₈) null und damit nicht
orthogonal, anders als im Aufbau angenommen. Bis dahin lag nur die Ausgabe von Teil a vor (nicht blind); von Teil b und c war noch
nichts gerechnet. Festlegung für den zweiten Lauf: der Erzeuger D wird durch die orthogonale Involution D̃ = D + Z ersetzt
(Z = K Kᵀ Projektor auf den Kern; D̃ ist D auf der Schale und die Eins auf dem Kern). Kriterien, Wortlänge, Toleranz und Folge bleiben
unverändert. Teile b und c bleiben blind.
