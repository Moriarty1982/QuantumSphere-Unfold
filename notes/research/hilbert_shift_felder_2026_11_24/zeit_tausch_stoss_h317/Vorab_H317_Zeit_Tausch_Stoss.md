# Vorab-Notiz H317 (k541): Sind t und it im Modell dasselbe, und begründet das mit dem ersten Stoß ½ die Setzung u² = 0?

Stand 01.12.2026, vor der Rechnung. **Teilweise nicht blind** (siehe unten). Anlass, Autor 01.12.2026, 12:13 MEZ: „wenn ich das richtig
verstanden habe, kann das modell selbst keine zeitrichtung bevorzugen? was ist wenn t und it in dem modell schlicht das selbe sind, heißt,
sobald das ding sich einmal in bewegung setzt, ist das unser natürliches t im bezugsrahmen und was in unserem frame materie wird, hängt nur
von diesem ursprünglichen stoß an, der kann am anfang ja erstmal unendlich genau 1/2 sein als erstes ansatz“. Bezug: OP1, Koide (OP3-Umfeld).
Nummern H317, k541 gegen `main` und den offenen PR #542 geprüft (frei).

## Frage
Macht die Annahme „t und it sind austauschbar“ zusammen mit einem ersten Stoß ½ eine der Setzungen der Lesart β = ½ ln 3 (u² = 0 bzw. s = 0 an
der Wand zu M; Tiefe ½ ln 3) zu einer Folge, oder ist sie eine weitere Umbenennung (nach „kleinste Verdrehung“, „gleiche Gewichte“, „Haftung“,
„Leck“, „Feld des Lichtpunkts“, „s = 0“)?

## Vorwissen geprüft
- **k253 (README Hilbert-Shift-Felder, Ergebnis 1 und 2):** HS(0) ist genau die zeitumkehrinvariante Teilfamilie a = b („keine Größe zeichnet
  eine Zeitrichtung aus“); ein ungerader Stoß verschiebt a gegen b und erzeugt HS(1); der Drehsinn u = ±i bleibt gesetzt. Der erste Teil der
  Idee (keine bevorzugte Zeitrichtung, der erste Stoß legt sie fest) steht also im Bestand.
- **r07, r51, r81, H144:** z ↦ iz ist die Dualitäts-/Tachyon-Abbildung, z ↦ z̄ die Zeitumkehr; nicht verwechseln. z ↦ iz ist nicht die
  Wick-Drehung von thm:artqft (r07.1).
- **H170:** c ↦ −ic macht aus der Drehung einen Schub (Einheit k = i·e₇, k² = +1), Ordnung 4; am Feld ist −i die Achteldrehung e^(−iπ/4), also
  die Wurzel von z ↦ iz; sie führt den neutralen in den geladenen Term über. **k255/H247/H290 A7:** K = ⅔ ⇔ Ψ = exp(uπ/4) ⇔ Kern bei ±45°
  (zu gleichen Teilen in 1 und e₈); K(κ) = ⅓ + 1/(6 cos²κ) für den Kern cos κ + sin κ·e₈ bei Richtungsamplitude 1. Aus den Daten abgelesen,
  nicht hergeleitet.
- **H271, H276:** ½ ln 3 = artanh ½ im Fenster (nachträglich); Familie ρ(p) = tanh(qp)/q, linear nur bei q² = u² = 0; Fenster
  q² ∈ [−0,00864; +0,00420]; Zählpostulat ≙ q² = −0,0018. Die Spiegelwand (e² = +1 für die äußere Einheit, obwohl e₈² = −1 in 𝕊) ist Lesart.
- **H285:** auf der Höhenlinie t′ = A + B t², A = a + b, B = a − b (a Drehung, b Schub), u² = b² − a² = −AB. K = 2 ⇔ beide Routen gleich
  gewichtet; das gleiche Gewicht bleibt gesetzt. **H288:** Eingabe ½ = Gewicht des Spin-Lifts, g = ½ + J hat die Rapidität ½ ln 3; gesetzt bleibt,
  dass die Wand zu M sie trägt. **H311/H312:** HC-Projektor ½(1 + j); n₊ = i·e₊ ist Null-Element; nötig ist s = 0, kein Grund.
  **H313–H316:** kein Grund für die Nähe; Bilanz H311–H316: Empfehlung Strang anhalten.
- Suche nach „Wick“, „t = it“, „Tausch der Achsen“ zusammen mit u² = 0 unter `notes/research/`: kein Vorbefund, der die Kern-Lage (Koide) mit
  dem Wand-Erzeuger verbindet.

## Fassung der Idee
Ebene mit zwei Achsen (1, e): die Achse 1 steht für t, die Achse e für it. Drei Abbildungen:
- Zeitumkehr Θ: Koeffizient der e-Achse wechselt das Vorzeichen (z ↦ z̄; am Erzeuger u ↦ −u).
- Tausch X: die beiden Koeffizienten werden vertauscht, (x, y) ↦ (y, x). In der Kreisebene (e² = −1) ist das z ↦ e·z̄, in der Spiegelebene
  (e² = +1) z ↦ e·z; für einen Erzeuger u = a·i + b·k (Drehung i, Schub k) ist es a ↔ b, also Drehung ↔ Schub (Winkel ↔ Rapidität).
- Annahme (P), „t und it sind dasselbe“: Ein Objekt ist bis aufs Vorzeichen fest unter X.
Globale Fassung (jede Größe des Modells ist X-invariant) und lokale Fassung (nur bestimmte Objekte) werden getrennt geprüft.

## Rechnung (k541 Python, k541b Wolfram exakt)
Wandprodukt wie k452/k505, (a,b)(c,d) = (ac + g·conj(d)b, da + b·conj(c)), Muster mit 2, 3 und 4 Wänden, alle Vorzeichen der inneren Wände,
äußere Wand Spiegel (e² = +1) und Verdrehung (e² = −1). e ist die äußere Einheit, n läuft über alle Basiseinheiten der inneren Hälfte
(ohne 1) und über 20 zufällige normierte innere imaginäre Elemente je Muster.

- **Teil A (exakt, nicht blind).** A1: Θ lässt u² fest und legt κ nicht fest. A2: feste Mengen von X bis aufs Vorzeichen: Kreisebene κ = ±45°
  (also K = ⅔), Erzeuger a = ±b (also u² = 0), Höhenlinie: t(i·s) = i·t(s) genau für B = 0. A3: Tausch der Frames J_B (t ↦ 1/t auf der
  Höhenlinie, r51/H285/H297): Wirkung auf (a, b) und auf u². A4: globale Fassung an den Formeln des Bestands, β² ↦ −β²: Bild von γ_L und von
  m_W/m_Z; feste Punkte.
- **Teil B (Kopplung Kern → Wand).** Kern z(κ) = cos κ + sin κ·e. Erzeuger aus Richtung und Kern:
  E1 Element n·z; E2 Element z·n; E3 Operator L(n)L(z) (Feldregel ψ′ = n(zψ)); E4 Operator L(z)L(n).
  Für κ auf dem Gitter 0°, 5°, …, 180°: M² (bzw. L(u)²), Prüfung „Null-Erzeuger“ (‖M²‖ ≤ 10⁻¹²) und Fluss exp(sM)·1 = 1 + sM·1 bei
  s = ½ ln 3 (Rest ≤ 10⁻¹²). Ist M² ein Vielfaches der Eins, dann q²(κ) als Funktion.
- **Teil D (Kontrolle: wie billig ist „null bei 45°“?).** Dieselbe Prüfung für E5 Im z + n (Feld F = z + n, imaginärer Teil);
  E6 n·z̄; E7 n·z²; E8 ½[n, z]; E9 z(nz); E10 ½(L(n)L(z) + L(z)L(n)); E11 Im z allein. Gezählt wird je Erzeuger, bei welchen κ er null ist.
- **Teil C (Zahlen, nur Bericht).** K aus den Polmassen der geladenen Leptonen (PDG, wie H227) → κ → q² → β = ρ(½ ln 3; q²); dazu das K, das
  dem Zählpostulat entspräche (q² = −0,0018), in Standardabweichungen des gemessenen K. Normierung: Komponentenverhältnis und Betrag des
  Richtungsteils bei Kern der Norm 1.
- **Teil E (Sichtung, keine Rechnung).** Sagt der Bestand, (i) dass der Erzeuger der Wand zu M „Richtung mal Kern“ ist (Feldregel
  ψ′ = u w ψ, k253: was ist w?; Produktformel H290), (ii) dass die äußere Einheit als Spiegel zu lesen ist?

## Entscheidungskriterien (fest)
- **K1 (Teil A):** A2 gilt exakt (symbolisch 0 bzw. Rest ≤ 10⁻¹²), und weder Θ (A1) noch J_B (A3) erzwingen u² = 0. Dann ist geklärt: „keine
  bevorzugte Zeitrichtung“ allein trägt nichts bei; nötig ist der Tausch X.
- **K2 (Teil B):** In **allen** Mustern mit äußerer Spiegelwand und für **alle** n sind E1 bis E4 genau bei κ = 45° und 135° Null-Erzeuger
  (sonst auf dem Gitter nirgends), mit exakt linearem Fluss; in **keinem** Muster mit äußerer Verdrehung sind sie es bei irgendeinem κ.
- **K3 (Teil E):** Der Bestand legt beides fest: Erzeuger = Richtung mal Kern, und die Spiegel-Lesart der äußeren Einheit.
- **Urteil:** *trägt*, wenn K1, K2 und K3 erfüllt sind (dann folgt u² = 0 aus der Kern-Lage K = ⅔). *Trägt teilweise*, wenn K1 und K2 erfüllt
  sind, K3 nicht: Dann ist u² = 0 auf die Kern-Lage zurückgeführt, aber nur mit benannten Setzungen; die Ergebnis-Notiz zählt, ob die Zahl der
  Setzungen gesunken ist. *Widerlegt*, wenn K2 nicht erfüllt ist: Dann ist (P) für die Wand nur ein weiterer Name für u² = 0.
- **Was nicht zählt:** andere Erzeuger als E1 bis E4 für K2; Nachstellen der Normierung, damit ½ ln 3 herauskommt; Abgleich mit m_W über das
  Fenster hinaus. Register und Zählpostulat bleiben in jedem Fall unverändert.

## Was vorab feststeht (nicht blind) und Erwartung
- Nicht blind: ganz Teil A (auf Papier: X-feste Mengen; J_B gibt (a, b) ↦ (−a, b); global γ_L ↦ 1/γ_L, also m_W/m_Z = cos θ_W ↦ sin θ_W, fest
  nur β = 0). E1 im assoziativen Fall (zwei Wände): (nz)² = n²·(cos²κ − e²·sin²κ), also null bei 45° genau für e² = +1. E5 auf Papier bei
  zwei Wänden: nicht null bei 45°. Normierung: Komponente p₀/√2 = 0,3884, Betrag p₀. Tendenz von Teil C (K ≈ ⅔ gibt q² ≈ 0).
- **Blind:** E1 bis E4 in den nicht assoziativen Mustern (drei und vier Wände; L(n)L(z) ≠ L(nz)), alle Zufallsrichtungen, die Kontrolle
  E6 bis E11, die Zahlen von Teil C.
- Erwartung: K1 erfüllt; K2 offen (bei drei und vier Wänden unsicher für E3/E4); K3 nicht erfüllt. Erwartetes Urteil: trägt teilweise.

## Grenzen
Die Fassung von „t = it“ als Tausch X ist eine Wahl des Prüfers; die Spiegel-Lesart der äußeren Einheit ist selbst eine Art dieses Tauschs
(e₈² = −1 in 𝕊 gegen j² = +1). Geprüft werden Wandmuster bis vier Wände, nicht 𝕊 mit der vollen Feldgleichung.

## Folge
Trägt: Folgetest an der Feldgleichung D_θ (H247) und Vorlage an den Autor, ob die Lesart ½ ln 3 ins Register soll (nur mit Freigabe). Trägt
teilweise: Bilanz der Setzungen, Weggabel an den Autor. Widerlegt: Bilanz H311–H317 fortschreiben, Strang bleibt angehalten.
