# k735 · Fundstellen zu H504 (Stichwortsuche und Wortlaut zu K3 (c)), ohne Urteil

Suche am 06.12.2026 mit `grep -rIn` über `notes/research/` und `sources/research/parts/v5-research-layers.tex` (Muster: „gemeinsamer Rahmen“, „gleiche Basis“,
„ein i“, „alle drei Generationen“, „beide Sektoren“, jeweils mit Filter auf Kopie/Generation/Sektor/Rahmen) sowie über `sources/research/parts/v4100-post-release-layers.tex`
(θ₁₂-Stellen). Die Zeilenangaben beziehen sich auf den Stand des ausgecheckten Zweigs.

## Stichwortsuche („Vorwissen geprüft“)
- „gemeinsamer Rahmen“ und „gleiche Basis“: einzige Treffer sind `Vorab_H504.md` selbst (Zeile 27, 13). Kein früherer Fund.
- „ein i“ (mit Kopie/Generation/Sektor/Rahmen): Treffer nur in anderen Zusammenhängen (`qam_r27_richtungsreadout_2026_11_07.md`, `op3_repair_connected_family_2026_11_10.md`,
  `op3_generation_carrier_review_2026_11_13.md`, `qam_hc_flaechenquantum_2026_11_07.md`); kein Treffer verbindet S8 „ein i“ mit der Lage der Neutrino-Seite relativ zur Kopienbasis.
  (Zum Wortlaut von S8 siehe `notes/research/Seed_Liste.md`, nicht erneut ausgewertet.)
- „alle drei Generationen“: `op3_third_generation_singlet_2026_11_14.md:94`; `lage_grund_h298/Ergebnis_H298_Lage_Grund.md:29` („Einen Automorphismus P von 𝕊 mit P U_k = −U_k für alle drei Generationen gibt es genau bei φ₃ = 0“);
  `vierter_bereich_h420/Ergebnis_H420.md:39`; `vierte_richtung_e7_h423/Vorab_H423.md:19`, `Ergebnis_H423.md:48` („Verlangt man, dass alle drei Generationen dieselbe Ladung sehen, …“).
  Keine dieser Stellen verlangt „alle drei Generationen nehmen an der θ₁₂-Störung teil“ als Auswahlbedingung für S/T/C.
- „beide Sektoren“: `Seed_Liste.md:28` (B2, entfallen), `Seed_Liste.md:29` (B4), `Seed_Liste.md:178`, `kopplung_w_h462/Ergebnis_H462.md:8, 24, 45`, `op3_indefinite_form_2026_11_13.md:72`.
  Dort: Phasentripel und ℤ₃-Charakter beider Sektoren (H462: „W ≠ 0 heißt nur, dass beide Phasentripel denselben ℤ₃-Charakter haben“), Spektrum von C(1,d) für beide Sektoren; kein Rahmen-Argument gegen S/T/C.
- Die Fragestellung selbst (H503-Ergebnis): `sektor_versatz_h503/Ergebnis_H503.md:77`: „Gibt der Bestand einen Grund, dass beide Sektoren in einem Rahmen stehen (zum Beispiel S8 „ein i“ oder der gemeinsame Versatz H273), sodass die relative Lage 0 folgt; und schließt die Bedingung „alle drei Generationen …“.
- Kein Fund beantwortet die Frage vor der Rechnung.

## K3 (c): Wortlaut zur Bestimmung der θ₁₂-Störung (Zweck der Störung; Verschiebung von θ₁₂ oder der ersten Zeile?)
Wörtlich, mit Datei:Zeile.
1. `notes/research/hilbert_shift_felder_2026_11_24/theta12_z3_h246/Vorab_H246_Theta12_Z3.md:34-35`:
   „Wenn Korrekturen nur aus rein ℤ₃-geladenen Richtungen kommen dürfen (wie θ₁₃), senkt das den θ₁₂-Boden bei erhaltenen Massen und maximaler CP in den 1σ-Bereich der Daten.“
   (Zeile 8-12: „Die feste Spalte v₀ ergibt |U_e1|² = 2/3 und damit TM1. … Die Daten bräuchten |U_e1|² = 0,681.“)
2. `…/theta12_z3_h246/Ergebnis_H246_Theta12_Z3.md:4-6`: „Im rein ℤ₃-geladenen Störraum G liegt der Boden bei erhaltenen Massen und |sin δ| > 0,99 bei sin²θ₁₂ = 0,2637 (−6,2σ). … Die ℤ₃-Regel legt θ₁₂ damit nicht fest.“
   Zeile 35-37: G_anti, „sin²θ₁₂ läuft fast linear mit a: 0,3195 bei a = 0 (K₂ allein), 0,3036 bei a = −29,47°“ (Datenwert 0,3036).
3. `sources/research/parts/v4100-post-release-layers.tex:10877-10880` (r77): „The outcome in one sentence: inside the ℤ₃-charged perturbations the angle θ₁₂ is not fixed, … the sign of the θ₁₂ direction can be tied to the chirality of the field equation, but its position, sign bit and strength need settings each time, … The minimal prediction with K₂ alone, sin²θ₁₂ = 0.3195, stays.“
   Zeile 11096: „Honest limit: after the correction θ₁₂ has no structural prediction beyond the minimal value with K₂ alone until the angle a is fixed; candidates for a (r77.3–r77.11) rest on …“
   Zeile 11321: „Required by the balance rule after repeated „partly holds“ on the same open assumption (position, sign and strength of the θ₁₂ perturbation).“
4. `sources/research/parts/v4100-post-release-layers.tex:11205-11212` (r78): „The question of the strand is the perturbation in the plane G_anti (the purely ℤ₃-charged antisymmetric edge currents of r77) that moves θ₁₂ away from the TM1 value ⅓ of the tree onto the data: its position (angle a in G_anti, data window a ∈ [−40°, −18°]), its strength κ and its sign.“ (Fortsetzung: „… the dictionary „copy k ↔ edge opposite site k“ selects the …“)
5. `…/staerke_anteil_h261/Ergebnis_H261_Staerke_Anteil.md:3, 23`: „Urteil nach Vorab: trägt“; „θ₁₃ ist damit keine Eingabe mehr (Regel (iv) entfällt), sondern Vorhersage: −0,98σ bis −1,50σ je nach Variante, θ₁₂ +0,02σ bis +0,32σ.“ (Tabelle Zeile 12-18: volles Modell V1: θ₁₃ −1,22σ, θ₁₂ +0,07σ, θ₂₃ +1,44σ, δ_CP 101,5°). Gesetzt laut Zeile 28-30: Anteils-Lesart, Einzelkopie-Regel, Vorzeichen fürs Fenster, Zuordnung Z01/Z11.
6. `…/kopie_kante_h263/Ergebnis_H263_Kopie_Kante.md:7-9`: „Das Wörterbuch „Kopie k ↔ Kante gegenüber Ort k“ wählt die Zuordnung eindeutig: Z01. … Mit (+, +, +) liegt die Störung bei −30° − x/2 = −31,1338° im Fenster“; Zeile 19-21: „Gesetzt: das Wörterbuch selbst. …“; Zeile 25-26: „Warum Kopie k zur Kante gegenüber Ort k gehört. … Ein Beweis aus der Oktonionen-/Sedenionen-Struktur fehlt.“
   `…/kopie_kante_h263/Vorab_H263_Kopie_Kante.md:1`: „Legt das Kopie↔Kante-Wörterbuch von N̂ die Zuordnung (und das Vorzeichen) der θ₁₂-Störung fest?“
7. Stichwort „erste Zeile“ im Zusammenhang mit θ₁₂ in `notes/research/hilbert_shift_felder_2026_11_24/` und `v4100-post-release-layers.tex`: kein Treffer. Die Stelle, die die Störung als Verschiebung von |U_e1|² beschreibt, ist Nr. 1 (Zeile 8-12: „feste Spalte v₀ ergibt |U_e1|² = 2/3 … Die Daten bräuchten |U_e1|² = 0,681“) und Nr. 4 („moves θ₁₂ away from the TM1 value ⅓“).
   Eine Stelle, die „alle drei Generationen nehmen teil“ als Bedingung der Störung formuliert, wurde nicht gefunden (Stichwortsuche oben).

Lesehilfe (kein Urteil): Der Zweck „θ₁₂ vom TM1-Wert ⅓ auf den Datenwert verschieben“ steht wörtlich in Nr. 4 (r78) und Nr. 1 (H246); die Datenwerte (0,3036; |U_e1|² = 0,681) sind dort die Zielgrößen. Ob das als „Bestimmung des Objekts“ oder als Datenanpassung zu lesen ist, entscheidet der Hauptagent.

## Fehlläufe und Wahlen
- Lauf 1 (`k735_out_lauf1_fehlerhaft.txt`): SyntaxError, weil `_src.index("# ===… K0")` die Zeichenkette im Quelltext von k734 selbst traf (Zeile 20); Marker mit Zeilenumbruch abgesichert.
- Lauf 2 (`k735_out_lauf2_fehlerhaft.txt`): KeyError `pinvD` (liegt im Namensraum von k732, in k735 über `NS["NS"]`), danach NameError `Anum` (in k734 erst hinter K0 definiert, in k735 neu berechnet).
- Lauf 3 vollständig (`k735_err.txt` leer). Die Ausgabetexte der Läufe 1 und 2 enthalten nur die Kopfzeilen bzw. K0-Teile.
- sympy musste im Container nachinstalliert werden (pip), sonst nichts verändert.
