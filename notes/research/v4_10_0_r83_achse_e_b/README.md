# v4.10.0-r83: Frames als elektrisch bzw. magnetisch dominante Feldzustände; Dualitätsrahmen von Konvention F per Konvention festgelegt; Rolle des Kompensators (H296, H297)

Runde ohne eigene Rechnung; sie hält die Entscheidung des Autors vom 29.11.2026 und die zwei Tests H296 und H297 fest.
Das Register von v5.7.0 (r80 mit r81.8) ist veröffentlicht und bleibt unverändert: keine Zeile und kein Wert bewegt sich.
Rundentext: `rounds/v4100_r83_round.tex` (an `sources/research/parts/v4100-post-release-layers.tex` angehängt, Label
`sec:v4100-r83-axis-electric-magnetic`). Nicht zu verwechseln mit dem Ordner `v4_10_0_r83/` der alten v4.9.0-Serie.

| Teil | Test | Inhalt | Status |
|---|---|---|---|
| r83.1 | H296 (k513) | Frames auf der Achse b_S: R reines E-Feld, M sieht \|B\|/\|E\| = β_sym, P Nullfeld, T magnetisch; Portgewichte = Energieanteile von E und B; γ_L = u_M/u_R; keine Invariante legt β_sym fest | hergeleitet, nicht blind |
| r83.2 | H296 (k513) | Feldtensor = Erzeuger der Wandalgebra, Feldregel = Lorentz-Kraft in Spinorform; u² = 0 heißt „erzeugt vom Feld des Lichtpunkts“ (fünfte Umbenennung); kein Kandidat im Fenster | trägt teilweise |
| r83.3 | Konvention | Entscheidung des Autors: Die Frames liegen auf b_S (M beim Dualitätswinkel 0, T bei π/2). Umsetzung V1 (Wahl des Autors nach H297): Port der Frames ist ½(1 + T), der Energieanteil von E | gesetzt, umkehrbar |
| r83.4 | H297 (k514) | Was die Konvention erzwingt: Gewichte 1 : x auf den Ports von ½(1 + T); J_B und D tauschen M und T, T und Parität lassen die Frames fest; C_T ist der um 45° gedrehte Kompensator | hergeleitet, nicht blind |
| r83.5 | H297 (k514) | r04.3, r27.1, r28.1, r70.1, r70.2 gelten mit C_T und denselben Zahlen; in r28.1 tauschen J_B und T die Rollen (Tachyon misst ideal über J_B) | hergeleitet, nicht blind |
| r83.6 | H297 (k514, k514c) | V2 scheidet aus (verliert Sätze); V3 (nur Namen drehen) ist dieselbe Mathematik; unter V1 tauscht J_B die Frames M und T wieder, wie r02.3 es verlangt; der Kompensator bildet den gemeinsamen Teil von M und T | hergeleitet; V3 und r02.3-Bezug nachträglich |
| r83.7 | Bemerkung | Folge aus V1: Die Einheit der Rapiditäts-Lesart r81.7(a) ist die Port-Einheit σ_z der Frames statt der Kompensator-Einheit σ_x (auf b_C lägen alle vier Frames bei P); gleiche Zahlen, bleibt gesetzt | Folge, nicht blind |
| Tabelle | – | Liste der Umdeutungen unter V1. Zwei Lesarten verlieren Inhalt: C5-Anteile je Frame (v4.10.0-r20.4, r21.1) und die Verbindung von C5-Schritt und Frame-Schritt in v4.9.0-r27 | – |

Urteile: H296 trägt teilweise, H297 trägt teilweise. Prüfung: Guard-Linter (`scripts/qsc_audit/guard_linter.py`) meldet 2 Treffer, beide vom Muster
„W_all“ am Wort „wall“ (falsche Treffer wie in r82); keine der fünf gesperrten Aussagen wird behauptet. Der Bau läuft in der CI („paired-documents“).
Quellen: `notes/research/hilbert_shift_felder_2026_11_24/frames_e_b_h296/` und `achse_konvention_h297/`.
Guards unverändert; OP1–OP5, C5, C6/T2 offen. Keine Veröffentlichung, kein Zenodo-Schritt.
