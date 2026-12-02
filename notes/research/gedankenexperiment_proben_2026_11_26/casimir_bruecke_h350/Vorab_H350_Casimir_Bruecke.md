# Vorab-Notiz H350 (k577): Casimir-Brücke an der Naht – Planck-Spalt (H304) und Masse aus M (H301) zugleich

Stand 02.12.2026, vor der Rechnung. **Teilweise nicht blind** (siehe unten). Anlass: Idee I8 (Autor 02.12.2026, 09:17–09:25 MEZ): Casimir-Brücke an der
Naht der verklebten x³-Lichtlinie, von innen gelesen als Austauschterm der zwei Arme; Skala: „wie die planck länge aus dem bruch entstehen kann, haben
wir ja schon“ (gelesen als H304) und „1. + 3. könnten und müssten dann eigentlich gleichzeitig gelten“ (Spalt = Planck-Länge und Masse aus dem
Materie-Frame). Nummern: H350, k577 (gegen `main` und offene Thread-Zweige geprüft; H350 nur als Vorgriff in I8 genannt).

## Vorwissen geprüft
- **I8** (`../../v4_10_0_w1/Zurueckgestellte_Ideen.md`), **H349** (J = Dualitätsdrehung, w ↦ −1/w, Spinor-Klebung, antiperiodisch),
  Erkundung `naht_epsilon` (Enden per Schub bis ε ≈ e^(−2η) bei −P).
- **H304:** Planck-Länge je Frame aus der Zählung, Exponent ½: L1 (Entropie-Zelle) ℓ_T = √γ_L ℓ_M, L2 (kleinste Flächenlücke) ℓ_T = ℓ_M/√γ_L;
  R und P tragen keine Zählung.
- **H301:** rotierendes Kondensat in M: m₀²/ω² = 2 − γ_L (0,1353), Anregungslücke m_gap = 2ω cosh η mit tanh η = β_sym (m_gap/ω = 2,394); ω ohne
  absoluten Wert.
- **H348:** EC-Linie, einzige absolute Länge aus G (Planck). **H283, r56:** keine Länge aus dem Modell.
- **H344, r50/H120c:** Schranken für einen Zusatzterm: Cassini α² < 3,4·10⁻⁵; Vakuum-Kopplung g_m² ≲ 8,6·10⁻²⁷.
- Casimir-Effekt (nicht Casimir-Operator) im Bestand: keine Rechnung gefunden (Suche „Casimir-Effekt“, „Casimir effect“).

## Annahmen (gemeinsam, wie vom Autor verlangt)
(A1) Die Naht ist die Klebestelle M ↔ T durch J (H349). (A2) Der Spalt der Brücke ist eine Planck-Länge, und zwar in der Länge des Frames, von dessen
Seite man schaut (H304, beide Lesarten L1/L2). (A3) Das Feld im Spalt trägt die Masse aus M (H301; zwei Kandidaten: m₀ und m_gap). (A4) Austausch-
stärke = Überlapp über den Spalt, g² = e^(−2 m ε) (Yukawa-Faktor); masselos fiele er nur wie eine Potenz ab.

## Hypothese H350
(a) J ist auf der Sphäre eine Isometrie (Drehung um 180°); der Spalt ist von beiden Seiten gleich lang. Mit (A2) und H304 (ℓ_T ≠ ℓ_M) sind beide Seiten
nicht zugleich „eine Planck-Länge“; das ginge nur mit einem zusätzlichen Schub η = ¼ ln γ_L an der Naht, den J nicht enthält.
(b) Mit (A3)/(A4) ist g² = exp(−2 (m/ω) · ωℓ_P). Das Produkt ωℓ_P ist im Bestand nicht festgelegt. Mit der einzigen absoluten Wahl ω = 1/ℓ_P liegt g²
bei O(0,01–0,5) und damit Größenordnungen über Cassini; die Schranken verlangen ωℓ_P ≳ 14 (Cassini) bzw. ≳ 80 (r50) für m₀.

## Entscheidungskriterien (vor der Rechnung)
- **K-1:** Ist w ↦ −1/w eine Isometrie der runden Sphäre (Abstände vor/nach gleich, Matrix in PSU(2))? Ja ⇒ (a): Bedingung „Planck von beiden Seiten“
  nur mit zusätzlichem Schub; dessen η = ¼ ln γ_L wird angegeben.
- **K-2:** g² für ω = 1/ℓ (ℓ = ℓ_M, ℓ_T in L1 und L2) und m ∈ {m₀, m_gap}: liegt g² für alle acht Fälle über 3,4·10⁻⁵ ⇒ (b) trägt: die Kombination fällt
  ohne weitere Zutat. Nötiges ωℓ für beide Schranken wird angegeben.
- **K-3 (blind):** Liegt das nötige ωℓ (Cassini- bzw. r50-Schwelle) innerhalb 1 % an einer Zahl der festen Liste {ln(M_Pl/v) = 38,44; ln(M_Pl/m_e);
  ln(M_Pl/m_W); ½ ln(ℓ_Λ/ℓ_P) ≈ 70; 2π; 4π; γ_L; 1/β_sym}? Treffer nur als Hinweis (Look-elsewhere angeben).
- **Gesamturteil:** widerlegt, wenn K-1 ja und K-2 alle Fälle über der Schranke (die Kombination 1 + 3 gibt allein keinen zulässigen Austauschterm);
  trägt teilweise, wenn eine Variante unter der Cassini-Schranke liegt; trägt, wenn eine Variante ohne zusätzliche Setzung beide Schranken erfüllt.

## Was nicht blind ist
K-1 ist elementar (w ↦ −1/w ∈ PSU(2)). Die Größenordnung in K-2 ist im Kopf überschlagen (e^(−0,74) ≈ 0,48). Blind: die genauen acht Werte und K-3.

## Werkzeuge
Python (numpy/sympy, k577), Wolfram (k577b) symbolisch für K-1 und numerisch für K-2/K-3. Qiskit und HDL nicht einschlägig.
