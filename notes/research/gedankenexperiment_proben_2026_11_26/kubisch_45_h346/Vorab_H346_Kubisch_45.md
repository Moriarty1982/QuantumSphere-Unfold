# Vorab-Notiz H346 (k573): Auseinanderziehen der Mitte auf einer x³-Bahn, Lichtachse am Ende unter 45°

Stand 02.12.2026, vor der Rechnung. **Großteils nicht blind** (siehe unten). Anlass: Autor 02.12.2026, 08:25 MEZ, im Anschluss an H344 und die
Skizze `/mnt/project-files/zwei-sonden-bild/zwei_sonden_bild_v3.png`: „prüfe, was passiert, wenn man annimmt, dass bei diesem gedanklichen
Auseinanderziehen der Mitte die Punkte nicht sauber nach links und rechts, sondern eine x³-Bewegung beschreiben, so dass die Lichtachse am Ende in
einem 45°-Winkel laufen würde“. Bezug: OP4 (Lepton-Phase), OP1 (Lage von M). Nummern: H346, k573 (gegen `main` und offene PRs geprüft; der
Vorzeichen-Thread nimmt H347).

## Vorwissen geprüft
- **H344 (k571) und Skizze v3:** Bild in der Ebene (Zeit t waagerecht, E/B-Dominanz senkrecht, Licht = Nullachse); Mitte → Enden ±∞ durch den
  Tausch J (t ↦ −1/t); Enden = ein Punkt (Höhenlinie r70/H285); Schatten z = a e^{iφ} + b e^{−iφ}; nachträglich: Neigung 57,57° = Lage von M (r70).
- **H290 (k507):** (F/√2)³ = −1 für jedes δ genau dann, wenn der Kern bei ±45° steht (gleichbedeutend mit K = ⅔).
- **H293/H295:** Darstellung genau bei δ = π/12 + nπ/6; (G) zeigt 3δ = 45° ab Grad 3.
- **H294, H322:** Am Baum (Kern 45°, δ = π/12 + nπ/6) ist m_e = 0, m_μ/m_τ = 7 − 4√3 (+20,7 %); Daten liegen 2,27° (= φ) daneben.
- **H317–H319:** Tausch Drehung ↔ Schub fest ⇔ Kern 45°; Spiegel-Lesart = Minkowski-Zeit (Licht unter 45° im Raum-Zeit-Diagramm, c = 1).
- **H149, H159:** Fixpunkte von J auf der 45°-Linie (|a| = |b|).
- Suche nach „x³“, „kubisch“, „dritte Potenz“ in `notes/research/`: außer H290/H295 (Kubus des Kernelements) kein Vorbefund zu einer kubischen Bahn.

## Zwei Lesarten (beide werden gerechnet)
- **Lesart R (reell, in der Skizze):** Die zwei Punkte laufen auf y = k·t³ (ungerade: ein Punkt nach rechts oben, der andere nach links unten).
  „Lichtachse am Ende unter 45°“ heißt entweder (R1) die Gerade durch beide Endpunkte steht unter 45° (k·t_e² = 1) oder (R2) die Bahn läuft am Ende
  unter 45° ein (3k·t_e² = 1).
- **Lesart K (komplex, Phase):** Die Bewegung ist die dritte Potenz einer Phase, w = z³. Endrichtung 45° ⇒ Anfangsrichtungen sind die drei
  Kubikwurzeln von e^{iπ/4}: 15° + k·120°.

## Hypothese H346
(a) In Lesart R ist der 45°-Winkel nur mit einer festgelegten Einheit zwischen t- und E/B-Achse bestimmt; ohne sie ist er Konvention (jede Skala
macht aus der Bahn einen anderen Winkel). Ungerade x³ gibt automatisch das J-Paar (eine Seite elektrisch, die andere magnetisch).
(b) In Lesart K liefern die drei Kubikwurzeln drei Richtungen im Abstand von 120° mit Phase δ = π/12 = 15°, also drei Generationen am **Baum**
(H322): m_e = 0, m_μ/m_τ = 7 − 4√3. Mit Kern bei 45° (H290) folgt K = ⅔. φ = 2,27° folgt nicht.

## Entscheidungskriterien (vor der Rechnung)
- **K-a:** Skalierung der senkrechten Achse um λ ∈ {0,5; 1; 2}: Ändert sich der Endwinkel, ist 45° in Lesart R eine Konvention ⇒ (a) **trägt**
  (dann kein physikalischer Inhalt ohne Einheitenwahl). Endwinkel der Bahn in R1 und Sehne in R2 werden angegeben (erwartet arctan 3 = 71,57° bzw.
  arctan ⅓ = 18,43°) und gegen die Winkel des Bestands verglichen (45°, 57,57°, 30°, 60°, 15°, arccos ⅓); Treffer < 0,1° werden gemeldet, aber nur als
  nachträglich.
- **K-b:** Brannen-Massen m_k ∝ (1 + √2 cos(δ + 2πk/3))² bei δ = 15°: m_e/m_τ < 10⁻¹⁰ und m_μ/m_τ = 7 − 4√3 auf 10⁻¹² ⇒ (b) **trägt** (Baum). Liegt
  δ = 15° innerhalb 0,1° des gemessenen Lepton-δ (12,73°), wäre das ein Treffer; erwartet ist 2,27° Abstand = φ. Zusätzlich: Kern-Kubus (F/√2)³ bei
  45° gleich −1 (Kontrolle H290).
- **Gesamturteil:** trägt teilweise, wenn (a) und (b) wie erwartet ausgehen (Struktur ja, φ nein); trägt, nur wenn φ folgt; widerlegt, wenn die drei
  Kubikwurzeln nicht auf den Baum führen.

## Was nicht blind ist
K-a ist Geometrie, das Ergebnis steht fest. K-b folgt aus H290/H322 im Kopf (15° = π/12 ist die Baum-Phase). Blind offen ist nur, ob eine der zwei
reellen Winkelzahlen (71,57°, 18,43°) einen Winkel des Bestands trifft.

## Werkzeuge
Python (numpy/sympy, k573); Wolfram (k573b) symbolisch für die Kubikwurzeln, Brannen-Massen am Baum und die Winkel der reellen Bahn. Qiskit nicht
geeignet. Kein HDL/MMA-Vergleich.
