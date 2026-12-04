# k641 Katalog (Teil B, blind): Wo wird S11 benutzt, wie ist der gemeinsame Versatz definiert, wo stehen Bedingungen an die Phasen von N̂?

04.12.2026. Zu `Vorab_H413.md` (a6d27de). Reine Bestandsaufnahme, kein Urteil. Zeilenangaben beziehen sich auf den Stand dieses Zweigs;
`HSF/` steht für `notes/research/hilbert_shift_felder_2026_11_24/`. „S11“ heißt im Bestand vor H357 nur „N̂ reell“ (H173); die Nummer S11 gibt es erst seit H357.

## 1. Stellen, an denen S11 („N̂ reell“, Ein-Feld-Form, b² ≥ 0) benutzt wird

Rolle: R1 = wählt den Zweig (π/6 − φ statt π/6 + φ), R2 = legt die Form fest (reell symmetrisch, gleiche Diagonale; daraus TM1, θ₂₃, δ_CP), A = andere.

| Stelle | Rolle | Status laut Stelle | Anmerkung |
|---|---|---|---|
| `HSF/mischung_h173/Ergebnis_H173_Drehwinkel_aus_Spektrum.md:14, 25` (H173a, Lesart) | R2 (Ursprung) | **gesetzt** („eine Setzung, keine Herleitung“, Z. 25); Ein-Feld-Form „k278, H158“ | N = {{a,b,c},{b,a,−b},{c,−b,a}}, b² = cos δ (cos δ − √3 sin δ)/2; für δ_ν > π/6 b² < 0 „keine reelle Lösung“ (Z. 14). Folgen: TM1, θ₂₃ = 45°, \|sin δ_CP\| = 1, sin²θ₁₃ = sin²φ/3. Zahl später widerlegt/ersetzt (H246–H269). |
| `HSF/mischung_h173/k368_test_h173.py:33–41, 61–67` | R2 | Code | `field()`: Eigenwert a + c = λ_fest auf w = (1,0,1)/√2, b² mit `max(…,0)` geklemmt; `closed()` bricht für t2 < 0 ab. |
| `HSF/setzungen_k262/README.md:3–6, 33–35, 40–41, 49–54` (k262, 25.11.2026) | R2 (Vorläufer) | Setzung „Träger s, reelle Massenform“ (Lesart B) | „Die Spannung sitzt in der Wahl des Trägers der Neutrinos.“ Auf s ist die Massenform reell; „die CP-Verletzung kommt allein daher, dass die Massenform reell ist und die geladenen Leptonen in der komplexen ℤ₃-Basis stehen“ (Z. 40). k262b: μτ-Spiegelung gilt für jede reelle Form (Z. 35). Offen: „ob die Algebra den Träger festlegt“ (Z. 54). In der Seed-Liste steht „Träger s“ nicht als eigener Eintrag. |
| `HSF/z6_zweig_h245/Ergebnis_H245_Z6_Zweig.md:10, 23, 36–37, 44–46, 57, 64` (H245, 28.11.2026) | **R1** | „Folge“ aus √m ≥ 0 (Im) und N̂ reell (Re); N̂ reell „bestehende Setzung“ (Z. 46); Autor: „Als Folge führen“ (Z. 64) | Von π/6 ∓ φ ist nur π/6 − \|φ\| reell (b² +0,0350 gegen −0,0335). Teil E (blind): 1 von 128 Regeln wählt die Datenzweige. Bäume beide am Rand (Z. 36–37). Z. 50: „Ob das Vorzeichen als hergeleitet gilt, entscheidet der Autor.“ |
| `HSF/z6_zweig_h245/k462_test_h245.py:21–22, 42, 80–99` | R1 | Code | `adm["Re"] = b2(d) ≥ 0`; Regel (Re: Muster (−,+,+) mit `real=True`). |
| `HSF/zweigwahl_skalenfrei_h222/Ergebnis_H222_Zweigwahl_skalenfrei.md:39–41` (H222, vor H245) | R1 (Vorläufer) | Zweig über das Vorzeichen q < 0 (kubische Invariante cos 3δ), **gesetzt** | „Im Re-Sektor haben beide Zweige eine negative Wurzel, Positivität allein entschiede dort nicht“ (Z. 41); Bemerkung (i): bei φ < 0 entgegengesetzte Versätze (Z. 39–40). H245 ersetzt q < 0 durch N̂ reell (Re). |
| `HSF/ordnung_bit_h357/Ergebnis_H357_Ordnung_Bit.md:7, 28–32, 43` (H357) | R1/R2 | Nachtrag als S11 („nicht neu, war nicht mitgezählt“, Z. 7); gesetzt (Z. 28) | „Reelles N̂ (b² ≥ 0) gibt es nur für δ innerhalb von 30° um 0°, 120°, 240°“; Re-Baum π/6 liegt genau auf dem Rand (b = 0), π/6 + φ außerhalb (Z. 30–32). Normale Ordnung verlangt S3, Z2, N̂-Bau (Z. 28). |
| `HSF/zweig_lage_h378/Ergebnis_H378.md:6–9, 28–33, 46, 51–52, 62–63` (H378) | R1 (Vergleich) | S11 **gesetzt, unverändert** (Z. 46) | Regel σ_Re = σ_Im (neu, nicht übernommen) wählt π/6 − \|φ\| am Baum, deckt sich mit b² ≥ 0 auf [0°, 60°], global 50 % (Z. 29–33). „Ein-Feld-Anteil (gleiche Diagonale) ist nicht Gegenstand des Tests“ (Z. 62–63). `Vorab_H378.md:7–9, 28–33`. |
| `HSF/zweig_lage_h378/k606_zweig_lage.wl:3`, `k606b_gegenprobe.py` | R1 | Code | b²-Sortierung wie H173/k370. |
| `notes/research/Seed_Liste.md:44, 50–51, 84` | R1 + R2 | Eintrag S11 „N̂ reell aus den Brannen-Wurzeln gebaut“; „legt mit S3 den Zweig π/6 − φ fest (H245)“ | Seed-Liste führt beide Rollen in einem Eintrag. |
| `HSF/seed_ziel_erkundung/Katalog_Seed_Ziele.md:62, 70, 225–232, 255` | R1/R2 | Katalog | V5 (S3/S11 am Rand), V7 (Z5 aus S11), „Zahl 3 seit H245“. |
| `HSF/diagnose_schliessen_h257/Ergebnis_H257_Diagnose_Schliessen.md:69` (H257) | R2 | gesetzt | „Die Wurzel steckt in N̂ selbst (Setzung H173: N̂ reell mit b² = −o₀o₂).“ (Hinweis: b² = −(a²/2)·o_p o_q, K = ⅔ gibt a²/2 = 1.) |
| `HSF/bit_spiegel_h272/Ergebnis_H272_Bit_Spiegel.md:77` (H272) | R1 | benutzt | „√m ≥ 0 legt mit N̂ reell nur cos 3δ ≥ 0 fest (H245).“ |
| `HSF/kopie_kante_h263/Ergebnis_H263_Kopie_Kante.md:13, 19` (H263) | A | gesetzt | „N̂ hat reelle symmetrische Einträge, keine Ströme“ (Z. 13); das Wörterbuch fasst „die Lage der Kopie mit kleinstem \|l\| auf der Kante (0,2) in N̂ (H173)“ als Setzung (Z. 19). Z5 hängt daran. |
| `HSF/paritaet_massen_h299/Ergebnis_H299_Paritaet_Massen.md:32–34, 77` (H299) | A | gesetzt (Z. 77 „N̂ reell (H173)“) | Unter P (2 − r) ist „c zum betragskleinsten Eigenwert“ für das Bild b² = −0,033, „keine reelle Form“. |
| `HSF/vierer_summen_h291/Ergebnis_H291_Vierer_Summen.md:87` (H291) | A | „Stelle, an der die Setzungen von H173 (Ein-Feld-Form, N̂ reell) in die Mischung eingehen“ | N̂(δ_ν) hängt von δ_ν mit Ordnung 1 und 2 ab, nicht nur von 3δ_ν. |
| `HSF/bilanz_setzungen_2026_11_29/Bilanz_Setzungen_Lepton_Mischung_Feld.md:14–15` | R1 + R2 | „N̂ reell: gesetzt (H173)“; „Zweigvorzeichen: hergeleitet aus N̂ reell + √m ≥ 0“ | |
| `HSF/hand_konvention_h405/k633_katalog.md:28, 50`; `k633_out.txt:141–144` | A | übernommen | Spektrum gleich unter δ ↦ −δ (N vor Sort); K wirkt auf reelle Zahlenmatrizen trivial. |
| `mischung_h174/Ergebnis_H174_Beimischung_neutrale_Form.md:21–24`; `mischung_h175/…` | A | benutzt | Beimischung η·N̂ „reell und symmetrisch“; nötiger Term hat reellen symmetrischen und gleich großen imaginären antisymmetrischen Anteil; „einen imaginären antisymmetrischen Term kann keine reelle Form liefern“ (H174 Z. 21–24). |
| `HSF/konfigurationen_k374/Ergebnis_k374_Konfigurationen_je_Sektor.md:61` | A | Aufbau | „Neutrinos: reelle Form auf s, nicht zirkulant“ (Ausnahme unter den Sektoren). |
| `HSF/komplexe_sprache_h290/…`, `restgruppe_kopien_h391/k619_katalog.md:11`, `drei_kopf_maschine_h309/Vorab_H309…:29` | andere Bedeutung | „reelle Form“ meint hier reelle Formen e^{iθ}ℝ⁷ der Kopien, nicht N̂ | zur Abgrenzung genannt. |
| `wiki/Forschungsstand.md:324–325, 1491–1503`; `wiki/Hinweise-fuer-LLMs.md:114`; `wiki/Offene-Probleme.md:10, 232, 614`; `wiki/Vorhersagen-und-Tests.md:283, 341, 368` | R1 + R2 | gibt H245/H357/H378 wieder | Forschungsstand:1503 „Re-Sektor: N̂ ist reell (H173), das gilt genau für δ_ν ≤ π/6.“ |
| `sources/research/parts/v5-research-layers.tex:2052, 2245, 2678, 2700, 2732` (Companion-Runden v5-r06, r08) | R1 + R2 | Tabellen | „S11 added by H357 (was not counted)“; H378 „S11 unchanged“. |

Einordnung der zwei Rollen nach dem Bestand:
- **R1 (Zweig):** H245 (Z. 10, 23, 64), H357 (Z. 32), H272 (Z. 77), H378. Status: „Folge“ von √m ≥ 0 und N̂ reell; also so fest wie S11 selbst.
- **R2 (Form):** H173 (Z. 25), k262 (Träger s), H263, H299. Status: Setzung. Wirkung: TM1, θ₂₃ = 45°, \|sin δ_CP\| = 1 am Baum (H173a; k262 Z. 4, 33–35).
- Nicht gefunden: eine Stelle, die die reelle Form aus einem anderen Eintrag ableitet. H378 verneint nur S4.

## 2. Wie definiert der Bestand den gemeinsamen Versatz φ?

| Stelle | Definition | vorzeichenbehaftet? | sektorübergreifend? | Repräsentant |
|---|---|---|---|---|
| `HSF/delta_h168/Ergebnis_H168_Skala_und_Sektoren.md:14, 24–25` (H168) | δ_e = π/12 − x, δ_ν = π/6 − x mit x = 0,0395773407; „beide liegen um denselben Betrag x unter ihrem Minimum“ | Der Betrag x ist positiv, geschrieben als „− x“; kein Vorzeichen-Freiheitsgrad | ja (ein x für beide) | die gefalteten Minima des Spin-1-Terms (Re 0, π/6, π/3; Im π/12, π/4); der Baum ist ein gefaltetes Minimum |
| `HSF/skala_zwei_sektoren_h221/Ergebnis_H221_Skala_zwei_Sektoren.md:20, 32` (H221) | „gemeinsame Drehung χ → χ + φ in beiden Sektoren: Minima exakt bei π/12 − φ und π/6 − φ für jedes φ“ (Wolfram symbolisch) | ja, φ ist ein Drehwinkel des **Feldwinkels** (χ bzw. d); im gefalteten Brannen-Winkel steht dann „− φ“ | ja (ein Drehwinkel, „ein Winkel, keine Skala“) | Feldwinkel d, nicht der gefaltete Brannen-δ; „ohne Ordnung 6 ist jedes Minimum zweifach entartet (π/12 ± φ bzw. π/6 ± φ)“ (Z. 33, Offen (ii)) |
| `HSF/zweigwahl_skalenfrei_h222/Ergebnis_H222_Zweigwahl_skalenfrei.md:39–40` (H222) | Zweige Im: π/12 − φ und π/4 + φ; Re: π/6 ∓ φ; Regel „größeres cos 3δ“ wählt π/6 − φ (Re), π/12 − φ (Im) für φ > 0 | ja; bei φ < 0 „entgegengesetzte Versätze“ (π/6 − \|φ\|, π/12 + \|φ\|) | ja (ein φ) | gefaltete δ; Im-Gegenzweig ist π/4 + φ, nicht π/12 + φ |
| `HSF/z6_zweig_h245/k462_test_h245.py:28` (H245) | `BR`: Im {Daten: π/12 − f, anderer: π/4 + f}, Re {Daten: π/6 − f, anderer: π/6 + f} | ja, f ∈ ±[0,01; 0,06] | ja (dasselbe f) | gefaltete δ je Sektor; φ > 0 folgt aus der Im-Positivität (Ergebnis Z. 11, 23) |
| `HSF/doppelzaehlung_h236/Ergebnis_H236_Doppelzaehlung.md:5, 22, 59` (H236) | φ trägt den Versatz, q → 0⁻ nur Vorzeichen der Zweigwahl | φ > 0 | ja (x_ν als eigener Messwert 0,04336 ± 0,00213 daneben, −1,78 σ) | – |
| `HSF/sektor_drift_h273/k490_test_h273.py:17–21, 51–54` (H273) | `V("Im") = −cos 2(d − π/4 − φ) + q cos 3d`, `V("Re") = cos 2(d − φ) + q cos 3d`; `off_S = Baum_S − fold(d_min)` | ja (φ im Feldwinkel d); off_S = φ_S nur in führender Ordnung | In H273 getrennt gelassen: φ_Im, φ_Re; „gemeinsamer Versatz ist eine Bindung, kein Gleichgewicht“ (Ergebnis Folgerung) | Feldwinkel d, mit fold |
| `HSF/zweig_lage_h378/Vorab_H378.md:22–23` (H378) | „Phasen 2πk/3 − δ mit δ = δ_e = π/12 − φ (Im) bzw. δ = δ_ν (Re)“ | ja | beide Sektoren in demselben Feldbild (dieselben Richtungen n_k) | δ als **Feldphase** mit fester Orientierung; sin 6δ ist ungerade, also darstellungsabhängig |
| `HSF/z6_zweig_h245/Ergebnis_H245_Z6_Zweig.md:50–52` | ℤ₂ = Spiegelung δ → π/3 − δ | – | – | – |
| H168 `Ergebnis:35–37` | „gemeinsamer Drehwinkel der Mischung (χ → χ − x in beiden Sektoren). Das war nicht Gegenstand eines Kriteriums.“ | ja | ja | – |
| Aus `Katalog_Seed_Ziele.md:62` zitiert, Originale H320:44, H281:84–87 nicht gelesen | „θ ↦ −θ unter J vertauscht die zwei Händigkeiten von D_θ; nur θ = 0 ist J-fest. Ob das mit dem Sektortausch (H273, H281) zusammenhängt, ist nicht geprüft“ | – | – | – |

Zusammenfassung des Befunds im Bestand (nur Fundstellen):
- Der Versatz ist an keiner Stelle als „δ_Re − Baum_Re = δ_Im − Baum_Im im Brannen-Winkel mit gemeinsam gewähltem Repräsentanten“ definiert. Er ist eine **gemeinsame Drehung des Feldwinkels** (H221, H273, k490). Der gefaltete Brannen-Winkel entsteht danach durch fold(d); dabei fällt die Orientierung heraus.
- Das Vorzeichen steht als „− φ“ in den Datenzweigen; das Gegenstück „+ φ“ gilt als anderer Zweig (H222 Z. 39–40, H245 `BR`).
- Eine Aussage über Repräsentantenwahl (δ ↦ −δ, δ ↦ δ + 2π/3) für den Versatz habe ich im Bestand nicht gefunden; H378 liest δ als Feldphase mit fester Orientierung.

## 3. Wo stellt der Bestand Bedingungen an die Phasen von N̂?

| Bedingung | Stelle | Wirkung auf N̂ |
|---|---|---|
| N̂ reell (S11) | H173 (Ergebnis Z. 25), H245, Seed-Liste:44 | setzt alle Phasen = 0 |
| Träger s (Realteil des Tripletts) statt z = s + i v; Majorana | k262 `README.md:40, 49–54` | reelle Massenform; k262b:35 μτ-Spiegelung für jede reelle Form |
| ℤ₃ (Ladungs-/Leptonbasis) und ungerade ℤ₂ A | k262 `README.md:33–35` | A-invariante reelle Form {{f,b,c},{b,d,−b},{c,−b,f}} (vier reelle Parameter); „Gruppe allein legt den Winkel nicht fest“ (H173 Z. 24) |
| Ein-Feld-Form, gleiche Diagonale (k278, H158) | H173 Z. 25 | f = d; drei Parameter für drei Eigenwerte |
| CP als Cayley–Dickson-Involution (H8; K ∘ S₀ aus k256) | k262 `README.md:41` | TM1, θ₂₃ = 45°, δ = ±90° als Muster (H8); Register: „nach JUNO disfavorisiert“ |
| S1 Tausch J | k462 D (`Ergebnis_H245:24`): J bildet jeden Zweig auf den gleichnamigen ab, cos 3δ invariant; H320 (Zitat) | wirkt auf (δ, φ), keine Aussage zu arg N̂_ij |
| S6/S8 (i = sign(c)·R(e₈), ℂ-lineares Wörterbuch) | Seed-Liste:40, 42; H407 | legt die Einheit i fest, nicht Phasen von N̂ |
| CP-Fairness / Vorzeichen δ_CP | H325 `Ergebnis:23–42` (sin δ_CP < 0 relativ zur Zeitrichtung, „in allen vier Kombinationen“); H257 `Ergebnis:60` (s_b wählt das Vorzeichen von sin δ_CP) | betrifft das Vorzeichen, setzt reelle Form voraus |
| Beimischung (H174/H175) | `mischung_h174/Ergebnis:21–24` | nötiger Zusatzterm hat imaginären antisymmetrischen Anteil; kann von N̂ (reell) nicht kommen; „Ladungsrichtung naheliegend, nicht gezeigt“ |
| Z3-Mischung H243 | `z3_mischung_h243/Vorab_H243_Z3_Mischung.md:32` | Kontrolle mit zufälligen reellen symmetrischen Matrizen (Majorana-Regel) und reellen antisymmetrischen (Dirac-Regel) |

Keine Stelle gefunden, die „Majorana: komplex-symmetrisch“ als allgemeinere Form durchrechnet.

## Nicht gelesen
- Originale H320 (`j_ungerader_fluss_h320/`), H281 (`sektor_seite_h281/`), H325 vollständig, H131 (`mischung_h131/`), H128/H131-Vorab (nur Treffer gesehen), H246–H269 im Einzelnen (nur über die Seed-Liste), H293/H295 (nur über H378).
- Companion-Text (`sources/research/parts/*.tex`) nur über Treffer in v5-research-layers.tex, nicht die älteren Teile (v4100, v490); `paper/` (Preprint, Physik-Paper) nicht durchgesehen, nur gezählt.
- `notes/research/predictions/` und die Register (r75, r80, r85, v5.9.0) nicht gelesen; `wiki/QAM.md`, `Pruefbare-Vorhersagen.md`, `Wiki-Pflege.md` nur Treffer.
- Alte Notizen (`v4_*`, `qam_*`, `op3_*`, `op5_*`, `referee/`) wurden nur über Stichwortsuche erfasst; die Treffer dort betrafen andere „reelle Formen“.
- Keine Suche nach Varianten wie „N-hat“ ohne Strich in .tex-Rohform außer den oben genannten Mustern; Treffer können fehlen.
