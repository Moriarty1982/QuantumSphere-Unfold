# Vorab-Notiz H628: Haben die Phasen der geladenen Leptonen und der Neutrinos dasselbe Defizit, und in welchem Maß gemessen?

**Stand:** 22.12.2026, vor der Rechnung festgelegt. Wahl des Autors vom 22.12.2026 (Karte „Gleiches Defizit bei δ_e und δ_ν“,
Vorschlag T-c der Bestandsaufnahme vom 21.12.2026).
Nummern: H628, k903 (gegen main 634c79b geprüft, keine offenen PRs), Runde voraussichtlich v5-r145.
Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche durch einen Subagenten (Sonnet, nur lesend);
Rechnung, Gegenprobe und Notizen durch Subagenten (Sonnet) und Wolfram.

**Blindheit (offen gesagt):** überwiegend nicht blind. Nicht blind: Teil a ganz (x, x_ν und der Abstand 1,78σ stehen in H213; „gleich
relativ zum Baumwert“ heißt x_ν = 2x und ist in H299 T6 mit −15σ ausgeschlossen; der Subagent hat x_ν/x = 1,096 ± 0,054 schon
überschlagen). Nicht blind in Teil b: die Lage der Kandidaten q = 1 (1,78σ), q = 2, q ≈ 1,042 (volles Modell, liegt am Rand des
1σ-Fensters), q = cosh η ≈ 1,197 und 2/√3 ≈ 1,155 gegen 1,096 ± 0,054; damit steht vor der Rechnung fest, dass b mit den heutigen Daten
keinen Kandidaten auszeichnen kann. Blind sind: die genauen Abstände in σ mit der nichtlinearen Ablesung, die Zufallskontrolle, die
Ergebnisse mit den alternativen Datensätzen (NuFIT ohne SK, JUNO), Teil c (Bestandsstellen) und Teil d (welche Genauigkeit trennt).

## Frage

Die Brannen-Phasen beider Lepton-Sektoren liegen unter ihren Baumwerten: δ_e = π/12 − x (Im-Sektor) und δ_ν = π/6 − x_ν (Re-Sektor).
Die Seed-Liste führt „gemeinsamer Versatz“ (x_ν = x = φ) als Setzung S3; gemessen ist das auf 1,78σ verträglich (H213). Die Idee T-c:
erzeugt ein gemeinsamer Abfluss beide Defizite, sollten sie in einem bestimmten Maß gleich sein. Geprüft wird, **in welchem Maß** (absolut,
relativ zum Baum, mit einem Frame-Faktor, im vollen Modell mit Störung P) die zwei Defizite gleich sind, ob die Daten ein Maß vor den
anderen auszeichnen, ob der Bestand einen Faktor zwischen den Sektoren trägt, und welche Messgenauigkeit die Maße trennt.

## Vorwissen geprüft

Suche (Subagent, 22.12.2026) über `notes/research/`, `predictions/`, die Schichtdateien, `wiki/`, `qam/recipes`.

- **H168** (bestätigt): c = 0/1 gibt die Bäume π/6 und π/12, gemeinsames x, −1,78σ. **H213** (trägt): x = 0,03957463 ± 0,00000626 (drei
  Polmassen frei), x_ν = 0,043359 ± 0,002128 (aus R = Δm²₂₁/Δm²₃₁, K = ⅔, normale Ordnung, Zweig π/6 − x), Abstand 1,78σ; **H214**: nur
  Polmassen zulässig. **H99**: δ_ν = δ_e + π/12, R-Vorhersage 0,030839, +1,80σ (NuFIT 6.1), nicht blind.
- **H299 T6** (widerlegt): „Re-Felder = Im-Ströme“ gäbe x_ν = 2φ, R bei −15σ. Das ist „gleiches relatives Defizit zum Baumwert“.
- **H235** (widerlegt): alternative Baummodelle x_ν = 0,0630, +9,2σ.
- **H495/H496**: mit K = ⅔ exakt ist φ = 0,0395773407 ± 7,8·10⁻⁷ (Z3); im vollen Modell (C + P) ist δ_e = 132,6377° statt 132,7324°
  und ρ = 0,9993004, das Defizit der ungestörten Koordinate gegen den Baum wäre dann etwa 0,04123. Welche der zwei Größen „das Defizit“
  ist, hat bisher kein Test gegen x_ν gehalten.
- **δ_ν ist nicht unabhängig gemessen:** gemessen ist nur R; x_ν folgt mit Brannen-Form für Neutrinos (H99, P1), K = ⅔ (Z2), normaler
  Ordnung (H357) und Zweigwahl (S11). Das Register setzt δ_ν = π/6 − φ.
- **Frames:** Polmassen sind invariant, die Ablesung ist eine Aussage in M (Frame-Werkzeug-Matrix). Die Maske (H45) gilt für
  Mischungswinkel; eine Übertragungsregel für δ zwischen Frames oder Sektoren steht nicht im Bestand (H166d: 0 von 24).
- **H622/H623**: ein Abflusskanal gibt nur Defizite, der Kanal selbst ist instabil; „Rest“ = 3φ − (π/4 − φ₁) = 0,0123761.
- Ein Verhältnis x_ν/x gegen eine feste Liste von Faktoren, das volle Modell gegen x_ν und eine Aussage, welche Genauigkeit die Maße
  trennt, wurden nicht gefunden. Der Strang φ ruht („offen lassen“); dieser Test ist die Wahl des Autors für T-c und nimmt den Strang
  nicht allgemein wieder auf.

## Aufbau (gesetzt, mit Herkunft)

- Brannen-Form √m_k = μ(1 + √2 cos(δ + 2πk/3)) in beiden Sektoren (K = ⅔, Z2; H99/P1), normale Ordnung, Zweige wie in H213.
- Eingaben: Polmassen m_e, m_μ, m_τ (PDG, wie H213); Datensatz D1 NuFIT 6.1 (mit SK, NO) Δm²₂₁ = 7,537(97)·10⁻⁵, Δm²₃₁ =
  2,511(21)·10⁻³ eV²; D2 NuFIT 6.1 ohne SK (Werte aus dem H99-Nachtrag im Repo); D3 wie D1 mit Δm²₂₁ = 7,50(12)·10⁻⁵ (JUNO, wie im
  Repo geführt). Maßgeblich ist D1.
- Defizite: x_A = π/12 − δ* mit K = ⅔ (Z3, φ); x_B aus dem freien Fit dreier Massen (H213); x_C = π/12 − δ_e des vollen Modells
  (`solve_charged`, k525, Klasse der Daten); x_ν aus R (nichtlinear invertiert, Fehler aus Monte Carlo mit fester Saat 628 und linear).
- Messgröße q_obs = x_ν/x_A mit σ_q.
- **Kandidatenliste für q = x_ν/x (16 Werte, fest):** 1 (S3); 2 (relativ zum Baum; ebenso „relativ zur Phase selbst“, das ist dieselbe
  Gleichung); x_C/x_A (volles Modell); Frame-Faktoren cosh η, 1/cosh η, γ_L, 1/γ_L, e^η, e^(−η), cosh²η = 1/(1 − β²), 1 + β²;
  Raten von G: 3/2, 3; Zahlen des Kerns und der Wand: √2, √3, 2/√3. η = artanh β_sym.

## Frame und Versatz

Rechen-Frame ist M (Ablesung der Polmassen und von R). Invariant: Polmassen, Δm², K, δ. Übersetzt wird nichts als Bestandsregel. Die
Möglichkeit, dass die zwei Sektoren ihr Defizit in verschiedenen Frames tragen, wird nicht nur behauptet, sondern gerechnet: das sind
die Kandidaten cosh η, γ_L, e^η, cosh²η und ihre Kehrwerte in der Liste (Faktoren der Frame-Werkzeug-Matrix zwischen R und M; zwischen
M und T gibt es keinen kinematischen Faktor).

## Kriterien

- **a (nicht blind, Kontrolle):** x_A, x_B, x_ν reproduzieren H213/H495 (x_ν auf 2·10⁻⁵, x auf 10⁻⁸); q = 1 liegt mit D1 bei 1,5 bis
  2,1σ, q = 2 ist mit mehr als 10σ ausgeschlossen.
- **b (Auszeichnung eines Maßes):** erfüllt, wenn mit D1 genau ein Kandidat q ≠ 1 innerhalb 1σ von q_obs liegt, q = 1 um mehr als 3σ
  ausgeschlossen ist und unter 20 000 zufälligen Listen (16 Werte, log-gleichverteilt in [½, 3], Saat 628) höchstens 5 % mindestens so
  viele Treffer innerhalb 1σ haben wie die feste Liste. Berichtet werden alle 16 Abstände in σ für D1, D2, D3 und für x_B, x_C als
  Nenner.
- **c (Bestand):** erfüllt, wenn eine Bestandsstelle einen Faktor zwischen den Defiziten der zwei Sektoren festlegt oder einen Abfluss
  führt, der beide Sektoren speist (Fundstellen mit Zitat).
- **d (Zusatz, kein Kriterium):** welche Genauigkeit von Δm²₂₁ und Δm²₃₁ trennt q = 1 von jedem anderen Kandidaten mit 3σ; Stand mit den
  JUNO-Zielen 0,3 % und 0,2 % nach sechs Jahren (arXiv:2204.13249; Zahlen aus dem Gedächtnis des Modells, nicht am Original geprüft);
  wie viele σ würde der heutige Zentralwert dann von q = 1 abweichen. Dazu die Modellunsicherheit: wie stark x_ν von K = ⅔ abhängt
  (dx_ν/dK bei festem R).

## Urteil nach Wortlaut

- **trägt:** b und c erfüllt. **trägt teilweise:** genau eines von b, c erfüllt.
- **widerlegt:** b und c nicht erfüllt und der Wortlaut von T-c („dasselbe relative Defizit“, q = 2) ist mit mehr als 5σ ausgeschlossen.
- **nur umbenannt:** b und c nicht erfüllt und q = 2 nicht ausgeschlossen.

**Erwartung (nicht blind):** a erfüllt; b nicht erfüllt, weil q = 1 nur bei etwa 1,8σ liegt (mit den heutigen Daten nicht erfüllbar);
c offen; Urteil voraussichtlich „widerlegt nach Wortlaut“, mit dem Zusatz, dass der gemeinsame absolute Versatz (S3) verträglich bleibt.

## Seed-Liste

Senken könnte der Test S3 (gemeinsamer Versatz der zwei Bäume) nur, wenn ein Maß aus dem Bestand folgt (c). Erwartet: Zahl gleich
(6 Zahlen, 1 Bit, 8 Setzungen).

## Werkzeuge

Python (mpmath/numpy, `k903_test_h628.py`, Ausgabe `k903_out.txt`), vorhandene Funktionen aus k426 (H213) und k525 wiederverwenden.
Gegenprobe in Wolfram Language (`k903b_gegenprobe.wl`: FindRoot für δ*, x_ν(R), die 16 Abstände, dx_ν/dK). Qiskit ist ungeeignet (keine
Schaltung). QAM-Akte mit höchstens 64 Vergleichswerten.
