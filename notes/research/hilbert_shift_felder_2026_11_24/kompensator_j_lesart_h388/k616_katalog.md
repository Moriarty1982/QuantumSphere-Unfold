# k616_katalog: Stellen mit "compensator" in `sources/research` (H388, Teil A)

Stand 03.12.2026, erzeugt mit Clustering der 574 Treffer (`grep -rn -i compensator sources/research`): Treffer derselben Datei mit Abstand <= 12 Zeilen bilden eine Stelle. **287 Stellen** in 30 Dateien. Davon einzeln aufgenommen (J explizit/per Verweis oder pruefbare Aussage): **82**; Sammelzeilen (reine Erwaehnungen): **205** Stellen in der Tabelle unten. Pfade relativ zu `sources/research/`. Lesarten: J_B = L8.C (antilinear, Frame-Tausch), J_L = L8^-1 R8 (Kern-Projektion, r79.1(c)), J_ch = i L_e7 (r42/r43, gefunden).

Spalte "Pruefbar": ja = Aussage, die Teil B (`k616_test_h388.py`) rechnet; Ergebnis in der letzten Spalte. Zuordnung der Stelle zur Aussage ist von Hand (Stellen mit mehreren Aussagen: siehe Gruppe).

## Einzelstellen

| Datei:Zeilen | Runde/Abschnitt (Label) | J dort | pruefbare Aussage | Ergebnis B |
|---|---|---|---|---|
| parts/v410-state-mediator-synthesis.tex:77-79 | \subsection{An orientation-complete local mediator (subsec:v410-oriented-mediator) | explizit: J_B = i x Konjugation; C_+ = (I+sx)/2 | ja: Mediator: Phasen-, J_B-, Konjugations- und Kompensator-Operationen vertraeglich mit Lesen | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:2157-2157 | \subsection*{v4.10.0-r16 status notes (subsec:v4100-r16-status) | explizit J_B (r02.3: J_B z = i zbar) (r16.2, r19) | ja: r16.2(b): sigma_y-Eigenvektoren -> Kompensator-/Partner-Port; Eigenbasen von J_B | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:2209-2209 | \subsection*{v4.10.0-r16 status notes () | explizit J_B (r02.3: J_B z = i zbar) (r16.2, r19) | ja: r16.2(b): sigma_y-Eigenvektoren -> Kompensator-/Partner-Port; Eigenbasen von J_B | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:2620-2620 | \subsection*{v4.10.0-r19 status notes (subsec:v4100-r19-status) | explizit J_B (r02.3: J_B z = i zbar) (r16.2, r19) | ja: r16.2(b): sigma_y-Eigenvektoren -> Kompensator-/Partner-Port; Eigenbasen von J_B | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:2720-2720 | \subsection*{v4.10.0-r20 results (subsec:v4100-r20-results) | explizit J_B (r02.3: J_B z = i zbar) (C_HC = 1/2(1+sx)) | ja: C5-Score = Inhalt des Kompensator-Ports; J_B fixiert Ports | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:2745-2745 | \subsection*{v4.10.0-r20 results (subsec:v4100-r20-results) | explizit J_B (r02.3: J_B z = i zbar) (C_HC = 1/2(1+sx)) | ja: C5-Score = Inhalt des Kompensator-Ports; J_B fixiert Ports | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:2842-2842 | \subsection*{v4.10.0-r21 the restatement (subsec:v4100-r21-restatement) | explizit J_B (r02.3: J_B z = i zbar) (C_HC = 1/2(1+sx)) | ja: C5-Score = Inhalt des Kompensator-Ports; J_B fixiert Ports | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:3230-3232 | \subsection*{v4.10.0-r23 results (subsec:v4100-r23-results) | explizit J_B (r02.3: J_B z = i zbar) (C_HC) | ja: r23.2: Bild unter C hat E'=B'; r24(c): C richtet Straenge aus | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:3250-3250 | \subsection*{v4.10.0-r23 results (subsec:v4100-r23-results) | explizit J_B (r02.3: J_B z = i zbar) (C_HC) | ja: r23.2: Bild unter C hat E'=B'; r24(c): C richtet Straenge aus | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:3367-3376 | \subsection*{v4.10.0-r24 results (subsec:v4100-r24-results) | explizit J_B (r02.3: J_B z = i zbar) (C_HC) | ja: r23.2: Bild unter C hat E'=B'; r24(c): C richtet Straenge aus | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:4245-4247 | \subsection*{v4.10.0-r30 results, part II: orientation of th (subsec:v4100-r30-results-op3) | explizit J_B (r02.3: J_B z = i zbar) (r30: J_B = R o T) | ja (nicht rechenbar) | nicht anwendbar |
| parts/v4100-post-release-layers.tex:9391-9403 | \subsection*{v4.10.0-r69 convention (subsec:v4100-r69-convention) | explizit J_B (r02.3: J_B z = i zbar) (C_HC = 1/2(1+sx)) | ja: r70.1/70.2: Kompensator = Messung entlang b_C; Port-Gewichte; Bild von C = R | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:9465-9474 | \section*{v4.10.0-r70 Source-Only: Port Weights against Ampl (subsec:v4100-r69-ledger-guard) | explizit J_B (r02.3: J_B z = i zbar) | ja: r70 | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:9492-9502 | \subsection*{v4.10.0-r70 the state sphere of the doublet (subsec:v4100-r70-sphere) | explizit J_B (r02.3: J_B z = i zbar) (C_HC = 1/2(1+sx)) | ja: r70.1/70.2: Kompensator = Messung entlang b_C; Port-Gewichte; Bild von C = R | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:9518-9542 | \subsection*{v4.10.0-r70 the compensator on the sphere (subsec:v4100-r70-sphere) | explizit J_B (r02.3: J_B z = i zbar) | ja: r70 | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:9576-9577 | \subsection*{v4.10.0-r70 weights against amplitudes (subsec:v4100-r70-weights) | explizit J_B (r02.3: J_B z = i zbar) (C_HC = 1/2(1+sx)) | ja: r70.1/70.2: Kompensator = Messung entlang b_C; Port-Gewichte; Bild von C = R | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:9607-9607 | \subsection*{v4.10.0-r70 recalculation (subsec:v4100-r70-recalculation) | explizit J_B (r02.3: J_B z = i zbar) | ja: r70 | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:11599-11599 | \subsection*{v4.10.0-r79 results (subsec:v4100-r79-results) | explizit: J = L8^-1 R8 (+1 auf Kern, -1 auf 14 Richtungen) | ja: r79.1(b),(c): J diagonal, [J,G]=0, Rang C=2, A=14; C = Projektion auf Kern | nur J_L (J_B Rest 5,7-15) |
| parts/v4100-post-release-layers.tex:11641-11641 | \subsection*{v4.10.0-r79 results (subsec:v4100-r79-results) | Verweis auf r79 | ja: Kern traegt nur e8-Teil (nachtraeglich) | nur J_L (J_B Rest 5,7-15) |
| parts/v4100-post-release-layers.tex:12412-12412 | \subsection*{v4.10.0-r82 four reasons sought for \texorpdfst (subsec:v4100-r82-null-wall) | Verweis auf r79 (C = Kern-Kompensator) | ja: -G^2 = 2C + 1/4 (nachtraeglich) | nur J_L (J_B Rest 5,7-15) |
| parts/v4100-post-release-layers.tex:12682-12688 | \section*{v4.10.0-r83 Source-Only: The Frames as Electricall (subsec:v4100-r82-ledger-guard) | explizit J_B (r02.3: J_B z = i zbar) | ja: r83 | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:12709-12709 | \subsection*{v4.10.0-r83 setting (subsec:v4100-r83-setting) | explizit J_B (r02.3: J_B z = i zbar) = sigma_x (r83.setting) | ja: r83: C_HC=1/2(1+J_B); J_B = sx, T = sz; r83.5(c) Messgeraet; V1/V2 | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:12769-12769 | \subsection*{v4.10.0-r83 the convention (subsec:v4100-r83-convention) | explizit J_B (r02.3: J_B z = i zbar) = sigma_x (r83.setting) | ja: r83: C_HC=1/2(1+J_B); J_B = sx, T = sz; r83.5(c) Messgeraet; V1/V2 | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:12794-12794 | \subsection*{v4.10.0-r83 what the convention forces (H297) (subsec:v4100-r83-forced) | explizit J_B (r02.3: J_B z = i zbar) = sigma_x (r83.setting) | ja: r83: C_HC=1/2(1+J_B); J_B = sx, T = sz; r83.5(c) Messgeraet; V1/V2 | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:12813-12825 | \subsection*{v4.10.0-r83 what the convention forces (H297) (subsec:v4100-r83-forced) | explizit J_B (r02.3: J_B z = i zbar) = sigma_x (r83.setting) | ja: r83: C_HC=1/2(1+J_B); J_B = sx, T = sz; r83.5(c) Messgeraet; V1/V2 | nur J_B (J_L: Rest 1..38) |
| parts/v4100-post-release-layers.tex:12842-12862 | \subsection*{v4.10.0-r83 re-readings under V1 (subsec:v4100-r83-rereadings) | explizit J_B (r02.3: J_B z = i zbar) = sigma_x (r83.setting) | ja: r83: C_HC=1/2(1+J_B); J_B = sx, T = sz; r83.5(c) Messgeraet; V1/V2 | nur J_B (J_L: Rest 1..38) |
| parts/v470/08_nomenclature.tex:17-17 | \section*{Nomenclature () | keins (Nomenklatur C(f) = 1/2(f+Jf)) | nein | keine pruefbare Aussage |
| parts/v470/10_sphaera_and_physics.tex:240-270 | \begin{theorem}[Stratified Lorentz invariance] (thm:lorentz) | explizit: J: z^- -> -z^- (linear); C = 1/2(id+J) | ja: tau_n invariant unter J; C unveraendert unter J-erhaltenden Relabelings | nur J_L (Annahme z^-~span(e1,e9)) |
| parts/v470/10_sphaera_and_physics.tex:386-386 | \begin{theorem}[Unitary equivalence via Stone--von Neumann] (thm:unitary-equiv) | keins (J = Boost) | ja (nicht rechenbar) | nicht anwendbar |
| parts/v470/10_sphaera_and_physics.tex:413-414 | \begin{proposition}[Compensator as near-collision in $K_3$] (prop:compensator) | explizit J_B im Satz (z x J_B z); C = 1/2(f+Jf) | ja: Projektion auf K3; Produkt z x J_B z = 2ExB orthogonal | nur J_B (J_L: Rest 1..38) |
| parts/v470/10_sphaera_and_physics.tex:1348-1362 | \begin{remark}[Light as the Heisenberg compensator of the un (thm:light-equil) | implizit: C(b_sym) = 1/2(b-b) = 0 | ja: Licht als Kompensator: Jb = -b (angenommen) | nur J_L (Annahme z^-~span(e1,e9)) |
| parts/v470/12_structural_core.tex:116-116 | \begin{definition}[Semantic structural kernel] (def:semantic-structural-kernel) | keins ausser J^2 = id, C = 1/2(x+Jx) (abstrakt) | ja: Idempotenz, C eindeutige J-symmetrische Projektion, Intertwining MJ=JM, spektraler Projektor; 722: Bild = Singlett C in O | beide (nur J^2=1 noetig); 722: nur J_L |
| parts/v470/12_structural_core.tex:150-155 | \begin{definition}[Tensor realization of the structural kern (def:tensor-structural-kernel) | keins ausser J^2 = id, C = 1/2(x+Jx) (abstrakt) | ja: Idempotenz, C eindeutige J-symmetrische Projektion, Intertwining MJ=JM, spektraler Projektor; 722: Bild = Singlett C in O | beide (nur J^2=1 noetig); 722: nur J_L |
| parts/v470/12_structural_core.tex:173-175 | \begin{definition}[Tensor realization of the structural kern (def:tensor-structural-kernel) | keins ausser J^2 = id, C = 1/2(x+Jx) (abstrakt) | ja: Idempotenz, C eindeutige J-symmetrische Projektion, Intertwining MJ=JM, spektraler Projektor; 722: Bild = Singlett C in O | beide (nur J^2=1 noetig); 722: nur J_L |
| parts/v470/12_structural_core.tex:213-215 | \begin{proposition}[Semantic forcing chain] (prop:semantic-forcing-chain) | keins ausser J^2 = id, C = 1/2(x+Jx) (abstrakt) | ja: Idempotenz, C eindeutige J-symmetrische Projektion, Intertwining MJ=JM, spektraler Projektor; 722: Bild = Singlett C in O | beide (nur J^2=1 noetig); 722: nur J_L |
| parts/v470/12_structural_core.tex:240-250 | \begin{proposition}[Semantic forcing chain] (prop:semantic-forcing-chain) | keins ausser J^2 = id, C = 1/2(x+Jx) (abstrakt) | ja: Idempotenz, C eindeutige J-symmetrische Projektion, Intertwining MJ=JM, spektraler Projektor; 722: Bild = Singlett C in O | beide (nur J^2=1 noetig); 722: nur J_L |
| parts/v470/12_structural_core.tex:278-278 | \begin{proposition}[Tensorial intertwining conditions for th (prop:tensorial-intertwining-m) | keins ausser J^2 = id, C = 1/2(x+Jx) (abstrakt) | ja: Idempotenz, C eindeutige J-symmetrische Projektion, Intertwining MJ=JM, spektraler Projektor; 722: Bild = Singlett C in O | beide (nur J^2=1 noetig); 722: nur J_L |
| parts/v470/12_structural_core.tex:506-548 | \begin{lemma}[HC idempotence lemma] (lem:hc-idempotence-lemma) | keins ausser J^2 = id, C = 1/2(x+Jx) (abstrakt) | ja: Idempotenz, C eindeutige J-symmetrische Projektion, Intertwining MJ=JM, spektraler Projektor; 722: Bild = Singlett C in O | beide (nur J^2=1 noetig); 722: nur J_L |
| parts/v470/12_structural_core.tex:614-622 | \begin{theorem}[HC as spectral projector of the compensator  (lem:diagonal-traversal-scalar-action) | keins ausser J^2 = id, C = 1/2(x+Jx) (abstrakt) | ja: Idempotenz, C eindeutige J-symmetrische Projektion, Intertwining MJ=JM, spektraler Projektor; 722: Bild = Singlett C in O | beide (nur J^2=1 noetig); 722: nur J_L |
| parts/v470/12_structural_core.tex:722-722 | \begin{corollary}[Standard Model realization of the spectral (cor:SM-spectral-realization) | keins ausser J^2 = id, C = 1/2(x+Jx) (abstrakt) | ja: Idempotenz, C eindeutige J-symmetrische Projektion, Intertwining MJ=JM, spektraler Projektor; 722: Bild = Singlett C in O | beide (nur J^2=1 noetig); 722: nur J_L |
| parts/v470/15_hc_repair_and_transport.tex:3462-3493 | \begin{proposition}[Functional annihilation of deficiency el (prop:functional-hc-annihilation) | keins ausser Jf = -f => Cf = 0 | ja: Funktionale Annihilation (prop:functional-hc-annihilation) | beide (nur J^2=1 noetig); 722: nur J_L |
| parts/v470/16_master_model.tex:323-339 | \begin{definition}[Global Heisenberg-compensator reading] (sec:millennium-hc) | keins (C = 1/2(id+J), M16 erweitert C) | nein | keine pruefbare Aussage |
| parts/v470/16_master_model.tex:555-555 | \begin{definition}[Photon branch] (subsec:mtp-readout) | keins (C = 1/2(id+J), M16 erweitert C) | nein | keine pruefbare Aussage |
| parts/v470/20_frame_and_teichmueller.tex:65-65 | \begin{theorem}[HC-projection is quasiconformal with dilatat (thm:hc-quasiconformal) | keins (C = 1/2(f+Jf)) | ja: C quasikonform mit mu = b_sym^2, K = gamma_L | keins (mu=1 bzw. 0, Soll 0,302) |
| parts/v470/26_inherited_technical_appendices.tex:82-99 | \begin{definition}[Frame-balancing tool] (app:hc-tools) | keins (abstrakte Involution) | ja: Frame-Balancing: C X = X^+ | beide (nur J^2=1 noetig); 722: nur J_L |
| parts/v480-post-release-layers.tex:425-430 | \subsection*{v4.8.0-r04 standalone Heisenberg compensator (subsec:v480-r04-source-audit) | explizit abstrakt: J linear unitaere Involution, J^2=1, J*=J (Hilbertraum) | ja: Def. v4.8.0-r04.1; C, A Projektoren; kein RH noetig | nur J_L (J_B antilinear, Rest 8) |
| parts/v480-post-release-layers.tex:1643-1653 | \subsection*{v4.8.0-r12 pre-registered tests (subsec:v480-r12-tests) | J als Vorzeichen-Automorphismus (H7) | nein | keine pruefbare Aussage |
| parts/v490-post-release-layers.tex:292-292 | \subsection*{v4.9.0-r02 the involutive Umkehrwalze must cont (subsec:v490-r02-antilinear) | explizit J_B (r02.3: J_B z = i zbar) | ja: Re s des Kompensator-Bildes = 0 (r02.4) | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:416-442 | \section*{v4.9.0-r03 Source-Only: The Compensator as a Two-A (subsec:v490-r02-ledger-guard) | explizit J_B (r02.3: J_B z = i zbar) | ja: z x J_B z = 2 ExB; z.J_B z = 2iu; Dyon; Ports C,A; A=-iC(if) | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:519-519 | \subsection*{v4.9.0-r03 sum and product (subsec:v490-r03-product) | explizit J_B (r02.3: J_B z = i zbar) | ja: z x J_B z = 2 ExB; z.J_B z = 2iu; Dyon; Ports C,A; A=-iC(if) | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:534-563 | \subsection*{v4.9.0-r03 sum and product (subsec:v490-r03-product) | explizit J_B (r02.3: J_B z = i zbar) | ja: z x J_B z = 2 ExB; z.J_B z = 2iu; Dyon; Ports C,A; A=-iC(if) | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:579-598 | \section*{v4.9.0-r04 Source-Only: The Compensator as a Matri (subsec:v490-r03-ledger-guard) | explizit J_B (r02.3: J_B z = i zbar) | ja: C_HC = 1/2(1+sx); tr(GC)=u+E.B; J_B R_a = R_-a J_B | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:620-634 | \subsection*{v4.9.0-r04 the doublet and its matrices (subsec:v490-r04-doublet) | explizit J_B (r02.3: J_B z = i zbar) | ja: C_HC = 1/2(1+sx); tr(GC)=u+E.B; J_B R_a = R_-a J_B | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:676-681 | \subsection*{v4.9.0-r04 the interferometer as a measurement (subsec:v490-r04-measurement) | explizit J_B (r02.3: J_B z = i zbar) | ja: C_HC = 1/2(1+sx); tr(GC)=u+E.B; J_B R_a = R_-a J_B | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:695-698 | \subsection*{v4.9.0-r04 relation to the compensator matrix o (subsec:v490-r04-measurement) | explizit J_B (r02.3: J_B z = i zbar) | ja: C_HC = 1/2(1+sx); tr(GC)=u+E.B; J_B R_a = R_-a J_B | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:1630-1630 | \subsection*{v4.9.0-r10 rotate, then compensate (subsec:v490-r10-rotate-compensate) | explizit J_B (r02.3: J_B z = i zbar); C_HC = 1/2(1+sx) | ja: C R_{pi/2} u = 0; Port-Dynamik (r10, r27) | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:1656-1656 | \subsection*{v4.9.0-r10 rotate, then compensate (subsec:v490-r10-rotate-compensate) | explizit J_B (r02.3: J_B z = i zbar); C_HC = 1/2(1+sx) | ja: C R_{pi/2} u = 0; Port-Dynamik (r10, r27) | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:1678-1684 | \subsection*{v4.9.0-r10 a class of shape-(iii) witnesses (subsec:v490-r10-shape-three) | explizit J_B (r02.3: J_B z = i zbar); C_HC = 1/2(1+sx) | ja: C R_{pi/2} u = 0; Port-Dynamik (r10, r27) | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:1766-1766 | \subsection*{v4.9.0-r11 the proposal (subsec:v490-r11-proposal) | explizit J_B (r02.3: J_B z = i zbar) | ja: r11 | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:2124-2124 | \section*{v4.9.0-r14 Source-Only: Why Six Kicks per Beat --- (sec:v490-r14-readout-directions) | explizit J_B (r02.3: J_B z = i zbar) | nein | keine pruefbare Aussage |
| parts/v490-post-release-layers.tex:2138-2138 | \subsection*{v4.9.0-r14 kicks as passages of readout directi (subsec:v490-r14-passages) | explizit J_B (r02.3: J_B z = i zbar) | nein | keine pruefbare Aussage |
| parts/v490-post-release-layers.tex:3002-3002 | \subsection*{v4.9.0-r21 premises (subsec:v490-r21-premises) | explizit J_B (r02.3: J_B z = i zbar) (r28: J_B fixiert Ports, z->iz tauscht) | ja: Ports/Frames; J_B fixiert, i tauscht; Messgeraet (r28.1) | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:3162-3162 | \subsection*{v4.9.0-r22 the rule (subsec:v490-r22-rule) | explizit J_B (r02.3: J_B z = i zbar) (r28: J_B fixiert Ports, z->iz tauscht) | ja: Ports/Frames; J_B fixiert, i tauscht; Messgeraet (r28.1) | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:3205-3205 | \subsection*{v4.9.0-r22 the main statements frame by frame (subsec:v490-r22-statements) | explizit J_B (r02.3: J_B z = i zbar) (r28: J_B fixiert Ports, z->iz tauscht) | ja: Ports/Frames; J_B fixiert, i tauscht; Messgeraet (r28.1) | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:3844-3870 | \subsection*{v4.9.0-r27 the model (subsec:v490-r27-model) | explizit J_B (r02.3: J_B z = i zbar) | ja: r27-Modell | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:3887-3896 | \subsection*{v4.9.0-r27 what the dynamics does not give (subsec:v490-r27-limits) | explizit J_B (r02.3: J_B z = i zbar) | ja: r27-Modell | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:3912-3912 | \subsection*{v4.9.0-r27 status in the three frames (subsec:v490-r27-frames) | explizit J_B (r02.3: J_B z = i zbar) (r28: J_B fixiert Ports, z->iz tauscht) | ja: Ports/Frames; J_B fixiert, i tauscht; Messgeraet (r28.1) | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:3982-3982 | \subsection*{v4.9.0-r28 correction: the tachyon map is the d (subsec:v490-r28-correction) | explizit J_B (r02.3: J_B z = i zbar) (r28: J_B fixiert Ports, z->iz tauscht) | ja: Ports/Frames; J_B fixiert, i tauscht; Messgeraet (r28.1) | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:3998-4003 | \subsection*{v4.9.0-r28 the tachyon as measuring device (subsec:v490-r28-tachyon-meter) | explizit J_B (r02.3: J_B z = i zbar) (r28: J_B fixiert Ports, z->iz tauscht) | ja: Ports/Frames; J_B fixiert, i tauscht; Messgeraet (r28.1) | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:4069-4069 | \subsection*{v4.9.0-r28 status in the three frames (subsec:v490-r28-frames) | explizit J_B (r02.3: J_B z = i zbar) (r28: J_B fixiert Ports, z->iz tauscht) | ja: Ports/Frames; J_B fixiert, i tauscht; Messgeraet (r28.1) | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:4146-4146 | \subsection*{v4.9.0-r29 results (subsec:v490-r29-results) | explizit J_B (r02.3: J_B z = i zbar) (r28: J_B fixiert Ports, z->iz tauscht) | ja: Ports/Frames; J_B fixiert, i tauscht; Messgeraet (r28.1) | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:4235-4312 | \section*{v4.9.0-r30 Source-Only: The Compensator Avoids the (subsec:v490-r29-ledger-guard) | explizit J_B (r02.3: J_B z = i zbar) (r30.2: J_B = R_{pi/2} o T) | ja: Kompensator rechnet nur mit Amplituden: C(b)=1/2(b-b)=0 (r30.1); Ports, Kohaerenz | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:4341-4343 | \subsection*{v4.9.0-r30 register entries (subsec:v490-r30-register) | explizit J_B (r02.3: J_B z = i zbar) (r30.2) | ja: Register r30: J_B = R o T | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:5739-5739 | \subsection*{v4.9.0-r42 construction (subsec:v490-r42-construction) | explizit: J = i L_e7 (aeussere mal innere Einheit), J^2=1 | ja: C_ch = 1/2(1+J) Rang 16 von 32 (H27); Chiralitaetsprojektor | dritte Lesart J_ch=iL_e7 (weder J_B noch J_L) |
| parts/v490-post-release-layers.tex:5781-5789 | \subsection*{v4.9.0-r42 results (subsec:v490-r42-results) | explizit: J = i L_e7 (aeussere mal innere Einheit), J^2=1 | ja: C_ch = 1/2(1+J) Rang 16 von 32 (H27); Chiralitaetsprojektor | dritte Lesart J_ch=iL_e7 (weder J_B noch J_L) |
| parts/v490-post-release-layers.tex:5851-5851 | \section*{v4.9.0-r43 Source-Only: The Choice of the Chiralit (sec:v490-r43-choice-anomalies) | explizit: J = i L_e7 (r42) | ja: Wahl H28 / U(1)_J anomaliefrei | dritte Lesart J_ch=iL_e7 (weder J_B noch J_L) |
| parts/v490-post-release-layers.tex:6777-6777 | \subsection*{v4.9.0-r51 setting (subsec:v490-r51-setting) | explizit: J_B = R o T auf C(x)O (r51); innere Einheit L_e7 | ja: J_B antilinear, T/J_B bilden P_(l,r) auf P_(-l,-r) ab; Bild von C = span(1,e7) | nur J_B (r16.1 Eigenstrahlen: J_L Rest 1,0) |
| parts/v490-post-release-layers.tex:6808-6814 | \subsection*{v4.9.0-r51 results (subsec:v490-r51-results) | explizit: J_B = R o T auf C(x)O (r51); innere Einheit L_e7 | ja: J_B antilinear, T/J_B bilden P_(l,r) auf P_(-l,-r) ab; Bild von C = span(1,e7) | nur J_B (r16.1 Eigenstrahlen: J_L Rest 1,0) |
| parts/v490-post-release-layers.tex:8777-8784 | \subsection*{v4.9.0-r70 results (subsec:v490-r70-results) | explizit J_B (r02.3: J_B z = i zbar) (Port-Dynamik) | ja: r70-Kosmologie: Kompensatormessung (widerlegt) | nur J_B (J_L: Rest 1..38) |
| parts/v490-post-release-layers.tex:10166-10166 | \subsection*{v4.9.0-r81 decisions and the action W1 (subsec:v490-r81-action) | explizit: J = i L_e7 (r42) | ja: Wahl H28 / U(1)_J anomaliefrei | dritte Lesart J_ch=iL_e7 (weder J_B noch J_L) |
| parts/v490-post-release-layers.tex:10208-10208 | \subsection*{v4.9.0-r81 the complex reading and the matter-- (subsec:v490-r81-pairing) | explizit J_B (r02.3: J_B z = i zbar) (T = sz, R = sy) | ja: r81(b): R und T geben dasselbe Bild auf der Kompensator-Achse | nur J_B (J_L: Rest 1..38) |
| parts/v5-research-layers.tex:994-1002 | \subsection*{v5-r04 the two of \(K=2\) from the HC (H311) (subsec:v5-r04-hc-two-halves) | Verweis auf H270 (Kern-Kompensator C = 1/2(1+J), 2:14) | ja: H311(c),(f): keine rein durch den Projektor laufende Einheit beim Kern-Kompensator | nur J_L (J_B Rest 5,7-15) |

## Sammelzeilen: reine Erwaehnungen (J nicht definiert, keine pruefbare Aussage)

| Datei | Stellen | Zeilenbereiche |
|---|---|---|
| README.md | 1 | 64-76 |
| parts/coupling-scale-candidate.tex | 1 | 130 |
| parts/hc-mass-identification.tex | 1 | 122 |
| parts/native-operator-link.tex | 1 | 23 |
| parts/support-route.tex | 1 | 103-108 |
| parts/v4100-post-release-layers.tex | 21 | 1400, 1422, 1461, 2875, 2946, 2991-2994, 3109, 3270, 3288, 3305, 3871, 4305, 4373, 7590, 8568-8569, 9365, 9654, 9804, 12131, 12227, 12924 |
| parts/v470/00_preamble.tex | 1 | 46 |
| parts/v470/02_release_frontmatter.tex | 1 | 130 |
| parts/v470/07_qam_infrastructure.tex | 2 | 1015, 1068-1078 |
| parts/v470/08_nomenclature.tex | 3 | 62, 79, 97-98 |
| parts/v470/09_preclosure_memory.tex | 1 | 18 |
| parts/v470/10_sphaera_and_physics.tex | 27 | 20, 35, 331, 591-598, 616, 632, 794, 961, 1404, 1569, 1621, 1946, 1967, 2034, 2048, 2070, 2103-2104, 2117, 2135, 2235-2236, 2261-2270, 2289-2301, 2339-2355, 2380-2392, 2434, 2592, 2609 |
| parts/v470/12_structural_core.tex | 20 | 22, 35-66, 337-344, 366-375, 439, 578-579, 745, 785, 818, 886, 902, 921-938, 1002-1007, 1134, 1575, 1593, 1637, 1745, 1812-1847, 1879 |
| parts/v470/13_hc_hypotheses.tex | 10 | 1-41, 58-61, 85-102, 132-141, 159-163, 180-194, 211-222, 235-247, 266, 281-298 |
| parts/v470/15_hc_repair_and_transport.tex | 37 | 1163-1210, 1241-1310, 1330, 1346, 1365-1370, 1400, 1436-1442, 1463-1473, 1689, 1710, 1739, 1753, 1769, 1782-1791, 1808-1820, 1864, 1911-1921, 1967, 2025-2032, 3526-3541, 3560, 3583, 3598, 3620-3639, 3653-3655, 5290-5296, 5562, 5580, 5600, 6058-6073, 6091, 6104-6110, 6216, 6241-6256, 6283-6295, 6333, 6403-6426 |
| parts/v470/16_master_model.tex | 19 | 8, 22, 42, 59, 82, 102-112, 125, 138, 157-161, 176-201, 214-219, 234-247, 266-280, 294-298, 356-368, 434-436, 571, 658, 683 |
| parts/v470/17_open_question_genealogy.tex | 4 | 82-83, 120-121, 217, 569 |
| parts/v470/26_inherited_technical_appendices.tex | 3 | 7, 56-67, 127 |
| parts/v470/29_shifted_qam.tex | 2 | 31, 570 |
| parts/v470/30_reader_hygiene_history.tex | 2 | 1171, 1195 |
| parts/v470/31_op_selector_and_routes.tex | 2 | 2270, 3731 |
| parts/v470/33_bounded_readout_scope.tex | 1 | 65-67 |
| parts/v480-integration.tex | 1 | 71 |
| parts/v480-post-release-layers.tex | 7 | 353, 456, 550, 566, 1305, 1321, 1760 |
| parts/v480-release-layers.tex | 2 | 76, 1118 |
| parts/v490-post-release-layers.tex | 32 | 368, 734, 748-749, 791-792, 814-816, 1055-1056, 1098, 1822-1834, 1932, 2025, 2275-2277, 2616, 2658, 3187, 3365, 3667, 3822-3831, 3930, 3968, 4376, 4419, 5711-5718, 5818-5819, 6553, 9412-9422, 9435-9439, 9472, 9506-9507, 9523-9534, 9554, 10264, 10286 |
| parts/v5-research-layers.tex | 1 | 979 |
| parts/working-orientation.tex | 1 | 13-18 |

Hinweis: In den Sammelzeilen stehen auch Stellen, die den Kompensator inhaltlich nutzen, ohne J zu nennen (v470/15 lokaler HC/Bombe-Menue, v470/13 Meta-Feld-Hypothese, v470/10:2038-2400 Feldwirkung mit H_C, v470/16 M16). Sie verweisen nur auf C = 1/2(id+J) oder M16; die Kette dazu steht in Teil C des Berichts. Pruefbare Aussagen: keine.

## Ergebnis-Notizen unter notes/research mit "Kompensator" (17, nur Ergebnis*.md)

| Notiz | J-Lesart | Rechnung |
|---|---|---|
| v4_8_0_r03_r12/llm/Ergebnis_H7_Heisenberg_Kompensator.md | abstrakt (Vorzeichen-Automorphismus J), kein J_B | Test, negativ (keine Auswahl fuer irgendein J) |
| v4_8_0_r03_r12/llm/Ergebnis_H10_Assoziator.md | nur Erwaehnung | Assoziator |
| v4_10_0_r34_r47/llm/Ergebnis_H27_MM_Kompensator_Chiralitaet.md | J = i L_e7 (J_ch) | Rang 16 von 32, idempotent, J^2=1 |
| v4_10_0_r48_r55/llm/Ergebnis_H33_Photon_Achse_e7.md | span(1,e7) = Bild des Kompensators (Kern-Lesart-artig) | Doppelbelegung der Ebene |
| v4_10_0_r48_r55/llm/Ergebnis_H35_e7_als_Frame_Achse.md | 1/2(1+iL_e7), T tauscht Ports (J_ch) | Matrizen |
| v4_10_0_h48/Ergebnis_H48_Einfrieren_beta.md | Erwaehnung | - |
| .../k_gleich_2_h284, eingabe_halb_h288, rand_der_stabilitaet_h285 | Erwaehnung/Kern-Kompensator | Zaehlung |
| .../frames_e_b_h296, achse_konvention_h297 | J_B = sigma_x, C_HC = 1/2(1+sx); H297: Port der Frames = 1/2(1+T) | Python+Wolfram (k513/k514) |
| .../hc_zwei_haelften_h311 | Kern-Kompensator C = 1/2(1+J) aus H270 (2:6, 2:14) = J_L | 42 Faelle |
| .../op2_dirac_nativ_h270 | J = L8^-1 R8, Rang C=2, A=14 (J_L) | Python+Wolfram |
| .../null_fluss_h276 | Kompensator-Einheit sigma_x = Spiegeleinheit j (J_B-artig, "gesetzt") | Flussrechnung |
| .../postulat_tausch_h322, stoss_entscheidung_h324 | "Frame-Tausch J, Kompensator 1/2(1+J)" (J_B, H385/H386-Sprache) | Rechnung |
| .../z2_vorzeichen_kondensation_h387 | beide Lesarten gegenuebergestellt | k615 |
