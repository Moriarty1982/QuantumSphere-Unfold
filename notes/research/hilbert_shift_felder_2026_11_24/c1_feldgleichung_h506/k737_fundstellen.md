# Fundstellen H506 (k737): Nennt der Bestand die Kopplung der Kopien als Kompression/Matrixelement eines Feldgleichungs-Operators oder die Störungsrichtung als Feld V(w)?

Pfade relativ zu `notes/research/hilbert_shift_felder_2026_11_24/` (außer wo angegeben). Gesucht: „Kompression“, „⟨U_a“, „Matrixelement“, „Feldgleichung“ mit „Kopplung der Kopien“/„Störung“, „V(w)“, „V(u)“, „Störungsrichtung“, „Lesart C1“ in `notes/research`, `sources/research/parts/*.tex`. Kurzfassung: Eine Fundstelle, die die Frage beantwortet, gibt es nicht; es gibt die ausdrückliche Aussage, dass die Herleitung aus der Feldgleichung fehlt.

## Herleitung aus der Feldgleichung: fehlt (wörtlich)
1. `woerterbuch_g2_h264/Ergebnis_H264_Woerterbuch_G2.md:32-33`: „Kantenströme mit Kommutatoren ist eine Lesart; ihre Herleitung aus der Feldgleichung fehlt.“ (Zeile 33; Zeile 27: „Gesetzt: … Identifikation ‚Kantenstrom j_ab ↔ Kommutator [u_a, u_b]‘ (bis aufs Vorzeichen).“)
2. `additive_kopplung_h500/k731_fundstellen.md:26` zitiert dieselbe Stelle: „gesetzt; Herleitung fehlt (wörtlich)“.
3. `bit_spiegel_h272/Setzung_Haendigkeit_2026_11_29.md:15-16`: „SÂ ist ein Platzhalter, bis die Feldgleichung (Kopplung der Kopien an den Kern) das Vorzeichen liefert.“ (Die Feldgleichung als Quelle der Kopplung der Kopien wird als künftig gefordert genannt, nicht ausgeführt; „Kopplung … an den Kern“, nicht an Generationsfelder.)
4. `lesart_c1_begruenden_h452/Ergebnis_H452.md:18`: „und H264; der Vermerk ‚Lesart C1‘ schrumpft auf ‚Prüfgleichung gilt für die Generationsfelder (Stufe 0)‘, wie sie in H293 definiert ist.“ (Lesart C1 dort = Re-Felder bei δ_ν/2, Ströme als Kommutatoren; keine Kompression.)
5. `Seed_Liste.md:28` (Zeile B2), 162-163, 167: Lesart C1 als „Re-Felder mit Phase δ_ν/2, Ströme als Kommutatoren“, als Bestand vermerkt, keine Herleitung aus der Feldgleichung.

## Kopplung als Produkt/Kommutator der Generationsfelder (Setzung, nicht aus der Gleichung)
6. `woerterbuch_herleiten_h505/k736_fundstellen.md:6-14` (Sammlung H505): Kantenströme als Kommutatoren der Generationsfelder, „ausdrücklich als Lesart/Setzung geführt“; u. a. `lage_generationen_h293/Vorab_H293_Lage_Generationen.md:13`, `lage_vertraeglich_h295/Ergebnis_H295_Lage_Vertraeglich.md:35-36`.
7. `additive_kopplung_h500/Vorab_H500.md:15-16`: „P = λ·L(o − o_Baum) ist als lineare, S₃-äquivariante Kopplung der Kopien-Amplituden an die Kantenströme angesetzt … Gesetzt: Zuordnung, Vorzeichen, Bezug auf o_Baum, Normierung.“ (angesetzt, nicht aus einer Gleichung)
8. `kopien_freiheitsgrad_h258/Ergebnis_H258_Kopien_Freiheitsgrad.md:11, 18, 26`: „Jede S₃-äquivariante Kopplung P = λ·L(o − o_Baum) …“; „Die Kopien-Kopplung ist also der K₂-Term, und ‚nur der Versatz koppelt‘ bleibt eine eigene Setzung.“

## Kompression im Bestand (andere Gegenstände)
9. `querimpuls_kugelgrad_h367/Ergebnis_H367.md:21`: „Die Querterme Γ_aΓ_b (a ≠ b) bilden den Kern in die Richtungen ab, also C Γ_aΓ_b C = 0. … bei der Kompression auf den Kern“: Kompression des Dirac-/Feldoperators auf den Kern (span{e0, e8}), nicht auf die Generationsfelder U_a. Ebenso `wand_kerntiefe_h372/Ergebnis_H372.md:25` („native Kompression aus H367“), `gewicht_drei_halbe_h369`, `kern_zuordnung_w_h402`.
10. `../op3_inner_operator_terms_2026_11_11.md:11-16, 70-71` und `../op3_generation_embedding_gate_2026_11_12.md:17, 112-122`: „innere Kompression der vorhandenen Mastergleichung“ (S*MS, S*TS) auf die Generationsseeds; „Die Kompression lässt sich algebraisch angeben. Unvollständig.“; unter Farbinvarianz „skalar“ (`../op3_generation_carrier_review_2026_11_13.md:44`). Das ist eine Kompression der Master-Gleichung auf drei Seeds in einem anderen Aufbau (OP3, Matrixseite), nicht ⟨U_a, Op U_b⟩ mit D_θ-Operatoren auf Sedenionen-Kopienfeldern.
11. `../v4_10_0_r79_op2_dirac/README.md:13-14`: „Kompression D₋ …; Kompression gegen Schur-Komplement“ (OP2, Dirac-Kern), ebenfalls nicht die Generationsfelder.
12. `../../sources/research/parts/generation-coupling.tex:300-306`: „triadic channels … a place to seek such extra matrix elements, not a specification of them. They must be realized on the same generation/probe carrier …“ (Matrixelemente gesucht, nicht angegeben; `k630_katalog.md` unter `kern_zuordnung_w_h402/` Zeile 6: „keine Abbildung“).

## V(w) / Störungsrichtung als Feld
13. Keine Fundstelle für „V(w)“, „V(u)“ oder „Störungsrichtung“ als Summe Σ_c ⟨u,u_c⟩U_c der Generationsfelder (Suche nach „V(w)“, „V(u)“, „Richtung der Störung“, „Störungsrichtung“ ohne einschlägigen Treffer; die Treffer betreffen `op1_op4_variationsansatz/Zwei_Zeitfelder.md:13` „Störungen in dieser Richtung“ = Wellennormale, und Dublett-Felder in OP3-Notizen, andere Gegenstände). Das Dublett u ∈ ℝ² erscheint im Bestand als Koordinate der Kopien-Ebene/Kantenstrom-Richtung (u_k = Dd^T e_k, `gsym_ausschluss_h501/k732`), nicht als Feld.

Schluss (ohne Urteil): Der Bestand führt „Kopplung = Kommutator/Produkt der Generationsfelder“ als gesetzte Lesart mit ausdrücklich fehlender Herleitung aus der Feldgleichung (1, 2, 4–8); Kompressionen kommen für Kern und Master-Seeds vor (9–12), nicht für ⟨U_a, Op U_b⟩; „V(w)“ ist nicht belegt (13).
