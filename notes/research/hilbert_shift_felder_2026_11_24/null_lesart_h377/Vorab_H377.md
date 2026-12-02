# H377 · Folgt die Lesart β = η aus der Wandgleichung selbst?

02.12.2026, vor der Rechnung. Anlass: Auftrag des Autors „erst h377“ (2.12.2026) nach dem Halt des Strangs H368–H376. Nummern H377,
k605 (Wolfram, Hauptrechnung), k605b (Python, Gegenprobe), gegen main und die offenen Zweige geprüft. Arbeitsteilung nach der Regel des
Autors vom 2.12.2026.

## Ausgangslage

Nach H374–H376 bleibt im Wandbild genau eine Setzung offen: die Lesart **β = η** („M liest die Rapidität der Stufe“, H275 K2; H271:
β_sym ≈ ½ ln 3). Die Stufe zwischen Kern (Rate 3/2) und Richtungen (Rate ½) der Gleichung Γ₈ψ′ + m(x)Gψ = 0 (H270, H375) hat
η = ½ ln 3. Der Bestand liest eine verlustfreie Stufe als Boost: Messwert tanh η = ½ (Lorentz-Lesart, H275 A2) oder Amplitude
e^(−η) = 1/√3 (Hopf-Wert, H275 C2). β = η selbst ist die Null-Lesart (H276: bei u² = 0 ist Tiefe = Geschwindigkeit; H277: kein Grund
für u² = 0; H284–H287 und H296: fünfmal umbenannt).

## Idee

Die Gleichung hat mehr als die e₈-Richtung. Mit Querimpuls p längs e_a (a = 1…7) lautet der Fluss längs x₈ ψ′ = N(p)ψ mit
N(p) = mΛ + i p Γ₈Γ_a, Λ = Γ₈G = ½ + J, Γ_μ = L(e_μ). Der spurfreie Teil T(p) = mJ + i p Γ₈Γ_a entscheidet über die Art des Flusses:
T² > 0 Schub (Spiegel-Lesart, Messwert tanh), T² = 0 Null-Fluss (β = η), T² < 0 Drehung. Frage: Gibt es einen **nativen** Punkt
(ohne Wahl), an dem der Fluss null ist **und** die Stufe dort η = ½ ln 3 trägt? Dann folgte β = η aus der Gleichung.

## Nicht blind

Analytisch vorab erwartet (deshalb kein blinder Teil): Wenn Γ₈Γ_a mit J antivertauscht und (Γ₈Γ_a)² = −1 gilt, ist
T² = m² + (ip)²(Γ₈Γ_a)² = m² + p² für reelles p, also null nur bei p = ± i m (Schwelle, Wick-Kegel). An dieser Stelle fallen die
Eigenwerte ½m ± √(T²) zusammen (½m, Jordan-Block): das Verhältnis der Raten wird 1, also η = 0. Blind sind: ob die Antivertauschung
für alle a gilt, ob Γ_a Kern und Richtungen mischt oder trennt, die Querausbreitung der Wandmoden (Kern flach? Richtungen mit
Lichtgeschwindigkeit?) und die Lage aller Lesungen am Null-Punkt gegen den Korridor.

## Vorwissen geprüft

H275 (`rapiditaet_wand_h275`: Stufe = Boost, Kandidaten C1 ½, C2 1/√3, C3 ½ ln 3; K2 nur mit neuer Setzung), H276 (`null_fluss_h276`),
H277 (`einbahn_h277`), H270 (`op2_dirac_nativ_h270`, Spektralversatz ½), H288 (Γ₈G = ½ + J, Rapidität von ½ + J), H318 (Tiefen-Erzeuger
null genau auf dem Lichtkegel, Spiegel-Lesart = Minkowski-Zeit), H371 (Tiefe = ln r Spiegel, x₈ Null), H372 (Null-Lesart braucht c = 0,
Hardy-Grenzfall), H374–H376 (Wandbild), Bilanz H284–H287 und H296 (u² = 0 umbenannt). Zurückgestellte Ideen I1–I8 gesichtet, keine greift.

## Rechnung (Wolfram k605, Gegenprobe Python k605b)

A. **Struktur.** Γ_μ = L(e_μ) auf den Sedenionen, μ = 1…8: Antikommutatoren {Γ_μ, Γ_ν} = −2δ? (Γ₈Γ_a)²? {J, Γ₈Γ_a} = 0 für a = 1…7?
   [Λ, Γ_a]? Bildet Γ_a den Kern span{1, e₈} in die Richtungen ab (P_K Γ_a P_K = 0)?
B. **Art des Flusses.** Eigenwerte von N(p) und T(p)² für reelles p (euklidisch) und für zeitartigen Impuls (eine Querrichtung als
   Zeit, p² → p² − E²): Ort des Null-Flusses; Eigenwerte und Jordan-Struktur von N dort.
C. **Wandmoden quer.** Einzelwand m = μ tanh x: Nullmoden (Kern am Antikink, Richtungen am Kink, H375); wirksamer Queroperator
   P Γ₈Γ_a P auf dem Nullmoden-Raum; Querdispersion E(p) der Wandmoden (Kern flach / Richtungen mit Geschwindigkeit 1?).
D. **Lesungen am Null-Punkt.** Vorab festgelegte Kandidaten, ohne weitere Wahl: (D1) Verhältnis der Raten dort → η_0 = ½ ln(k₁/k₂);
   (D2) Lorentz-Lesart tanh η_0; (D3) Parameter des parabolischen Flusses je Wandbreite (Nilpotent-Anteil/Spuranteil); (D4) Querimpuls
   |p|/m am Null-Punkt. Jede Lesung gegen den Korridor [0,549074; 0,549784].

## Kriterien

- **Trägt:** Es gibt einen nativen Punkt (reelles p oder eine Konfiguration des Bestands ohne neue Wahl), an dem der Fluss null ist und eine
  der Lesungen D1–D4 dort im Korridor liegt (η = ½ ln 3 als Geschwindigkeit). Dann folgt β = η aus der Gleichung.
- **Trägt teilweise:** Null-Fluss und η = ½ ln 3 kommen gemeinsam vor, aber nur auf einem gewählten Ort (Schwelle, Lichtkegel) oder nur
  nach Umbenennung einer bestehenden Setzung.
- **Widerlegt:** Wo der Fluss null ist, liegt keine Lesung im Korridor (z. B. η_0 = 0), und wo η = ½ ln 3 gilt, ist der Fluss ein Schub
  (Lesungen ½ bzw. 1/√3). Dann schließen sich β = η und η = ½ ln 3 in derselben Gleichung aus.

**Seed-Liste:** Z1 (β_sym) fiele nur bei „trägt“ und nur, wenn keine neue Setzung entsteht; das Register bliebe bis zur Entscheidung des
Autors beim Zählpostulat. Sonst Zahl gleich. Nichts wird an β angepasst.
