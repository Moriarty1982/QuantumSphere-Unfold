# H397 · Sind die vier Kopien (H142/H146/H147) dieselbe Vierheit wie „zwei Sonden + Kerndublett“ am W-Punkt? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, Karte „N = 4 aus dem Bestand prüfen“ (nach H396). Hypothese, Kriterium und Urteil: starkes
Modell. Katalog, Rechnung und Gegenprobe: kleines Modell.

## Ausgangslage
- H396: W = Austauschteil des Summenfelds von vier gleich gekoppelten Moden (A, B, e₀, e₈), g(J₄ − 1). Gesetzt: N = 4 mit Zuordnung, Abzug des Eigenanteils,
  Z2 (J_B statt C, H395). N = 4 kommt im Bestand nur aus H147 (vier Kopien, Kopplungsvektor gleich) bzw. den 2 × 2 Hilfskernen der Erkundung.
- H142 (k325): vier oktonionische Kopien in HS(5) (9 Kopien v = a ⊗ b); in 9 von 126 Viererauswahlen enthält der Kern 0 und 1. H145/r62.7: Restlinie
  c = (−1, −1, 1, 1) über den vier Kopien, reell, nur ±c, zeitumkehrfest, HS(0)-Merkmale. H146/r62.8: Gram der vier Kopien hat Eigenwert 0 genau auf c,
  2 + 2-Block. H147/r62.9: Linie c ist neutraler Skalar; zwei Skalarrichtungen c ⊗ e₀, c ⊗ e₇ mit freiem Mischwinkel θ; H148: θ = π/4 gibt K = ⅔.
- Vorzeichenmuster c = (−1, −1, 1, 1) teilt die vier Kopien **2 + 2**. Die W-Vierheit teilt sich ebenfalls 2 + 2: Sondenpaar (A, B) und Kerndublett (e₀, e₈).

## Hypothese
Die vier Kopien einer H142-Auswahl sind die W-Vierheit: Das Paar mit c = −1 entspricht dem Sondenpaar (A, B), das Paar mit c = +1 dem Kerndublett
(oder umgekehrt), und die Zweiteilung durch c ist dieselbe wie Sonde gegen Kern. Weiter (H147): Das Skalardublett (c ⊗ e₀, c ⊗ e₇) mit Mischwinkel θ ist die
Kern-Lesart von Ψ_⊥, und θ = π/4 (Koide, H148) ist der Kern-45°-Zustand (H395). Dann wäre N = 4 samt Zuordnung aus dem Bestand und die 45° von W und von
Koide dieselbe Zahl.

## Vorwissen geprüft
H138–H148 (`../generationszahl_h138/`, k325–k331), r62.5–r62.9 (`v4100-post-release-layers.tex` um Z. 8100–8160), H393 (keine Abbildung Kern → (s, e₃);
Koide-45° in mitdrehender Ebene), H394–H396 (W-Vierheit, Bilanz), H380 (Kern 45° ⇔ fair unter C), H386–H392 (J_B, D4, Z2), H344(b) (Spurkopplung α).

## Test
- **A (nicht blind):** Für die 9 H142-Auswahlen mit Kern ∋ 0, 1 (und zum Vergleich alle 126): Lage der Linie c, Vorzeichenmuster (welche zwei Kopien haben
  gleiches Vorzeichen), Gram-Matrix der vier Kopien in der Zerlegung a·J₄ + b·1 + Rest, Symmetriegruppe der Gram-Matrix (S₄, D4 = (S₂ × S₂) ⋊ ℤ₂, kleiner).
- **B (blind):** Vergleich mit der W-Vierheit Ω = g(J₄ − 1) auf (A, B, e₀, e₈): (i) Ist die 2 + 2-Teilung der Kopien durch c in jeder Auswahl dieselbe
  Struktur wie (Sondenpaar | Kerndublett), d. h. gibt es eine Kopien-Operation, die innerhalb eines Paares tauscht (wie J_B auf dem Kern bzw. A ↔ B), und
  eine, die die Paare tauscht? (ii) Welche Kopplung der vier Kopien (Gram, Austausch mit c abgezogen, Summenfeld) ist mit g(J₄ − 1) verträglich; Abstand
  ‖Gram-Austausch − a(J₄ − 1)‖. (iii) Hat die Gram-Matrix im Raum ⊥ c die W-Gewichte (¼, ¼, ½ nach Zusammenlegen eines Paares)?
- **B2 (blind):** Skalardublett (c ⊗ e₀, c ⊗ e₇): Wirkt die Zeitumkehr C bzw. die Ladungsdrehung darauf wie C bzw. L8 auf dem Kern (diag(1, −1), 90°-Drehung)?
  Ist θ = π/4 dort der Fixpunkt einer Spiegelung vom Typ J_B (σ_x)? Ist die Koide-45° (H148) damit derselbe Zustand wie der Kern-45° von W?
- **C:** Tabelle Merkmal × (Kopien | W-Vierheit | gleich?).

## Kriterium
- **trägt:** In den H142-Auswahlen mit Kern ∋ 0, 1 teilt c die Kopien 2 + 2 mit derselben Symmetrie wie (Sondenpaar | Kerndublett), eine Kopplung des Bestands
  ist g(J₄ − 1) bis auf den Eigenanteil, und das Skalardublett trägt C, L8, J_B wie der Kern mit θ = π/4 = Kern-45°. Dann ist N = 4 mit Zuordnung hergeleitet.
- **trägt teilweise:** N = 4 und die 2 + 2-Teilung passen, aber die Kopplung ist nicht S₄-gleich (Gram-Rest ≠ 0), oder die Zuordnung Paar ↔ Rolle bleibt
  wählbar, oder B2 passt nur in einem Teil (etwa C, aber nicht J_B).
- **widerlegt:** Die 2 + 2-Teilung hängt von der Auswahl ab oder hat eine andere Symmetrie als die W-Vierheit, und das Skalardublett hat nicht die
  Kernstruktur.
Hinweis: Die vier Kopien leben in HS(5), Sonden und Kern in 𝕊 bzw. OP5; ein „gleich“ heißt hier gleiche Struktur (Gruppe, Matrix, Gewichte), keine
Einbettung. Eine Einbettung wäre eine eigene Frage.

## Seed-Liste
Könnte senken: keinen gezählten Eintrag direkt; bei „trägt“ würde zusätzlich K = ⅔ (über θ = π/4) mit dem Kern-45° (Z2) verbunden. Zahl in jedem Fall gleich,
außer B2 zeigt, dass Koide-45° und Z2 dieselbe Setzung sind (dann Prüfung, ob ein Eintrag wegfällt, in der Ergebnis-Notiz).

## Werkzeuge
Python `k625_test_h397.py` → `k625_out.txt` (Kopienkonstruktion aus `../generationszahl_h138/k325_vier_kopien.py`, Gram aus `k329_massen_gram.py`, Skalar aus
k330); Wolfram-Gegenprobe `k625b_gegenprobe.wl` → `k625b_out.txt`. Kein Qiskit.
