# Vorab-Notiz H289 (k506): Erkundung der Leck-Scherung im Turm

Stand 29.11.2026, vor der Rechnung. Anlass: Weggabel 3 aus H287, vom Autor gewählt („2. + 3.“). Punkt 2 (Eingabe ½ der Wandtiefe) läuft
getrennt als H288. Bezug: k452, H237, H238, H239, H240, H241, H277, H280, H286, H287. Nummern H289 und k506 gegen `main` und offene Zweige
geprüft; k505 bleibt für H288.

**Art:** Erkundung am Turm mit vorab festgelegten Fragen, Listen und Kriterien. Sie sucht keinen weiteren Grund für K = 2. Die Regel
„Bilanz der Setzungen“ ist in H287 erfüllt worden; diese Runde hängt nicht an der Voraussetzung u² = 0.

## Ausgangspunkt (H287, Teil B)
In 𝕊 (vier Wände, alle verdreht) ist für alle 336 geordneten Paare von Basis-Nullteilern x = e_a ± e_b, y = e_c ± e_d mit x·y = 0 der
Durchgang M = L_x L_y nilpotent mit M³ = 0 (Rang 8, Rang von M² gleich 2; Jordan-Blöcke zur 0: zwei der Größe 3, vier der Größe 2, zwei der
Größe 1). Wegen (x·y)·z = 0 ist M z = x·(y·z) der negative Assoziator.

## Vorwissen geprüft
- **H287:** wie oben; dazu: [L_x, L_y], L_x + L_y, L_x − R_x und D_{x,y} sind nicht nilpotent. Nur Basis-Nullteiler geprüft.
- **H277 C:** Ein einzelner Nullteiler ist eine Drehung mit ruhendem Unterraum (L_x antisymmetrisch, Rang 12).
- **H239/H240:** L_x ist blockdiagonal: invertierbar auf B_x = ℍ_x ⊕ ℍ_x·e₈ (8), Rang 4 auf dem Komplement. Die Koordinaten 1 und e₈ sind
  „ungeschützt“. Basis-Nullteiler: 42 Ebenen („assessors“), 7 Box-Kites (de Marrais; Literatur, im Projekt nicht gerechnet).
- **H139:** Nullteiler von 𝕊 sind genau die Paare (a, b) mit a ⊥ b, |a| = |b| (Moreno). Auf HS(5) gibt es ganze Nullteiler-Familien.
- **H237/H238/H241:** Kreis wellenfähiger Richtungsräume U_θ; Leck-Energie L(θ) = 42 sin² 3θ mit Minima an den drei Kopien; Produktregel
  u_α(p)·u_β(q) = −(p·q)[cos(β−α) + sin(β−α) e₈] + u_{−(α+β)}(p × q); ℤ₃-Gesetz der Kopien; Kern span{1, e₈}.
- **k452:** Spannung: Eine stabile Trennung wählt den Spiegel (g = +1), der Divisionsturm die Verdrehung (g = −1) an jeder Wand.
- **H276/H277/H280/H286:** Wandalgebra (+, −) mit u = A n₊ + B n₋, u² = −AB; u² = 0 ist die einfache Scherströmung (Couette), in der
  Wirbelstärke und Verzerrungsrate gleich groß sind; Q = −u².
- Zurückgestellte Ideen I1 bis I6: kein Auslöser berührt.
- QAM-Belege: Der Lese-Server `qsc-qam` ist in dieser Sitzung nicht erreichbar; es werden keine gespeicherten MMA-Belege verwendet.

## Suchrichtung (Rückwärtssuche)
Damit die Leck-Scherung etwas mit der Wand zu M zu tun haben kann, müsste im Turm mit lauter Verdrehungen (1) eine Scherung erster Stufe
(Quadrat 0) stehen und (2) die Wandalgebra (+, −) mit einem Spiegel-Element auftreten, obwohl keine Wand gespiegelt ist. Beides wird direkt
abgefragt (Teile D und E), bevor Zahlen gelesen werden. Die Zahl ½ ln 3 wird nicht angesteuert.

## Fragen und feste Listen

Normierung überall: N(x) = N(y) = 1 (x = (e_a ± e_b)/√2). Skalarprodukt: das euklidische von ℝ¹⁶. Mᵀ ist die Transponierte.

**Teil A, Aufbau der einzelnen Scherung (alle 336 Paare).**
- A1: Singulärwerte von M und von M².
- A2: Schließt (M, Mᵀ, H = [M, Mᵀ]) zu sl(2), also [H, M] = c M mit einem c für alle Blöcke? Wenn ja: Zerlegung von 𝕊 in Spins.
- A3: Lage von Bild und Kern von M und M² gegen span{1, e₈}, gegen B_x und B_y (H240), gegen die drei Kopien V₁, V₂, V₃ und gegen die
  Algebra, die x und y erzeugen.
- A4: Verhältnis der Gewichte von symmetrischem und antisymmetrischem Teil (Okubo-Weiss-Maß aus H286, hier Q = −tr(M²)/‖M‖²).

**Teil B, Gruppen.**
- B1: Graph der 84 Basis-Nullteiler mit Kanten x·y = 0: Komponenten, Grad, Dreiecke. Zuordnung der Komponenten zu den sieben Einheiten
  von 𝕆 und zu den Büscheln aus H241.
- B2: Lie-Algebra, die alle 336 M erzeugen (Dimension, Typ über invariante Bilinearformen und Kommutant). Dasselbe je Komponente aus B1.
- B3: Wirkung der Symmetrie G₂ × S₃ und des ℤ₃ der Kopien auf die Scherungen: Wird die Menge der 336 von der Drehung um 120° in sich
  abgebildet, und was ist der Mittelwert von M über die drei Kopienlagen?

**Teil C, Stufen.**
- C1: 200 allgemeine Nullteiler-Paare von 𝕊 (x = (a, b), y aus dem Kern von L_x): derselbe Jordan-Typ?
- C2: Turm darunter: drei Wände in allen acht Mustern (Paare e_a ± e_b mit x·y = 0, wo es sie gibt), zwei Wände zur Kontrolle (assoziativ,
  M = 0).
- C3: Turm darüber: HS(5) (fünf Wände, alle verdreht, Dimension 32), alle Paare von Basis-Nullteilern e_a ± e_b mit x·y = 0: Rang,
  Nilpotenz, Exponent, Jordan-Typ.

**Teil D, Scherung erster Stufe. Feste Liste (ohne Projektor, nur aus Multiplikationen mit x und y gebaut):**
1. M² = L_x L_y L_x L_y (doppelter Durchgang),
2. L_x L_y L_x (Durchgang hin, hin, zurück),
3. M + Mᵀ = L_x L_y + L_y L_x,
4. L_x L_y L_z für Tripel paarweise auslöschender Basis-Nullteiler (falls es Dreiecke gibt),
5. R_x R_y und L_x L_y R_x R_y.
Zweiter Rang (nur Bericht, zählt nicht für K2): der Spin-½-Anteil von M, falls A2 schließt.
Eine Scherung erster Stufe ist ein Operator N ≠ 0 mit N² = 0.

**Teil E, Verbindung zur Wand.**
- E1: Erzeugen N und Nᵀ (N aus Teil D) die Wandalgebra (+, −), also die reellen 2×2-Matrizen, mit N als Einbahn-Teil n₊, Nᵀ als n₋,
  einem symmetrischen Element mit Quadrat +1 (Spiegel) und einem antisymmetrischen mit Quadrat −1 (Verdrehung)? Prüfgröße: N Nᵀ N = c N.
- E2: Weg von einer Kopie zum Nullteiler: x_t = (a, t b), y_t = (c, t d) mit x₁ y₁ = 0, T_t = L_{x_t} L_{y_t} − L_{x_t y_t} (negative
  Assoziator-Abbildung). Verlauf von q(t) = −tr(T_t²)/‖T_t‖² für t ∈ [0, 2]: Liegt der Nullteiler (t = 1) auf dem Rand zwischen
  Drehung (q > 0) und Verzerrung (q < 0), wie K = 2 in H280/H284/H286, oder berührt q die Null nur?
- E3: Lesart des Flusses exp(s M) = 1 + s M + s² M²/2 bei s = ½ ln 3 mit der Normierung oben: linearer Eintrag (Singulärwert von M auf
  einem Block der Größe 2, mal s) und quadratischer Eintrag. Nur Bericht.
- E4 (Zuordnung nach Sichtung, keine Rechnung): Gibt eine Aussage des Bestands vor, dass die Wand zu M ein doppelter oder einfacher
  Durchgang durch zwei auslöschende Wände ist?

**Teil F, Leck-Energie (H238) und Scherung.**
- F1: Kreisdrehung ψ_φ: (a, b) ↦ (cos φ·a − sin φ·b, sin φ·a + cos φ·b) auf den Imaginärteilen (Automorphismus nur bei 0°, 120°, 240°).
  f(φ) = ‖ψ_φ(x)·ψ_φ(y)‖² und D(φ) = ‖L_{ψx} L_{ψy} − ψ M ψ⁻¹‖² mit Fourier-Zerlegung.
- F2: Assoziator-Energie auf dem Kreis der Richtungsräume: A(θ) = Σ_{a,b} ‖L_{u_a} L_{u_b} − L_{u_a u_b}‖² und Σ tr(T²) über U_θ.

## Schon überschlagen (nicht blind)
- Mᵀ = L_y L_x, weil L_x, L_y antisymmetrisch sind; mit x·y = 0 ist auch y·x = 0. Die Menge der 336 ist unter Transposition abgeschlossen,
  die erzeugte Lie-Algebra deshalb reduktiv.
- A4: Aus Nilpotenz folgt tr(M²) = 0, also ‖symmetrischer Teil‖ = ‖antisymmetrischer Teil‖. Jede Leck-Scherung hat Wirbel und Verzerrung
  zu gleichen Gewichten, wie die Couette-Strömung in H286. Das ist eine Folge von H287 und kein neuer Befund.
- D1: (M²)² = M⁴ = 0 und M² ≠ 0 (Rang 2) folgen aus H287. M² ist also sicher eine Scherung erster Stufe mit zwei Scherebenen. Offen (blind)
  ist, wo sie liegt und ob E1 gilt.
- E1: Für N mit N² = 0 und gleichen Singulärwerten schließen N, Nᵀ zu den 2×2-Matrizen (je Scherebene). Ob die Singulärwerte gleich sind,
  ist blind.
- C1: G₂ ist transitiv auf orthonormalen Paaren (a, b) (H240); erwartet wird derselbe Typ für allgemeine Paare. Für den Partner y im
  vierdimensionalen Kern ist das nicht überschlagen.
- C2: Bei zwei Wänden ist M = L_{xy} = 0.
- F1: f hat als Betragsquadrat einer in ψx, ψy bilinearen Größe nur die Moden 0, 2, 4 in φ, also f(φ + 180°) = f(φ). Mit doppelten
  Nullstellen bei 0°, 120°, 240° und dann auch bei 60°, 180°, 300° hätte f zwölf Nullstellen bei höchstens acht erlaubten. Erwartung:
  f ≡ 0, die ganze Kreisdrehung erhält x·y = 0, obwohl sie kein Automorphismus ist.
- F2: A(θ) ist vom Grad 4 in cos θ, sin θ (Moden 0, 2, 4), unter θ → θ + 120° invariant (Automorphismus). Erlaubt bleibt nur Mode 0.
  Erwartung: A(θ) und Σ tr(T²) sind konstant auf dem Kreis; sie unterscheiden die Kopien nicht. Die Leck-Energie aus H238 (Mode 6) misst
  dann eine andere Größe (fehlende Abgeschlossenheit) als der Assoziator.
- Nicht überschlagen und blind: A1, A2, A3, B1 (Zuordnung), B2, B3, C3, D2 bis D5, E2, E3, die Form von D(φ).

## Kriterien
- **K1 (Aufbau):** Alle 336 Scherungen haben denselben Aufbau, und (M, Mᵀ, [M, Mᵀ]) schließt zu sl(2) (A2), in beiden Werkzeugen.
- **K2 (erste Stufe):** Mindestens ein Operator der Liste D ist für alle zugehörigen Paare (oder Tripel) eine Scherung erster Stufe. Weil
  D1 schon feststeht, zählt K2 nur dann als neuer Befund, wenn E1 für diesen Operator gilt.
- **K3 (Wand):** E1 gilt (die Wandalgebra (+, −) steht im Turm ohne Spiegelwand) **und** E4 findet eine Aussage des Bestands, die diese
  Scherung zur Wand zu M macht.
- **K4 (Leck-Energie):** D(φ) = c·sin²(3φ/2) mit demselben c für alle Paare (nur Moden 0 und 3). Dann messen Scherung und H238 längs des
  Kreises dieselbe Abhängigkeit.
- **Urteil:** *trägt*: K1, K2 und K3. *trägt teilweise*: K1 und K2 mit E1, ohne E4. *widerlegt*: K1 oder E1 scheitert (die Scherung hat
  keinen einheitlichen Aufbau oder trägt die Wandalgebra nicht).
- **Erwartung:** *trägt teilweise*; E4 wird voraussichtlich nichts finden (H287 D).
- **Look-elsewhere:** Liste D hat fünf Einträge und einen Bericht zweiten Rangs. E3 liefert Zahlen bei der gesetzten Tiefe ½ ln 3; ein
  Treffer im Fenster [0,549074; 0,549784] zählt nicht als Herleitung (Tiefe, Normierung und Zuordnung sind gesetzt) und ändert das Urteil
  nicht. Keine Normierung wird nachträglich geändert.

## Werkzeugwahl
Python (numpy, ohne scipy) für alle Auszählungen: 336 Paare, Lie-Algebra-Abschluss in gl(16), HS(5), Fourier-Zerlegungen. Wolfram Language
exakt für: Tripel und Singulärwerte an allen 336 Paaren, Jordan-Typen, E1 und E2 symbolisch in t, F1 und F2 symbolisch im Winkel, HS(5)
an einer Stichprobe exakt. Qiskit und HDL-Vergleich sind nicht einschlägig (keine Schaltung, kein endlicher Steuerablauf).

## Folge, vorab festgelegt
- In jedem Fall: Register bleibt beim Zählpostulat, OP1 bleibt offen. Wiki und OP-Register werden nachgezogen.
- *trägt*: Entscheidung über eine Companion-Runde und über die Lesart beim Autor.
- *trägt teilweise* / *widerlegt*: keine Companion-Runde aus diesem Thread; Bericht mit Weggabel.
