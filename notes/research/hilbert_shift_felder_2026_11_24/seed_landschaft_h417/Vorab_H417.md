# H417 · Ist unser Seed einer von vielen? Diskrete Landschaft der Seeds und was unseren auszeichnet. Vorab

04.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, 04.12.2026: „jetzt müssen wir uns nochmal die quellen zur
multiversentheorie annehmen, diesen seed den wir da haben, könnte nur eine der möglichen startkonfigurationen sein, die die natur hätte
nehmen können“. Quellen dazu: `Quellen_Multiversum.md` in diesem Ordner. Abgrenzung: H416 (anderer Strang) prüft Selbststabilisierung als
dynamisches Prinzip; H417 zählt nur die diskreten Alternativen und prüft statische Kriterien, keine Dynamik.
Hypothese, Kriterium und Urteil schreibt das starke Modell; Rechnung und Gegenprobe macht das kleine Modell.

## Ausgangslage
- Seed-Liste nach H415: 7 Zahlen (Z1 β_sym, Z2 K = ⅔, Z3 φ, Z4 λ = ⅔, Z5 a₀ = 30°, Z6 m_τ, Z7 Δm²₃₁), 2 Bits (B1 Ebene,
  B2 Zweig δ_CP), 9 Setzungen (S1, S2, S3, S4, S6, S8, S9, S10, S11). Seit H406 fanden Angriffe auf einzelne Einträge nur Umbenennungen.
- Die Multiversen-Literatur kennt drei Antworten auf „warum dieser Seed“: (a) ein fehlendes Prinzip legt ihn fest; (b) er ist eine
  Anfangsbedingung, und es gibt viele Gebiete/Zweige mit anderen Werten (Landschaft, ewige Inflation, Everett); (c) Auswahl, weil nur
  bestimmte Werte Beobachter erlauben (Weinberg 1987 für Λ, Hogan 2000 und Jaffe–Jenkins–Kimchi 2009 für Massen) oder weil sie sich
  besser vermehren (Smolin). In allen Bildern ist die erste Frage dieselbe: Wie groß ist die Menge der möglichen Seeds, und wie viele
  davon sind physikalisch verschieden?
- In unserem Modell lässt der Bestand an mehreren Stellen eine diskrete Wahl offen, die Daten treffen sie (H347, H392). Das ist die
  natürliche „Landschaft“ des Modells. Die Zahlen Z3, Z6, Z7 sind reine Messzahlen; sie bleiben hier fest (Landschaft nur diskret).

## Hypothese
Der Bestand lässt eine endliche Landschaft diskreter Seeds zu, die physikalisch verschiedene Welten geben, und unser Seed ist darunter
**ohne Messdaten** ausgezeichnet: Er ist (bis auf Schreibweisen) der einzige, der ein datenfreies Kriterium der Materiefähigkeit erfüllt.
Dann folgten die betroffenen Bits/Setzungen aus diesem Kriterium, und die Seed-Liste würde kürzer.

## Landschaft L (vor der Rechnung festgelegt)
Jede Konfiguration ist ein Tupel aus diesen Wahlen, alle übrigen Einträge wie im Register (β_sym, φ, λ = ⅔, a₀ = 30°, m_τ, Δm²₃₁):
| Achse | Werte | Unser Seed | Herkunft der Wahl |
|---|---|---|---|
| D1 Kernwinkel θ | 0° (K = ⅓), 45° (K = ⅔) | 45° | H392: unter D4 sind nur 0° und 45° stationär; K = 1/(3 cos²θ) (H379) |
| D2 Baumzuordnung | Im-Sektor π/12, Re-Sektor π/6 / vertauscht | Im π/12, Re π/6 | S3 |
| D3 Versatz im Im-Sektor | π/12 − φ / π/12 + φ | − | S3 (gemeinsamer Versatz) |
| D4 Versatz im Re-Sektor | π/6 − φ / π/6 + φ | − | S11 (H245) |
| D5 Ebene | an / aus | an | B1 |
| D6 Zweig | s_b = +1 / −1 (mit a → 180° − a) | Register | B2 |
| D7 Lage | s = +1 / −1 | +1 | S4 ⇔ SÂ |
| D8 Kante | −1 / +1 | −1 | H263 (nach H347 Schreibweise) |

Das sind 2⁸ = 256 Konfigurationen. Gerechnet wird mit dem Register-Modell k525 (`k525_modell.py`, unverändert importiert): geladene
Leptonen aus der Brannen-Form am Im-Winkel, Skala m_τ = schwerstes geladenes Lepton; Neutrinos aus N̂ bzw. h227 am Re-Winkel, Skala
Δm²₃₁; Mischung aus `full_model` mit den Massen der jeweiligen Konfiguration. Wo der Massenfit des Mischungsmodells scheitert,
wird das notiert und die Konfiguration nur über Massen bewertet.

## Kriterien (vor der Rechnung)
1. **Physikalisch verschieden:** zwei Konfigurationen sind gleich, wenn ihr Beobachtungsvektor (m_e, m_μ, m_τ; m₁, m₂, m₃;
   sin²θ₁₂, sin²θ₁₃, sin²θ₂₃, δ_CP mod Konvention) auf 6 relative Stellen übereinstimmt. N_phys = Zahl der Klassen.
2. **F0 materiefähig im Modell (datenfrei, keine äußere Zahl):** drei geladene Massen > 0 und paarweise verschieden (relativer Abstand
   > 10⁻³), N̂ reell (b² ≥ 0), drei Neutrinomassen paarweise verschieden, Mischungsmatrix nicht trivial (alle drei Winkel > 10⁻⁴).
3. **F1 anthropische Schwelle (äußere Messzahl, Hogan 2000):** leichtestes geladenes Lepton m_ℓ < m_n − m_p = 1,2933 MeV (sonst fängt
   der Wasserstoff sein Elektron ein und wird zum Neutron). Diese Zahl kommt nicht aus dem Modell; F1 senkt daher keinen Eintrag.
4. **F2 Daten:** χ² gegen m_e, m_μ, sin²θ₁₂, sin²θ₁₃, sin²θ₂₃ (Werte wie k574).

## Urteil (vor der Rechnung festgelegt)
- **trägt:** N_phys ≥ 2, unsere Klasse erfüllt F0, und **keine** andere Klasse erfüllt F0. Dann sind die betroffenen Achsen hergeleitet
  (aus F0), die Seed-Liste sinkt um die betroffenen Einträge (Prüfung, dass F0 selbst kein neuer Eintrag ist).
- **trägt teilweise:** N_phys ≥ 2, unsere Klasse erfüllt F0, aber auch andere. Dann ist unser Seed „einer von vielen“ im Sinn von (b)/(c);
  Auswahl nur durch F1 oder F2. Zahl der Einträge gleich. Es wird berichtet, wie viele Klassen F0, F0 ∧ F1 und F2 (χ² < 11,07, 5 FG,
  95 %) bestehen.
- **widerlegt:** N_phys = 1 (alle Wahlen sind Schreibweisen, die Landschaft hat nur einen Punkt), oder unsere Klasse verfehlt F0.

## Welcher Eintrag könnte sinken
B1, B2, S3 (Baumzuordnung, Versatzvorzeichen), S4, S11 und der Kernwinkel-Teil von Z2, je nachdem welche Achsen F0 allein festlegt.

## Vorab-Erwartung (nicht blind, auf Papier)
- D1 = 0° gibt K = ⅓, Gewicht √(6K − 2) = 0: drei gleiche Massen, F0 verfehlt. Das ist analytisch klar, also nicht blind.
- D8 und D7 sind nach H347 Schreibweisen von (λ, a); sie sollten die Klassen nicht vermehren.
- Offen vor der Rechnung: ob vertauschte Bäume (geladene Leptonen bei π/6 ± φ) und die Versatzvorzeichen F0 bestehen und F1 erfüllen.
  Erwartet wird „trägt teilweise“: mehrere materiefähige Klassen, Auswahl erst durch Daten. Das ist eine Erwartung, keine Rechnung.

## Vorwissen geprüft
- Seed-Liste `notes/research/Seed_Liste.md` (Stand H415).
- H347 (`rueckwaerts_seed_h347/`, k574): Bits Ebene und Zweig von Daten verlangt; s, Kante, s_b Schreibweisen von (λ, a).
- H357 (`ordnung_bit_h357/`): Ordnung folgt; invertiert nur nahe δ = 60°, 180°, 300°.
- H379, H380, H392: K = ⅔ ⇔ θ = 45°; D4-stationär nur 0° und 45°.
- H245, H273, H378: Zweig π/6 − φ aus S11 mit S3; freie Sektoren driften zu π/12, π/6; gemeinsamer Versatz gesetzt.
- H293/H295/H298–H300: Lage ⇔ SÂ, Bestand wählt nicht.
- Im Repo keine frühere Notiz zu Multiversum, Landschaft oder anthropischer Auswahl (Suche nach multivers, anthrop, landscape, tegmark,
  smolin, everett in `notes/`, `wiki/`, `paper/`; nur Treffer zu „Anthropic“ als Firma).

## Werkzeuge
Hauptrechnung Python (`k647_landschaft_h417.py`, Ausgabe `k647_out.txt`), Gegenprobe Wolfram Language (`k647b_gegenprobe.wl`,
Ausgabe `k647b_out.txt`) für die Massen aller Klassen (exakt aus der Brannen-Form). Qiskit ist für diese Zählung nicht geeignet
(keine Schaltung). Nummern: H417 (H416 vergibt der parallele Strang), k647 (k644–k646 für den parallelen Strang freigelassen).
