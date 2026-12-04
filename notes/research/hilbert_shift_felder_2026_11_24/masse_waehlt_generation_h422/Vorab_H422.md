# H422 · Zeichnet die Masse eine Generation aus und wählt damit das 45°-Dreierprodukt? Vorab

04.12.2026, vor der Rechnung festgeschrieben. Auftrag: Marc, 04.12.2026, „prüfe beides“ auf die Weggabel nach H421 (Punkt 2: Massen-Operator C
aus H300 als Grund, der eine Generation auszeichnet). Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das
kleine. Nummern H422, k652 (gegen `origin/main` und alle offenen Zweige geprüft). Parallel H423 (k653).

## Ausgangslage
- H421: Am Im-Baum δ = π/12 hat n₃·(U₀U₁)U₂ den Kernwinkel 45° (K = ⅔). τ dreht R₄ um 120°, und symmetriefest bleibt nur die H293-Menge.
  Offen ist die Wahl der Startgeneration, also welches Feld die Phase −δ trägt.
- H300: C = 1 + (1/√2)(e^{Iδ*}τ + (e^{Iδ*}τ)⁻¹) ist aus τ gebaut. Sein Spektrum ist das der Brannen-Massen. Das Elektron sitzt auf der
  g-festen Richtung (n₀+n₁+n₂)/√3, also auf keiner einzelnen Richtung.
- H263: Kopie k = Ort k = Generation k. H247: Die Kopie k trägt die Phase θ_k. Lesart der Massen als Amplitude 1 + √2 cos θ_k je Kopie.

## Vorab-Analyse (auf Papier, nicht blind)
- C ist ein Polynom in τ. Also gilt [C, τ] = 0, und C allein zeichnet keinen Ort aus. Seine Eigenzustände sind Fourier-Moden der drei Orte.
- Die Kopien-Lesart dagegen ordnet die Orte. Mit θ_k = 2πk/3 − δ und δ ∈ (0°, 60°) ist U₀ am schwersten, U₁ in der Mitte und U₂ am
  leichtesten (bei 15°: 2,366 / 0,634 / 0,0002).
- Nach Massen geordnete Wörter mit den Phasen aus H420 und dem Kernwinkel a − δ (mod 180°) aus H421:

  | Ordnung | Klammerung | Wort | a | 45° bei 15°? |
  |---|---|---|---|---|
  | absteigend | links | (U₀U₁)U₂ | 240° | ja |
  | aufsteigend | rechts | U₂(U₁U₀) | 240° | ja |
  | aufsteigend | links | (U₂U₁)U₀ | 180° | nein |
  | absteigend | rechts | U₀(U₁U₂) | 180° | nein |
  | absteigend | Assoziator | A[U₀,U₁,U₂] | 300° | nein |
  | aufsteigend | Assoziator | A[U₂,U₁,U₀] | 120° | nein |

  Die beiden Treffer sind vermutlich ein Objekt, denn Umkehr von Reihenfolge und Klammerung ist die Konjugation. Ob „absteigend links“ oder
  „absteigend rechts“ gilt, ist dann ein Bit.
- Erwartetes Urteil: trägt teilweise.

## Hypothese
Eine Massenregel des Bestands, C (H300) oder die Kopien-Lesart (H247, H263), legt Startgeneration und Reihenfolge fest. Zusammen mit einer
schon festgelegten oder klammerfreien Bildung ergibt sie genau eine Gerade in R₄. Diese trägt nach Transport mit n₃ den Kernwinkel 45° am
Im-Baum π/12, und nur dort im Fenster, in dem die Massenordnung gilt.

## Tests
Rahmen: Bausteine aus `k651_bruecke_h421.py`, `k650_vierter_bereich_h420.py` und `k517_test_h300.py`. Alle 1344 (N)-Fälle, Kontrolle (G).
- **T1 C und τ:** Ist [C, τ] = 0 auf dem Spann der Richtungen und auf ganz ℂ ⊗ 𝕊 (wie C dort definiert ist)? Eigenzustände und τ-Eigenwerte.
  Hat ein Eigenzustand von C Gewicht auf nur einem Ort?
- **T2 Massen-geordnete Wörter:** Die sechs Wörter der Tabelle für die Massenordnung der Kopien-Lesart, in allen 1344 Fällen. Kernwinkel von
  n₃·W und W·n₃ bei 15°, 15° − φ und 30°. Liste aller δ in (0°, 60°), bei denen cos² = ½ gilt. Ist (U₀U₁)U₂ = ±Konjugat von U₂(U₁U₀)?
- **T3 Eigenmoden-Produkte (blind):** Felder aus den Eigenzuständen von C (elektron-, myon-, tau-artig, je mit fester Phasenwahl, wo der
  Bestand eine gibt: reeller g-fester Vektor für das Elektron). Dreierprodukte in Massenordnung, Anteil in R₄. Ist die Phase dort unabhängig
  von der freien Phase der Eigenvektoren? Wenn nicht, ist sie keine Bestandsgröße.
- **T4 Fenster:** Gilt in dem Fenster, in dem die Massenordnung gilt, die 45°-Bedingung nur bei δ = π/12? Welche Werte liegen am Rand?
- **Gegenprobe Wolfram:** [C, τ] symbolisch, Kopienmassen als Funktion von δ, Kernwinkel der sechs Wörter symbolisch (kanonischer Fall).

## Urteil (vor der Rechnung festgelegt, in dieser Reihenfolge geprüft)
- **trägt:** Eine Massenregel mit Fundstelle legt Start und Reihenfolge fest. Die Bildung ist entweder klammerfrei oder durch den Bestand
  festgelegt, oder alle mit der Regel verträglichen Klammerungen stimmen überein. Das Ergebnis trägt den Kernwinkel 45° im Ordnungsfenster nur
  bei π/12. Es bleibt keine weitere Wahl. Dann folgt der Im-Baumwert aus Z2 (oder umgekehrt), und die Seed-Liste sinkt um 1.
- **trägt teilweise:** Die Massenordnung legt die Startgeneration fest, aber eine weitere Wahl bleibt (Klammerung bzw. Richtung, ein Bit).
  Oder die Auswahl kommt nur aus der Kopien-Lesart, während C selbst τ-symmetrisch ist. Netto 0.
- **widerlegt:** Keine massengeordnete Bildung trägt 45° am Baum, oder T3 zeigt, dass jede Phase in R₄ von freien Phasen abhängt und die
  Kopien-Lesart keine Fundstelle hat. Netto 0.

## Welcher Eintrag könnte sinken
Der Im-Baumwert in S3 oder Z2.

## Vorwissen geprüft
H421, H420 (Wortphasen), H300 (C, τ, Elektron auf g-festem Vektor), H263 (Kopie = Generation), H247 (Brannen δ = θ/2), H293 (Menge
π/12 + nπ/6), H357 (Massenordnung), H174 (Elektron auf T-Eigenwert 1).

## Werkzeuge
Python `k652_masse_generation_h422.py` → `k652_out.txt`; Wolfram `k652b_gegenprobe.wl` → `k652b_out.txt`. Qiskit ungeeignet.
