# H394 · Legen die triadischen Austauschslots des OP5-Blocks das Verhältnis χ/g_Y = √2 fest? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc „dann fang damit an“ (Reihenfolge: H393 Abbildung Kern → Triade, dann die triadischen
Austauschslots in OP5, dann die Mehrkern-Ablesung, jeweils falls der vorige Schritt nicht trägt). H393 ist widerlegt, daher dieser Schritt. Hypothese,
Kriterium und Urteil: starkes Modell. Katalog, Rechnung und Gegenprobe: kleines Modell.

## Ausgangslage
- `prop:triadic-two-probe` (`sources/research/parts/v470/10_sphaera_and_physics.tex:2159–2195`): Ω_△ hat die Slots g_Y 𝒯₁₂, g_Y 𝒯₂₁ (zwischen den Sonden)
  und χ 𝒯_{i⊥}, χ 𝒯_{⊥i} (zur dritten Komponente). Der Diagonalblock trägt Ω₁, Ω₂, Ω_⊥.
- `thm` Resonanzoperator (`…:2085–2096`): Ω = m₀ 1 + α P̂_{C₇} 𝓜₁₆ P̂_{C₇} + β g_Y 𝒯 + γ 𝓗_C mit **einem** triadischen Kopplungsoperator 𝒯.
- H382: Die Spinbilanz legt ε = g_Y fest. Offen bleibt χ/g_Y = √2, und kein Kandidat des Bestands gab √2 (Tabelle D).
- H383: Die Rang-eins-Form Ω_△ + g = 4g |v⟩⟨v| ist nativ (ein gelückter komplementärer Modus), aber der Vektor v ∝ (1, 1, √2) ist gesetzt.
- `coupling-scale-candidate.tex:42, 408`: g_Y, χ und die paarweisen Triadenoperatoren geben Produkte an, keine Faktorisierung in Skala und normierte Matrix.
  Es gibt keine nativen Zahlenwerte.
- H381: Der Koframe gibt ε = 2g nicht. Nicht geprüft waren die Austauschslots selbst (Weggabel (b)).

## Hypothese
Die Slotstruktur des Bestands legt χ/g_Y = √2 ohne neue Wahl fest. Drei Lesarten:
- **S1 (ein Operator):** Die Slots g_Y 𝒯₁₂ und χ 𝒯_{i⊥} sind Blöcke des einen 𝒯 aus dem Resonanzoperator (eine Kopplung β g_Y).
  - Für jede im Bestand definierte Form von 𝒯 wird χ/g_Y als Verhältnis der Blocknormen bestimmt.
  - Geprüfte Formen: S₃-symmetrische Triade, Generationszyklus U + U†, Fano-/Quaternion-Tripel L_x auf Im 𝕆, Kopien-ℤ₃ (H241/H391).
- **S2 (Vielfachheit der dritten Komponente):** Ψ_⊥ ist „orthogonal“. Trägt ihr Träger im C₇-Sektor oder in 𝕊 die doppelte Dimension einer Sonde (etwa 2 gegen 1), so gibt eine
  gleich gekoppelte Reduktion auf die symmetrische Kombination χ = √(dim) · g. Geprüft wird, ob der Bestand diese Dimension festlegt.
- **S3 (Kompensatormatrix):** Der Slotblock kommt aus P̂_{C₇} 𝓜₁₆ P̂_{C₇} (HC als Spektralprojektor, `12_structural_core.tex:614`). Geprüft wird, ob die
  Matrixelemente zwischen den drei Sondenrichtungen im Bestand stehen und welches Verhältnis sie geben.

## Vorwissen geprüft
- H379–H385 (`w_*`, `kern_hc_halb_h380/`).
- H381 Weggabel (b).
- `analysis/OP5_Native_Action_Closure_Penalty_Audit.md`: Austauschslots vorhanden, Einbettung der drei Komponenten in P_C7 offen; Slots und Varianten nicht setzen.
- `coupling-scale-candidate.tex` (keine nativen Werte; zwei Kanäle geben K ≤ ½).
- `native-operator-link.tex:182–250`.
- `generation-coupling.tex:300`.
- `v5-research-layers.tex:2885` (keine native Einbettung des Drei-Moden-Selektors in P_C7) und `:3062` (Setzungen T_⊥ ∝ σ_x, Arbeitspunkt).
- H393 (keine Bestandsabbildung Kern → Triade).
- „Yokamono“ ist im Bestand nur als Symbol belegt (keine Definition von 𝒯).

**Vorab-Erwartung:** eher widerlegt oder nicht prüfbar, weil 𝒯 und 𝓜₁₆ im OP5-Block keine Matrix haben. Der Test bleibt sinnvoll, weil S2 eine
strukturelle (dimensionale) Quelle für √2 wäre, die die Tabelle D von H382 nicht enthielt.

## Test
- **A (Katalog, blind):** Alle Stellen sammeln, die 𝒯, 𝒯₁₂, 𝒯_{i⊥}, g_Y, χ, Ψ_⊥, „Yokamono“, „triadic coupling“ oder 𝓜₁₆ auf Sondenrichtungen konkret machen.
  - Quellen: `sources/research`, `sources/parts`, `analysis/`, `notes/research/op3_slot_u3_gauging_2026_11_13.md`.
  - Je Stelle Datei:Zeile, ob eine Matrix oder Dimension angegeben ist, und welche.
- **B (Rechnung, blind):**
  - Für jede in A gefundene oder in S1 genannte Form von 𝒯: Ω_△ auf die gleich gekoppelte Reduktion (s, d, e₃) bringen und χ/g_Y ablesen. Dazu prüfen, ob ε = g dazu passt (H382) und ob das Spektrum {3g, −g, −g} folgt.
  - Für S2: Dimension des Trägers von Ψ_⊥ laut Bestand, Reduktionsfaktor √n und das Verhältnis für n = 1, 2, 3, 4, 7.
  - Für S3: Matrixelemente von 𝓜₁₆ zwischen den Sondenrichtungen, falls vorhanden, sonst „nicht definiert“.
- **C:** Kandidat × (im Bestand definiert? χ/g_Y? = √2? zusätzliche Wahl?).

## Kriterium
- **trägt:** Eine im Bestand definierte Slot-Lesart gibt ohne neue Wahl χ/g_Y = √2, verträglich mit ε = g. Dann ist der W-Arbeitspunkt (3g, −g) aus
  Spinbilanz und Slotstruktur hergeleitet, und der Vektor v ist nicht mehr gesetzt.
- **trägt teilweise:** √2 folgt nur mit einer benannten Zusatzwahl (etwa Dimension 2 des Trägers von Ψ_⊥, eine bestimmte Form von 𝒯), oder eine Bestandsform
  gibt ein festes Verhältnis ≠ √2, das den W-Punkt auf andere Werte legt.
- **widerlegt:** Keine Bestandsform von 𝒯, Ψ_⊥ oder 𝓜₁₆ legt χ/g_Y fest (nur Symbole), oder die definierten geben ein Verhältnis ≠ √2 ohne Ausweg.

## Seed-Liste
W hat keinen eigenen Eintrag; χ/g_Y = √2 und der Vektor v sind Setzungen außerhalb der Zählung (über Z2 und H382/H383). Bei „trägt“ fällt die Setzung
χ/g_Y weg; die Seed-Zahl bleibt in jedem Fall gleich.

## Bilanz-Hinweis
Der W-Strang hatte H382 und H383 „trägt teilweise“, danach H384/H385 und H393. Die offene Wahl ist mehrfach umformuliert worden (ε, χ/g, Vektor v,
Zuordnung C ↔ S). Trägt H394 nicht, wird vor der Mehrkern-Ablesung die Bilanz der W-Setzungen aufgeschrieben.

## Werkzeuge
- Katalog `k622_katalog.md`.
- Python `k622_test_h394.py` → `k622_out.txt` (Konstruktion wie `../w_spinbilanz_triade_h382/k610_test_h382.py`).
- Wolfram-Gegenprobe `k622b_gegenprobe.wl` → `k622b_out.txt`.
- Kein Qiskit (keine Schaltung).
