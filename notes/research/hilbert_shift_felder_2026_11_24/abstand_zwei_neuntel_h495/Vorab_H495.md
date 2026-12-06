# Vorab-Notiz H495 · Kommt der Abstand der Lepton-Phase zu 2/9 aus einer bekannten Korrektur?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (je Kriterium vermerkt). Anlass: Der Autor wählte am 06.12.2026 um
04:08 MEZ auf der Entscheidungskarte „Abstand zu 2/9 erklären? (H495)“; die Karte nannte, dass der Test den ruhenden Strang zu φ berührt.
Hypothese, Kriterien, Vorwissen und Urteil: Fable. Rechnung, Gegenprobe und Fundstellen: kleines Modell (Sonnet-Subagent), Python
`k726_abstand_zwei_neuntel_h495.py` → `k726_out.txt`, Wolfram `k726b_gegenprobe.wl` → `k726b_out.txt`, Fundstellen `k726_fundstellen.md`.

## Frage
Bei exaktem K = ⅔ liegt die Phase der geladenen Leptonen bei δ* = 2/9 − 1,751·10⁻⁷ (H166a); „K = ⅔“ und „δ = 2/9“ zugleich gäben
m_μ/m_e = 206,770316 statt 206,7682827(46), relativ +9,8·10⁻⁶ (442σ). Frage: Gibt es eine bekannte Korrektur, aus der Standardphysik oder
aus dem Modell selbst, die diesen Abstand mit richtigem Vorzeichen und richtiger Größe liefert, ohne freien Parameter? Dann könnten der
Selbstbezug Φ_e = K (H494, G3) und Z2 zusammen gelten.

## Vorwissen geprüft
- H166 (`delta_h166/`): Zielwert δ* unter J; 442σ; der Abstand relativ 7,9·10⁻⁷ liegt zwischen (α/π)² und (α/π)³; exakt 2/9 kann kein
  polynomiales Potential geben; die Maske mit festem ε erzeugt die Phase aus keinem nativen Winkel, Form S lässt K und δ in jedem Frame
  gleich (H166d). Die Maske wird hier deshalb nicht noch einmal gerechnet.
- H154: Laufen der Massen an eine gemeinsame Skala ändert K um 1,2·10⁻³. H1: δ = 2/9 gilt nur bei Polmassen (Kalibrierung).
- H151: Die Koide-Verschiebung des Flusses hängt nicht mit 2/9 zusammen; 540 Vergleiche gegen 15 Setzungen, nicht auffällig.
- H429 (`versatz_brannen_h429/`, `k659`): Im vollen Modell ist die Massenmatrix C(ρ, δ_e) + P mit der Störung P; der Fit an die Massen gibt
  ρ = 0,999300 und δ_e = 132,6377° gegen den ungestörten Wert π/12 − φ + 120° = 132,7324°.
- k459, H170: „3δ = K“ ist ein Selbstbezug, der von den Daten nicht getrennt wird; φ bleibt Messzahl, Ruheregel.
- H494: G3 gibt m_τ = 1776,9665 MeV; Z3 ist bei exaktem K = ⅔ aus m_e/m_μ definiert.
- H213, H224: freie Amplitude a, x = 0,0395746 ± 0,0000063.
Nicht im Bestand gefunden: ein Vergleich des nötigen Abstands mit den Massen m_i(m_i) der Quantenelektrodynamik und die Frage, ob die Nähe
zu 2/9 im vollen Modell mit Störung P überhaupt besteht.

## Aufbau
Brannen-Form √m_j = A·(1 + √2·ρ·cos(δ + 2πj/3)), K = ⅔ ⇔ ρ = 1. Daten: m_e = 0,51099895 MeV, m_μ = 105,6583755 MeV (Verhältnis mit der
Unsicherheit aus H166a), m_τ = 1776,93 ± 0,09 MeV. Nötige Verschiebung: Δ = relative Änderung von m_μ/m_e, mit der ρ = 1 und δ = 2/9
zugleich exakt gelten (Sollwert +9,8·10⁻⁶), dazu die zugehörige Änderung von m_τ/m_μ.

Kandidaten, vorab festgelegt (keine weiteren nach Sicht der Zahlen):
- **C1** Massen m_i(m_i) der Quantenelektrodynamik statt Polmassen, eine Schleife (m(m) = M·(1 − α(m)/π), α laufend mit Elektron-Schleife).
- **C2** dasselbe mit dem Zwei-Schleifen-Term aus der Literatur (Quelle nennen; sonst als ungeprüft kennzeichnen und nur C1 werten).
- **C3** gemeinsame Skala (μ = m_e, m_μ, m_τ, M_Z), eine Schleife; erwartet groß (H154).
- **C4** Störung P des vollen Modells bei ungestörten Parametern ρ = 1 und δ_e = 2/9 (in der Klasse, die die Winkel wählen, H429):
  vorhergesagte Verhältnisse m_μ/m_e und m_τ/m_μ gegen die Messung.
- **C5** Störung P mit Stärke t·P, t ∈ [0, 1]: Gibt es ein t*, bei dem der Fit an die gemessenen Massen genau ρ = 1 und δ = 2/9 gibt?

## Kriterien
- **K0 (Kontrolle):** δ* = 0,2222220471 und 442σ aus H166a; Fit des vollen Modells ρ = 0,999300, δ_e = 132,6377° aus H429 (Definitionen
  aus `k525_modell.py`/`k658` wiederverwenden).
- **K1 (teilweise nicht blind):** für C1 bis C3 die relative Änderung von m_μ/m_e und von m_τ/m_μ gegenüber Polmassen, Vorzeichen und
  Verhältnis zum Sollwert; dazu δ* und K, wenn man die Beziehungen auf diese Massen anwendet. Von Fable beim Schreiben überschlagen: C1
  gibt etwa −1,9·10⁻⁵ (falsches Vorzeichen). Blind: C2, die genauen Werte, m_τ/m_μ.
- **K2 (blind):** C4: Abstand der Vorhersage von der Messung in σ für m_μ/m_e und m_τ; dazu die drei Varianten „ρ = 1 fest, δ frei“,
  „δ = 2/9 fest, ρ frei“ und „beide frei“ (Fit), je mit ρ, δ, m_τ.
- **K3 (blind):** C5: Kurven ρ_fit(t) und δ_fit(t); Wert t*, falls vorhanden, und ob ρ(t*) = 1 dort zugleich gilt (Rest angeben).
- **K4 (Fundstellen):** Wie führt der Bestand Z2 (K = ⅔) und Z3 (φ) im vollen Modell: sind beide an der ungestörten Form definiert,
  während der volle Fit ρ und δ_e freigibt? Ist ρ = 0,9993 irgendwo als Abweichung von K = ⅔ vermerkt? Welche Größe des Registers hängt an
  welcher Fassung?

## Entscheidung, vorab
- **trägt:** ein Kandidat ohne freien Parameter (C1, C2 oder C4) liefert die nötige Verschiebung von m_μ/m_e mit richtigem Vorzeichen und
  auf 10 % genau, und m_τ bleibt innerhalb 2σ.
- **trägt teilweise:** ein Kandidat hat richtiges Vorzeichen und trifft die Größe bis auf einen Faktor 3, oder C5 hat ein t* mit ρ = 1
  und δ = 2/9 zugleich (dann wäre die Stärke rückwärts bestimmt, keine Herleitung).
- **widerlegt:** kein Kandidat hat richtiges Vorzeichen und passende Größe (Faktor 3), und C5 hat kein gemeinsames t*.
Unabhängig vom Urteil wird berichtet, ob die Nähe von δ zu 2/9 im vollen Modell (mit P) überhaupt besteht.

## Folge, vorab festgelegt
Das Register bleibt unverändert, φ bleibt Messzahl, solange das Urteil nicht „trägt“ ist. Bei „trägt“ wäre die Bindung Φ_e = K mit Z2
verträglich, aber noch nicht hergeleitet; ob daraus ein neuer Test für die Streichung von Z3 wird, entscheidet der Autor. Ein Treffer in
C5 zählt nicht als Herleitung.

## Seed-Liste
Der Test kann keinen Eintrag senken (Stand 6 Zahlen, 1 Bit, 8 Setzungen); er klärt nur, ob ein späterer Test an Z3 möglich ist.
