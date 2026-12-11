# Vorab-Notiz H566 (k835): Passen die drei Kopien (ℤ₃) als zahme Trägheit zum Weil–Deligne-Paar aus H564?

**11.12.2026, vor der Rechnung festgeschrieben.** Anlass: Marc „Arbeite mit dem, was du gefunden hast, weiter“ nach H564 (PR #924).
H564 ergab: HC + Gewicht w gibt ein Weil–Deligne-Paar (F = 1 + wJ, N = A X C, q = (1+w)/(1−w)); w = ½ → q = 3 (H288), w = ⅔ → q = 5 (K, λ).
Offen blieb ein Grund, warum q eine Primzahlpotenz sein soll. Naheliegender Anker im Bestand: die Kopien-Drehung ψ der Ordnung 3 (H241, H300,
H391) als „Trägheit“ σ. In der zahmen Galois-Gruppe gilt F σ F⁻¹ = σ^q, und die Trägheit muss mit N vertauschen (Weil–Deligne: r(σ) N r(σ)⁻¹ = N
für σ in der Trägheit). Nummern: H565/k834 im Zweig `claude/project-thread-2k7i0q` vergeben, daher H566, k835.

## Vorwissen geprüft
- H564 (k833): Definitionen D1/D2, q(w), Stelle, Leck-Scherung. J = L(e₈)⁻¹R(e₈) = +1 auf span{1, e₈}, −1 auf den 14 Richtungen (Spur −12).
- H391 (k619): ψ = Drehung um 2π/3 auf den Richtungen mit der ℂ-Struktur R₈, Kern fest; U_{2π/3} = −ψ; C, J_B, X invertieren ψ (Diedergruppe),
  J_L = L₈⁻¹R₈ vertauscht mit ψ. Bau: C16 = diag(1⁸, −1⁸), J_B = L₈·C16, X = R₈·C16.
- H389: J_B, L₈⁻¹R₈, X, J_L bilden eine Klein-Gruppe (vertauschen).
- **Nicht blind:** Weil J auf den Richtungen −1 ist und ψ nur dort wirkt, vertauschen J und ψ (also F = 1 + wJ fixiert ψ, q ≡ 1 mod 3 nötig).
  Und q = 3 verträgt keine Trägheit der Ordnung 3 (σ³ = 1 ≠ σ). Beides steht analytisch fest.

## Frame-Werkzeug-Matrix
Zahme Relation und Weil–Deligne-Bedingung sind Gleichungen zwischen Operatoren auf 𝕊 (Sedenionen), frame-invariant (nur Konjugation). Kein
Frame wird übersetzt.

## Teile und Kriterien
- **H566a (Restklasse, teils nicht blind).** Für die Frobenius-Kandidaten F_h = h·(1 + wJ) mit h ∈ {1, J_B, C16, X, J_L} (nur solche, die mit J
  vertauschen) bestimme ich exakt, ob h ψ h⁻¹ = ψ (dann q ≡ 1 mod 3) oder = ψ⁻¹ (q ≡ 2 mod 3). Bericht, kein Kriterium.
- **H566b (Weil–Deligne-Verträglichkeit, blind in der Zahl).** Gibt es ein N ≠ 0 mit N² = 0, J N J = −N (HC-Transfer), ψ N ψ⁻¹ = N
  (Trägheit vertauscht mit N) und h N h⁻¹ = N für mindestens ein h aus a? Rechnung: Dimension des Lösungsraums (lineare Algebra, exakt).
  *Erfüllt*, wenn die Dimension > 0 ist.
- **H566c (Auswahl).** Nur wenn b erfüllt: welche Bestandsgewichte w ∈ {½, ⅔, β_sym} geben q in der erlaubten Restklasse und als Primzahlpotenz?
  *Erfüllt*, wenn genau ein Gewicht übrig bleibt.
- **Erwartung vor der Rechnung:** b vermutlich nicht erfüllt, weil ψ auf den Richtungen keinen Fixvektor hat und N den Kern mit den Richtungen
  verbindet. Das ist eine Vermutung, die Rechnung entscheidet.

## Urteilsregel
- **trägt teilweise:** b und c erfüllt (die Kopien wählen ein Gewicht).
- **nur umbenannt:** b erfüllt, c nicht (keine oder mehrere Gewichte).
- **widerlegt:** b nicht erfüllt (Kopien-Trägheit und HC-Monodromie schließen sich aus).

## Seed-Liste
Berührt: Z1 und Z2/Z4 (Gewichte ½ bzw. ⅔). Senken kann der Test nichts, weil die Lesart „Kopien = Trägheit“ eine neue Setzung wäre.
Erwartung: gleich.

## Werkzeuge
Python/numpy (Sedenionen-Bau wie k619) und sympy für Nullräume mit rationaler Rundung; Wolfram-Gegenprobe der Nullraum-Dimension.
