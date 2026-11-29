# Vorab-Notiz H288 (k505): Woher kommt die Eingabe ½ der Wandtiefe (artanh ½ = ½ ln 3)?

Stand 29.11.2026, vor der Rechnung. Anlass: Weggabel 2 aus H287, vom Autor freigegeben („2. + 3.“; Punkt 3, Leck-Scherung, läuft getrennt als
H289). Bezug: OP1; k395, k396, H247, H267, H270, H271, H274, H275, H276, H278. Nummern H288, k505 gegen `main` und offene Zweige geprüft (frei;
H289 mit k506/k507 gehört dem Parallel-Thread).

## Frage
Die Lesart β = ½ ln 3 hat zwei Setzungen: u² = 0 an der Wand zu M (H276 bis H287, ohne Grund geblieben) und die Eingabe ½, also „dieselbe
Tiefe hat in der Spiegel-Lesart das Verhältnis ½“ (tanh p = ½). Gibt es im Bestand eine hergeleitete Größe, die diese ½ ist, und sagt der
Bestand, dass sie die Tiefe der Wand zu M festlegt?

## Vorwissen geprüft
- **H271:** ½ ln 3 = artanh ½ im 1σ-Fenster von m_W (nachträglich, nicht blind). Die ½ ist dort ohne Herkunft („Lorentz-Bild von ½“).
- **H275, K3:** Drei mögliche Quellen genannt, keine geprüft: b = 1/γ = ½ im glatten Fall (k395); Spektralversatz ½ (H270), additiv, gäbe
  typgerecht tanh ½; Ladungen 3/2 : ½ (H270) geben an einer Stufe r = ½, η = ½ ln 3, „nachträglich gefunden“. H275, Punkt 3: Der glatte Fall
  ist genau eine Wand 3 : 1.
- **H276, E:** Keine Bestandsgröße von M (1/γ_L, p₁, arctan β_sym, x) liegt im Fenster der Spiegel-Lesart [0,499826; 0,500358].
  „Spiegel-Lesart derselben Tiefe = ½: gesetzt.“ H276 setzt außerdem die Lesart Kompensator-Einheit σ_x = Spiegeleinheit j, also C = e₊.
- **k395:** Schleife L3 (Stärke und Drehwinkel justieren sich): b′ = 2b² − 2b + 1, Fixpunkt b = ½, dort x = ⅓, γ = 2, β = 1/√3, α = π/6.
  **k396:** Die Zählregel mit der Fläche j + ½ (glatter Fall) gibt γ = 2, also 1/γ = ½; mit der Casimir-Fläche 1/γ_L = 0,53628.
- **H247:** Kopienwechsel S(θ) = exp(θG), G = −½L(e₈) − R(e₈), eindeutig aus D_θ = S D₀ Sᵀ (hergeleitet); Ladungen 3/2 (Kern) und ½ (Richtungen);
  S(2π) = −1. **H270:** Kompensator C = ½(1 + J) ist die Projektion auf den Kern; Spektralversatz ½. **H274:** G = −L(e₈)(½ + J),
  J = −G² − 5/4; keine Wahl von J verschiebt den Versatz ½ zu β_sym.
- **H278:** G mit denselben Gewichten an einer Spiegelwand übertragen (als Lesart **gesetzt**, nicht aus der Verflechtung neu hergeleitet):
  Seiten ∓3/2, Einbahn-Richtungen ∓½. Wörtliche Lesart „Hinweg : Rückweg = −3 : 1“ liegt außerhalb.
- **H284 bis H287 (Bilanz in H287):** Setzung u² = 0 viermal umbenannt, nie begründet; die Eingabe ½ dreimal als Weggabel genannt, nie geprüft.
- Zurückgestellte Ideen I1 bis I7: kein Auslöser berührt (I1, Auslöser 3 betrifft die Statistik je Frame, hier nicht berührt).

## Suchrichtung (rückwärts)
Ziel: tanh p = ½. Gleichwertig (exakt): e^(2p) = 3; Portgewichte 1 : ⅓; Stufe 3 : 1 mit Reflexion ½; Amplitude e^(−p) = 1/√3;
sech p = √3/2; Gudermann-Winkel gd(p) = π/6 und tan(π/12) = tanh(p/2); cosh 2p = 5/3, sinh 2p = 4/3. Notwendig für eine Herkunft: eine
Bestandsgröße in einer dieser Formen, die (i) hergeleitet ist, (ii) den Typ „Verhältnis in der Ebene (1, Spiegeleinheit)“ hat, (iii) zur Wand
zu M gehört.

**Vor der Rechnung auf Papier gesehen (nicht blind):** Mit H274 ist G = −L(e₈)·g, g = ½ + J. In der Ebene (1, J) mit J² = 1 ist
g = (√3/2)·J·exp(p₀J) mit p₀ = artanh ½ = ½ ln 3, denn (√3/2)(sinh p₀ + J cosh p₀) = ½ + J. Das Verhältnis 1-Anteil : J-Anteil von g ist
½ (das Gewicht von L gegen R im Spin-Lift), die Portgewichte von g auf C = ½(1 + J) und 1 − C sind 3/2 und −½. Mit der Lesart C = e₊ aus H276
ist J die Spiegeleinheit der Wand. Kandidat: **Die Eingabe ½ ist die Spinor-Hälfte des Kopienwechsels; ½ ln 3 ist die Rapidität von G in der
Ebene (1, J).** Die drei ½ des Bestands (Spektralversatz, Ladungen 3/2 : ½, Fixpunkt b = ½) wären dann dieselbe.

## Was zu rechnen ist
- **Teil A (nicht blind, exakt):** Die Identitäten oben in 𝕊 als Operatoren: J = L(e₈)⁻¹R(e₈), J² = 1, [J, L(e₈)] = 0, G = −L(e₈)(½ + J),
  g = (√3/2) J exp(p₀J), Portgewichte, J = −G² − 5/4; ψ(s) = exp(sJ)·1 ist bei s = p₀ proportional zu J·g. Dazu k395 (Fixpunkt von L3) und
  die glatte Zählregel (γ = 2) als Kontrolle, und die Winkel-Identitäten (gd(p₀) = π/6).
- **Teil B (blind): Ist das Gewicht ½ des Spin-Lifts eine Eigenschaft des Turms oder nur der Sedenionen?** Für das Wandprodukt
  (a,b)(c,d) = (ac + g·d̄b, da + bc̄) in den Dimensionen 4, 8, 16, 32 und für alle Vorzeichenfolgen (4, 8, 16 Muster; bei 32 nur äußere
  Vorzeichen ± mit inneren alle −1 und alle +1): Richtungen eᵢ der inneren Hälfte, äußere Einheit e, Familie u_t(eᵢ) = c(t)eᵢ + s(t)eᵢ′ mit
  eᵢ′ = (0, eᵢ) (cos/sin bei e² = −1, cosh/sinh bei e² = +1). Löse [G, L(eᵢ)] = L(eᵢ′), [G, L(e)] = 0 in voller Allgemeinheit (alle Matrizen):
  Rest, Dimension des Lösungsraums (Eindeutigkeit bis auf den Kommutanten), Anteil in span{L(e), R(e)} mit Gewichten (a, b), Spektrum von G,
  Ladungsverhältnis Kern : Richtungen. Zusätzlich prüfen, ob exp(tG) die ganze Familie verflicht.
- **Teil C (blind): Welche Zählregel gibt die ½?** Zählgleichung Σ_k w·2^(−γ a_k) = 1 für eine vorab feste Liste von Flächen (Casimir
  √(k(k+2)/3); glatt (k+1)/2; linear k; Dirac-Kreis (2n+1), n ≥ 0; G-Ladungen {1 (siebenfach), 3 (einfach)} und {1, 3} einfach; äquidistant
  1 + (k−1)d für d ∈ {¼, ⅓, ½, 1}) und Gewichte w ∈ {1, 2}: γ, b = 1/γ, Rapidität artanh b. Ausgezählt wird, welche b = ½ exakt geben.
- **Teil D (blind in der Auszählung): Trefferdichte.** Vorab feste Liste von Verhältnissen des Bestands (Gewicht 2 je Spin; Ränge 2 : 14;
  Vielfachheiten 1 : 7; drei Kopien; G²-Eigenwerte 9/4 : 1/4; 5/4; Leck 42, 168; Holonomie-Ordnungen 2, 3, 6; Casimir ¾) unter den Abbildungen
  r, 1/r, √r, 1/√r, (r−1)/(r+1), (1−r)/(1+r): Wie viele geben ½ oder ⅓ oder 3? Das misst, wie billig eine „Quelle für ½“ ist.
- **Teil E (Zuordnung, keine Rechnung):** Was legt im Bestand die Lage von M auf dem Spiegelfluss fest (H276: η_b = −ln β_sym aus dem
  Zählpostulat), und sagt irgendeine Aussage, dass die Wand zu M die Rapidität von G trägt?

## Kriterien (fest)
- **K1 (Quelle):** Es gibt eine hergeleitete Bestandsgröße mit exakter Identität zu tanh p = ½ und dem Typ „Verhältnis in der Ebene
  (1, Spiegeleinheit)“. Erfüllt, wenn Teil A die Operator-Identitäten mit Rest 0 bestätigt.
- **K2 (Robustheit, blind):** In jeder nicht assoziativen Stufe von Teil B (Dimension ≥ 8) und für jedes Muster ist der Erzeuger im Raum
  span{L(e), R(e)} eindeutig mit Gewichten im Verhältnis ½ : 1 (Ladungen 3 : 1). Erfüllt nur bei allen; sonst wird berichtet, wo es gilt.
- **K3 (Anbindung an M):** Der Bestand legt ohne neue Setzung fest, dass die Spiegel-Lesart an der Wand zu M die ½ von G ist. Nicht erfüllt,
  wenn dafür die Fläche j + ½ statt der Casimir-Fläche oder eine neue Zuordnung „Tiefe von M = Rapidität von G“ gesetzt werden muss.
- **Urteil:** trägt = K1, K2, K3. Trägt teilweise = K1 ohne K3. Widerlegt = K1 nicht erfüllt.

## Erwartung
K1 erfüllt (nicht blind). K2 offen: In assoziativen Stufen (Dimension 4) vertauscht R mit allen L, das Gewicht von R ist dort frei; ob 8, 16
und 32 und die Spiegel-Muster ½ : 1 erzwingen, weiß ich nicht. K3 erwarte ich nicht erfüllt: Das Zählpostulat mit Casimir-Fläche gibt
1/γ_L = 0,5363, nicht ½; unter der Regel des Bestands gibt die ½ den glatten Fall β = 1/√3 (weit außerhalb). Erwartetes Urteil: trägt
teilweise. Das Ziel ½ ln 3 ist nachträglich; nichts wird an die Messung angepasst. Register bleibt beim Zählpostulat, OP1 offen.

## Werkzeuge
Python (numpy, scipy, mpmath) als Hauptrechnung `k505_test_h288.py`; Wolfram Language exakt als Gegenprobe `k505b_gegenprobe.wl` (Identitäten
aus Teil A symbolisch, Teil B in Dimension 8 und 16 mit exakten Matrizen, Teil C geschlossen). Qiskit und HDL-Vergleich nicht einschlägig
(keine Schaltung, kein endlicher Such- oder Guard-Ablauf).
