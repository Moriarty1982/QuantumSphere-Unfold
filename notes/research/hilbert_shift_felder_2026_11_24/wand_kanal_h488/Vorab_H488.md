# Vorab-Notiz H488 · Wählt die Wand den Kanal J_B für die Zählung?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (unten je Kriterium vermerkt). Anlass: Der Autor wählte am 06.12.2026
um 01:20 MEZ auf der Entscheidungskarte nach H487 „Wählt die Wand den Kanal? (H488)“. Hypothese, Kriterien, Vorwissen und Urteil: Fable.
Rechnung und Gegenprobe: kleines Modell (Sonnet-Subagent), Python `k719_wand_kanal_h488.py` → `k719_out.txt`, Wolfram
`k719b_gegenprobe.wl` → `k719b_out.txt`.

## Frage
H487: Der Faktor 1/3 je Stufe ist das Eigenwert-Verhältnis von ½ + J. Zwischen den zwei P-Zuständen u = x₀ + x_e und v = x₀ − x_e entsteht er
nur mit J = J_B (Tausch im Kern). Im G des Bestands steht J_R = L(e)⁻¹R(e) (Kern +1, Richtungen −1); dort trennt der Faktor Kern und
Richtungen. J_B und J_R stimmen im Kern nur auf dem 45°-Strahl u überein (H389), und genau dieser Strahl ruht nach H479 an der Wand (W′, in der
Spiegel-Lesart D1). Frage: Legt W′ den Kanal J_B fest?

## Hypothese
An einer Einbahn-Wand (Erzeuger n mit n² = 0, L_n e₊ = 0) bleibt die ruhende Seite e₊ im Kern, und die andere Seite e₋ wird von der Wand in
eine Richtung getragen (L_n e₋ ist ein Null-Erzeuger). Mit Φ = P₊ + L_n (P₊ Projektor auf den ruhenden Strahl) gilt dann auf der Kern-Ebene
J_R ∘ Φ = Φ ∘ J_B. Der Kanal J_B wäre damit der Kanal des Bestands, durch die Einbahn-Wand gesehen, und „Seite gegen Seite“ (H487 im Kanal
J_B) wäre dasselbe wie „Richtung gegen Kern“ (H487 K2c im Kanal des Bestands).

## Vorwissen geprüft
- H479 (`ruhender_strahl_wand_h479/`): Wand-Algebra aus H276–H278; ruhende Kern-Strahlen nur e± bei ±45°, nur für Einbahn-Erzeuger, nur in
  der Lesart D1; bei drei Wänden annulliert der Eigenraum −½ von G_X (Dimension 3, Null-Elemente) genau e₋, der Eigenraum +½ genau e₊; die
  Seiten e± tragen ∓3/2.
- H487 (`summe_eins_h487/`): K2a–K2d, Kanal J_B gegen Kanal des Bestands; Normierung gesetzt.
- H389/H388 (`ein_kompensator_messung_h389/`, `kompensator_j_lesart_h388/`): Klein-Gruppe {1, J_B, X = R8·C, J_L = L8⁻¹R8}; gleich nur am
  45°-Strahl; der Bestand wählt den Kanal von 𝓗_C nicht.
- H288 (`eingabe_halb_h288/`): Gewichte ½ : 1 eindeutig in allen 28 nicht assoziativen Wandmustern.
- H287, H277: Der Bestand gibt keinen Nullteiler als Wand vor; Sedenion-Nullteiler = Drehung mit ruhendem Unterraum.
- H276: Spiegel-Lesart D1 und β = Tiefe sind gesetzt.
Die Frage selbst (Kanal aus der Wand) ist im Bestand nicht beantwortet. Gesamtbild: betrifft OP1 (Zählpostulat, Alternativlesart ½ ln 3),
Thesen zum HC und zur Wand.

## Aufbau
Wand-Algebra wie in k709 (H479): eine Wand (Spiegel j, Kern-Ebene (1, j), Seiten e± = (1 ± j)/2, Null-Erzeuger n±) und die vier Muster mit
drei Wänden und äußerem Spiegel X aus H278. Operatoren auf der Wand-Algebra: L(j), R(j), J_R^W = L(j)⁻¹R(j) (bei drei Wänden L(X)⁻¹R(X)),
der Tausch der Kern-Ebene σ (Bild von J_B|Kern unter D1). Zusätzlich die Sedenionen (n = 16) und Oktonionen (n = 8) als Kontrolle.

## Kriterien
- **K1 (nicht blind für eine Wand, blind für drei Wände):** Unter D1 ist das Bild von J_B|Kern der Tausch σ = L(j) = R(j) auf der Kern-Ebene;
  J_R^W ist +1 auf der Kern-Ebene und −1 auf allen übrigen Richtungen der Wand-Algebra, in allen fünf Mustern. Erfüllt, wenn exakt.
- **K2 (nicht blind für eine Wand, blind für drei Wände):** Für einen Erzeuger u ohne 1-Anteil gilt (½ + J_R^W)∘Φ_u = Φ_u∘(½ + σ) auf der
  Kern-Ebene, Φ_u = P_{ker L_u} + L_u, genau dann, wenn L_u e₊ = 0 (bzw. mit −σ und e₋ für die andere Seite). Bei drei Wänden für jeden
  Erzeuger aus dem dreidimensionalen Eigenraum. Erfüllt, wenn exakt in allen Mustern und wenn für Erzeuger mit AB ≠ 0 die Gleichung mit
  keinem von ±σ gilt.
- **K3 (blind): Eindeutigkeit.** Menge aller Involutionen J der Kern-Ebene mit J_R^W∘L_u = L_u∘J (a) für Einbahn-Erzeuger, (b) für
  allgemeine u. Vorab festgelegt: „Die Wand wählt den Kanal“ zählt nur, wenn bei der Einbahn unter den orthogonalen Involutionen J ≠ −1
  genau σ übrig bleibt und bei AB ≠ 0 nur J = −1. Gibt es weitere orthogonale Lösungen oder ist J = −1 die einzige, ist K3 nicht erfüllt.
- **K4 (folgt aus K2, als Kontrolle gerechnet):** Auf Sym^k (k = 1 … 5): Verhältnis der Eigenwerte von ½ + J_R^W auf Φ(e₊)^k und Φ(e₋)^k
  ist 3^{−k}; die G-Werte der Wand sind 3/2 auf Φ(e₊) und ½ auf Φ(e₋) (Beträge).
- **K5 (blind): Sedenionen und Oktonionen.** Gibt es ein x in den Richtungen (reell, dann komplex) mit L_x(1 + e) = 0 oder L_x(1 − e) = 0?
  Gibt es keines, lebt die Aussage nur in der Wand-Algebra (wie H479). Gibt es eines, K2 dort wiederholen.
- **K6 (blind): Wörterbuch DW.** Dieselbe Konstruktion mit dem G-verträglichen Wörterbuch DW aus H479: Welches J auf der Kern-Ebene entsteht
  (erwartet: kein reeller ruhender Strahl, also nur J = −1 auf reellen Zuständen)?
- **K7 (Textprüfung):** Sagt der Bestand, dass die Zählung den Zustand hinter der Wand liest (also Φ), oder dass die Wand zu M eine Einbahn
  ist? Fundstellen in `k719_k4_fundstellen.md`. Nach H277/H287/H479 erwartet: nein, W′ und D1 sind gesetzt.
- **Kontrolle:** Σ_{k≥1} 2·3^{−k} = 1; ½ ln 3 = 0,5493061 im Fenster [0,549074; 0,549784]; Register 0,5494056. Nicht blind.

## Entscheidungsregel, vorab festgelegt
- **trägt:** K1 bis K4 erfüllt und K7 findet im Bestand eine Aussage, aus der W′ und das Lesen hinter der Wand folgen.
- **trägt teilweise:** K1 bis K4 erfüllt, aber W′, D1 oder das Lesen hinter der Wand bleiben gesetzt (K7 nein) oder die Aussage lebt nur
  in der Wand-Algebra (K5).
- **widerlegt:** K2 oder K3 scheitert (die Gleichung gilt nicht in allen Mustern, oder σ ist nicht ausgezeichnet).
Was nicht folgt: Eine neue Zahl entsteht nicht (dieselbe Summe, ½ ln 3); die Normierung „Summe = 1“ bleibt in jedem Fall gesetzt (H487). Die
Gleichung in K2 ist für eine Wand von Hand nachgerechnet und ist dort W′ in anderer Schreibweise (L_n(1 + σ) = 0); als Herleitung zählt nur,
was K3 und K7 darüber hinaus zeigen.

## Seed-Liste
Könnte keinen Eintrag direkt senken: Das Register nutzt S2 mit Casimir-Fläche. Berührt die Vermerke bei S2 und Z2 (Kanal, W′). Erwartung:
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).
