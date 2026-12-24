# Vorab-Notiz H649 (k924): Legt der Turm der Kopien die Wahl hinter Bit B4 fest?

**Stand:** 24.12.2026, vor jeder Rechnung festgeschrieben. Wahl des Autors vom 24.12.2026 auf der Karte nach H648: „OP4: Turm gegen
Bit B4“. Problem: OP4 (Seed-Eintrag B4). Runde voraussichtlich v5-r166. Hypothese, Kriterien und Urteil: Claude Fable 5.2;
Rechnung und Gegenprobe: kleineres Modell mit Python und Wolfram.

## Frage

B4 ist nach H466 die Wahl eines relativen S₃-Elements σ(g) = εg + t zwischen den Zuordnungen Generation → Kopie im Re- und im
Im-Sektor (sechs Alternativen; ε = relative Orientierung σ_rel, t ∈ ℤ₃). Auf Stufe 4 (Sedenionen) gibt es drei Kopien in einer
Sorte (H640), dort ist keine ausgezeichnet. Auf Stufe 5 gibt es 15 Kopien in zwei Sorten: 9 oktonionische v = a ⊗ b mit
a, b ∈ {f₀, f₁₂₀, f₂₄₀} (H142) und 6 mit Träger 1. Die 9 bilden ein Gitter 3 × 3. **Trägt dieses Gitter eine Struktur, die
unter den sechs Alternativen von B4 auswählt, oder wenigstens ε oder t festlegt?**

## Aufbau (aus dem Bestand)

- Kopien auf Stufe 5 ↔ Tupel (z₁, z₂) ∈ {0, 1, ω, ω̄}² ohne (0, 0) (H638). Tensor-Schreibweise des Bestands (H142):
  a = ω^p, b = ω^q ↦ (z₁, z₂) = (ω^{p+q}, ω^{p−q}) (Vorhersage der Handrechnung, in der Rechnung zu prüfen; die Rollen von
  z₁, z₂ und das Vorzeichen von q dürfen sich als Konvention unterscheiden).
- Σ₅ wird erzeugt von den Hebungen ψ₄, ε₄, ψ₅, ε₅ (H640), nach H642 ist Aut(A₅) = G₂ × Σ₅, Ordnung von Σ₅ 36.
- Eine Zuordnung zwischen zwei Dreiermengen von Kopien ist im Gitter eine **Transversale**: drei Gitterpunkte, je einer
  in jeder Zeile und jeder Spalte, {(p, εp + t)}. Es gibt sechs, genau die sechs Alternativen von B4.

## Lesarten (beide gesetzt, keine steht im Bestand als Regel)

- **L1 (Sektoren = Tensorfaktoren):** der Faktor a trägt die Kopien des einen Sektors, b die des anderen; eine Zuordnung
  ist eine Transversale.
- **L2 (Sektoren = Komponenten z₁, z₂):** eine Zuordnung ist {(z₁, z₂) = (ω^c, ω^{εc+t})}; in Tensor-Koordinaten sind das
  Zeilen (ε = +) und Spalten (ε = −) des Gitters.

## Handrechnung vor der Rechnung (nicht blind)

Aus Teil 2 des Satzes von H640: ψ₄ verschiebt p, ψ₅ verschiebt q, die zwei Spiegelungen wirken als p ↦ −p und q ↦ −q
getrennt. Also Σ₅ ≅ S₃ × S₃, je ein Faktor auf Zeilen und Spalten, kein Tausch der Faktoren. Daraus:
alle sechs Transversalen liegen in einer Bahn, der Stabilisator einer Transversalen ist ein diagonales S₃ (Ordnung 6);
Zeilen und Spalten sind zwei getrennte Bahnen. Die 84 Tripel aus den 9 Kopien zerfallen in **6 Bahnen der Längen
3, 3, 6, 18, 18, 36** (Zeilen, Spalten, Transversalen, zwei Arten „Paar in einer Linie plus freier Punkt“, Ecken).

## Kriterien

- **a (nicht blind):** Die vier Erzeuger sind Automorphismen von A₅ (0 Verletzungen auf allen 32 × 32 Basisprodukten),
  bilden die 15 Kopien auf Kopien ab, erzeugen auf den Kopien eine Gruppe der Ordnung 36 und wirken auf den 9
  oktonionischen Kopien in geeigneten Koordinaten (p, q) als S₃ × S₃ getrennt auf p und q. Die Koordinaten stimmen mit
  v = a ⊗ b aus H142 überein (Vergleich der Richtungen mit `k325_vier_kopien.py`).
- **b (Zahlen angesagt):** Bahnen von Σ₅ auf den 84 Tripeln: genau 6 mit Längen 3, 3, 6, 18, 18, 36; die sechs
  Transversalen sind eine Bahn mit Stabilisator der Ordnung 6; Zeilen und Spalten je eine Bahn. Direkt in der Algebra
  gerechnet, nicht aus der Tupel-Regel.
- **c (Auswahl, blind in den Einzelzahlen):** Mindestens eine der folgenden Zusatzstrukturen des Bestands verkleinert
  die Zahl der Alternativen in der jeweiligen Lesart (L1: 6 Transversalen; L2: Zeile gegen Spalte), gemessen als Zahl der
  Bahnen unter dem Stabilisator der Zusatzstruktur in Σ₅:
  C1 die Einbettung A₄ ⊂ A₅ (untere Hälfte) samt den drei Sedenion-Kopien darin;
  C2 die Standard-Kopie als Grundpunkt;
  C3 eine Größe, die nur aus den drei Kopien einer Zuordnung gebaut ist und zwischen Alternativen verschiedene Werte
  annimmt: Dimension der Summe der drei 8-dimensionalen Unterräume, Dimensionen der paarweisen Schnitte, Rang und
  Relation der drei Richtungen, Dimension der erzeugten Unteralgebra, Summe der Normquadrate der Assoziatoren
  (x, y, z) über Basisvektoren x, y, z aus den drei Kopien;
  C4 der Kern von ⊕ C_v → ℂ ⊗ A₅ und sein Ladungsspektrum (Aufbau H141/H142).
  Erfüllt ist c nur, wenn danach **eine** Alternative übrig bleibt oder ε oder t festliegt, und die Zusatzstruktur nicht
  selbst eine gleich große Wahl ist (ein Grundpunkt in beiden Faktoren ist eine Wahl aus 9).
- **d (Bestand):** Es gibt eine Fundstelle, die die Tensorfaktoren oder die Komponenten auf Stufe 5 als die zwei
  Lepton-Sektoren liest oder sonst eine Regel Sektor ↔ Faktor gibt. Suche in `notes/research/` (H138 bis H146, H281,
  H430, H454 bis H467, H546, H586, H637 bis H644) und `wiki/`.
- **e (Zusatz, blind, ohne Gewicht im Urteil):** Kern-Dimension und Ladungsspektrum (C4) für je ein Tripel jeder der
  sechs Bahnen. Kontrolle: Zeile mit drei Sedenion-Kopien gibt Kern 9 und Spektrum ⅓³, ½³, ⅔³ (H141/H142).

## Urteilsregel

- **trägt:** a, b, c und d erfüllt.
- **trägt teilweise:** a, b und c erfüllt, d nicht (Auswahl nur unter einer gesetzten Lesart).
- **nur umbenannt:** a und b erfüllt, c nicht. Der Turm gibt dann die Form von B4 wieder (sechs gleichwertige
  Alternativen, Wahl ⇔ ein diagonales S₃), wählt aber nichts.
- **widerlegt:** a oder b nicht erfüllt (das Gitter hat nicht die angesagte Struktur).

**Erwartung:** nur umbenannt. In L1 sind die sechs Alternativen eine Bahn. In L2 ist ε die Unterscheidung Zeile gegen
Spalte (invariant, aber ohne Regel, welche gilt), t bleibt frei. C2 lässt zwei Transversalen durch den Grundpunkt, die der
Stabilisator vertauscht. Für C1 und C4 habe ich keine Handrechnung.

## Vorwissen geprüft

- H466, H461, H460–H467 (`hilbert_shift_felder_2026_11_24/…`): B4 = relatives S₃-Element; kein Mechanismus des Bestands
  wählt; σ_rel = +1 ⇔ ein gemeinsames g. Alles auf Stufe 4, Phasen an festen Richtungen.
- H138, H142, H143, H144 (`generationszahl_h138/`): 9 oktonionische Kopien a ⊗ b auf HS(5); 9 Viererauswahlen mit
  Relation v₁ − v₂ + v₃ − v₄ = 0 tragen eine Rest-Generation; die Rest-Generation trägt keinen eigenen Sektor (H144).
  Keine Lesart der Faktoren als Re/Im.
- H637, H638, H640, H642 (Turm): Zählung, Sorten, Aut(A₅) = G₂ × S₃². H640: „Stufe 4 eine Sorte, passt zu B4, leitet
  nichts her“. Stufe 5 gegen B4 ist dort nicht gerechnet.
- H546 (`wandbit_sigma_rel_h546/`): H281 legt keine Einbettung der Sektoren fest. H586: Unteralgebren basis- und
  idempotentabhängig wie B4.
- Zurückgestellte Ideen I1–I6: kein Auslöser trifft.

## Seed-Liste, Frames, Werkzeuge

- Senken könnte der Test B4 (bei „trägt“ fiele das Bit oder schrumpfte auf t). Erwartet: Zahl gleich (6 Zahlen, 1 Bit,
  8 Setzungen).
- Frame: reine Algebra auf A₅, keine Frame-Übertragung; die Sektoren kommen nur über die Lesarten L1, L2 herein.
- Werkzeuge: Python (exakte Ganzzahl-Arithmetik mit √3 wie in `k915_kopien_turm_sorten.py`) als Hauptrechnung, Wolfram
  mit eigener Umsetzung als Gegenprobe (a, b, C3). Qiskit nicht geeignet (keine Schaltung). QAM-Akte nach Abschnitt 4a.
- Nicht blind: a, die Bahnstruktur in b als Handrechnung (die Zahlen sind hier angesagt), die Erwartung zu C2.
  Blind: C1, C3, C4, e.
- Bekannter Mangel: Die Liste C1–C4 ist endlich; ein „nicht erfüllt“ zeigt nur, dass diese Strukturen nicht wählen.
