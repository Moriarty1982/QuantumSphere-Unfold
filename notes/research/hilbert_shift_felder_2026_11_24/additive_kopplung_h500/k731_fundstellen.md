# k731 (H500): Fundstellen zur Herleitung der additiven Kopplung (K4, nur gelesen), Fehlläufe

Pfade relativ zu `notes/research/hilbert_shift_felder_2026_11_24/`. Suche: grep in `notes/research` und `wiki` nach „aus der Feldgleichung“, „Herleitung fehlt“, „Feldregel“, „Herleitung“, „linear“,
„Ansatz“, „Kantenstr“, „nur die Ströme“, „nur der Versatz“, „additiv“, „Kopplung“, „Störung“ in den Ergebnis-Notizen zu H205–H207, H246–H272, H293–H300, H421–H454 und H495–H499;
Einzelstellen gelesen (H253, H254, H258, H260, H261, H264, H300, H451, H454, H497, H498, H499, Seed_Liste, Bilanz_Setzungen). Grenze: Stichwortsuche; Aussagen ohne diese Wörter können übersehen sein; Zeilenangaben nur, wo grep sie lieferte.
**Ergebnis: Kein Fund beantwortet die Frage (hergeleitete Linearität, Beschränkung auf Ströme oder Bahn von C₀ aus Feldgleichung oder Massen-Operator). Abbruchbedingung nicht erfüllt, Rechnung durchgeführt.**

## (a) Linearität (erste Ordnung in der Kopien-Amplitude)
| Datei:Zeile | Kurzbefund | Status |
|---|---|---|
| `kopien_freiheitsgrad_h258/Ergebnis_H258_Kopien_Freiheitsgrad.md:11, 18, 30` | „Jede S₃-äquivariante Kopplung P = λ·L(o − o_Baum) ist in beiden G_anti-Richtungen linear in x“; „Kopplung linear und rein symmetrisch“ als Voraussetzung; „nur der Versatz koppelt“ bleibt eigene Setzung | linear **gesetzt** (Ansatz „lineare äquivariante Kopplung“); Folge (Form bis auf Zuordnung und Konstante) hergeleitet |
| `kopien_freiheitsgrad_h258/…:33-37` (Prinzip 1–3) | Kopplung an einen Noether-Strom des Kopienkreises „wäre“ eine Lesart; Stärke 2/3 „Normierung von L, ohne Wirkung gesetzt“ | offen, für Fable festgehalten |
| `staerke_anteil_h261/Ergebnis_H261_Staerke_Anteil.md:28` | „Massen sehen den Überlapp o_k, Ströme den Anteil c_k = (2/3) o_k“; Anteils-Lesart linear in o; „Diese Asymmetrie ist nicht hergeleitet“ | **gesetzt** (= Seed-Liste Z4) |
| `versatz_kraft_h451/Ergebnis_H451.md:4, 32` | Versatz-Lesart folgt aus Z4 (linear in o) und S3 (Baum ungestört); Kraft und Knotenkopie weichen erst in dritter Ordnung ab | umgeschrieben/hergeleitet **aus der Setzung** Z4; kein Grund für Linearität selbst |
| `kraftkopplung_h260/Ergebnis_H260_Kraftkopplung.md:15, 25` | Kraft F = −V′ ∂o/∂δ, lineare Antwort Verschiebung = Kraft/Steifigkeit; „Setzung mit klarer Lesart, keine Herleitung aus einer Wirkung“ | gesetzt |
| `erzeuger_x_h499/Ergebnis_H499.md` (Was das heißt 1, 4) | X = ad(C₀)⁻¹P ist die Störungsrechnung erster Ordnung der additiven Form; „Frage, warum P additiv in die Massenmatrix kommt, bleibt offen“ | Befund, kein Grund |
| `strom_massenterm_h498/k729_fundstellen.md` | Im Bestand nur „additiv“ (Implementierung `Cmat + P`, k525_modell.py:112) und keine Begründung; Drehungsform steht nirgends | Befund |

## (b) Nur Ströme (G_anti), nicht G_sym
| Datei:Zeile | Kurzbefund | Status |
|---|---|---|
| `theta12_z3_h246/Ergebnis_H246_Theta12_Z3.md:32, 39`; `bilanz_setzungen_2026_11_29/Bilanz_Setzungen_Lepton_Mischung_Feld.md` (Abschnitt 5, Nr. 1) | `z3-charged-perturbation`: „θ₁₂-Korrektur nur aus G_anti (H246)“; G_anti von K₂ und e₂ aufgespannt; Klasse-0-Störungen ändern Eigenvektoren nicht | **gesetzt** (Setzung in der Bilanz geführt); G (dim 6) und G_anti (dim 2) hergeleitet |
| `wirkung_kopplung_h253/Ergebnis_H253_Wirkung_Kopplung.md:37` | G = Tangentialraum der unitären Bahn von C (in erster Ordnung massenerhaltend); Kommutator-Kopplung V = ‖[M_e,M_ν]‖² legt G_anti nicht fest (f_anti 0,81), „widerlegt“; Eichkopplung scheidet aus; G_anti = „geladen und T-ungerade“ | G hergeleitet; „nur G_anti“ **nicht** hergeleitet (Kandidat widerlegt) |
| `winkel_in_ebene_h206/Ergebnis_H206…md` (Teil A) | Massenerhaltung erster Ordnung erzwingt K₂ (diag K₂ = 0 in der zirkulanten Eigenbasis), aber nur innerhalb der Ebene ⊥ v₀ (H205); G_sym nicht behandelt | hergeleitet für die Richtung innerhalb G_anti; Beschränkung auf die Ebene Setzung |
| `k2_spinorfeld_h254/Ergebnis_H254_K2_Spinorfeld.md` (A, 56) | „Jede Kopien-Amplitude der Form cos/sin(δ + 2πk/3) ist auf den Kanten umlauffrei, liegt also in G_anti“ (Kantenströme), Kopplung an die Kanten | hergeleitet **für den Strom-Ansatz** (Ziel = Kantenströme gesetzt) |
| `woerterbuch_g2_h264/Ergebnis_H264_Woerterbuch_G2.md:27, 33` | Kantenstrom j_ab ↔ Kommutator [u_a,u_b] „Lesart; ihre Herleitung aus der Feldgleichung fehlt“; „Kopie k = Generation k“ gesetzt | **gesetzt**; Herleitung fehlt (wörtlich) |
| `ebene_b1_h450/Ergebnis_H450.md` (Z. 21, 69-72), `z5_zuordnung_h454/Ergebnis_H454.md:22` | Dublett in G_anti einmal, für alle 12 Zuordnungen dim 1; betrachtet wurde nur der Zielraum der Ströme, nicht ganz Herm(3) (Vorab H500) | hergeleitet für Ziel = Ströme |
| `bilder_zusammen_h300/Ergebnis_H300_Bilder_Zusammen.md` (T2, T3) | Massen-Operator C(1,d) = 1 + (1/√2)(e^{Id}g + inv), ohne P; Umlaufstrom erzeugt die Verschiebung nicht (T3 widerlegt); Kopplung von Strömen an den Massen-Operator nicht behandelt | Befund |

## (c) M auf der Bahn von C₀ (Z2, Z3 für die volle Matrix)
| Datei:Zeile | Kurzbefund | Status |
|---|---|---|
| `rho_folge_oder_fit_h496/Ergebnis_H496.md` (K1, K5, „Was das heißt“ 5) | ρ² = 1 − κ²/3 ⇔ K_M = ⅔; Begründungen von Z2 beziehen sich auf die ungestörte Form; „Lesart (L)“ (Z2, Z3 gelten für die volle Matrix) ist Umdeutung | (L) **gesetzt** |
| `z2_volle_matrix_h497/Ergebnis_H497.md:13, 31, 40-42` | Bestand hat kein Wörterbuch für M = C + P auf der Algebra-Seite; Ströme liegen ganz in den Richtungen, ohne feste J_B-Parität; D1 („Kern aus den Eigenwerten von ganz M“) reproduziert (L) nur durch Konstruktion; „P ist als Strom definiert, wird im vollen Modell aber additiv … gesetzt“ | **gesetzt**; Wörterbuch fehlt |
| `Seed_Liste.md:16-18` (Z2, Z3, Z4) | Z2 „gesetzt“, gleichbedeutend mit „Kern fair unter der Zeitumkehr“ (H380); Z4 λ = ⅔ gesetzt (H261); Z3 reine Messzahl | gesetzt |
| `z2_frame_tausch_h386/Ergebnis_H386.md` (nach H497-Zitat Zeilen 7, 8, 15, 49) | Z2 = S1 auf dem Kern + Vorzeichen β > 0 (gesetzt); gilt für den Kernzustand | hergeleitet für den Kern, gesetzt (β) |

## Befund zu K4
Für (a), (b) und (c) steht im Bestand **keine Herleitung aus der Feldgleichung oder aus dem Massen-Operator von H300**: (a) Linearität ist Ansatz der äquivarianten Kopplung (H258), die Stärke Z4 gesetzt; (b) die Beschränkung auf G_anti ist die Setzung `z3-charged-perturbation` (H246), H253 widerlegte den einzigen Kandidaten einer Wirkung, H264 nennt die fehlende Herleitung ausdrücklich; (c) „Z2/Z3 für M“ ist die gesetzte Lesart (L) (H496/H497). Ein Kandidat für eine Herleitung wurde nicht gefunden und daher nicht nachgerechnet.

## Fehlläufe, Korrekturen, Anmerkungen zum Lauf
1. Wolfram-Erstlauf (K1): `FindRoot` für θ ohne `?NumericQ`-Schutz gab θ = −2,2003 (falsche Wurzel, ρ imaginär) wegen symbolischer Sortierung; mit `?NumericQ` und Secant behoben. Die ersten beiden Wolfram-Ausgaben sind verworfen (in `k731b_out.txt` vermerkt).
2. `$MinPrecision = 30` erzwang 30 Stellen bei `N[.,25]`; entfernt.
3. Python: `fsolve` (xtol 1e-15) meldet mehrfach „not making good progress“ (RuntimeWarning, stderr in `k731_err.txt`); die Wurzeln sind in K0/K1 gegen mpmath und Wolfram bestätigt (δ_e 132,637564003°), die Warnung betrifft nur die letzte Toleranz.
4. Eichgleichungen von X_A (K2): Python Rest 1,6·10⁻¹⁶, Wolfram 10⁻¹⁶ (MatrixLog-Genauigkeit); kein Fehler, aber nicht auf 40 Stellen.
5. K1(iii): Die Zählung (6 auf der Bahn, 24 insgesamt) folgt k727 und wurde neu gerechnet (4 Vorzeichenmuster zu je 6). „Genau einer je Z₃-Klasse und Spiegelung“ gilt für das Muster mit Spektrum von C₀; alle 6 hängen bei t → 0 an ρ = 1.
6. K3: Die k475-Stromabbildung (Ziel span{j₀₁,j₁₂,j₀₂}) und das Hom in G_anti stimmen überein (Differenz 8·10⁻¹⁷). G_sym enthält das Dublett **zweimal**, daher ist der Gesamtraum dreidimensional; die Basis L₁, L₂ von Hom(D → G_sym) ist nur bis auf eine Drehung η bestimmt (Parameter η im Skript).
7. Die k475-Zuordnungsnummern Z00–Z11 werden in derselben Schleifenreihenfolge erzeugt wie in k475 (Nummern stimmen mit k475_out.txt überein, Z01: a = −31,1338°).
