# Frame-Werkzeug-Matrix

**Stand:** 07.12.2026 (Auftrag des Autors im Thread „Frame-Werkzeug-Matrix“). Maschinenlesbar: [frame_werkzeug_matrix.json](frame_werkzeug_matrix.json).

Wozu: Lehrbuchformeln (WKB, Instanton, Landau-Zener, Zustandssummen, Raten …) sind im Ruhesystem der jeweiligen Anordnung formuliert.
Das Modell vergleicht aber in Konvention F (Frames M, T, P; Ruheframe R) und misst aus dem Materie-Frame M. Diese Matrix sagt je Werkzeug,
**in welchem Frame die Lehrbuchform gilt, was invariant bleibt, was übersetzt werden muss und womit.** Sie ist Pflichtschritt jeder
Vorab-Notiz ([hypothese-testen.md](hypothese-testen.md), Abschnitt 2) und jedes OP5-Laufs ([op5-vergleichsmodell-rechnen.md](op5-vergleichsmodell-rechnen.md)).

Statuswörter je Zeile:
- **belegt**: im Bestand gerechnet (Fundstelle genannt).
- **Standard**: Lehrbuchphysik, im Projekt nicht eigens geprüft (aus Vorwissen; mit Literatur-Werkzeug nachschlagen, wenn ein Urteil daran hängt).
- **Lesart**: im Bestand als Deutung geführt, nicht hergeleitet (oft eine Setzung der Seed-Liste).
- **offen**: im Bestand nicht entschieden. Wer das Werkzeug benutzt, legt die Wahl **in der Vorab-Notiz** fest und rechnet möglichst beide Fälle.

## 1. Die Übersetzungsgrößen

Frames auf der Höhenlinie t (r70, H285; Konvention F, Namen r69):

| Frame | t | Bedeutung (Achse b_S, H296/H297) |
|---|---|---|
| R Ruheframe | 0 | reines E-Feld, „eingefroren“ (H528, H519) |
| M Materie-Frame | β_sym = 0,5494056 | unser Frame, sieht \|B\|/\|E\| = β_sym |
| P Lichtpunkt | 1 | Nullfeld, Fixpunkt des Tauschs; c ist hier frame-fest (H319) |
| T Dual-Frame | 1/β_sym | magnetisch dominiert, Bild von M unter J_B |

| Größe | Wert | Was sie übersetzt | Status |
|---|---|---|---|
| η = ε = artanh β_sym | 0,6175295 | Rapidität R → M; Stärke der Maske D = exp(εW) (H45) | belegt (H45, H134) |
| cosh η = 1/√(1 − β_sym²) | 1,1968082 | **kinematischer** Lorentz-Faktor M gegen R: Zeitdehnung, Längenkürzung, Γ⊥ quer zum Feld (H521) | belegt als Kinematik (H319, H521) |
| γ_L = cosh 2η | 1,8646996 | Energiedichte u_M/u_R desselben Feldes (H296, H521: u/u_R = 2Γ⊥² − 1); Lorentz-Faktor **M gegen T** (Relativgeschwindigkeit 2β/(1 + β²) = 0,8440, H319) | belegt; dass γ_L als Lorentz-Faktor zwischen Frames wirkt, bleibt Setzung hinter **Z1** (Seed-Liste, H528) |
| e^{2ε} | 3,4386 | Achsenverhältnis der Ellipse, Gewichte M 76,8 : 23,2 (r70.3/4) | belegt |
| Δ/Θ = −2 ln t | M +1,1978, P 0, T −1,1978 | Register-Temperatur; J_B kehrt sie um (H522) | belegt, nur Etikett (H522) |

**Faktor-Falle.** Für eine Rate oder Zeit aus R nach M ist der kinematische Faktor **cosh η = 1,1968**, nicht γ_L. γ_L tritt erst auf,
wenn die Größe mit der Energiedichte skaliert oder wenn zwischen M und T übersetzt wird. Der alte Satz `thm:frame-offset` liest γ_L als
Lorentz-Faktor „zwischen Materie- und Photon-Frame“ (β ≈ 0,844); auf der Höhenlinie ist 0,844 aber die Geschwindigkeit M gegen T. Der
Bestand selbst nennt die Herkunft dieser Lesart unbelegt (v4.8.0-Nachtrag in `parts/v480-post-release-layers.tex`). Wer γ_L als Zeitfaktor
benutzt, schreibt das als Lesart unter Z1 in die Vorab-Notiz.

**Zwei Abbildungen, die nicht verwechselt werden dürfen** (AGENTS.md, r51, r81): Tachyon-Abbildung z ↦ iz (vertauscht Schub und Drehung,
t ↦ −1/t, H319) und Zeitumkehr z ↦ z̄. Ebenso ist die Drehung z = E + iB ↦ iz **keine** Wick-Rotation (r07; Skill `wick-rotation-check`).

**Abbildungen, die nichts verschieben:** Mit der Gruppe vertauschende Abbildungen (iz, z̄, HC-Schatten μ) verschieben feste Spalten der
Mischung nicht (H134). Senkrechte Schübe sind auf der Frame-Kugel derselbe Punkt (H521): die Kugel kennt von jedem Boost nur Γ⊥.

## 2. Matrix

Spalten: Lehrbuch-Frame · invariant · übersetzen (wie) · Status/Beleg.

### 2.1 Tunneln und Übergänge

| Werkzeug | Lehrbuch-Frame | invariant | übersetzen | Status |
|---|---|---|---|---|
| **WKB / Gamow** Γ ∼ A·exp(−S_E/ħ), S_E = ∫\|p\| dx | Ruhesystem der Barriere | S_E, wenn als Wirkungsintegral (Lorentz-Skalar) gerechnet; Zahl der Durchgänge | Rate Γ und Vorfaktor A (Versuchsfrequenz) sind „pro Zeit“: R → M mit 1/cosh η; ein \|p\|-Integral in einem Frame ist **nicht** invariant, erst die kovariante Wirkung | Standard; Faktor offen (cosh η vs. γ_L, siehe Faktor-Falle) |
| **Coleman-Bounce / Instanton** Γ/V = A·e^{−B}, B = S_E[Bounce] − S_E[falsches Vakuum] | euklidisch, O(4)-symmetrisch; kein bevorzugter Frame | B; Γ/V als Rate je 4-Volumen ist Lorentz-invariant | nur wenn eine Rate je Zeit eines **lokalisierten** Systems gebraucht wird: wie WKB. Vakuumenergie-Differenz ist invariant, ihre Ablesung als Λ in OP5 nicht (siehe 2.4) | Standard; OP5-Anschluss offen |
| **Landau-Zener** P = exp(−2π a²/(ħ\|α\|)), α = d(E₁ − E₂)/dt | Ruhesystem des Zwei-Niveau-Systems, Zeit = Eigenzeit | P, wenn α in Eigenzeit gemessen | Energien (Doppler) und Zeiten (cosh η) transformieren getrennt; α aus einem anderen Frame erst auf Eigenzeit umrechnen. Für Stufen im OP5-Lauf (t₀ ≈ π) ist t die Laufzeit des Modells, kein Frame-Zeitmaß; Abbildung angeben | Standard; Zeitmaß des OP5-Laufs offen |
| **Hartle-Hawking / Vilenkin** Ψ ∼ exp(±S_E) | euklidische de-Sitter-Geometrie; Temperatur H/2π für den statischen Beobachter | S_E der Geometrie | Vorzeichen im Exponenten ist die Wahl HH (+) vs. Vilenkin (−); thermische Lesart hängt am Beobachter (2.2). Anschluss an H528 (R eingefroren → M) nur als Lesart | Standard; Anschluss offen |
| **Pfad durch den Kern** (e₈, span{1, e₈}) | – | – | Der Kern trägt die Zeit-Einheit und L(e₈) = 2G; J_B tauscht dort M ↔ T. Ein Weg nach e₈ ist aus M **nicht automatisch** derselbe wie aus R: getrennt rechnen (aus R, aus M, aus T) | **offen** (Erkundung flache Frames, Punkte 60–66; H497) |

### 2.2 Thermik und Zustandssummen

| Werkzeug | Lehrbuch-Frame | invariant | übersetzen | Status |
|---|---|---|---|---|
| **Zustandssumme** Z = Tr e^{−H/k_BT} | Ruhesystem des Wärmebads (H dort definiert) | Entropie, Zustandszahl, Z selbst bei fester Bad-Ruhe | Temperatur unter Boost ist **konventionsabhängig** (Planck–Einstein T/γ, Ott T·γ, Landsberg invariant); im Vorab festlegen, welche, oder nur im Bad-Ruhesystem vergleichen | Standard; Konvention offen |
| **Tolman** T√g₀₀ = const | statische Beobachter im Gravitationsfeld | T√g₀₀ | Rotverschiebung, **kein** Lorentz-Faktor zwischen Frames; Verhältnis hängt nicht vom Beobachter ab (H523) | belegt (H523) |
| **Register-Temperatur** Δ/Θ = −2 ln t | Höhenlinie | Reihenfolge der Gewichte | J_B kehrt das Vorzeichen (M +, T −); negative Temperatur in T ⇔ Null-Energie-Bedingung verletzt (k182); **keine** Zustandsgleichung (H522) | belegt (H522), nur Etikett |
| **Zählregeln** (DL, ABCK, Casimir/glatt) | jeweils eine Zählung, kein Frame | Zustandszahlen | „Verhältnis zweier Zählungen = Lorentz-Faktor“ ist allgemein leer, auf der Frame-Linie nur für ein Paar (H520); R eingefroren, T zählt wie M (H519) | belegt (H519, H520); Z1 bleibt Setzung |

### 2.3 Teilchenphysik

| Werkzeug | Lehrbuch-Frame | invariant | übersetzen | Status |
|---|---|---|---|---|
| **Ruhemassen, Polmassen** | Ruhesystem des Teilchens | invariant (Lorentz-Skalar) | im Modell aus der Zählregel in M gelesen (m_W aus β_sym); kein Faktor, aber die Ablesung ist eine M-Aussage | belegt (Register); Ablesung = Zählpostulat |
| **Energien, Frequenzen** | Ruhesystem der Quelle | Viererimpuls-Quadrat | Doppler mit e^{±η} längs, cosh η quer | Standard |
| **Raten, Lebensdauern, Zerfallsbreiten** | Ruhesystem des Zerfalls | Breite Γ im Ruhesystem (Masse-artig) | beobachtete Lebensdauer × cosh η (R → M); γ_L nur mit Z1-Lesart | Standard; Faktor siehe Faktor-Falle |
| **Wirkungsquerschnitte** | beliebig (mit Flussfaktor) | σ (longitudinaler Boost) | Flussfaktor im gewählten Frame | Standard |
| **Mischungswinkel (PMNS, Lepton)** | Eigenbasen im **selben** Frame | Überlapp im selben Frame | vor jedem Datenvergleich Maske D = exp(εW_l), ε = artanh β_sym anwenden; Abbildungen, die mit der Gruppe vertauschen, verschieben nichts | belegt (H45, H134, Regel 25.11.) |
| **Kopplungen (γ_BI, α …)** | Messung in M | – | `thm:frame-offset`: γ_beob = γ₀·γ_L ist Lesart (Z1), OP1 offen | Lesart |
| **Feldenergie, E/B-Anteile** | R (reines E-Feld) | E² − B², E·B | u_M/u_R = γ_L; Anteile E²:B² = 76,8 : 23,2 in M (H296); Achse b_S ist Konvention (H297) | belegt |

### 2.4 Kosmologie (OP5)

| Werkzeug | Lehrbuch-Frame | invariant | übersetzen | Status |
|---|---|---|---|---|
| **FRW, H(t), Ω_i** | mitbewegtes Ruhesystem (CMB) | Krümmungsskalare, ρ − 3p-artige Spuren | Zuordnung CMB-Ruhesystem ↔ R oder M ist im Bestand **nicht** festgelegt; im Vorab nennen | offen |
| **Λ, Vakuumenergie** | invariant (T_μν ∝ g_μν) | Λ selbst | alte Aussage Λ = 0 bei β_sym = 0 gehört zu R, Fixpunkt des Tauschs ist P (H159); Λ ist in OP5 Eingabe (r56) | belegt (H159, r56) |
| **Zustandsgleichung w** | Ruhesystem der Flüssigkeit | – | w aus dem OP5-Lauf ist eine Ablesung (a³ = J/t); Besetzungsumkehr (T-Lesart) ist exakte Symmetrie des Laufs (H522 K3) | belegt |
| **Ω_m = β²-Lesart** | – | – | Alternativlesart; bricht H102 bei z > 1,36 (H323) | Lesart |
| **Hubble-Rate, Alter** | mitbewegt | – | Rate: wie 2.3 Raten, sofern ein Frame-Wechsel behauptet wird | offen |

## 3. Pflichtschritt in jeder Vorab-Notiz

Abschnitt **„Frame und Versatz“** (nach „Aufbau“), drei bis fünf Zeilen:
1. **Werkzeug(e)** und die Zeile dieser Matrix.
2. **Rechen-Frame**: wo die Lehrbuchform gilt (meist R oder das Ruhesystem der Anordnung).
3. **Invariante Teile** (werden nicht übersetzt) und **übersetzte Teile** mit Faktor (cosh η, γ_L unter Z1, Maske exp(εW), J_B für M ↔ T, Doppler).
4. **Offene Wahl** aus der Matrix (z. B. Temperatur-Konvention, cosh η vs. γ_L, Pfad durch den Kern): welche gewählt ist, oder dass beide gerechnet werden.
5. **Vergleich mit Daten erst nach der Übersetzung nach M.** Vor „von Daten disfavorisiert“ die Materie-Frame-Übertragung prüfen (Regel des Autors 25.11.2026, Maske H45).

Ist keine Zeile passend: das Werkzeug als neue Zeile hier eintragen (Status „offen“, wenn nicht belegt) und im selben PR die JSON-Datei nachziehen.
In der Ergebnis-Notiz unter „Kontrollen“ ein Satz, ob die Übersetzung das Urteil ändert (z. B. „mit cosh η und mit γ_L gerechnet, Urteil gleich“).

## 4. Umrechnungsmatrix als Modul

Idee des Autors (07.12.2026): eine Matrix von jedem Frame zu jedem anderen, Diagonale = Identität; die Werkzeuge registrieren ihren
Heimat-Frame und holen sich den Eintrag selbst. Umgesetzt in [`tools/framematrix/`](../../tools/framematrix/README.md):

- Ein Eintrag (a → b) hängt von der **Größenart** ab: `skalar` 1, `zeit` cosh Δy, `rate` 1/cosh Δy, `doppler` exp(−Δy), `feldenergie`
  cosh 2Δy (belegt nur R–M), `zeit_z1` cosh 2Δy (Lesart Z1), `maske_mischung` exp(εW) (belegt R → M), `temperatur` (Konvention wählen),
  `dualitaet_jb` (nur M ↔ T, P fest).
- Rapiditäten R 0, M +η, T −η (±β-Lesart aus H319; R–T daher nur Lesart, H296), P singulär. Komposition und Inverse laufen über die
  Rapidität. Zeitfaktoren sind auf einer Linie nicht multiplikativ (H520); die Tests prüfen das.
- Zeitmatrix (`python -m framematrix matrix --art zeit`): R–M 1,1968; M–T 1,8647 = γ_L; R–T 1,1968 (Lesart); alles mit P singulär.
- Jedes Werkzeug aus Abschnitt 2 ist registriert und erzeugt den Baustein „Frame und Versatz“ für die Vorab-Notiz.
- Ergänzt das QAM-Werkzeug `apply_frame_maps` (MCP), das typisierte Abbildungen auf der Feldkoordinate z ausführt (Viertelwendung nur
  M → T, Tausch J auf M/T, Zeitumkehr auf M oder T; R und P ohne typisierte Abbildung). Die Matrix hier rechnet physikalische
  Größenarten, nicht die Feldkoordinate.

## Fundstellen

- H45: [Ergebnis](../research/v4_10_0_r56_r60/llm/Ergebnis_H45_eps_als_Frame_Rapiditaet.md); H134: [Ordner](../research/hilbert_shift_felder_2026_11_24/frame_h134/README.md)
- r70 Höhenlinie und Frame-Kugel: [Runde](../research/v4_10_0_r70/README.md); H285: [Ergebnis](../research/hilbert_shift_felder_2026_11_24/rand_der_stabilitaet_h285/Ergebnis_H285_Rand_der_Stabilitaet_Hoehenlinie.md)
- H296/H297 Achse E/B: [H296](../research/hilbert_shift_felder_2026_11_24/frames_e_b_h296/Ergebnis_H296_Frames_E_B.md), [H297](../research/hilbert_shift_felder_2026_11_24/achse_konvention_h297/Ergebnis_H297_Achse_Konvention.md)
- H319 c frame-fest, Grenzfälle: [Ergebnis](../research/hilbert_shift_felder_2026_11_24/beta_grenzfaelle_h319/Ergebnis_H319_Beta_Grenzfaelle.md)
- H520 und H521 Boosts: [H520](../research/hilbert_shift_felder_2026_11_24/immirzi_lorentz_allgemein_h520/Ergebnis_H520.md), [H521](../research/hilbert_shift_felder_2026_11_24/senkrechte_boosts_h521/Ergebnis_H521.md)
- H522 Register-Temperatur: [Ergebnis](../research/hilbert_shift_felder_2026_11_24/negative_temperatur_t_h522/Ergebnis_H522.md); H523 Tolman: [Ergebnis](../research/hilbert_shift_felder_2026_11_24/mu_dreiviertel_h523/Ergebnis_H523.md)
- H159 Λ und Photon-Frames: [Ergebnis](../research/hilbert_shift_felder_2026_11_24/lambda_photon_h159/Ergebnis_H159_Lambda_Photon_Superposition.md); H528 Auftauen: [Ergebnis](../research/hilbert_shift_felder_2026_11_24/auftauen_leiter_h528/Ergebnis_H528.md)
- r07 Drehung ≠ Wick-Rotation: [Erkundung](../research/v4_10_0_r07/Erkundung_Gravitation_Tachyonframe_Dualitaet.md); Kern-Pfade: [Erkundung flache Frames](../research/erkundung_flache_frames_sonden_2026_12_06/Aufbau_Erkundung.md)
- Seed-Liste (Z1): [Seed_Liste.md](../research/Seed_Liste.md)
