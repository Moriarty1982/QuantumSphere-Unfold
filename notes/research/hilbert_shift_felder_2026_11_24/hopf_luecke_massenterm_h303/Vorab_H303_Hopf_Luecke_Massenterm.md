# Vorab-Notiz H303 (k520): Ist die Hopf-Lücke ein Massenterm eines in der Tiefe rotierenden Feldes?

Stand 30.11.2026, vor der Rechnung. Anlass: Entscheidung des Autors zur Weggabel aus H301 („C dann B“); C war H302 (widerlegt), B ist
dieser Test. Bezug: OP1; H301 (Modell K), k245 (Hopf-Lücke als Nullpunkt der Fläche), H288 (−G² = 2C + ¼), H296 (Feldregel und Feldtensor).
Nummern H303 und k520 gegen `main` und die offenen PRs (#512, #514) geprüft: frei.

**Zum großen Teil nicht blind.** Beim Entwurf habe ich auf Papier gesehen: (i) die Zerlegung a(j)² = (j + ½)² − ¼; (ii) dass ein
Kondensat mit Phasengradient q längs einer Raumrichtung statische Lösungen mit Abfallrate κ² = m_h² − (2q)² hat (noch nicht nachgerechnet);
(iii) die erste Ordnung 2 − γ_L(μ) ≈ μ² (7 − 8 ln 2)/3 der Familie unten; (iv) den Wert bei μ = ½, weil er die bekannte Zahl 2 − γ_L ist.
Blind sind die Kurve γ_L(μ) jenseits der ersten Ordnung, die Liste Q und die Zufallskontrolle. Meine Erwartung vorab: „trägt teilweise“.

## Frage
In Modell K (H301) dreht ein komplexes Feld seine Phase in der Zeit, und mit c_s = β_sym gilt exakt m₀²/ω² = 2 − γ_L; der Hopf-Wert
γ_L = 2 ist der masselose Fall. In k245 ist γ_L = 2 der Fall des glatten Flächenspektrums j + ½ in der Zählgleichung, und das exakte
Spektrum √(j(j+1)) gibt 1,8647. Liegt die Drehung nicht in der Zeit, sondern in der inneren Tiefe s der Feldregel ψ′ = uψ:
1. Hat die Zählgleichung einen Term, der wie ein Massenterm eines rotierenden Feldes wirkt?
2. Folgt daraus 2 − γ_L (oder β_sym) ohne neue Eingabe?

## Vorwissen geprüft
- **k245** (`notes/research/hopf_gap_2026_11_23/`): Zählgleichung Σ_j g e^{−2πγ a(j)} = 1; M alle j ≥ ½ mit g = 2, T nur j = ½. Spektrum
  j + ½ gibt γ_L = 2 exakt, j gibt log₂ 3, √(j(j+1)) gibt 1,864700. Abstand der Spektren 1/(8j) − …; Lesart „Quantenkorrektur“, ungeprüft.
- **H104** (`predictions/Ergebnis_H104_Zaehlregel_Flaechenspektren.md`): 253 Regelpaare gezählt; nur das exakte Spektrum trifft die Daten.
- **H288** (`eingabe_halb_h288/`): G = −L(e₈)(½ + J); −G² = 2C + ¼, |G| = j + ½ („glatt gegen Casimir = Dirac- gegen Laplace-artig“,
  nachträglich). Die glatte Fläche zu nehmen wäre ein anderes Postulat (K3 nicht erfüllt). k396: glatte Zählregel gibt γ = 2.
- **H270/H274:** Spektralversatz ½, J = −G² − 5/4 gesetzt.
- **H296, H284–H287:** Feldregel ψ′ = uψ, u² = ¼(E² − B²); u² > 0 Schub, u² < 0 Drehung, u² = 0 Scherung (Setzung, fünfmal umbenannt).
- **H301** (`higgs_ablesung_h301/`): Modell K, Dispersion (ω² − k² − 2A)(ω² − k²) = 4ω_rot² ω² mit A = λ₀v²; Landau-Geschwindigkeit = c_s.
- r63, v4.10.0-r09, r67 (Zählpostulat): Gewicht 2 je Spin aus Robertson-Sättigung; Grund der Zählregel offen.
- Suche nach „Landau“, „Suprastrom“, „Massenterm“ der Zählgleichung in `notes/research/`, `wiki/`: keine weitere Fundstelle.

## Werkzeugwahl
Python (sympy für die Dispersion, mpmath für die Zählgleichung mit 30 Stellen), Gegenprobe Wolfram Language (eigene Herleitung der
Abfallrate, NSum/FindRoot). Qiskit nicht eingesetzt (keine Schaltung). Kein RUN_TAPE betroffen.

## Aufbau
### Teil A: Struktur (nicht blind)
- A1: a(j)² = (j + ½)² − ¼, mit n = j + ½ = |G| (H288).
- A2: Modell K mit Phasengradient q längs einer Raumrichtung s statt Drehung in der Zeit: Φ = (v/√2) e^{iqs}. Hintergrundgleichung,
  Dispersion der Schwankungen, statische Lösungen e^{−κs}. Behauptung: κ² = m_h² − (2q)² mit m_h² = 2λ₀v², und Schallgeschwindigkeit
  längs s: c_∥² = κ²/m_h².
- A3: Wörterbuch D3: m_h = j + ½, 2q = ½. Dann κ = a(j) und c_∥² = j(j+1)/(j + ½)². Lage der Mode j = 0 (κ = 0).
- A4: Vergleich mit dem Wörterbuch D1 aus H301 (Drehung in der Zeit, m₀²/ω² = 2 − γ_L): Welcher Fall ist jeweils der Hopf-Wert?

### Teil B: Zahlen (blind bis auf die genannten Punkte)
- B1: Familie a_μ(j) = √((j + ½)² − μ²), μ ∈ [0; ½], Zählregel wie im Bestand. γ_L(μ); Prüfung, ob 2 − γ_L(μ) = μ²/Ω² mit einem von μ
  unabhängigen Ω² gilt (in Modell K ist die Beziehung exakt linear). Ω²(½) gegen die vorab feste Liste des Bestands:
  1, ¾, 2, 3/2, 3, γ_L, 1/β², 4/3, 1/(1 − β²), 3/(7 − 8 ln 2) (erste Ordnung). Fenster: γ_L auf ±0,003 (m_W-Fenster aus k245).
- B2: Liste Q, Mittel über die Gewichte p_j = 2 e^{−2πγ_M a(j)} (Summe 1) des exakten Spektrums: Q1 = ⟨c_∥²⟩, Q2 = ⟨c_∥⟩,
  Q3 = ⟨1/(2j+1)⟩, Q4 = ⟨2j+1⟩, Q5 = ⟨a⟩, Q6 = ⟨j + ½⟩, Q7 = ⟨a⟩/⟨j + ½⟩, Q8 = Q5/a(½), Q9 = Q6/1. Ziele: β, β², 1/β, γ, γ_L, 1/γ_L,
  2 − γ_L, η, 2η. Treffer heißt relative Abweichung unter 10⁻³.
- B3 (Kontrolle): dieselbe Liste Q gegen 2000 zufällige Zielsätze (β′ gleichverteilt in [0,30; 0,80], daraus dieselben neun Ziele);
  Anteil der β′ mit mindestens einem Treffer.

## Entscheidungskriterium (vor der Rechnung)
- **trägt:** A2 und A3 gelten exakt, und B1 oder B2 liefert γ_L im Fenster beziehungsweise einen Treffer, der aus dem Wörterbuch D3 folgt
  (nicht nur aus der Liste), ohne neue Eingabe; die Kontrolle B3 liegt unter 5 %.
- **trägt teilweise:** A2 und A3 gelten exakt (die −¼ ist die Wirkung einer Drehung in der Tiefe), aber keine Zahl folgt ohne neue Setzung.
- **widerlegt:** A2 gilt nicht in der behaupteten Form, oder das Wörterbuch D3 widerspricht dem Bestand.
Das Register wird in keinem Fall geändert; β_sym bleibt Zählpostulat. Keine neue Umbenennung von u² = 0. Am Ende steht eine Bilanz der
Setzungen für H301 bis H303.
