# k734 · Fundstellen zu H503 (Stichwortsuche)

Suche am 06.12.2026 mit `grep -rIl` über `notes`, `wiki`, `sources/research/parts` (Muster unten). Kurzbefund je Gruppe. **Kein Fund beantwortet die Frage** (Versatz der zwei Lepton-Sektoren
gegeneinander als lineare Verschiebung, die S in T überführt, und Festlegung durch eine geführte Setzung); die Rechnung wurde trotzdem ausgeführt.

## „Viertelphase“ zusammen mit „Sektor“
Treffer: `notes/research/qam_r27_richtungsreadout_2026_11_07.md`, `notes/research/Seed_Liste.md`, `wiki/Forschungsstand.md`, `Vorab_H503.md`.
- Seed_Liste (S2, H472): „w ↦ 2 − w ist die Viertelphase der Tiefen-sl(2)“, „Kern selbstdual unter der Viertelphase (w = 1) ⇔ 45°“; H479/H484 (Forschungsstand): Wörterbuch „Viertelphase am e₈-Anteil, t = it“, die Viertelphase führt das P-Paar in das Kern-Paar über, ist aber keine Symmetrie. Hier meint „Sektor“ den Faser-/Tiefen-Sektor des Turms, **nicht** Re-/Im-Sektor der Leptonen. Keine Aussage über eine Phase zwischen Re- und Im-Sektor.
- `notes/research/hilbert_shift_felder_2026_11_24/kern_hc_halb_h380/Erkundung_HC_Viertelphase.md` (Fund über „relative Phase“): Viertelphase W = diag(1, −i) in der Koide-Portbasis (HC-Schaltung), relative Phase −π/3 beim Winkel π/6; ebenfalls kein Lepton-Sektor-Bezug.

## „N̂ reell“
Viele Treffer (Seed_Liste S11, H173, H245, H257, H272, H378, H413, H414, H466, H499 u. a.). Kurzbefund:
- Seed_Liste S11: „N̂ reell aus den Brannen-Wurzeln gebaut“ (H173; legt mit S3 den Zweig π/6 − φ fest, H245); H413: zwei Rollen, Zweig (⇔ σ_Re = σ_Im) und reelle Form (⇔ CP-Bedingung G = 1, wirkt auf θ₁₃, θ₂₃, δ_CP); H414: keine antilineare Symmetrie des Bestands gibt G = ±1; H416: keine Dämpfung wählt sie.
- H173 (`mischung_h173/Ergebnis_H173_Drehwinkel_aus_Spektrum.md`): Ein-Feld-Form, gleiche Diagonale, N = {{a, b, c}, {b, a, −b}, {c, −b, a}}.
- H245 (`z6_zweig_h245/Ergebnis_H245_Z6_Zweig.md`): „Re-Sektor: neutrale Form N̂ reell (Setzung aus H173)“.
- Keiner dieser Funde prüft, ob „N̂ reell“ eine Verschiebung der Neutrino-Seite um eine Phase auf dem umlauf-neutralen Zustand zulässt. Das ist die Rechnung K2.

## „relative Phase“ der Sektoren
Treffer: `qam_hc_flaechenquantum_2026_11_07.md`, `kern_hc_halb_h380/Erkundung_HC_Viertelphase.md`, `wiki/QAM.md`, `Vorab_H503.md`. Alle betreffen HC-/Port-Phasen, nicht Re-/Im-Sektor der Leptonen. Verwandt: H281 (`sektor_seite_h281`, Sektortausch und Seitentausch), H455 (`t_null_sektor_transport_h455`: kein Sektor-Transport legt t fest; gemeinsamer Versatz H273): Sie behandeln Abbildungen zwischen den Sektoren (J, Sektortausch), nicht eine unitäre relative Phase auf m = 0.

## „Spin 1“ zusammen mit „Generation“
Treffer: `op3_spin1_triangle_2026_11_15/README.md`, `generationszahl_h138/…Rest_als_Graviton…`, `ko_kontra_versatz_h471/…`, `op3_dixon_copies_2026_11_16`, `op3_frame_algebras_observer_2026_11_16`, Wiki-Seiten Gesamtbild, Forschungsstand, Offene-Probleme, Forschungslinie, Inhalt, Wiki-Pflege.
- Ältere OP3-Notizen: Generationen als Spin-1-Triplett (Flavor-so(3) = Spin 1 auf ℂ³), Dixon-Kopien. Das passt zur Spin-1-Darstellung von S und T (3-dimensional irreduzibel, Casimir 2) in K1, ist aber die Flavor-Darstellung, nicht die Darstellung der Kopplung selbst. Keine Aussage, die Spin ½ ⊕ 0 (C) ausschließt.

## Fehlläufe und Korrekturen
- Erster Lauf von `k734_sektor_versatz_h503.py` brach im Gitterscan von K1 (2) ab (Fehler in `best_J_res`: doppeltes `np.diag`, `LinAlgError: Incompatible dimensions`); behoben, Neulauf vollständig (`k734_err.txt` leer).
- Erste Fassung von K3 (b2) meldete nur das Leck der einzelnen Ströme; nachträglich ergänzt: Leck und Eigenwerte des Casimir-Operators Σ(σ·op(Y_e))² (Zusatz, nicht in der Vorab-Notiz). Ergebnis: Der Casimir-Operator lässt den 6-dimensionalen Spann in allen Lagen invariant und ist dort ein Vielfaches der Eins (Lage (G), ad, 3-dim-Spann der U_c: Leck 0,196/0,200).
- Wolfram: erster Lauf von Teil C hatte `c` durch eine Zuweisung im Do-Block überschrieben (Symbol `c` global belegt), das Ergebnis „Im N̂′ = 0“ war falsch; ebenso setzte `ComplexExpand[…, {b, c, chi}]` die Symbole als komplex an. Beides korrigiert (Zuweisung umbenannt, `ComplexExpand` ohne Variablenliste mit reellen Symbolen); die oben abgelegte Ausgabe ist der korrigierte Lauf. Der erste Lauf des Casimir-Blocks hatte einen fehlerhaften `Do`-Iterator (`Do::nliter`) und wurde wiederholt.
- Die TM1-Zeile in Wolfram wurde nicht vereinfacht (Form (5 − |2 + e^{iχ}|² + 4 cos χ)/9); die Gleichheit mit (8/9) sin²(χ/2) ist von Hand nachgerechnet, Python bestätigt sie numerisch (Spalte „exakt“ in k734_out.txt).
- Wolfram deckt nur K1 und K2 (Setzungsreste) ab; K3 (b1)/(b2), die Schar K4 und die numerische W-Suche wurden nur in Python gerechnet.

## Wahlen des kleinen Modells
- Neutrino-Seite: aus k525/k732 übernommen (N̂ = Nhat(π/6 − φ, +1, 2/3) in der Original-Basis; keine eigene Zirkulanten-Seite). „(iii) δ_ν = π/6“ ist daher als Spektrum-Invarianz geprüft, nicht als Zirkulanten-Kommutator der Neutrino-Seite (diesen gibt es in k525 nicht); der Kommutator wurde für den geladenen Zirkulanten C(ρ, δ) geprüft.
- „N̂ reell“ gelesen als reell-symmetrische Matrix in der Original-Basis von k525 (dieselbe wie in der D-Basis, da D reell ist). „TM1“ gelesen als (a) Betragsform (2/3, 1/6, 1/6) der ersten Spalte in der Umlauf-Eigenbasis und (b) erste Spalte fest (parallel zu (1, 0, 1)/√2, dem exakten Eigenvektor von N̂ zum Eigenwert 1 + c); beides getrennt berichtet.
- „Ein-Feld-Form“ (H173a) als zusätzliche Setzung der Neutrino-Seite mitgeprüft: gleiche Diagonale, N₀₁ = −N₁₂, reell symmetrisch.
- D_χ mit Phase auf m = 0 (a₀ = χ, a₊ = a₋ = 0); J in den ON-Koordinaten u des Dubletts; Konvention L(e₁) + i L(e₂) = A; Vorzeichen J = R(+90°) bei χ = +90°.
- (b1): Normen der Kantenbilder: HS und Operatornorm; Zweig λ′ < 0; r = |λ′|/‖P‖ (gleiche Norm aller Kanten). Algebra-Seite: Euklid-Norm der 16 Koordinaten; Lagen (N) mit σ = +1 und (G) mit σ = −1 bei δ = π/12; keine feste Umrechnung Y ↔ P im Bestand angenommen, stattdessen der Faktor ν angegeben, der nötig wäre.
- (b2): Spann der drei Felder U_c (3-dim reell) und der 6-dim Spann ((n_k, 0), (0, n_k)) wie k729; Operatoren ad, L, R mit σ.
- K4: Massenfit mit freiem (ρ, δ_e) wie k732; Abstände in σ mit denselben Fehlern wie dort; „Bestwert“ nach dem kleinsten Maximum der |σ|-Abstände.
- Wolfram-Ausgabe von Hand in `k734b_out.txt` übertragen (Evaluator liefert keine Datei).
