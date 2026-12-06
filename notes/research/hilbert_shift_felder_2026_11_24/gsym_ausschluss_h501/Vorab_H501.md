# Vorab-Notiz H501 · Schließt eine Bedingung des Bestands die zwei symmetrischen Kopplungen aus, sodass „nur Ströme“ folgt?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind: K0 Kontrolle; zu K1 steht unten eine auf dem Papier gewonnene Erwartung von
Fable. Blind sind K2 bis K4. Anlass: Der Autor wählte am 06.12.2026 um 07:48 MEZ die Karte „Schließt etwas G_sym aus? (H501)“. Hypothese, Kriterien,
Vorwissen und Urteil: Fable. Rechnung, Gegenprobe und Notizen: kleines Modell. Skript `k732_gsym_ausschluss_h501.py` (Python, sympy exakt, numpy;
Bausteine aus k475, k525, k730, k731), Gegenprobe `k732b_gegenprobe.wl` (Wolfram).

## Frage
H500: Vom Kopien-Dublett gibt es für jede der 12 Zuordnungen drei äquivariante lineare Kopplungen in das spurfreie Herm(3): L_anti (in die Ströme G_anti)
und zwei symmetrische L₁, L₂ (in G_sym). Das Register benutzt nur L_anti (Setzung aus H246). Gibt es im Bestand eine Bedingung, die L₁, L₂ und alle
Mischungen ausschließt?

## Vorwissen geprüft
- H500 (`additive_kopplung_h500`): Dimension 3 (G_anti 1, G_sym 2, Zirkulanten 0), alle 12 Zuordnungen; Schranken an symmetrische Anteile nur rückwärts.
- H246 (`theta12_z3_h246`): G (dim 6), G_sym (dim 4), G_anti (dim 2); „nur G_anti“ nachträglich gefunden und gesetzt; Böden in G_sym weit unter den Daten.
- H253 (`wirkung_kopplung_h253`, widerlegt): Die Kommutator-Wirkung ‖[M_e, M_ν]‖² legt G_anti nicht fest (Anteil 0,81).
- H254: G_anti ist umlauffrei. H258: äquivariante Kopplung in die Ströme, je Zuordnung eindimensional. H450/H454: Dublett in G_anti = span{E₁, E₂}.
- H264: Ströme ↔ Kommutatoren, antisymmetrisch in den Kanten, „Lie-Homomorphismus“ (Lesart); der symmetrische Teil des Kopienprodukts liegt im Kern.
  H293/H295: Prüfgleichung [σY_e, σY_f] = λ·c·σ·(2G)·Y_g, lösbar genau bei δ = π/12 + nπ/6 mit λ = 2. H298: Die Prüfgleichung erzwingt orthonormale Richtungen.
- H272 A2, H499: Spin-1-Form; in der Eigenbasis von n̂·L (m = 0, +1, −1) ist der Kommutant von C₀ die Menge der Diagonalmatrizen.
- H497 D4: J_B wirkt in der Operator-Lesart als komplexe Konjugation von M: C(ρ, δ) → C(ρ, −δ), P → −P.
- Auf dem Papier (Fable, nicht blind): Ein ℤ₃-geladener Operator der Klasse 1 hat in der Eigenbasis die Form A = a|+⟩⟨0| + b|0⟩⟨−| + c|−⟩⟨+|. Der
  Abschluss mit dem Umlauf n̂·L zu einer dreidimensionalen Lie-Algebra verlangt c = 0 und |a| = |b|. Mit den reellen Linien der Äquivarianz bleiben
  dann voraussichtlich genau zwei: a = b (Ströme, L₊) und a = −b (Tensor-Dublett {n̂·L, L₊}). Das wird in K1 geprüft.
- Suche nach einem Vorbefund „symmetrische Kopplung“, „G_sym ausgeschlossen“, „Kantenbeträge“ als Kopplung (H272 B2 nennt Kantenbeträge nur als
  Umschreibung): Das kleine Modell wiederholt die Suche und trägt Fundstellen in `k732_fundstellen.md` ein; beantwortet ein Fund die Frage schon, wird
  das vor der Rechnung gemeldet.
- Gesamtbild: Mischung der Leptonen (OP4). Zurückgestellte Ideen: kein Auslöser.

## Aufbau
Zuordnung Z01 (Register), Basis L_anti, L₁, L₂ des äquivarianten Raums wie k731 (Normierung ‖L u‖ = 2), allgemeine Kopplung
L(α, β, γ) = α·L_anti + β·L₁ + γ·L₂. Umlauf U = n̂·L (Zirkulant, in C enthalten). Kopien-Basisvektoren e_k (Projektion auf Σ = 0) geben die drei
Kantenbilder P_k = L(e_k).

## Hypothesen und Kriterien
- **K0 (Kontrolle, nicht blind):** Der Raum aus H500 (Dimension 3, Zerlegung 1 + 2) und P₀ = (2/3)·L_anti(Δo) werden reproduziert (Reste < 10⁻¹²).
- **K1 (Erwartung notiert): Abschluss als Lie-Algebra.** Bedingung (A): Für alle u, v im Dublett ist i[L(u), L(v)] ein Vielfaches des Umlaufs U, und
  [U, L(u)] liegt im Bild von L (also span{L(u), U} ist eine dreidimensionale Lie-Algebra). Gesucht ist die Menge der (α, β, γ) (bis auf Skala), die
  (A) erfüllen, exakt (sympy). Erwartung: genau zwei Geraden, die Strom-Gerade und eine symmetrische; alle Mischungen und die zweite symmetrische
  Richtung fallen. Ausgegeben wird, welche symmetrische Richtung bleibt und ob sie das Tensor-Dublett {n̂·L, b·L} aus H499 ist.
- **K2 (blind): Prüfgleichung in Matrixform.** Bedingung (B): i[P_e, P_f] = λ·c·(U-Wirkung)·P_g zyklisch mit gemeinsamem λ > 0, in der Form, die für
  die Ströme j_ab (L_anti) die Matrixfassung der Prüfgleichung aus H293 ist (das kleine Modell liest H293/H295 nach, schreibt die Matrixfassung auf und
  prüft zuerst, dass L_anti sie erfüllt; erfüllt L_anti sie nicht, wird das berichtet und K2 zählt nicht). Dann: Welche (α, β, γ) erfüllen (B)?
- **K3 (blind): Zeitumkehr.** Verhalten der drei Kopplungen unter der komplexen Konjugation K von M (H497 D4) zusammen mit der Wirkung auf die Kopien,
  die die Äquivarianz vorgibt: Vorzeichen je Kopplung. Frage: Gibt es eine Bestandswirkung der Zeitumkehr auf das Kopien-Dublett (C: θ → −θ, H455), unter
  der nur L_anti äquivariant ist? Kriterium: exakter Äquivarianz-Rest je Kopplung für die im Bestand vorhandenen antilinearen Elemente; Dimension des
  Raums, der zusätzlich diese Bedingung erfüllt.
- **K4 (blind, Bericht): Was gäbe die übrig bleibende symmetrische Kopplung allein?** Mischung des vollen Modells mit P = (2/3)·L_sym(Δo) für jede
  Gerade, die K1 übrig lässt (Massenfit wie im Register), gegen die Messung. Rückwärts bestimmt, geht nicht ins Urteil ein.

## Urteil, vorab festgelegt
- **trägt:** Eine der Bedingungen (A), (B) oder die Zeitumkehr aus K3, jeweils so, wie sie im Bestand steht, lässt genau die Strom-Gerade übrig.
- **trägt teilweise:** Die Bedingungen verkleinern den Raum (von 3 auf 2 Geraden oder auf eine Gerade plus eine diskrete Alternative), aber die
  Strom-Gerade wird nicht eindeutig; der verbleibende Unterschied wird benannt.
- **widerlegt:** Keine der Bedingungen verkleinert den dreidimensionalen Raum.
Sollte ein Fall auftreten, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

Was nicht folgt: Auch bei „trägt“ bleiben Linearität, Stärke (Z4) und Zuordnung (B4) gesetzt. Das Register bleibt unverändert.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Die Setzung „nur Ströme“ (H246) hat keinen eigenen Eintrag (Beobachtung aus H500). Der Test kann zeigen, dass sie
aus einer geführten Lesart folgt (H264 „Lie-Homomorphismus“, Prüfgleichung), oder dass sie eigenständig ist. Die Zahl der Einträge ändert der Test nicht.
