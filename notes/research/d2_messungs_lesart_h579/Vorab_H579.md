# H579 (k852) · Folgt D2 aus der Messungs-Lesart des Heisenberg-Kompensators? Vorab-Notiz

11.12.2026, vor der Rechnung. Auftrag des Autors (Karte nach Runde v5-r87: „D2 aus Messungs-Lesart prüfen“). Strang Z2 (OP3).
Hypothese, Kriterium, Vorwissen und Urteil: Claude Fable 5.2. H578/k851 sind durch PR 948 belegt, daher H579, k852.

## Frage
H570 hat Z2 (K = ⅔) auf die Setzung D2 umgeschrieben: der Abschluss-Sektor P̂ der Gleichung [g, P̂] = 0 ist der Strahl des Zustands.
Der Bestand liest den Kompensator auch als Messung (v4.9.0-r04.3, r27, v4.10.0-r70.2): C = ½(1 + J), A = ½(1 − J), nicht selektiver
Schritt ρ ↦ CρC + AρA. **Hypothese:** D2 ist die Aussage „die nicht selektive Messung längs der HC-Achse ändert den Zustand nicht“, und
der Bestand verlangt diese Aussage für den Kern-Zustand der Massen aus einem Grund, der Z2 nicht voraussetzt.

## Vorwissen geprüft
- H570 (Ergebnis_H570.md): Defekt = ½‖[g, P_ψ]‖², auf dem Kern cos² 2θ; D2 gesetzt; C3: der Bestand gibt P̂ keinen Rang.
- v4.10.0-r70.2: HC = Messung entlang b_C, p₊ = (1 + b_C)/2; behaltenes Stück am Pol R; nicht selektiv bleibt der Schatten auf der Achse.
  r70.1: Höhen der Frames b_C = 1 (R), 1/γ_L (M), 0 (P), −1/γ_L (T). v4.10.0-r23.2: die Kompensator-Kaskade endet bei R.
- H359 (S10): Gewichte (1 ± mz)/2 des HC aus der Stromerhaltung, Bornsche Regel. H356: fairer HC und glatte Zählregel.
- H386: J_B auf dem Kern 1:1 gibt K = ⅔ aus S1 und einem gesetzten Vorzeichen. H388: 15 Stellen rechnen mit J_B (Frame-Kompensator),
  7 mit L8⁻¹R8 (Kern-Projektor), 𝓗_C endet bei einem abstrakten J² = 1. H389: einziger gemeinsamer Fixstrahl ist der 45°-Strahl.
- H297: der Kompensator ½(1 + J_B) bildet den gemeinsamen Teil von M und T. H547: „Kernstrahl eindeutig unter J_B“ ist T1, nur umbenannt.
- H379, H380: K = λ nur über θ = 45°; Kern 45° ⇔ fair unter der Zeitumkehr.
Kein Vorbefund prüft D2 gegen den nicht selektiven Schritt. **Nicht blind:** Teil a steht vor der Rechnung fest (Handrechnung unten),
ebenso die Zahlen von Teil b und die Erwartung zu Teil c. Blind ist nur die Durchsicht der festen Quellenliste in Teil b.

## Handrechnung (Erwartung)
Für g² = 1, g symmetrisch ist Φ_g(ρ) = CρC + AρA = ½(ρ + gρg). Also Φ_g(ρ) = ρ ⇔ [g, ρ] = 0, und für ρ = P_ψ gilt
‖P_ψ − Φ_g(P_ψ)‖² = ½(|ψ|⁴ − ⟨ψ, gψ⟩²) = ½·Defekt aus H570. D2 und „Messung stört nicht“ wären damit dieselbe Gleichung.
Auf dem Kern: Φ_{J_B}(P_θ) = p₊P₄₅ + p₋P₋₄₅ mit p± = (1 ± sin 2θ)/2, Höhe b_C = sin 2θ.

## Teile und Kriterien
- **H579a (exakt, nicht blind):** Auf den Sedenionen gelten für g ∈ {J_B, X, J_L}: Φ_g(P_ψ) = P_ψ ⇔ [g, P_ψ] = 0; Störung = ½·Defekt;
  die Mittelung über die Klein-Gruppe ist Φ_B∘Φ_X; ihre reinen Fixpunkte auf dem Kern sind genau ±45°. Erfüllt, wenn alle Reste < 10⁻¹⁰
  (Python) und in Wolfram exakt 0.
- **H579b (Bestand, Durchsicht blind; Zahlen nicht blind):** Feste Quellenliste: v4.9.0-r04.3, r27; v4.10.0-r23.2, r70.1, r70.2; `thm:hc-spectral-projector`,
  `prop:compensator`; v5-r02.3; H297, H359, H386, H388, H547. Erfüllt, wenn mindestens eine Stelle den Kern-Zustand der Massen als
  ungestörten Zustand (behaltenes Stück, Pol der HC-Achse) des J_B-Kanals festlegt, ohne den 45°-Strahl, K = ⅔ oder die Kanalwahl
  vorauszusetzen. Dazu die Zahlen: Kern-Winkel und K = 1/(3 cos² θ) (Koide-Winkel als Kern-Winkel, gesetzte Ablesung wie H379) auf den
  Höhen der vier Frames aus r70.1.
- **H579c (Erwartung notiert):** Messgrößen der Generationsfelder U_k (Lage (N) und (G), δ = π/12, π/12 − φ, π/6): Anteile
  p±,k = (1 ± ⟨U_k, J_B U_k⟩)/2. Vier vorab feste Ablesungen: A1 m_k ∝ p₊,k; A2 √m_k ∝ p₊,k; A3 m_k ∝ p₋,k; A4 √m_k ∝ p₋,k.
  Erfüllt, wenn eine Ablesung K = ⅔ auf 10⁻⁹ gibt, ohne dass ein Kern-Zustand bei 45° gesetzt wird. Erwartung: A2, A4 geben K = ½ für
  jedes δ, A1, A3 liegen zwischen 0,375 und 0,5; nicht erfüllt.

## Urteil nach Vorab-Regel
- **trägt:** a und b erfüllt. Dann ist D2 hergeleitet, und Z2 hinge nur noch an der Messungs-Lesart (Seed-Eintrag Z2 könnte fallen;
  Streichung Sache des Autors).
- **trägt teilweise:** a erfüllt, b nur mit einer gesetzten Zutat (Kanalwahl, Wörterbuch Kern ↔ Dublett) oder nur c erfüllt.
- **nur umbenannt:** a erfüllt, b und c nicht. D2 heißt dann „der Kern-Zustand wird vom HC nicht gestört“.
- **widerlegt:** a nicht erfüllt, oder der Bestand legt den Kern-Zustand der Massen auf eine Höhe, die der HC stört.

## Seed-Liste
Könnte Z2 senken (bei „trägt“). Stand 6 Zahlen, 1 Bit, 8 Setzungen.

## Werkzeuge und Frames
Python (numpy, Sedenionen wie k840) als Hauptrechnung, Wolfram exakt als Gegenprobe (Identitäten und Kern-Kanal). Qiskit nicht nötig
(der Kanal ist eine 2×2- bzw. 16×16-Abbildung ohne Schaltungsfrage). Frame: Rechnung in der Algebra (kein Frame); die Höhen b_C stammen
aus der Frame-Kugel r70 (Achse b_C), K ist eine Ablesung im Materie-Frame; der Vergleich braucht das Wörterbuch Kern-Dublett ↔ Feld-Dublett,
das hier nicht vorausgesetzt, sondern in Teil b gesucht wird.
