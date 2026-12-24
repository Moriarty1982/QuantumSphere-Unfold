---
test: H652
blind: partial
not_blind: [Kriterium a (Handrechnung vor der Vorab-Notiz, Punkte 1 bis 3), die Aussage „keine Expansion“ (Punkt 5), die Erwartung „Sperre bleibt“ aus der Handskizze (Punkt 4), die Erwartung zu d aus der Vorwissen-Prüfung]
---
# Ergebnis H652 (k927): Die Sperre des OP5-Sonden-Laufs hängt nicht an „H ohne Kinetik“, aber der Grenzfall kleiner Trägheit ist nicht der Lauf aus H650

**Stand:** 24.12.2026. Vorab-Notiz `Vorab_H652_Kompensator_Kinetik.md` (Commit f5755f3, vor jeder Rechnung, unverändert).
Rechnung `k927_kompensator_kinetik.py` → `k927_out.txt`, `k927_daten.json`; Gegenprobe `k927b_gegenprobe.wl` →
`k927b_out.txt`; Wertevergleich `vergleich.json`; Bild `k927_bild.png`. Wahl des Autors vom 24.12.2026. Hypothese, Kriterien
und Urteil: Claude Fable 5.2; Rechnung, Gegenprobe und Bestandssuche: kleinere Modelle (Sonnet, Haiku).

## Urteil

**Trägt teilweise nach Wortlaut der Vorab-Regel (a und b erfüllt, c und d nicht erfüllt).** In der Sache: In keinem
gerechneten Lauf mit eigener Kinetik des Kompensators erreicht J null; die Sperre aus H650 braucht die Annahme „H ohne
Kinetik“ in diesen Läufen nicht. Ein Satz dazu fehlt. Der Lauf mit kleiner Trägheit μ geht aber nicht in den Lauf aus H650
über, und der Bestand legt die Kinetik nicht fest. Kein Mensch hat geprüft.

| Teil | Befund | Entscheidung |
|---|---|---|
| a | SymPy 14 PASS, 0 FAIL, alle Reste 0: Tr(X_{μν}X^{μν}) = −2a²\|n^i\|² Tr(Ḣ²)/N²; zeitartiges n ohne Raumanteil gibt null; Null-n mit N n⁰ = 1 gibt μ = κ_c² > 0. Mit P = μa³Ḣ/N: Ṗ = −N[2λ_H a³(H − Λ) + γρ]; g = ρ_vac/X⁰ + 1/(κX⁰³) − p_H/X⁰, p_H = μ Tr Ḣ²/(2N²) − λ_H Tr(H − Λ)²; Bilanz d(m_tot + E_H)/dt = −J̇/(κt³) + p_H J/t²; μ = 0 auf dem Minimum gibt g aus H650. Wolfram bestätigt unabhängig (dort ohne N-Gleichung und Konsistenz). Vorfaktoren und Vorzeichen wie in der Handrechnung | erfüllt (nicht blind) |
| b | Saat 650, dieselben 137 Starts wie k925, γ = 1, bis t = 8, exakte Integration ohne Näherung. Fertig bis t = 8: (½, 1) 61,3 %, (½, 0,01) 74,5 %, (½, 100) 75,2 %, (5, 1) 87,6 %. In keinem gerechneten Punkt eines Kern-Laufs J < 10⁻⁸. Kleinstes min J/J₀: 0,435; 0,814; 0,217; 0,815 | erfüllt (blind) |
| c | Fünf Starts mit größtem J₀, λ_H = ½, t = 1 und 2: größte relative Abweichung von J gegen H650 (c = 1) bei μ = 10⁻² 0,106, bei μ = 10⁻³ 0,114. Schwelle 10⁻² und „kleiner als bei 10⁻²“ beide verfehlt | **nicht erfüllt** (blind) |
| d | d1 nein, d2 nein. Der Bestand hat die Trägheit nur auf flacher, fester Raumzeit mit konstantem Null-n (`HC_Null_Axis_Action_Check.md`, `hc-dynamics-and-geometry.tex`); die Normierung von n ist ausdrücklich offen („the axis normalization must therefore accompany any physical coefficient identification“), ω_H² = 2λ_H/[κ²(n⁰)²] „not yet evaluated natively“. Der OP5-Parent enthält kein H | nicht erfüllt |

**Zu b (Einschränkungen, wichtig).** (i) Die Anteile „fertig“ hängen an der Zeitgrenze je Lauf und damit an der Maschine.
Gewertet ist der Lauf mit 150 s je Start. Ein erster Lauf mit 60 s brach beim Schreiben der Ausgabe ab; dort waren in
(½, 1) erst 46,0 % fertig, das wäre nach Wortlaut „nicht entschieden“ gewesen. Die Vorab-Notiz hat die Zeitgrenze nicht
festgelegt (Mangel). (ii) Die Einzelbahnen sind zu späten Zeiten nicht punktweise konvergiert: rtol 10⁻¹¹ gegen 10⁻⁹ an
je acht fertigen Läufen gibt in J bis 4,1·10⁻² ((½, 1)), 2,8·10⁻³ ((½, 0,01)), 1,6·10⁻² ((½, 100)), 4,7·10⁻⁵ ((5, 1))
relative Abweichung. Die Zahlen der Tabelle sind Statistik, keine Bahnwerte. Die Aussage „kein J < 10⁻⁸“ hat einen Abstand
von vielen Größenordnungen zu diesen Fehlern (kleinstes J/J₀ 0,217). (iii) Start 108 beginnt mit J₀ = 5,09·10⁻⁷, liegt
also von Anfang an unter 10⁻⁶; das ist kein Abfall im Lauf. (iv) Die nicht fertigen Läufe sind bis zu ihrem erreichten t
ausgewertet und zeigen ebenfalls kein J < 10⁻⁸.

## Was herauskam

1. **Der kinetische Term wirkt wie die Quartik.** g bekommt den Anteil −Tr P² t/(2μJ²), dieselbe Form c·t/J² wie in H650,
   nur mit einer Größe Tr P², die sich mit der Zeit ändert. In den Läufen fällt J weniger tief als befürchtet: der Median
   von min J/J₀ ist 0,77 ((½, 1)), 0,95 ((½, 0,01)), 0,45 ((½, 100)), 0,95 ((5, 1)).
2. **„H ohne Kinetik“ ist für zeitartiges n keine Setzung.** Zeigt n auf dem homogenen Zweig rein in Zeitrichtung, ist der
   Krümmungsterm identisch null, und H650 gilt unverändert. Der Bestand nennt n aber eine Null-Achse.
3. **Keine Expansion (angesagt).** a(8) < a(t₀) in allen fertigen Läufen, Median a(8)/a(t₀) 0,38 bis 0,39, bei μ = 100
   0,61 (dort Spanne 0,26 bis 0,67).
4. **Der Grenzfall μ → 0 ist nicht H650.** Bei μ = 10⁻² und 10⁻³ weicht J um etwa 11 % ab, ohne Besserung. Nachträglich
   (ohne Kriterium): μ = 10⁻⁵ 0,98; μ = 10⁻⁷ kein Lauf erreicht t = 1; μ = 10⁻⁹ 1,1·10⁻³. Der Start auf dem Minimum
   mit P = 0 regt die schnelle Schwingung des Kompensators an (Frequenz √(2λ_H/μ) gegen die Drehrate der Sonde); eine
   Erklärung des Verlaufs ist nicht geprüft. Die Elimination in H650 ist damit als Grenzwert der dynamischen Gleichung auf
   diesem Start nicht belegt.
5. **Rand-Konfigurationen (ohne Wertung, Zeitgrenze 6 s).** (−½, 1), (½, −1): 0 von 137 fertig; (−½, −1): 7 von 137;
   (½, 1) mit Start H = P = 0: 25 von 137. Auch dort nirgends J < 10⁻⁸; J am Ende der nicht fertigen Läufe im Median
   2 bis 3·10⁻³. Über die Sperre bei falschem Vorzeichen sagt das nichts Belastbares.
6. **Bestand.** Nächste Stellen: `analysis/HC_Null_Axis_Action_Check.md` Abschnitte 2 und 4 (L_HC = κ² Tr(T²)(n·∂h)²/2,
   I_h = C(n⁰)², Gl. 7 mit ω_H), `v470/10_sphaera_and_physics.tex` (n „the distinguished null-axis direction“, κ nur reell),
   `analysis/OP5_Exact_Closure_And_Geometric_Connection.md` Z. 28 („If H_C is an independent field, its Euler equation
   includes its kinetic, probe and potential sources“). Keine Stelle auf einem kosmologischen Zweig.

## Berichtigungen zur Vorab-Notiz
- **Punkt 1, Spannungstensor:** „∝ n_μ n_ν“ war falsch. Für das homogene Profil ist T = diag(ρ, −ρ, ρ, ρ) (eine Achse mit
  Druck −ρ, zwei mit +ρ) mit ρ = κ_c² Tr Ḣ²/2. Der mittlere Druck ist ρ/3; das gesetzte isotrope L_H hat den Druck ρ.
  Die Laufgleichungen folgen aus L_H und ändern sich nicht; die Setzung „isotroper Anteil“ ist damit gröber als angegeben:
  sie ersetzt den mittleren Druck ρ/3 durch ρ.
- **Punkt 4, Skizze:** γ tr(ρH) in m_tot kann selbst von der Ordnung 1/J werden (H wächst wie ∫ P t/(μJ)). Die Skizze ist
  kein Beweis; ob J für alle Starts und Zeiten von null wegbleibt, ist offen.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (zwei Werkzeuge):** die Tensorrechnung, die Gleichungen mit Kinetik, die Bilanz, der formale Grenzfall μ = 0.
- **Numerisch belegt, nicht bewiesen:** kein J < 10⁻⁸ in den Kern-Läufen bis t = 8.
- **Gesetzt:** M → M + γH im OP5-Parent, γ, λ_H, μ, Λ = 0, Richtung und Normierung von n, der isotrope kinetische Term,
  Start auf dem Minimum mit P = 0, die Ablesung a³ = J/t.
- **Nachträglich:** die Werte zu μ = 10⁻⁵, 10⁻⁷, 10⁻⁹; die Zeitgrenze 150 s; der Spannungstensor.

## Kontrollen und Grenzen
- Wolfram: 17 von 18 Wertepaaren J(t) gleich (Starts 37, 123, 74; (½, 1) und (5, 1); t = 0,6, 1, 2; Toleranz relativ
  10⁻⁷, absolut 10⁻⁹). 1 FAIL bleibt stehen (`P2_A_J2`, relativ 2,2·10⁻⁷). NDSolve lief in die Zeitgrenze des Werkzeugs;
  gerechnet ist mit einem eigenen Runge-Kutta-Verfahren 8. Ordnung mit fester Schrittweite. Die Werte in `k927b_out.txt`
  sind von Hand übertragen; die Sammelfunktion am Ende des Skripts lief nicht am Stück.
- Gerechnet im exakten invarianten Unterraum (Dimension 8 für 26 Starts, 12 für 111) statt in 16 Dimensionen; gegen volle
  Matrizen bei t = 0,6 auf 8·10⁻¹⁰ gleich. Keine Umparametrisierung der Zeit.
- Bilanz in Integralform: Median der relativen Abweichung 3·10⁻⁶ bis 6·10⁻⁵, größte 2,0·10⁻³.
- Rechenzeit des großen Laufs 61 Minuten statt der vorgesehenen 25.
- t = 8 statt 32 wie in H650; ein Start und eine Wahl für Λ; kein Lauf mit dem anisotropen Spannungstensor.
- d ruht auf einer Suche; nicht vollständig gelesen: die meisten `analysis/HC_*`-Dateien, `wiki/`, `thm:master-field-equation`.

## Folgen
- Die Sperre aus H650 ist in den Läufen robust gegen eine eigene Trägheit des Kompensators. Für OP5 ändert das nichts
  Wesentliches: keine Expansion, kein Wert für Λ, die Kopplung des Kompensators an den OP5-Parent bleibt gesetzt.
- Offen und prüfbar: ein Satz zur Sperre mit Kinetik; der Lauf mit dem tatsächlichen Spannungstensor (mittlerer Druck ρ/3,
  dann ρ_H ∝ a⁻⁴ statt a⁻⁶); der Grenzfall μ → 0 mit einem Start ohne angeregte Schwingung.

## Frame und Werkzeuge
Sonden-Raum des OP5-Vergleichslaufs, t = Eigenzeit X⁰, Konvention F nicht berührt, nichts übersetzt. SymPy und Wolfram für
Variation und Tensorrechnung, Python mit C-Integrator (DOP853) für die Läufe, Wolfram für Wertepaare. Qiskit nicht nötig.

## Seed-Liste und Status
**Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen)**; kein Eintrag berührt. Register v5.16.0 unverändert. Kein Wert für Λ.
OP1 bis OP5 offen.

## Nachtrag vom 24.12.2026 (Präzisierung, Urteil unverändert)
1. **Abbruch per Hochrechnung.** Viele „nicht fertige“ Läufe wurden schon nach 1,5 s beendet, weil die hochgerechnete
   Rechenzeit über dem Doppelten der Zeitgrenze lag (in (½, 1) alle 53, in den Rand-Konfigurationen alle). Die Anteile
   „fertig“ hängen also auch an dieser Heuristik, und „ausgewertet bis zum erreichten t“ reicht bei diesen Läufen oft nur
   bis t ≈ 0,5 bis 3. Die Aussage „kein J < 10⁻⁸“ gilt für die gerechneten Punkte, nicht für diese Läufe bis t = 8.
2. **Tr P² an den Minima von J** (Bericht aus der Vorab-Notiz, oben ausgelassen): an frühen flachen Minima, wo P ≈ 0 ist,
   bis 2,5·10⁻²⁸; an Minima mit J < J₀/2 mindestens 0,24 ((½, 1)) und 2,4 ((½, 100)), in den anderen zwei
   Kern-Konfigurationen gibt es keine solchen Minima. Die Voraussetzung Tr P² ≠ 0 der Skizze ist an den tiefen Minima erfüllt.
3. **Kleine μ (nachträglich, außerhalb der Kriterien, nicht gespeichert).** Eine Nachrechnung an Start 37 bei μ = 10⁻⁷
   (Zeitgrenze 20 s): J fällt von 0,0135 auf etwa 10⁻⁵ (rtol 10⁻¹⁰, t ≈ 0,978) bzw. 7·10⁻⁵ (rtol 10⁻¹², t ≈ 0,963), mit
   max |H| von 10⁵ bzw. 3·10⁴; die Bahn ist nicht konvergiert, der Abfall um Größenordnungen ist in beiden Läufen da.
   Bei μ = 10⁻⁹ ist derselbe Start stabil (J = 0,013532188). **Die Aussage „Sperre robust gegen eine eigene Trägheit“
   gilt daher nur für die gerechneten Kern-Konfigurationen (μ von 0,01 bis 100); für sehr kleine μ ist sie offen.**
   Der Satz unter „Folgen“ ist in diesem Sinn zu lesen.
Die QAM-Akte wird nach diesem Nachtrag neu erzeugt.
