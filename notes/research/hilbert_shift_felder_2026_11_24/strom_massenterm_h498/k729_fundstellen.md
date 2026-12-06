# k729 Fundstellen zu H498 (Vorwissen und K4(a)), nur gelesen; Rechenteil ohne Urteil

Pfade relativ zu `notes/research/hilbert_shift_felder_2026_11_24/`, falls nicht anders angegeben.

## Ergebnis der Suche (K4(a))
Kein Fund beantwortet die Frage. Keine Notiz gibt eine Regel an, wie P in die Massenmatrix kommt. Wo es steht, ist P **additiv** (`C + P`) gesetzt, ohne Begruendung;
eine Konjugations-/Drehungsform (`e^{iX}`, `U C U^+`, isospektral) der geladenen Massenmatrix kommt in H174-H176, H207, H208, H246-H269, H272 nicht vor.
Gesucht: Stichwoerter isospektral, Konjugation, U C U, e^{iX}, "Drehung von C", additiv, "C + P", "Stoerung der zirkulanten Matrix" in `notes/research` und `wiki`
(Treffer ausserhalb des Themas: OP5-/HC-Notizen mit "additiv" in anderer Bedeutung; `notes/research/op3_inner_operator_terms_2026_11_11.md:31` nennt "isospektrale Freiheit" fuer einen anderen Operator).
Grenze: reine Stichwortsuche; eine Aussage ohne diese Woerter kann uebersehen sein.

## Fundstellen (Datei, Zeile, Kurzbefund)
- `abstand_zwei_neuntel_h495/k726_fundstellen.md:53`: P wirkt "additiv auf die Ladungs-Matrix C(rho, delta_e)" (`Cmat(q[0], q[1]) + P`, k525_modell.py:112); Z. 55-58: Kommutator-Befund H429 T2.
- `abstand_zwei_neuntel_h495/Ergebnis_H495.md:42`: "Die Stoerung P wirkt additiv auf die Matrix der geladenen Leptonen" (Beobachtung, gemeldet, nichts geaendert).
- `z2_volle_matrix_h497/Ergebnis_H497.md:40-42` (Punkt 4): "Der Bestand hat keine Regel ... P ist als Strom definiert ... wird im vollen Modell aber additiv in die Massenmatrix gesetzt" (offen benannt, Anlass von H498). `z2_volle_matrix_h497/k728_fundstellen.md`: dort ebenfalls "Zuordnung M = C + P <-> Algebra-Seite steht nirgends".
- `mischung_h174/Ergebnis_H174_Beimischung_neutrale_Form.md:12` (H174a): "Noetige Stoerung der zirkulanten Matrix" (e-mu-Element 0,0516); 99,7 % nicht zirkulant; reeller symmetrischer und imaginaerer antisymmetrischer Anteil gleich gross. Additive Lesart, keine Regel. (Passt zu K2: X hat einen grossen symmetrischen Anteil.)
- `theta12_z3_h246/Ergebnis_H246_Theta12_Z3.md:32, 39`: Stoerungen als Raum G (dim 6), "S+d" mit Klasse-0-Anteil faengt Skala und rho von C auf; Klasse-0-Stoerung (kommutiert mit T) laesst Eigenvektoren unveraendert. Additiv (C + Stoerung); keine Drehungsform.
- `bit_spiegel_h272/Ergebnis_H272_Bit_Spiegel.md:10` (A1): charakteristisches Polynom von C(rho, delta) + s P exakt gerade in s; `:49` (B2): "Exakt gilt C + P = Omega [1 + H(r, Phi)] Omega^+ " mit Kantenbetraegen r_k und Ortsphasen Omega (Diagonalmatrix). Das ist eine exakte Umschreibung der additiven Summe (Eichphasen), keine Drehung von C durch P.
- `versatz_brannen_h429/Ergebnis_H429.md:15` (T2): C(rho, delta + 2 pi/3) = D C D^-1 exakt (D = diag(1, w, w^2)), aber D P D^-1 != P (Abw. 0,0646). Konjugation tritt nur als Z3-Symmetrie von C auf, nicht als Wirkung von P.
- `mischung_spinor_h249/Ergebnis_H249_Mischung_Spinorbild.md:30`: Konjugation X -> T X T^T dreht G_anti um -120 Grad (Z3-Dublett). Konjugation wirkt dort auf die Stoerung, nicht auf C.
- `bilder_zusammen_h300/Ergebnis_H300_Bilder_Zusammen.md` (T2, T3): Massen-Operator C(1,d) = 1 + (1/sqrt2)(e^{Id} g + inv) ohne P; T3: der Umlaufstrom erzeugt die Verschiebung nicht (widerlegt).
- `woerterbuch_g2_h264/Ergebnis_H264_Woerterbuch_G2.md` Z. 6-16, `staerke_anteil_h261/Ergebnis_H261_Staerke_Anteil.md`: j_ab <-> sigma [u_a,u_b] (Lie-Homomorphismus, gesetzt); "Massen sehen den Ueberlapp, Stroeme den Anteil" (gesetzt). Kein Wort ueber die Wirkung auf C.
- `abhaengigkeiten_modellgroessen_k525/k525_modell.py:112, 139-146`: `solve_charged`: `Cmat(rho, delta) + P`; `full_model`: P = s kappa (cos a E1 + sin a E2). Die Implementierung ist additiv.

## Befund zu K4(a)
(a) Die Notizen geben als Weg nur **additiv** an (Implementierung und Beschreibung); eine Drehungsform steht nirgends. Die Frage ist im Bestand weder bejaht noch verneint. Abbruchbedingung (Fund beantwortet die Frage) nicht erfuellt.

## Laeufe, Fehllaeufe, Korrekturen (k729)
- Erstlauf scheiterte an einem Tippfehler im Formatstring (`::.6f`); korrigiert.
- Erster K4(b)-Entwurf extrahierte die komplexe 3x3-Matrix nur aus der ersten Spalte jedes 2x2-Blocks und las daraus faelschlich "ad(sigma Y_ab) proportional zu j_ab mit kantenabhaengiger Phase, Rest 0", obwohl die Projektion nicht C-linear ist (Leck, "nicht-C-linear 4,0" stand schon in der Ausgabe). Korrigiert: C-linearer und antilinearer Anteil getrennt (`split6`). Befund siehe k729_out.txt: die projizierten Operatoren sind rein antilinear (z -> c_ab j_ab conj(z)). Erstfassung verworfen.
- Der erste Entwurf des Erzeuger-Fits (komplexe 3x3-Anpassung) hat denselben Fehler geerbt; ersetzt durch reelle 6x6-Konjugation (projiziert und voll 16x16 eingeschraenkt).
- Wolfram: `E` ist geschuetzt, umbenannt in `Em`; dim G_sym in Wolfram zeigt 5 (Orthogonalize behaelt den abhaengigen Vektor), Python 4; die Normquadrat-Bruchteile stimmen auf 14 Stellen.
- Wolfram-Ausgabe von Hand nach k729b_out.txt uebertragen (Datei-Kopf).
- Messwerte: sigma fuer sin^2 th23 (0,470 +-0,017) und delta_CP (212 +26 -41 Grad) stammen aus der Tabelle in `h126/k257_test_h126.py:39` (H126), nicht aus k525; sie reproduzieren die +1,44 sigma aus H261/H263. s12 und s13 aus k525 INPUTS / k370. Ob diese Werte noch die aktuellen Fits sind, wurde nicht geprueft.
