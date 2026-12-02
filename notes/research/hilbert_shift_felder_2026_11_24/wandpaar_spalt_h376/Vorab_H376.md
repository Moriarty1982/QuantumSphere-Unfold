# H376 · Wandpaar als Spalt mit G-Masse: Vergleicht der Spalt beide Raten an einer Stelle?

02.12.2026, vor der Rechnung. Anlass: Weggabel aus H375, Option (b), vom Autor auf der Karte gewählt (2.12.2026, 23:25). Nummern H376,
k604 (Wolfram, Hauptrechnung), k604b (Python, Gegenprobe), gegen main und die offenen Zweige geprüft. Arbeitsteilung nach der Regel des
Autors vom 2.12.2026.

## Ausgangslage

H375: Mit G als Masse hat die H270-Gleichung längs e₈, Γ₈ψ′ + m(x)Gψ = 0, exakte Nullmoden: am Antikink der Kern (Rate 3/2·μ), am Kink
die 14 Richtungen (Rate ½·μ), profilunabhängig. Das Verhältnis 3 : 1 gibt η = ½ ln 3. Gesetzt blieben (i) der Vorzeichenwechsel der Masse,
(ii) dass die zwei Raten an zwei getrennten Wänden (Kink, Antikink) verglichen werden, (iii) β = η.

## Idee

Ein Wandpaar, m_d(x) = μ[tanh(x + d/2) − tanh(x − d/2) − 1] (außen −μ, im Spalt der Breite d etwa +μ), ist **eine** Feldkonfiguration mit
Kink (links) und Antikink (rechts). Mit Λ = Γ₈G = ½ + J (symmetrisch, Eigenwerte λ = 3/2 auf dem Kern, −½ auf den Richtungen) ist
D = Γ₈(∂ − mΛ), und D†D zerfällt in Blöcke H_λ = −∂² + λ²m² + λm′ (supersymmetrische QM mit W = λm). Im Paar gibt es keine exakten
Nullmoden mehr (Index 0 je Block); die beiden Wandmoden werden zu Fast-Nullmoden mit Energie E_λ(d) > 0. Frage: Gibt der Spalt eine Größe,
die Kern- und Richtungsrate in derselben Konfiguration vergleicht, und fällt damit Setzung (ii)? Gibt er darüber hinaus eine Zahl für β
ohne die Lesart β = η?

## Nicht blind

Dass die Fast-Nullmoden für großes d wie exp(−c·|λ|μd) gegen null gehen, mit Exponentenverhältnis 3, ist aus der WKB-Überlappung zu
erwarten. Ebenso, dass H_λ für λ und 1 − λ dieselbe sech²-Mulde hat, wenn μw = 1 (λ(λ − 1) = 3/4 für beide Eigenwerte, weil die Eigenwerte
von ½ + J zusammen 1 ergeben). Blind sind: die Konstante c, die Werte E_λ(d) bei endlichem d, ob die Moden an den erwarteten Wänden sitzen,
ob es ein ausgezeichnetes d* gibt (siehe C) und die Lage der daraus gelesenen Zahlen gegen den Korridor.

## Vorwissen geprüft

H375 (`massenwand_nullmode_h375`), H374 (`wand_nullmode_h374`: φ⁴-Wand, Formmode ω/m = sech(½ ln 3)), H275 (`rapiditaet_wand_h275`:
Stufe k₁ → k₂ ist ein Boost mit η = ½ ln(k₁/k₂)), H288 (Γ₈G = ½ + J), H372 (Spalt/Hardy-Grenzfall auf ℝ × S³). Suche „Wandpaar“, „Spalt“,
„Tunnel“, „kink-antikink“ im Repo: kein Wandpaar mit Massenterm gerechnet. Zurückgestellte Ideen I1–I8 gesichtet, keine greift direkt.

## Rechnung

A. **Struktur.** D†D = −∂² + m²Λ² + m′Λ symbolisch; Blöcke H_λ. Index je Block für das Paar (Lösungen von Dψ = 0 nicht normierbar).
B. **Spektrum im Spalt.** μ = 1, Breite der Einzelwand w = 1, d ∈ {1, 2, …, 10}: tiefste Eigenwerte von H_λ (λ = 3/2, −½) und Partner
   DD†, Schwerpunkt der Fast-Nullmode (an welcher Wand). Asymptotik: Fit ln E_λ(d) ≈ a_λ − κ_λ d; Verhältnis κ_K/κ_A; Kontrolle mit μ = 2.
C. **Ausgezeichnetes d.** Drei vorab festgelegte Kandidaten, ohne weitere Wahl: (C1) Schnitt E_K(d) = E_A(d); (C2) E_K(d) erreicht die
   Kontinuumsschwelle der Richtungen (¼μ²); (C3) d, an dem das Verhältnis ln E_K / ln E_A exakt 3 wird. Für jedes existierende d* die
   Lesungen ½ ln(E_A/E_K)/(μd*) und ½ ln(ln E_K/ln E_A) und deren Lage gegen den Korridor [0,549074; 0,549784]; dazu die Quote: welcher
   Anteil eines d-Bereichs [1, 10] fiele zufällig in den Korridor.
D. **Gleiche Mulde.** Für die Einzelwand bei μw = 1: H_K und H_A haben dieselbe Mulde −¾ sech² und verschiedene Schwellen 9/4 und 1/4;
   gebundene Zustände je Block (Pöschl–Teller mit ν = ½) und ihr Abstand zur Schwelle.

## Kriterien

- **Trägt:** Der Spalt liefert ohne gesetztes d eine Größe, die beide Raten in einer Konfiguration vergleicht und unmittelbar β (nicht nur
  η über β = η) gibt, und diese liegt im Korridor. Dann fielen Setzung (ii) und die Lesart β = η.
- **Trägt teilweise:** Beide Wandmoden existieren im selben Paar mit Exponentenverhältnis 3 (Setzung (ii) fällt im Wandbild weg), aber β
  bleibt nur über β = η erreichbar, oder ein ausgezeichnetes d* braucht eine Wahl.
- **Widerlegt:** Im Paar bleibt das Verhältnis 3 : 1 nicht erhalten (kein Grenzwert 3) oder eine der beiden Fast-Nullmoden verschwindet.

**Seed-Liste:** Bei „trägt“ fiele die Lesart β_sym = ½ ln 3 auf eine Herleitung (Register bliebe bis zur Entscheidung des Autors beim
Zählpostulat). Sonst Zahl gleich. Kein Parameter an β angepasst; d wird nicht an den Korridor angepasst, Treffer in C werden mit Quote
gemeldet.
