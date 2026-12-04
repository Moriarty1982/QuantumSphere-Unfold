# H419 · Sind die Lage (S4 ⇔ SÂ) und das Vorzeichen der Brannen-Phase δ dasselbe Bit? Vorab

04.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, 04.12.2026, „prüfe das mal“ zur Weggabel 2 nach H418 (H418, nachträglich:
der Wandprodukt-Operator L(n₃) bildet (Lage N, +δ, σ = +1) auf (Lage G, −δ, σ = +1) ab). Hypothese, Kriterium und Urteil schreibt das starke
Modell; Rechnung und Gegenprobe das kleine. Nummern H419, k649.

## Ausgangslage und Vorwissen geprüft
- **H378** (`zweig_lage_h378/`): Für alle 1344 (N)- und 336 (G)-Fälle gilt σ·λ = 2ℓ sin 6δ (exakt). Mit λ > 0 heißt das σ = ℓ·sign(sin 6δ).
  Das Feldbild sieht also nur das **Produkt** aus Lage ℓ und Vorzeichen von sin 6δ.
- **H418** (`vierte_richtung_seed_h418/`, k648): L(n₃)U_k = u(−θ_k, n₃n_k): Lage und δ wechseln zusammen, σ bleibt.
- **H405** (`hand_konvention_h405/`): Die Spiegelung K (absolute Hand) spiegelt Hand, Uhr, Ladung, Wörterbuch, Lage und δ_CP gemeinsam
  und ist Konvention; unter K bleiben σ = ℓ und sin δ_CP relativ zur gespiegelten Einheit gleich.
- **H404/S6:** Die Einheit i = sign(c)·R(e₈) ist durch die positive Frequenz festgelegt. Ein globaler Wechsel δ → −δ aller Brannen-Phasen
  ist im ℂ-linearen Wörterbuch (S8) eine komplexe Konjugation, also ein Wechsel von i.
- **Seed-Liste (Stand H418):** Das Vorzeichen der Bäume (+π/12, +π/6) steckt in S3, die Versatzvorzeichen (π/12 − φ, π/6 − φ) in S3/S11,
  die Lage in S4, das Bit SÂ = s ist durch S4 und das Wörterbuch gegeben (σ = ℓ bei δ = π/12), B2 ist das Zweig-Bit (Vorzeichen δ_CP).
- **H417:** Im Datenfenster unterscheiden sich zwei Klassen nur im gemeinsamen Wechsel von Zweig (D6) und Lage-Bit s (D7): δ_CP 91° ↔ 269°.

## Vorab-Analyse (auf Papier, nicht blind)
Im Mischungsmodell k525 ist die Matrix der geladenen Leptonen C(ρ, d) + s·κ(cos a·E₁ + sin a·E₂) mit reellem T und rein imaginären,
hermiteschen E₁, E₂; N̂ ist reell und hängt über eine Sortierung nur von der Menge {1 + w cos(δ_ν + 2πk/3)} ab, die unter δ_ν → −δ_ν gleich
bleibt. Daraus folgt: (δ, s) → (−δ, −s) ist die komplexe Konjugation (gleiche Massen, gleiche |U|², δ_CP → −δ_CP), und (δ, s) → (−δ, s)
ist gleichwertig mit (δ, −s) bis auf Konjugation, ändert also |U|² wie ein Wechsel des Lage-Bits (H417: θ₁₂ ändert sich). Erwartet wird
daher: Das Bild unter L(n₃) (ℓ und δ wechseln, σ = s bleibt) ist eine **andere** Welt. Offen ist vor der Rechnung, ob der Ort der
θ₁₂-Störung a = −a₀ − x/2 beim Vorzeichenwechsel von δ mitgespiegelt werden muss (Variante V2) und was dann herauskommt.

## Hypothese
Lage und Vorzeichen von δ sind ein einziges Bit: Die Abbildung (ℓ, δ) ↦ (−ℓ, −δ) bei festem σ (das Bild von L(n₃)) lässt alle
Beobachtungsgrößen des Modells gleich (Massen, |U|², sin δ_CP). Dann wäre S4 eine Schreibweise des Vorzeichens von δ in S3, und S4 fiele weg.

## Tests (vor der Rechnung festgelegt)
- **T1 (Kontrolle, nicht blind):** σ·λ = 2ℓ sin 6δ für δ ∈ {±π/12, ±π/4} an allen (N)/(G)-Fällen (Funktionen aus k648); Bild von L(n₃).
- **T2 (Hauptrechnung, Modell k525 unverändert importiert, Registerpunkt):** vier Welten mit gleichen Zahlen β_sym, K, φ, λ, a₀, m_τ, Δm²₃₁:
  - W0 unsere: δ_e = π/12 − φ (Start wie k525), δ_ν = π/6 − φ, s = +1;
  - W1 Bild von L(n₃): alle Brannen-Phasen negiert (δ_e → −δ_e, δ_ν → −δ_ν), s = +1 (σ fest);
  - W2: nur s = −1;
  - W3: alle Phasen negiert und s = −1.
  Je zwei Varianten für den Ort der Störung: V1 a unverändert; V2 a → −a (Störung mitgespiegelt).
  Für jede Welt: m_e, m_μ, m_τ, Neutrinomassen, sin²θ₁₂, sin²θ₁₃, sin²θ₂₃, δ_CP, J. Vergleich W1 gegen W0 und gegen W2, W3 auf 10⁻⁹.
  Technisch: lokale Kopie von `mixing`/`full_model` mit übergebenem δ_ν und Startwert δ_e; der Massenfit der geladenen Leptonen läuft mit
  Startwert −START_D für die negierten Welten (dokumentieren, falls der Fit eine andere Lösung findet).
- **T3 (Einordnung):** Ist der globale Vorzeichenwechsel von δ eine Konjugation, also ein Wechsel von i, und damit durch S6 (H404) schon
  festgelegt? Prüfung in T2: Ist W3 (bzw. W1) gleich der komplexen Konjugation von W0 bzw. W2 (U ↦ Ū)?

## Urteil (vor der Rechnung festgelegt)
- **trägt:** In V1 oder V2 hat W1 dieselben Beobachtungsgrößen wie W0 (einschließlich Vorzeichen von δ_CP), **und** das Vorzeichen von δ ist
  nicht schon durch S6 festgelegt. Dann ist die Lage nur eine Schreibweise des δ-Vorzeichens, **S4 entfällt** (Zahl der Setzungen 9 → 8).
- **trägt teilweise:** W1 stimmt mit W0 bis auf δ_CP → −δ_CP (bzw. U ↦ Ū) überein. Dann ist L(n₃) die bekannte Spiegelung (H405, B2/S9-Seite)
  und die Gleichsetzung eine Umbenennung; Zahl gleich.
- **widerlegt:** W1 unterscheidet sich von W0 in Massen oder |U|² in beiden Varianten. Dann sind Lage und Vorzeichen von δ getrennte Bits,
  die das Feldbild nur als Produkt sieht; Zahl gleich.

## Welcher Eintrag könnte sinken
S4 (Lage ⇔ SÂ), als Teil von S3 (Vorzeichen der Bäume).

## Vorab-Erwartung
„widerlegt“ (aus der Vorab-Analyse: W1 ≅ konjugiertes W2). Das ist eine Erwartung aus einer Papierrechnung, also nicht blind.

## Werkzeuge
Python `k649_lage_delta_h419.py` → `k649_out.txt`; Gegenprobe Wolfram `k649b_gegenprobe.wl` → `k649b_out.txt` (Konjugations-Identität
C(ρ, −d) + P(s) = conj(C(ρ, d) + P(−s)) symbolisch, und Invarianz der Brannen-Menge unter δ → −δ). Qiskit ungeeignet.
