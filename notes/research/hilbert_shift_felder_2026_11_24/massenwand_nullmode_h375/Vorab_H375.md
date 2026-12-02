# H375 · Hat die H270-Gleichung selbst eine Wand mit Nullmode in Richtung e₈?

02.12.2026, vor der Rechnung. Anlass: Weggabel aus H374, Option (b), vom Autor auf der Karte gewählt (2.12.2026, 23:17). Nummern H375,
k603 (Wolfram, Hauptrechnung), k603b (Python, Gegenprobe), gegen main und die offenen Zweige geprüft. Arbeitsteilung nach der Regel des
Autors vom 2.12.2026.

## Ausgangslage

H374: Die φ⁴-Wand trägt Spiegel (Profil), Null (Nullmode der Lage) und Verdrehung (Formmode); mit glatter Zählung und Lage-Lesart folgt
½ ln 3. Gesetzt blieben die Lage-Lesart, die Wandform φ⁴ und die glatte Zählung. Die Wand war ein eigenes skalares Feld, nicht die
H270-Gleichung.

## Idee

Die H270-Gleichung ist linear; eine Wand kann sie nur über einen ortsabhängigen Massenterm tragen. Längs e₈ (Querimpuls null):
Γ₈∂₈ψ + m(x₈)Mψ = 0, also ∂₈ψ = m(x₈)Γ₈Mψ. Wechselt m sein Vorzeichen (Kink, m → ±μ), gibt es nach Jackiw–Rebbi Nullmoden genau zu den
reellen Eigenwerten λ von Γ₈M mit passendem Vorzeichen, ψ ∝ exp(λ∫m), unabhängig von der Form von m (Index). Kandidaten für M aus dem
Bestand: 1, L(e₈), R(e₈), J = −L(e₈)R(e₈), G = −½L(e₈) − R(e₈) (H247/H270). Erwartung vor der Rechnung (nicht blind, aus H288):
Γ₈G = ½ + J mit den Eigenwerten 3/2 (Kern) und −½ (Richtungen). Dann trennte eine G-Massenwand Kern und Richtungen (Kink: nur der Kern
gebunden, Antikink: nur die Richtungen), und die Abklingraten stünden 3 : 1, die Wand aus H275 mit η = ½ ln(3/1) = ½ ln 3.

## Teilweise nicht blind

Γ₈G = ½ + J folgt aus H288 (G = −L(e₈)(½ + J)); das Jackiw–Rebbi-Argument ist Lehrbuch. Blind sind: die Spektren von Γ₈M für die übrigen
Kandidaten, die Zahl und Lage (Kern/Richtungen) der normierbaren Nullmoden für Kink und Antikink, die Unabhängigkeit vom Profil, ob die
Quer-Γ_a die gebundenen Kernmoden mischen (C Γ_a C), und die Lage gegen den Korridor.

## Vorwissen geprüft

H247, H270 (`op2_dirac_nativ_h270`), H275 (`rapiditaet_wand_h275`: Stufe k₁ → k₂ ist ein Boost mit η = ½ ln(k₁/k₂); Ladungen 3/2 : ½
nachträglich), H288 (`eingabe_halb_h288`), H318, H372–H374. Im Repo keine Massenwand oder Jackiw–Rebbi-Rechnung (Suche „Jackiw“,
„Domänenwand“). Zurückgestellte Ideen I1–I8 gesichtet, keine greift direkt.

## Rechnung

A. Eigenwerte von Γ₈M für M ∈ {1, L(e₈), R(e₈), J, G}, getrennt nach Kern C und Richtungen A; reell oder imaginär.
B. Kink m = μ tanh x₈ und Antikink: ψ = cosh(x₈)^{μλ} v für Eigenvektoren v; Lösung der Gleichung symbolisch; normierbar genau für μλ < 0;
   Anzahl und Lage der Nullmoden. Profilunabhängigkeit: zweites Profil m = μ·erf(x₈) numerisch (Normierbarkeit).
C. Für M = G: Verhältnis der Abklingraten und η = ½ ln(Verhältnis); Vergleich mit H275/H288; C Γ_a C für die Quer-Γ_a aller 35 Tripel.
D. Lage gegen den Korridor [0,549074; 0,549784] (nur wenn η aus C ohne weitere Wahl folgt).

## Kriterien

- **Trägt:** Ein Bestandselement M (ohne neue Wahl) gibt für jedes Kink-Profil exakte Nullmoden, die den Kern auszeichnen, und das
  Ratenverhältnis legt η = ½ ln 3 fest, ohne dass die Lage-Lesart oder die Wandform gesetzt werden muss.
- **Trägt teilweise:** M = G gibt profilunabhängige Nullmoden und das Verhältnis 3 : 1 (η = ½ ln 3), aber der Vorzeichenwechsel von m
  (die Existenz der Wand) oder die Lesart von η als β bleibt gesetzt. Dann fiele aus dem Wandbild von H374 die Setzung „Wandform φ⁴“ weg.
- **Widerlegt:** Kein Kandidat gibt reelle Eigenwerte von Γ₈M, oder das Ratenverhältnis ist nicht 3 : 1.

**Seed-Liste:** Bei „trägt“ fiele die Lesart β_sym = ½ ln 3 auf eine Herleitung (Register bliebe bis zur Entscheidung des Autors beim
Zählpostulat; Zahl gleich, da das Wandbild keinen Eintrag hat). Sonst Zahl gleich. Kein Parameter an β angepasst.
