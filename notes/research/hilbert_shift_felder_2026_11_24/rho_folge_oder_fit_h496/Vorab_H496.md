# Vorab-Notiz H496 · Ist ρ = 0,9993 im vollen Modell eine Folge oder eine angepasste Zahl?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (je Kriterium vermerkt). Anlass: Der Autor wählte am 06.12.2026 um
04:26 MEZ auf der Entscheidungskarte „ρ = 0,9993: Folge oder Fit? (H496)“. Hypothese, Kriterien, Vorwissen und Urteil: Fable. Rechnung,
Gegenprobe und Fundstellen: kleines Modell (Sonnet-Subagent), Python `k727_rho_folge_h496.py` → `k727_out.txt`, Wolfram
`k727b_gegenprobe.wl` → `k727b_out.txt`, Fundstellen `k727_fundstellen.md`.

## Frage
Im vollen Modell ist die Matrix der geladenen Leptonen M = C(ρ, δ_e) + P mit der Störung P (Stärke κ = λ·6√(2/3)·sin(x/2), Lage a,
Vorzeichen s). Der Code passt ρ und δ_e an die Massen an und findet ρ = 0,9993004, δ_e = 132,6377° (H495, Beobachtung). Die Seed-Liste
führt für die geladenen Leptonen aber nur Z2 (K = ⅔), Z3 (φ) und Z6 (Skala). Frage: Sind ρ und δ_e des vollen Modells aus Z2, Z3 und den
schon gezählten Setzungen (λ, a₀, Bit s) eindeutig bestimmt, oder braucht das volle Modell eine weitere angepasste Zahl?

## Vorwissen geprüft
- `notes/research/abhaengigkeiten_modellgroessen_k525/k525_modell.py`: `phi_from_masses` (φ an der ungestörten Form, ρ = 1),
  `solve_charged` (Fit von ρ und δ_e an zwei Massenverhältnisse), `full_model` (P aus λ, a₀, x, s).
- H272: Das charakteristische Polynom von C + s·P ist gerade in s; ρ = 0,9993004, δ_e = 132,6377° für beide Vorzeichen.
- H429: sechs exakte Lösungen bei ρ = 0,9993 (drei Z₃-Klassen von δ_e, gespiegelt), dazu Zweige mit ρ ≈ 1,05 und 2,1 bis 2,2; die Klasse
  ist rückwärts aus den Winkeln bestimmt.
- H208 (Kriterium „ρ = 1 ± 10⁻³“), H246 („Massen exakt nachgeführt, ρ = 0,999“): Zahl genannt, nicht bewertet.
- H471: K = ⅔ − N/(3·Spur²), K = ⅔ ⇔ lichtartig; H386: K = ⅔ aus S1 am Kern (Aussage über die ungestörte Form).
- H495 (`../abstand_zwei_neuntel_h495/`): ρ(t) − 1 und δ(t) für die Stärke t·P; ρ(t) − 1 ist überall negativ; `k726_fundstellen.md`.
- H347 (Seed-Liste, erster Stand): die Liste zählt K, φ und die Skala; ρ und δ_e des vollen Fits kommen nicht vor.
Eine Aussage, ob ρ und δ_e des vollen Modells aus den Seed-Einträgen folgen, steht nicht im Bestand.

## Aufbau
Lesart (L): Z2 und Z3 sind Aussagen über die gemessenen Massen, also über die Eigenwerte λ_j von M (√m_j ∝ |λ_j|): K = Σλ²/(Σλ)² = ⅔ und
Phase π/12 − φ aus m_e/m_μ. Dann sind die drei Massen aus Z2, Z3, Z6 festgelegt (Seed-Massen; m_τ = 1776,969 MeV), und ρ, δ_e sind die
Lösung von „M hat diese Eigenwerte“. Vermutung, von Fable vor der Rechnung auf Papier gebildet (nicht blind in der Größenordnung): Weil P
spurfrei ist und Spur(M²) = Spur(C²) + 2·Spur(CP) + Spur(P²) gilt, ist K = ⅔ für M gleichbedeutend mit ρ² = 1 − c·κ² mit einer festen
Zahl c aus den Spuren; mit c = ⅓ gäbe das ρ − 1 ≈ −κ²/6 ≈ −7,0·10⁻⁴.

## Kriterien
- **K0 (Kontrolle):** voller Fit an die gemessenen Massen gibt ρ = 0,9993004, δ_e = 132,6377° (Definitionen aus `k525_modell.py`/`k658`).
- **K1 (teilweise nicht blind): Identität für ρ.** Spur(P), Spur(CP), Spur(P²) exakt (sympy); Bedingung „K = ⅔ für M“ als geschlossene
  Gleichung in ρ, κ (und δ_e, a, falls sie eingehen); Vorzeichen der Eigenwerte prüfen (gilt √m_j ∝ λ_j ohne Betrag?). Vergleich der
  geschlossenen Form mit dem Fit an die Seed-Massen: Rest unter 10⁻¹².
- **K2 (blind): δ_e.** Mit den Seed-Massen (aus K = ⅔, φ, Skala) den vollen Fit lösen: ρ, δ_e. Gibt es für δ_e eine geschlossene Bedingung
  (über Spur(M³) oder det M)? Unterschied zum Fit an die gemessenen Massen und Einordnung gegen die Unsicherheit aus m_τ.
- **K3 (blind): Eindeutigkeit.** Alle Lösungen (ρ > 0, δ_e ∈ [0°, 360°)) zu den Seed-Massen; welche hängen stetig an t = 0 (Stärke t·P)
  mit ρ = 1; wie viele diskrete Wahlen bleiben außer der Z₃-Klasse aus H429 (dort schon als rückwärts bestimmt vermerkt) und der Spiegelung?
- **K4 (blind): Selbstbezug.** P hängt über x = φ selbst von Z3 ab. Prüfen, dass die Kette „φ aus den Seed-Massen an der ungestörten Form,
  P aus φ, (ρ, δ_e) aus den Seed-Massen“ ohne Zirkel schließt, und angeben, was sich ändert, wenn man stattdessen ρ = 1 festhält (Massen
  und K der gemessenen Größen, Verweis auf H495 C4).
- **K5 (Fundstellen):** Auf welche Matrix beziehen sich die Begründungen von Z2 im Bestand (H386 „K = ⅔ aus S1“, H379, H380, H471
  „lichtartig“): auf C allein oder auf die volle Matrix? Gilt die lichtartige Bedingung N = 0 aus H471 für M (rechnen: N für C allein bei
  ρ = 0,9993 und für M)?

## Entscheidung, vorab
- **trägt (Folge):** K1 gilt exakt, und nach K2 und K3 sind ρ und δ_e auf dem an t = 0 hängenden Zweig durch Z2, Z3 und die schon
  gezählten Setzungen eindeutig bestimmt, bis auf die in H429 schon vermerkte Klasse. Dann braucht das volle Modell keine weitere Zahl;
  die Seed-Liste bleibt gleich, mit dem Vermerk, dass Z2 und Z3 für die volle Matrix gelesen werden.
- **trägt teilweise:** ρ folgt (K1), aber δ_e oder die Wahl des Zweigs braucht eine weitere, bisher nicht vermerkte diskrete Wahl, oder
  die Begründungen von Z2 (K5) gelten nur für C allein, sodass die Lesart (L) eine Umdeutung von Z2 ist.
- **widerlegt (Fit):** ρ oder δ_e sind aus den Seed-Einträgen nicht bestimmt (zum Beispiel weil der Fit die gemessene Masse m_τ über
  Koide hinaus braucht), also fehlt eine stetige Zahl in der Seed-Liste.

## Folge, vorab festgelegt
Das Register bleibt unverändert. Bei „widerlegt“ würde ich dem Autor vorschlagen, die Seed-Liste um die fehlende Zahl zu ergänzen
(Entscheidung des Autors). Bei „trägt teilweise“ wird die Umdeutung oder die Wahl als Vermerk geführt. In keinem Fall sinkt die Zahl.

## Seed-Liste
Der Test kann keinen Eintrag senken (Stand 6 Zahlen, 1 Bit, 8 Setzungen). Er prüft, ob die Liste für das volle Modell vollständig ist;
die Zahl kann gleich bleiben oder steigen.
