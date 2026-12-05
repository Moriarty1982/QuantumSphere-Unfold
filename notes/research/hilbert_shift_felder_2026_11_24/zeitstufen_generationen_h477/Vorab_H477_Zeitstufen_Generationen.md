# Vorab-Notiz H477 (k707): Sind die Stufen mit gemeinsamer Zeitrichtung und die drei Generationen dieselbe Menge?

**Stand:** 05.12.2026, vor der Rechnung festgelegt. **Teilweise nicht blind** (Gründe unten je Teil).
Anlass, Marc 05.12.2026 15:08: „naja, bisher haben wir aber die 3 hart setzen müssen, so könnten wir zumindest sagen das es die
mächtigkeit der menge der zeitrichtungen“. Ausgangspunkt ist der nachträgliche Befund aus H473: In der strengen Linkseinheit-Fassung tragen
die Stufen 1 + 1 und 3 + 1 eine gemeinsame Zeitrichtung, 3 + 1 ist die höchste.

Nummern: H477, k707 (H476/k706 vergibt der parallele Zählregel-Thread; gegen `origin/main` 783773e und offene PRs geprüft).

## Vorwissen geprüft
- **H473** (`zeitpfeil_dimension_h473/`, k703): Zeitstrom und HC-Pfeil ab HS(1) = 1 + 1. Abstieg: b-Block von L_u ist R_u der unteren
  Stufe; S6b/S10-Rest 0 beim Schritt ℂ ↔ ℍ, 2,0 bzw. 1,36 ab ℍ ↔ 𝕆. Strenge L-Fassung: gemeinsame Zeitrichtung nur auf HS(1), HS(2).
  Bestand nutzt R(e₈) als Zeit (S6), dann keine Sperre.
- **H138** (`generationszahl_h138/`, k321): In 𝕊 genau drei G₂-stabile Oktonion-Kopien O_v = span{1} ⊕ Im 𝕆 ⊗ v, Abschluss
  Im((t₁ + i t₂)³) = 0, Winkel 0°, 60°, 120°; „die 3 ist die Zahl **einer** Verdopplung über 𝕆“; Kopienzahl wächst im Turm (HS(5): 15).
  Gesamtbild Nr. 44: „Generationszahl bleibt Eingabe“, weil Kopie = Generation nicht gezeigt ist.
- **H237, H241, H290** (Wiki Forschungsstand): Kopien = reelle Formen e^{iθ}ℝ⁷, θ = kπ/3, i = Kern-Einheit e₈; Phase e^{2πi/3} und
  Konjugation erzeugen S₃; unter den Phasen e^{2πi/n} bis n = 12 nur n = 3 ein Automorphismus.
- **H300** (k517): τ = ψ∘g, ψ = exp(4π/3·G) (Fluss von G, also nach S6 ein Zeitschritt), g ∈ G₂ (e₁ → e₂ → e₄, e₃ → e₆ → −e₅, e₇ fest);
  U_k = τ^k U₀. **H341** (k568): g vertauscht mit der Familie, Generation = Bildraum, g ∈ su(3)_c.
- **H293/H295, S4:** Generationsfelder auf einem Quaternion-Tripel (Lage G) geben σ = −1, Datenzweig ist „keine Gerade“ (N); die Ströme
  liegen auf einer Fano-Geraden (H437).
- **H404 / S6:** Die Zeit-Einheit ist im Bestand eindeutig, i = sign(c)·R(e₈).
- **Seed-Liste:** Die Generationszahl ist kein eigener Eintrag; gesetzt ist die Zuordnung Generation → Kopie (B4, t ∈ ℤ₃) und über OP3 die
  Lesart Kopie = Generation. Der Test könnte höchstens die Lesart „3 Generationen“ an eine Bestandsgröße binden; **kein Eintrag kann
  fallen** (vorab festgehalten).
- Gesamtbild: berührt OP3 (Generationen) und die Thesen zu Zeit/Turm; Zurückgestellte Ideen I1–I6: kein Auslöser.

## Aufbau (Skript `k707_test_h477.py`, Gegenprobe `k707b_gegenprobe.wl`)
Turm A_n wie k253/k703, (a,b)(c,d) = (ac − d̄b, da + b c̄), n = 0 … 4.

- **Teil A, Zählung (nicht blind für L, blind als Tabelle):** Für jede Fassung F ∈ {L (strenge Linkseinheit, u = e₁), R (Rechtseinheit der
  neuen Hälfte, wie S6)} die Menge Z_F der Stufen n mit Zeitrichtung (n ≥ 1), die mit allen tieferen Stufen ab HS(1) eine gemeinsame
  Zeitrichtung haben (S6b-Blockrest < 10⁻¹⁰ an jedem Schritt dazwischen). Dazu die Zahl der Zeitrichtungen: Basis von Im der höchsten Stufe
  in Z_F und die Zahl der Bestands-Zeiteinheiten mit positiver Frequenz (H404).
- **Teil B, Bijektion mit Äquivarianz (Beweis vorab auf Papier, numerisch blind):** Für ψ, g, τ und alle 2·|S₃| Elemente (h, s) mit h ∈
  {1, g}: Wirkung auf die drei Kopien (Permutation) und auf die Stufen-Unteralgebren ℂ, ℍ ⊂ 𝕆 (Bild wieder dieselbe Unteralgebra?) sowie
  auf Quaternion-Unteralgebren ℍ ⊂ 𝕆 (alle 7 Fano-Geraden). Gesucht: ein Element, das die Kopien zyklisch vertauscht **und** eine
  Stufen-Unteralgebra (oder ein Quaternion-Tripel i, j, k mit gemeinsamer Zeit) auf sich abbildet und dort zyklisch vertauscht.
- **Teil C, Stufenschritt gegen τ (analytisch, nicht blind):** Verdopplung A_n → A_{n+1} ändert die Dimension, τ ist ein Automorphismus
  fester Dimension der Ordnung 3. Numerisch: Dimensionen der Stufen und Ordnung von τ.
- **Teil D, Fassung (blind):** Für Zeit-Erzeuger X ∈ {G (Bestand), R(e₈), L(e₈), −R(e₈)} die Menge der t ∈ [0, Periode), für die e^{tX} ein
  Automorphismus von 𝕊 ist; Ordnung dieser Gruppe und ob sie die Kopien vertauscht. Die Kopienzahl 3 selbst ist zeitfrei (H138); die
  Frage ist, ob ihre Lesart als „Stellen auf dem Zeitkreis“ von der Fassung abhängt.
- **Teil E, Kopien je Verdopplung (Herleitung vorab auf Papier, numerisch und exakt blind):** Für die Schritte A_n → A_{n+1}, n = 1, 2, 3,
  Zahl der unitalen Unteralgebren span{1} ⊕ Im A_n ⊗ v, v ∈ S¹ (Suche über 3600 Winkel und exakt in Wolfram). Auf Papier: für orthogonale
  Imaginäre x, y gibt das Produkt (t₁² − t₂²)xy + t₁t₂(yx − xy)-Anteile; bei yx = −xy folgt v̄² ∝ v, also Im v³ = 0, bei kommutativem A_n
  (ℂ) gibt es keine Bedingung (Kreis). Erwartet: ∞, 3, 3. Neben H473 gelegt: Der S6b-Rest ist 0 genau dort, wo A_n kommutativ ist.

## Hypothesen und Kriterien
- **K1 (Zählung):** |Z_F| = 3 in der Fassung des Bestands (R, S6) oder in beiden Fassungen gleich 3. Sonst nicht erfüllt.
- **K2 (Richtungen):** Der Bestand zeichnet genau drei Zeitrichtungen aus (endliche Menge aus 3 Elementen, nicht Basiswahl einer
  Kugel). Sonst nicht erfüllt.
- **K3 (natürliche Bijektion):** Es gibt ein Element der untersuchten Gruppe, das die Kopien zyklisch vertauscht und die Stufen oder ein
  Zeit-Tripel auf sich abbildet und zyklisch vertauscht (Rest < 10⁻¹⁰). Sonst nicht erfüllt.
- **K4 (Fassungsunabhängigkeit):** Die Zahl 3 (Kopien bzw. Ordnung der Automorphismen im Zeitfluss) ist für alle vier Erzeuger in Teil D
  gleich. Sonst hängt die Lesart an der Fassung.
- **K5 (gemeinsame Wurzel, Nebenbefund):** In Teil E ist die Kopienzahl ∞ beim Schritt ℂ → ℍ und 3 bei ℍ → 𝕆 und 𝕆 → 𝕊, und der Wechsel fällt
  mit dem Wechsel des S6b-Rests aus H473 von 0 auf ≠ 0 zusammen.
- **Kontrollen:** Produkt-Tafel wie k703 (L_u² = −1 bis n = 4, Rest < 10⁻¹²); ψ, g, τ Automorphismen von 𝕊 mit Ordnung 3 (Rest < 10⁻¹⁰);
  H138-Winkel 0°, 60°, 120° beim Schritt 𝕆 → 𝕊 reproduziert.

## Urteil, vorab festgelegt
- **trägt:** K1 und K3 erfüllt (die Generationszahl wäre die Mächtigkeit der Zeitstufen, mit natürlicher Bijektion).
- **trägt teilweise:** genau eines von K1, K3 erfüllt, oder K5 erfüllt bei verfehltem K1 und K3 (gemeinsame Ursache, keine Gleichheit).
- **Umbenennung:** eine Bijektion gibt es nur als Wahl ohne Äquivarianz und K1 ist nur durch Umzählen (z. B. HS(0) mitzählen) erreichbar.
- **widerlegt:** K1 und K3 verfehlt und K5 verfehlt.

## Folge, vorab festgelegt
- Bei „trägt“: Vorschlag an den Autor, die Lesart „3 = Zahl der Zeitstufen“ in OP3 zu führen; Seed-Liste trotzdem gleich (kein Eintrag).
- Bei „teilweise“ über K5: Die Zahl 3 der Kopien bleibt in H138 begründet; neu wäre nur, dass sie und das Ende der gemeinsamen Zeit dieselbe
  Ursache haben (Nichtkommutativität der unteren Stufe). Die Lesart „Mächtigkeit der Menge der Zeitrichtungen“ wäre dann **nicht** gedeckt.
- In keinem Fall wird B4 oder OP3 als geschlossen dargestellt.

## Nachtrag 05.12.2026, vor dem ersten Lauf (nicht blind, auf Papier überlegt)
Teil B wird um eine Prüfung ergänzt, Kriterien unverändert: die Quaternion-Unteralgebra ℍ_t = span{1, e₈, e_a, e_{a+8}}, die die
Zeit-Einheit des Bestands e₈ enthält (Stufe 3 + 1 mit Bestandszeit). Auf Papier: ψ lässt ℍ_t fest und dreht die Ebene span{e_a, e_{a+8}}
senkrecht zur Zeit um 120°; die drei Kopien schneiden ℍ_t in drei Geraden dieser Ebene unter 60°, die ψ zyklisch vertauscht. Das wären drei
**Raum**-Geraden senkrecht zur Zeit, keine drei Zeitrichtungen; für K3 zählt es nur, wenn ψ ein Tripel mit gemeinsamer Zeit (i, j, k von
ℍ_t) zyklisch vertauscht. Gerechnet werden: Invarianz von ℍ_t, Wirkung auf {e₈, e_a, e_{a+8}}, Schnittgeraden der Kopien mit ℍ_t.
