# Erkundung H321 (k545): Die Spin-Leiter der Zählregel läuft geometrisch auf β_sym zu; eine Lesart als Leiter der Frames oder des Turms trägt sie nicht

**Datum:** 2026-12-01. **Plan:** `Plan_H321_Spin_Leiter.md` (Commit 128148b, vor der Rechnung). **Erkundung, kein Test:** kein Urteil, keine
Vorhersage, Register unverändert, OP1 offen. Die Lesarten, der Katalog und die Schwelle standen vorab fest.

## Werkzeuge und Prüfungen
- `k545_spin_leiter.py` → `k545_out.txt` (Python, mpmath 30 Stellen). `k545b_gegenprobe.wl` → `k545b_out.txt` (Wolfram Language, eigene
  Lösung der Zählsumme). Alle gemeinsamen Zahlen stimmen auf die gedruckten Stellen. Meldungen (Symbol::undefined2, General::messages) stehen
  in der Ausgabedatei; kein Wert ist betroffen.
- Wahl der Werkzeuge: nur Nullstellen einer Summe; Qiskit und HDL-Vergleich nicht einschlägig.
- Grenzen: Die Abschneidung bei j_max ist eine Rechenhilfe, keine Regel des Bestands. Das Fenster für m_τ hängt an der gesetzten Lesart H102.

## Befund

**L1 Die Leiter.** Mit Spins bis j_max = k_max/2:

| k_max | j_max | γ_L | β | Anteil an β_sym | Zuwachs |
|---|---|---|---|---|---|
| 1 | ½ | 1 | 0 | 0 | – |
| 2 | 1 | 1,584063 | 0,475421 | 86,5 % | 0,475421 |
| 3 | 3/2 | 1,753523 | 0,523123 | 95,2 % | 0,047702 |
| 4 | 2 | 1,816788 | 0,538490 | 98,0 % | 0,015367 |
| 5 | 5/2 | 1,843159 | 0,544571 | 99,1 % | 0,006081 |
| 7 | 7/2 | 1,860085 | 0,548380 | 99,81 % | 0,001183 |
| 9 | 9/2 | 1,863680 | 0,549179 | 99,96 % | 0,000254 |
| 10 | 5 | 1,864219 | 0,549299 | 99,98 % | 0,000119 |
| 15 | 15/2 | 1,864688 | 0,549403 | 99,9995 % | 2,8·10⁻⁶ |
| ∞ | | 1,8646998 | 0,5494056 | 100 % | |

Die Zuwächse fallen geometrisch; ihr Verhältnis läuft gegen 2^(−γ_L/√3) = 0,474150 (0,3221; 0,3957; 0,4318; … 0,4740 bei k_max = 30).
Jeder weitere halbe Spin bringt also knapp die Hälfte des vorigen. Die Gewichte der vollen Regel sind p₁ = 0,549161 (j = ½),
p₂ = 0,242315, p₃ = 0,111137, p₄ = 0,051683; p₁ ist die Zahl aus k396.

**L2 Fenster.** β liegt ab k_max = 9 (j_max = 9/2) im 2σ-Fenster von m_W. Im 2σ-Bereich von m_τ über H102 liegen nur k_max = 9 bis 12;
die volle Regel liegt knapp darüber (bekannt: +2,3σ). Das ist die bekannte Spannung von H102 in anderer Gestalt, kein Hinweis auf eine
Abschneidung: Eine Regel „Spins bis 6“ steht nirgends im Bestand.

**L3 Stufen des Turms.** Weder „Darstellungsdimension = Dimension einer Stufe“ (k_max = 1, 3, 7, 15: β = 0; 0,5231; 0,5484; 0,549403) noch
„k = 2ⁿ“ (0; 0,4754; 0,5385; 0,5489; 0,549404) zeichnet eine Stufe aus. Die Leiter läuft einfach durch das Fenster; ab k_max = 9 liegt jede
Stufe darin. Zählt man nur die Spins dieser Stufen, kommt β = 0,4127 bzw. 0,5043 heraus (außerhalb).

**L4 Frames als Spin-Inhalt.** R gehört zur Regel mit nur j = ½ (γ_L = 1 exakt), M zur vollen Regel. Für P (γ_L → ∞) trägt kein Spin, für T
(β ↦ 1/β gibt γ_L ↦ −γ_L) divergiert die Summe: P und T haben keine Zählregel. Die Zwischenstufen liegen zwischen R und M, die erste
(j ≤ 1) schon bei 84 % der Rapidität von M. Eine Leiter aus vier Frames ist das nicht; es ist dieselbe Aussage wie γ_M = γ_L·γ_string
(`thm:frame-offset`): Der Lorentzfaktor ist das Verhältnis der Zählgröße aller Spins zur Zählgröße des kleinsten.

**L5 Katalog.** Kein Treffer bei zehn Zielen (Schwelle 0,05 %); am nächsten β(3) = 0,523123 an π/6 (0,09 %), γ_L(2) an √(5/2) (0,18 %),
γ_L(3) an 7/4 (0,20 %). Kontrolle: 1 Treffer bei 60 verschobenen Zielen. Kein Hinweis.

**L6 Nähe zu ½ ln 3.** Die Stufe k_max = 10 (Spins bis 5) liegt 7,2·10⁻⁶ unter ½ ln 3. Bei einem Stufenabstand von rund 9·10⁻⁵ an dieser
Stelle ist das Zufallsmaß 0,17: kein Gewicht. Die Nähe von Zählpostulat und ½ ln 3 bleibt nachträglich (H271, H316).

## Lesart
- **Was die Leiter sagt:** β_sym ist im Zählpostulat keine Geschwindigkeit, die jemand hält, sondern die Summe der Beiträge aller Spins über
  dem kleinsten. „β fällt auf 0“ heißt „nur Spin ½ zählt“; „β steigt“ hieße mehr Gewicht je Spin (H316: Gewicht g statt 2).
- **Nachträglich (zählt nicht):** Mit nur dem kleinsten Spin ist Ω_m = β² = 0. Das passt zur Aussage des Autors vom 25.11., dass es auf
  HS(0)/HS(1) noch keine Masse im strengeren Sinn gibt, ist aber keine Zuordnung von Spins zu Stufen des Turms (L3 trägt sie nicht).
- **Keine Lesart als Leiter** der Frames oder der HS-Stufen. Kein Folgetest vorgeschlagen.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| Leiter β(k_max), geometrischer Zulauf mit Grenzverhältnis 2^(−γ_L/√3) | **hergeleitet** aus dem Zählpostulat |
| R ↔ nur j = ½; keine Zählregel für P und T | **hergeleitet** (R steht sinngemäß im Hauptkorpus) |
| Abschneidung bei j_max | Rechenhilfe, **nicht im Bestand** |
| Fenster ab k_max = 9; m_τ-Bereich k_max = 9 bis 12; Nähe von k_max = 10 zu ½ ln 3 | **nachträglich**, ohne Gewicht |
| Zählpostulat, H102 | **gesetzt** (unverändert) |

## Bilanz (Fortschreibung H311 bis H320)
Nichts gesetzt, nichts gewandert. H319, H320 und H321 zusammen: c ist frame-fest; die Grenzfälle sind verstanden; ein Halte-Gesetz steht
weder im Bestand noch in D_θ; die Spin-Leiter trägt keine weitere Struktur. Der Strang „Grund für β_sym“ ist aus dieser Richtung
ausgeschöpft und bleibt angehalten. Offen wie zuvor: Casimir-Fläche und Gewicht 2 (Register) oder lichtartige Mode, Tiefe ½ ln 3 und
Faktor i (Alternativlesart).

## Nummern
H321, k545, k545b. Nächste freie Nummern in diesem Thread: k546 bis k549; H322 und k550 ff. sind an den Thread „Zeitrichtung aus dem ersten
Stoß“ vergeben. Nächste freie H-Nummer nach Abgleich: H323.
