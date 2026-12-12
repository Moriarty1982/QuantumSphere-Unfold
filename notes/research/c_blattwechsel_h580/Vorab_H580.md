# Vorab H580 (k853) · Ist die Zeitumkehr C auf der Wand der Blattwechsel oder die Umkehr des Drehsinns?

11.12.2026, vor der Rechnung. Folgetest (ii) aus `Ergebnis_H577` (Kartenwahl des Autors „C als Blattwechsel prüfen“). Hypothese, Kriterium,
Vorwissen, Rechnung und Urteil: Claude Fable 5.2 (Cloud-Thread „Heisenberg-Kompensator neu designen“).

## Frage
In allen 288 Wörterbüchern des Rasters aus H577 erscheint die Zeitumkehr C = C16 auf der Wand als Ad(x), x ∈ {i, j, k}. Die Wandkette
kennt drei solche Konjugationen mit verschiedener Bedeutung (H551, H557): Ad(i) ist die Monodromie (Blattwechsel, Zustandswirkung d(±π),
s bleibt), die Konjugation mit der Spiegeleinheit kehrt den Drehsinn s um (das Bit H540), die Konjugation mit der dritten Einheit kehrt
Drehsinn und Tiefe zugleich um (Blattvertauschung aus k776, s bleibt). Welche davon ist C? Legt der Bestand das fest, und folgt daraus
das Bit H540 (etwa aus dem Vorzeichen in Z2 oder aus S6)?

## Vorwissen geprüft
- **H577 (k850):** Tabelle K01 bis K31. Reeller Spiegel-Typ (trägt W′ bei 45°/135°, also Z2): K25 C ↦ Ad(i) (32 Zuordnungen), K26 Ad(j) (8),
  K27 Ad(k) (8). **Diese Zeilen habe ich vor dieser Notiz gesehen; Teil b ist deshalb nicht blind.**
- **H551 (k820):** Monodromie als Zustandswirkung eindeutig d(±π) = ∓i (det +1, σ_x auf dem Paarraum); k (k776) hat det −1.
- **H557 (k826):** u_eff(s) = j + s·i. Ad(i): −u(−s) (derselbe Ring, halbe Zelle weiter); Ad(j): u(−s) (einzige Operation, die die Wandlösung
  in die Familie −s überführt); Ad(k): −u(s), Tiefe kehrt um. Im Pfadmodell kehrt nur die komplexe Konjugation oder die Inverse s um.
- **H567 (k836):** unter D(χ) (1 ↦ 1, e₈ ↦ j_χ = cos χ·j + sin χ·k) ruht ein reeller Kern-Strahl genau bei θ ≡ χ ± π/2, Strahl 45° oder 135°
  (s = +1: 45° bei χ + π/2); die Monodromie tauscht die zwei Stellen.
- **H546c (k815):** auf dem Kern mit (i, j, k) = (L8, C, J_B) gilt C·d(θ)·C = d(−θ); das ist die Ebene der Operatoren, nicht das Wörterbuch der
  Zustände. **H550 (k819):** s = σ_K·σ_τ ist relational, σ_K kehrt unter (c, δ) ↦ (−c, −δ) um, kein Wörterbuch Ring-Geometrie ↔ Algebra.
- **H575 (k848):** C_w = κ trennt D1 nicht von DW. Seed-Liste: S6 (Zeit = Fluss von c·G, positive Frequenz), Bit H540, Z2.
- Keine Fundstelle, die C auf der Wand einer der drei Konjugationen zuordnet (Suche nach „Zeitumkehr“ in den Wandketten-Ordnern H545–H577).

## Aufbau
Sedenionen, L8, R8, C = C16, J_B, X, G wie in k840/k850. Wandalgebra: reelle 2×2-Matrizen mit i, j, k. Gekräuselte Wand
u(s, θ) = s·i + cos θ·j + sin θ·k, s = ±1. Wörterbücher: die reellen Lösungen der Zuordnungen des Rasters aus H577 mit Rang 4 und Kern-Rang 2
im Spiegel-Typ (eigene, kleine Neurechnung; D(e₈) = S_w·D(1) mit S_w² = +1). Spiegeleinheit des Wörterbuchs: j_χ := D(e₈)·D(1)⁻¹,
dritte Einheit k_χ := j_{χ+π/2}. Ruhestelle: (s, θ, a) mit u(s, θ)·D(cos a·1 + sin a·e₈) = 0.
Frame und Werkzeuge: Materie-Frame an der Wand zu M, Algebra ohne Frame-Abbildung, kein Messwert, kein Fenster. C ist C16, nicht die
Tachyon-Abbildung. Python (numpy, sympy exakt), Wolfram als Gegenprobe der exakten Aussagen; Qiskit nicht nötig (das Pfadmodell ist in
k826/k788 gerechnet und wird nur zitiert).

## Teile und Kriterien
- **H580a (exakt, nicht blind; Handrechnung liegt vor).** In jedem Spiegel-Wörterbuch muss das Wand-Gegenstück von C die Spiegeleinheit j_χ
  umkehren; im Raster ist es Ad(i) (Art M) oder Ad(k_χ) (Art U), nie Ad(j_χ). Art M: (s, θ, a) ↦ (s, θ + π, −a), C ist die Monodromie.
  Art U: an den Ruhestellen θ = χ ± π/2 ist k_χ die örtliche Spiegelrichtung, C wirkt dort als (s, θ, a) ↦ (−s, θ, −a), also als Umkehr
  des Drehsinns im Sinn von H557. In beiden Arten tauscht C die Strahlen 45° und 135°. *Erfüllt*, wenn das für alle reellen
  Spiegel-Wörterbücher exakt gilt (zwei Werkzeuge).
- **H580b (nicht blind, Tabelle gesehen).** *Erfüllt*, wenn im reellen Spiegel-Typ genau eine Art vorkommt. Erwartung: nicht erfüllt
  (K25 ist M, K26/K27 sind U).
- **H580c (blind).** Wählt eine Bestandsaussage die Art?
  c1 (Strang): Gibt es in Art M bzw. U ein Wort Y aus {L8, R8, C} (Länge ≤ 4, mit Vorzeichen) mit D·Y = L(x)·D oder D·Y = R(x)·D,
  x die Einheit von C ↦ Ad(x)? Für Art M wäre das die Zustandswirkung d(±π) aus H551 als Bestandsoperator.
  c2 (Fluss): Ist das Wand-Gegenstück W(t) des Flusses e^{tG} (D·e^{tG} = W(t)·D) die Kräuselung der Wand, das heißt bildet W(t) die
  Familie u(s, θ) auf sich ab mit θ ↦ θ + ω·t, ω ≠ 0? Wenn ja, in welcher Art, und mit welchem Vorzeichen von ω·s?
  *Erfüllt*, wenn c1 und c2 dieselbe Art auszeichnen (in genau einer Art erfüllt, in der anderen nicht).
- **H580d (Folge, nur falls b oder c erfüllt).** Legen Z2 mit Vorzeichen (Strahl +45°, H386) und die Lage der Ruhestelle oder S6
  (Vorzeichen von ω) den Wert s fest?

## Urteilsregel
- **trägt:** eine Art ist ausgezeichnet (b oder c erfüllt) und s folgt aus Bestandseinträgen (d). Dann könnte das Bit H540 fallen
  (Entscheidung des Autors).
- **trägt teilweise:** eine Art ist ausgezeichnet, s folgt nicht.
- **nur umbenannt:** a erfüllt, b und c nicht: „C ist der Blattwechsel“ gegen „C kehrt den Drehsinn um“ ist die Wahl des Wörterbuchs
  in neuen Worten.
- **widerlegt:** a nicht erfüllt (C bildet die Wandfamilie in keinem reellen Spiegel-Wörterbuch auf sich ab).

Erwartung: nur umbenannt. Seed-Liste: der Test könnte das Bit H540 senken (bei „trägt“); Stand 6 Zahlen, 1 Bit, 8 Setzungen.
