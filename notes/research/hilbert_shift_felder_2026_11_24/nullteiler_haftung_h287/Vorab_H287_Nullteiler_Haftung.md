# Vorab-Notiz H287 (k504): Ist die Haftung (u hat einen Kern) eine Nullteiler-Eigenschaft, die der Turm vorgibt?

Stand 29.11.2026, vor der Rechnung. Anlass: Weggabel 2 aus H286, vom Autor freigegeben („weiter“). Bezug: OP1; k452, H239, H240, H276, H277,
H284, H286. Nummern H287, k504 gegen `main` und offene Zweige geprüft (frei).

## Frage
H286: u² = 0 heißt in der Sprache der Strömung „die Strömung haftet“, algebraisch „u hat einen Kern“, also „u ist Nullteiler“. Nullteiler
stehen im Turm (H239, H240). Gibt der Turm vor, dass die Wand zu unserem Frame ein solcher Nullteiler ist, und ist ein Nullteiler des Turms
eine Scherströmung?

## Vorwissen geprüft (und was davon die Frage schon beantwortet)
- **H277, Teil C (Kontrolle):** Für den Sedenion-Nullteiler u = e₁ + e₁₀ ist L_u antisymmetrisch, Rang 12, Kern 4, Rang(L²) = 12: keine
  Jordan-Kette, kein linearer Fluss. „Nullteiler des Divisionsturms liefern den Einbahn-Fall nicht.“ **Die einfache Fassung der Frage ist damit
  schon verneint.** Der Vorschlag in H286 hat diese Kontrolle übersehen; das wird im Ergebnis so benannt.
- **H277, G5 (i) und Teil D:** (X e₊)² = 0 für X = i, k; in jedem Turm mit äußerem Spiegel gilt (L_X L_e₊)² = 0. Existenz, kein Grund; die
  Regel mit Projektor ist eine Annahme.
- **H284 B:** L(u)² = u² in zwei und drei Wänden (alle Muster mit äußerem Spiegel); Kern genau bei u² = 0; Kern = Rechtsideal von ½(1 − k).
- **H276:** Eine Null-Einheit existiert genau bei mindestens zwei Wänden mit mindestens einem Spiegel.
- **k452:** Jede Wand mit g = +1 macht die Normform indefinit und erzeugt Nullteiler; Division verlangt g = −1 an jeder Wand; bei vier Wänden
  Lecks auch mit g = −1 überall. Spannung: Eine stabile Trennung (k449) wählt g = +1.
- **H239, H240:** Ein Sedenion-Nullteiler x teilt 𝕊 in ℍ_x ⊕ ℍ_x·e₈ (L_x invertierbar) und das Komplement (Rang 4, Kern 4).
- **H237, H238:** Die Leck-Energie 42 sin² 3θ hat ihre Minima an den drei Kopien: Im Bestand werden Lecks gemieden, nicht verlangt.
- Zurückgestellte Ideen I1 bis I6: kein Auslöser berührt.

## Was neu zu rechnen bleibt
- **Teil A, Einordnung über alle Muster (blind für vier Wände).** Für alle Vorzeichenfolgen bei zwei, drei und vier Wänden (4, 8, 16 Muster)
  und alle Elemente e_a, e_a ± e_b (imaginäre Basiseinheiten) dazu je Muster 2000 zufällige imaginäre Elemente und 2000 zufällige imaginäre
  Elemente mit Norm 0 (wo es sie gibt): Kern von L_u, Wert von u², Nilpotenz (L² = 0, sonst kleinster Exponent bis 16), Jordan-Block zur 0
  (Rang L > Rang L²), Antisymmetrie. Auszählen: „Kern und Scherung“, „Kern ohne Scherung“ (Haftung ohne Scherströmung), „u² = 0 ohne
  Nilpotenz“. Kleinster Rang von L_u je Muster (gibt es eine Ruhemenge der Kodimension 1?).
- **Teil B, zusammengesetzte Erzeuger aus H239/H240 (blind).** In 𝕊 für alle Paare von Basis-Nullteilern x = e_a ± e_b, y = e_c ± e_d mit
  x y = 0: Liste fest: L_x L_y, L_y L_x, L_x R_y, R_y L_x, [L_x, L_y], L_x + L_y, L_x − R_x, die Assoziator-Abbildung z ↦ (x y) z − x (y z) = −x (y z),
  die Ableitung D_{x,y} = [L_x, L_y] + [L_x, R_y] + [R_x, R_y]. Je Operator: Rang, Rang des Quadrats, nilpotent ja/nein, Spur. Ein Operator
  zählt als Scherung, wenn er nilpotent und nicht null ist.
- **Teil C, mit Projektor (Kontrolle, zählt als Annahme).** P = Projektor auf den Kern von L_x (Polynom in L_x). Operatoren L_y P, P L_y,
  L_z P für Basiseinheiten z: nilpotent?
- **Teil D, woher ein Spiegel käme.** Keine Rechnung, nur Zuordnung: Welche Aussage des Bestands liefert eine Wand mit g = +1 (k449), und
  verlangt irgendeine Aussage, dass der Erzeuger der Wand zu M Nullteiler ist?
- **Teil E, Nullteiler mit Einheitsanteil.** In der Zwei-Wand-Algebra für u = q₀ + v mit Norm 0: u_vec² = q₀². Lesart t(p₀) mit Anschluss 1
  für q₀ ∈ {0; 0,01; 0,03; 0,0648; 0,1; 0,3}; Seite der Abweichung.

## Schon überschlagen (nicht blind)
- A, bis drei Wände: Die Algebren sind alternativ und haben multiplikative Norm. Für imaginäres u ist u² = −N(u) und L_u² = L_{u²}. Also
  Kern ⇔ N(u) = 0 ⇔ u² = 0 ⇔ L_u² = 0. Kern und Scherung fallen zusammen; ohne Spiegel gibt es beides nicht.
- A, vier Wände, alle verdreht: L_u ist für imaginäres u antisymmetrisch. Ein antisymmetrischer Operator ist nie nilpotent. Nullteiler dort
  sind Drehungen mit ruhendem Unterraum (wie eine Drehung im Raum um eine Achse): Haftung ohne Scherung. H277 C ist ein Beispiel davon.
- A, vier Wände mit Spiegel: nicht überschlagen (nicht alternativ; ob u² = 0 noch L_u² = 0 gibt, ist offen). Blind.
- B: Produkte antisymmetrischer Operatoren können nilpotent sein. Nicht überschlagen. Blind.
- E: Die Wirkung auf der Höhenlinie sieht nur den spurfreien Teil. Mit Norm 0 ist u_vec² = q₀² ≥ 0, also B/A = −q₀² ≤ 0: Lesart
  tanh(q₀ p₀)/q₀ ≤ ½ ln 3, dieselbe Seite wie die Relaxation in H286. Im Fenster für q₀ ≤ 0,0648.
- Satz aus H286 genauer: Rang 1 und Spur 0 geben Nilpotenz in jeder Dimension. Haftung im Sinn der Strömungslehre verlangt eine Ruhemenge
  der Kodimension 1; ein Kern kleinerer Dimension (Drehachse) genügt nicht.

## Kriterien
- **K1 (Einordnung):** Bis drei Wände fallen Kern, u² = 0 und Nilpotenz für imaginäre u in allen Mustern zusammen (Auszählung ohne Ausnahme).
- **K2 (Anschluss an H239/H240):** Ein Operator der festen Liste B ist für die Nullteiler-Paare von 𝕊 nilpotent und nicht null, ohne
  Projektor und ohne Spiegelwand. (Teil C zählt nicht.)
- **K3 (Vorgabe aus dem Bestand):** Eine Aussage des Bestands verlangt, dass der Erzeuger der Wand zu M Nullteiler ist (oder einen Kern hat),
  und zusammen mit „u rein imaginär“ folgt u² = 0.
- **Urteil:** *trägt*: K1 und K3. *trägt teilweise*: K1 und K2 (der Divisionsturm enthält eine Scherung aus seinen Nullteilern; dass sie der
  Erzeuger der Wand ist, bleibt gesetzt). *widerlegt*: K1 gilt, aber weder K2 noch K3 (Nullteiler des Turms sind keine Scherströmung; Haftung
  ist nur dort gleichbedeutend mit u² = 0, wo eine Spiegelwand steht, und der Bestand gibt sie nicht vor).
- **Erwartung:** *widerlegt*, mit offenem Ausgang für K2.
- **Look-elsewhere:** Liste B hat neun Operatoren; ein Treffer dort gibt höchstens *trägt teilweise*. Keine Zahl wird auf das Fenster
  [0,549074; 0,549784] eingestellt.
- **Welcher Wert als Erfolg zählt:** wie H275 bis H286.

## Werkzeugwahl
Python (numpy) für die Auszählungen über alle Muster und Paare. Wolfram Language exakt für: L_u² = u² symbolisch in allen acht Mustern bei
drei Wänden; den Nullteiler e₁ + e₁₀ mit Partner e₄ − e₁₅ in 𝕊 (Ränge, Antisymmetrie, die Liste B exakt); ein Muster mit Spiegel bei vier
Wänden; Teil E. Qiskit und HDL-Vergleich nicht einschlägig.

## Folge, vorab festgelegt
- *trägt*: Entscheidung über das Register beim Autor.
- *trägt teilweise* / *widerlegt*: Register bleibt beim Zählpostulat; Kurztext höchstens ein Satz; OP1 offen; keine Companion-Runde aus diesem
  Thread.
