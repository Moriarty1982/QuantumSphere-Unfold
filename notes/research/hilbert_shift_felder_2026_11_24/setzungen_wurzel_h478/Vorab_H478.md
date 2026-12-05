# Vorab H478 · Sind die „Halb“-Setzungen Ablesungen eines Punkts, und was bleibt als Wurzel?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k708 (Python, numpy/sympy), Gegenprobe k708b (Wolfram). Ordner
`setzungen_wurzel_h478/`. Modell: Fable für Hypothese, Kriterium, Vorwissen und Urteil; Rechnung durch ein kleineres Modell.
Anlass: Frage des Autors 05.12.2026, 18:52 MEZ: „wenn das nur mehrere namen für das selbe problem sind, kann man nicht mal untersuchen was die
alle vereint und auf einen punkt zusammenziehen?“

**Blindheit: teilweise nicht blind.** Teil A (Karte) ist eine Zusammenstellung vorhandener Ergebnisse. Die Operator-Identitäten in K1 sind aus
H380, H386, H389, H392 und H472 absehbar. Blind sind K2 (Bahn-Spann), K3 (Annullatoren in der Wandalgebra des Kerns, Vergleich 45° gegen 0°)
und die Zählung K4.

## Vorwissen geprüft
- Seed-Liste Stand v5.11.0: 6 Zahlen, 1 Bit (B4), 8 Setzungen (S1, S2, S3, S4, S6, S8, S10, S11).
- Z2-Formen: H379 (K = λ ⇔ 45°), H380 (K = ⅔ ⇔ Kern fair unter C; sechs Spiegelungen mit Achse 45°/135°, Familie T(a, b)), H386 (Z2 = S1 auf dem
  Kern + Vorzeichen β > 0), H387–H391 (Kanal des Kompensators), H389 (Klein-Gruppe {1, J_B = L8·C, X = R8·C, J_L = L8⁻¹R8}; einziger gemeinsamer
  +-Zustand ist der 45°-Strahl), H392 (Kern-Gruppe D4, stationär nur 0° und 45°), H472 (Viertelphase: Kern fest ⇔ 45°, i·C = 45°-Spiegelung).
- C1 („M zählt nur den Kern“, Teil von S2): H363, H474 (Zahl 2 hergeleitet), H475 (keine Symmetrie wählt die Kern-Moden, als invariante
  Funktionen geprüft), H476 (Seite (1 + J)/2 des Lichtrands gesetzt; Koide-Lichtbedingung zweiseitig), H471/H472 (g₀(w = 0) = Kernprojektor).
- u² = 0: H276/H277 (Nullkegel der Wandalgebra, Einbahn-Einheiten n± = e∓ i e±, u² = −AB; Tausch gelesen verlangt |A| = |B|), H284–H287, H296,
  H311 (HC-Projektor ½(1 ± j), die Zwei), H312, H372–H374 ((k+1)² und u² = 0 sind zwei Werte einer Konstanten an derselben Wand).
- S10: H359 (Gewichte (1 ± mz)/2 aus Stromerhaltung), H415 (S10 und S2 nur bei m = 0 verträglich, keine folgt aus der anderen).
- Orientierungs-Setzungen: H378 (S11 ≠ S4), H419, H446, H470 (S11 ≠ B4), H416/H417 (Alternativen sind Bilder unter Symmetrien; 85 Welten),
  H466 (B4 = relatives S₃-Element).
- Bilanzen: H415 (r15.3: „untereinander unabhängig, soweit der Bestand sie heute fasst“), v5-r12, `seed_ziel_erkundung/`.
- Nicht gefunden: eine Karte, die alle Einträge und ihre Nebenformen zusammen führt; eine Prüfung, ob C1 und u² = 0 aus demselben Zustand folgen
  wie Z2; Paare ohne Befund siehe Teil A.

## Hypothese
Die Formen Z2 (Kern 45°, fair, K = ⅔), C1 (Seite (1 + J)/2), HC-Hälften ½(1 ± j), Kompensator-Kanal, Viertelphase und u² = 0 sind Ablesungen
**eines Punkts**: des Strahls v₊ = (e₀ + e₈)/√2, des gemeinsamen +1-Eigenstrahls des Frame-Tauschs von links (J_B = L8·C) und von rechts
(X = R8·C). Wurzel-Setzung **W**: „Der Zustand, den M abliest, ist unter dem Frame-Tausch von beiden Seiten fest“ (S1 gilt für den Zustand,
nicht nur für die Regel).

## Aufbau
Sedenionen auf ℝ¹⁶ wie in k617 (H389): L8, R8, C16, G = −L8/2 − R8, J_B, X, J_L, Kern = span{e₀, e₈}. Kern-Moden wie in k704 (H474):
harmonische Polynome in (x₀, x₈), w₀ = x₀ + i x₈, Wirkung von G auf Polynome über die Kern-Drehung (Ladung 3k/2).

- **Teil A (Karte, nicht blind):** Matrix aller Paare aus {S1, S2, S3, S4, S6, S8, S10, S11, Z2, Z4, B4, u² = 0} mit Typ der Beziehung (folgt aus /
  gleichwertig / unabhängig / nur bedingt verträglich / ungeprüft) und Fundstelle; Zusammenfassung in Gruppen.
- **K1 (Identitäten):** auf dem Kern J_B = X = L8·C16 = σ_x (also Viertelphase mal Zeitumkehr = Frame-Tausch), C_B·C_X = |v₊⟩⟨v₊| auf ganz ℝ¹⁶
  (Rang 1), C_L = (1 + J_L)/2 = Kernprojektor, v₊ fair unter C16 (Gewichte ½ : ½), HC-Projektor e₊ = ½(1 + σ_x) = |v₊⟩⟨v₊| auf dem Kern.
  Erfüllt, wenn alle Reste < 10⁻¹².
- **K2 (C1 aus dem Punkt, blind):** Für k = 0 … 5: harmonischer Anteil h_k von ⟨v₊, x⟩^k; Spann der Bahn {e^{tG} h_k}. Erfüllt, wenn der Spann für
  alle k ≥ 1 genau span{Re w₀^k, Im w₀^k} (Dimension 2) und für k = 0 Dimension 1 ist. Kontrollen: (a) dasselbe vom 0°-Strahl e₀ aus; (b) von
  einem Strahl außerhalb des Kerns (z. B. (e₀ + e₁)/√2) in Dimension 4 (Quaternionen, k ≤ 3): Spann größer als 2.
- **K3 (u² = 0 aus dem Punkt, blind):** Wandalgebra des Kerns 𝔚 = span{i, j, k} mit i = L8|Kern, j = J_B|Kern, k = j·i. Menge
  {u ∈ 𝔚 : u·v₊ = 0} und {u ∈ 𝔚 : uᵀ·v₊ = 0}. Erfüllt, wenn beide je genau eine Gerade sind, auf ihr u² = 0 gilt und die zwei Geraden die
  Einbahn-Einheiten n± aus H277 sind. Kontrolle: derselbe Schritt für den 0°-Strahl (erwartet: Nullgeraden bezüglich C statt J_B).
- **K4 (Zählung, blind im Ausgang):** Für jede Form der Liste F = {Z2, Z4, C1, u² = 0, β > 0/Kanal, HC-Hälften, Viertelphase, S10} festhalten:
  folgt sie aus W und dem Bestand allein, oder braucht sie zusätzlich eine eigene Lesart (welche)? Gezählt werden die verschiedenen zusätzlichen
  Lesarten.

## Urteil, vorab festgelegt
- **trägt:** K1–K3 erfüllt und in K4 folgen alle Seed-Einträge der Gruppe (Z2, Z4, C1 in S2) aus W und dem Bestand ohne eigene Lesart. Dann
  könnte die Seed-Liste sinken (Entscheidung des Autors).
- **trägt teilweise:** K1 erfüllt, K2 oder K3 erfüllt, aber in K4 bleibt mindestens eine eigene Lesart je Seed-Eintrag nötig. Dann ist W eine
  gemeinsame Darstellung (Umbenennung mit Wert), die Zahl der Einträge bleibt gleich.
- **widerlegt:** K1 verletzt, oder weder K2 noch K3 erfüllt, oder die Kontrollen in K2/K3 zeigen, dass der Punkt 45° keine Rolle spielt
  (0° leistet in K2 und K3 dasselbe mit denselben Operatoren).

## Seed-Liste
Senken könnte der Test Z2 (als Folge von W) und den Teil C1 von S2; im besten Fall Z2 gegen eine verschärfte Fassung von S1 tauschen.
Eine Umbenennung senkt die Zahl nicht. Die Orientierungs-Setzungen (S3-Bit, S4, S11, B4) und S6, S8, S10 werden nur kartiert, nicht neu getestet.

## Grenzen, vorab
W ist selbst eine Setzung. Die Koide-Ablesung (√m-Vektor) und die Zählung von M sind nach H472 getrennte Ablesungen; dass beide denselben
Zustand lesen, wird hier nicht bewiesen, nur geprüft, ob ein gemeinsamer Zustand möglich ist. H372 (zwei Werte einer Konstanten) bleibt bestehen.
