# Fundstellen H505 (k736): Steht im Bestand, dass die Kopplung (θ₁₂-Störung, Kantenströme) aus Produkten bzw. Kommutatoren der Generationsfelder gebaut ist?

Methode: Stichwortsuche (`grep -rn`) in `notes/research` und `sources/research/parts/*.tex` nach „Kommutator“, „Kantenströme“, „Y_ab“, „U_aU_b“, „Produkt zweier Generationsfelder“, „Kante gegenüber“, „Kantenbetrag“, „Orts-Kopplung“.
Keine inhaltliche Wertung. Pfade relativ zum Repo-Wurzelordner; `H/` = `notes/research/hilbert_shift_felder_2026_11_24/`. Zeilen nach Stand dieses Zweigs (ohne PR 790).

## Ja: Kantenströme als Kommutatoren der Generationsfelder (ausdrücklich als Lesart/Setzung geführt)
1. `H/woerterbuch_g2_h264/Ergebnis_H264_Woerterbuch_G2.md:9`: „Der antisymmetrische Teil des Produkts zweier Kopien (die Kantengröße, wie j_ab antisymmetrisch in a, b) liegt also in der **dritten** Kopie, dazu ein …“
2. `H/woerterbuch_g2_h264/Ergebnis_H264_Woerterbuch_G2.md:15`: „Der symmetrische Teil −(p·q) (cos + sin·e₈) landet im Kern span{1, e₈}: Massen-artige Größen im Kern, Ströme in den Kopien.“
3. `H/woerterbuch_g2_h264/Ergebnis_H264_Woerterbuch_G2.md:32-33` (Werkzeuge und Grenzen): „Grenze: Die Identifikation der Kantenströme mit Kommutatoren ist eine Lesart; ihre Herleitung aus der Feldgleichung fehlt.“
4. `H/woerterbuch_g2_h264/Ergebnis_H264_Woerterbuch_G2.md:28`: „**Offen (für Fable):** (1) warum Kopien Generationen sind; (2) die Abbildung Flavor-i ↔ ±e₈ …“
5. `H/woerterbuch_g2_h264/Vorab_H264_Woerterbuch_G2.md:17-19`: „Der antisymmetrische Teil des Produkts zweier verschiedener Kopien a ≠ b ist [u_a(p), u_b(q)] = 2·u_c(p × q) − 2(p·q) sin(θ_b − θ_a)·e₈ … Ströme (antisymmetrisch) einer Kante {a, b} landen also in der dritten Kopie, der symmetrische Teil (p·q) im Kern. Mit „Kopie k = Ort k“ (Setzung H247) ist das genau „Kopie k ↔ Kante gegenüber Ort k“.“
6. `H/lage_generationen_h293/Vorab_H293_Lage_Generationen.md:13`: „Was ändert sich, wenn (1) die Kantenströme, wie H264 es sagt, die Kommutatoren der Generationsfelder sind und (2) die Generationen auf …“
7. `H/lage_grund_h298/Ergebnis_H298_Lage_Grund.md:15`: „Schreibweise wie H293: Felder U_k = u(2πk/3 − δ, n_k), Ströme Y_ab = ½[U_a, U_b]; (N) keine Gerade, (G) Gerade (Quaternion-Tripel);“
8. `H/lage_vertraeglich_h295/Ergebnis_H295_Lage_Vertraeglich.md:35-36`: „Nach H293 und H295 lautet die Aussage: **Sind die Kantenströme die Kommutatoren der Generationsfelder und ist das Wörterbuch ℂ-linear, dann ist das Vorzeichenbit gleich der Lage …**“
9. `H/z2_volle_matrix_h497/Vorab_H497.md:21-22`: „H264, H293, H295 …: Kantenströme der θ₁₂-Störung sind Kommutatoren der Generationsfelder, Y_ab = ½[U_a, U_b], U_k = u(2πk/3 − δ, U_k …); … Kernteil in e₈. Mit „Kopie k = Ort k“ ist das genau „Kopie k ↔ Kante gegenüber Ort k“ aus H263.“
10. `H/hand_g_orientierung_h461/Vorab_H461.md:19`: „G4: Kantenströme als Kommutatoren (H264/H293) über Sektorgrenzen …“
11. `sources/research/parts/v4100-post-release-layers.tex:11352` (Runde r78, Setzungen): „*Set:* ``copy k = generation k'' (H242/H247, not shown); the identification of the edge current with the commutator up to sign.“
12. `sources/research/parts/v4100-post-release-layers.tex:11462` (Tabelle r78): „H264 & commutator in the third copy; uniform relative signs & copy = generation; current ↔ commutator & e₈ pattern per edge“ (Spalte der Setzungen).
13. `sources/research/parts/v4100-post-release-layers.tex:12496-12497` (Runde r82, H293): „Generation fields U_k = u(2πk/3 − δ, n_k) with orthonormal n_k ∈ Im 𝕆. Edge currents as commutators (the rule of H264 applied to the fields), Y_ab = ½[U_a, U_b] = u(2πc/3 + 2δ, n_a × n_b), c the third index. Dictionary j_ab ↔ σ Y_ab …“
14. `sources/research/parts/v4100-post-release-layers.tex:12532` (r82): „Under the premises ``edge currents are the commutators of the generation fields'' and ``the dictionary is ℂ-linear'' …“
15. `sources/research/parts/v5-research-layers.tex:5178` (v5): „… current ↔ commutator [u_a, u_b], H264, set); …“
16. `sources/research/parts/v5-research-layers.tex:5591`: „With the true commutator currents the check equation on the field plane and on the current plane are the same equation (Y_(ab) = ½[W_a, W_b]; difference 0) …“

## Nicht gefunden (Stichwortsuche)
- Ein Satz, dass die **Kopplung selbst (Matrix P / θ₁₂-Störung)** als *Produkt U_aU_b* (statt Kommutator) der Generationsfelder gebaut ist: Treffer nur für Kommutatoren / Y_ab = ½[U_a, U_b]. Der Bestand führt die Kantenströme als Kommutatoren (Lesart, Setzung „Strom ↔ Kommutator“), den symmetrischen Teil (Antikommutator) nur im Nebensatz (Nr. 2, 5) als „im Kern“.
- „Kantenbetrag“ und „Orts-Kopplung“ als Begriffe stehen nur in PR 790 (`…/gemeinsamer_rahmen_h504/nachtrag_traeger_fassungen/`, nicht auf main), nicht im Bestand auf diesem Zweig.
- Ein Satz „Einträge nur auf der Kante“ für das Wörterbuch H263: `H/gemeinsamer_rahmen_h504/k735_fundstellen.md:32` führt H263 als Zuordnung (Zitat dort: „Mit (+, +, +) liegt die Störung bei −30° …“); H263 ist laut `H/kopie_kante_h263/Ergebnis_H263_Kopie_Kante.md:19` „Gesetzt: das Wörterbuch selbst“ (Zeilen 19-20, Zusammenfassung zweier Setzungen aus H173 und H255).
- Eine Herleitung der Matrix-Kopplung aus der Feldgleichung: `Ergebnis_H264…:32-33` (s. o.): „ihre Herleitung aus der Feldgleichung fehlt“.
