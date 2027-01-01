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
| γ_L = cosh 2η | 1,8646996 | Energiedichte u_M/u_R desselben Feldes (H296, H521: u/u_R = 2Γ⊥² − 1). In der ±β-Lesart von H319 auch Lorentz-Faktor M gegen „T“ (0,8440); dort liegt T aber bei t = −β, nicht bei 1/β (siehe Abschnitt 4) | belegt als u_M/u_R; als Lorentz-Faktor zwischen Frames Setzung hinter **Z1** (Seed-Liste, H528) |
| e^{2ε} | 3,4386 | Achsenverhältnis der Ellipse, Gewichte M 76,8 : 23,2 (r70.3/4) | belegt |
| Δ/Θ = −2 ln t | M +1,1978, P 0, T −1,1978 | Register-Temperatur; J_B kehrt sie um (H522) | belegt, nur Etikett (H522) |

**Faktor-Falle.** Für eine Rate oder Zeit aus R nach M ist der kinematische Faktor **cosh η = 1,1968**, nicht γ_L. γ_L tritt erst auf,
wenn die Größe mit der Energiedichte skaliert oder unter der Lesart Z1. Zwischen M und T gibt es auf der Höhenlinie **keinen** kinematischen
Faktor: T (t = 1/β) liegt nicht auf der Schub-Bahn von R und M, es ist nur über J_B oder eine Dualitätsdrehung erreichbar (H296). Der alte Satz `thm:frame-offset` liest γ_L als
Lorentz-Faktor „zwischen Materie- und Photon-Frame“ (β ≈ 0,844); 0,844 ist die Relativgeschwindigkeit M gegen den Spiegelpunkt t = −β (±β-Lesart, H319), nicht gegen P und nicht gegen T bei 1/β. Der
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
| **Bargmann-/Berry-Phase der Kern-Konfiguration** (Fall A „removed“ φ_A = π/4 − Ω/2, Fall B „shielded“ φ_B = (π/2 − Ω)·2π/(4π − Ω), Entartung φ(Ω,λ) = (π/2 − Ω)(2π − λΩ/2)/(4π − Ω); Kern-Notiz 15.11., H719) | Generationskugel, Auslesung in M | Ω, λ und die Phasenformen selbst (geometrische Größen der Kugel) | keine Übersetzung nötig, solange nur M-Größen verglichen werden (Φ_e, Ω_ext, γ_M, 6φ); bei Frame-Wechsel getrennt rechnen | **offen** (Formen im Bestand Lesart, „nichts hiervon ist hergeleitet“; Wahl in Vorab-Notiz H721 festgelegt: Frame M) |
| **Kaskaden-Attraktor** (offenes System mit Tachyon-Reservoir, r28.2(c)/r23.4(a): \|b\|∞ = sin²θ/(1 − cos²θ·cos 2α)) | offenes System zwischen P und R (Reservoir-Winkel θ, Mischwinkel α) | die geschlossene Form \|b\|∞ selbst | Ablesung als β = \|b\|∞ ist eine M-Lesart (vgl. E/B-Anteile, 2.3); α = π/6 wie in r23.4(a) festgesetzt; Vergleich der Readouts mit β_sym/γ_L/η erst in M | **offen** (H671) |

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
| **OP2-Graduierung/Kompression** (H724: `D₋=A L₀ A`, `J=diag(I,−I)`) | H724-Hilfsrechnung frame-frei; Register-Heimat M nur für eine etwaige physikalische Auslesung | `J²`, Projektor- und Kommutatoridentitäten; Sektorerhalt `[D,J]=0` gegen Anticommutation `{D,J}=0` getrennt; Spektralversatz und Ladung als Skalare | keine Übersetzung und kein Faktor in der Hilfsrechnung; eine physikalische Spektralauslesung erst in M vergleichen. Alte D1-Kette nicht tragfähig; korrigierte native Kompression mit Versatz ½, D3/D4/GOE offen | **offen** (H724, Audit trägt; kein OP2-Schluss) |

### 2.4 Kosmologie (OP5)

| Werkzeug | Lehrbuch-Frame | invariant | übersetzen | Status |
|---|---|---|---|---|
| **FRW, H(t), Ω_i** | mitbewegtes Ruhesystem (CMB) | Krümmungsskalare, ρ − 3p-artige Spuren | Zuordnung CMB-Ruhesystem ↔ R oder M ist im Bestand **nicht** festgelegt; im Vorab nennen | offen |
| **Λ, Vakuumenergie** | invariant (T_μν ∝ g_μν) | Λ selbst | alte Aussage Λ = 0 bei β_sym = 0 gehört zu R, Fixpunkt des Tauschs ist P (H159); Λ ist in OP5 Eingabe (r56) | belegt (H159, r56) |
| **Zustandsgleichung w** | Ruhesystem der Flüssigkeit | – | w aus dem OP5-Lauf ist eine Ablesung (a³ = J/t); Besetzungsumkehr (T-Lesart) ist exakte Symmetrie des Laufs (H522 K3) | belegt |
| **Ω_m = β²-Lesart** | – | – | Alternativlesart; bricht H102 bei z > 1,36 (H323) | Lesart |
| **Hubble-Rate, Alter** | mitbewegt | – | Rate: wie 2.3 Raten, sofern ein Frame-Wechsel behauptet wird | offen |

## 3. Pflichtschritt in jeder Vorab-Notiz

Abschnitt **„Frame und Versatz“** (nach „Aufbau“), drei bis sechs Zeilen (Baustein: `python -m framematrix werkzeug <id> --nach M [--pfad "R,M M,T"]`):
1. **Werkzeug(e)** und die Zeile dieser Matrix.
2. **Rechen-Frame** (wo die Lehrbuchform gilt, meist R oder das Ruhesystem der Anordnung) und der **Transport** als Liste von
   Matrixkoordinaten. Gibt es zwischen denselben Endpunkten mehrere Pfade (z. B. M → T über J_B oder D_MT), den gewählten nennen
   oder beide rechnen (Holonomie).
3. **Invariante Teile** (werden nicht übersetzt) und **übersetzte Teile** mit Faktor (cosh η, γ_L unter Z1, Maske exp(εW), J_B für M ↔ T, Doppler).
4. **Offene Wahl** aus der Matrix (z. B. Temperatur-Konvention, cosh η vs. γ_L, Pfad durch den Kern): welche gewählt ist, oder dass beide gerechnet werden.
5. **Vergleich mit Daten erst nach der Übersetzung nach M.** Vor „von Daten disfavorisiert“ die Materie-Frame-Übertragung prüfen (Regel des Autors 25.11.2026, Maske H45).

Ist keine Zeile passend: das Werkzeug als neue Zeile hier eintragen (Status „offen“, wenn nicht belegt) und im selben PR die JSON-Datei nachziehen.
In der Ergebnis-Notiz unter „Kontrollen“ ein Satz, ob die Übersetzung das Urteil ändert (z. B. „mit cosh η und mit γ_L gerechnet, Urteil gleich“).

## 4. Umrechnungsmatrix als Modul: Gruppoid, Transport, Holonomie

Idee des Autors (07.12.2026): eine Matrix von jedem Frame zu jedem anderen, Diagonale = Identität; die Werkzeuge registrieren ihren
Heimat-Frame und holen sich den Eintrag selbst; der Transport einer Werkzeugkette ist eine **Liste von Matrixkoordinaten**, z. B.
[(R, M), (M, T)]. Umgesetzt in [`tools/framematrix/`](../../tools/framematrix/README.md):

- **Nur Erzeuger gespeichert** (Möbius-Abbildungen auf der Höhenlinie t, H285 A1): Schub S (R → M, Rapidität η; *gesetzt*, weil β_sym über
  das Zählpostulat Z1 kommt), Frame-Tausch J_B (t ↦ 1/t, M ↔ T, P fest; *hergeleitet* unter Konvention V1, H297), Dualitätsdrehungen
  D_MT (M → T) und D_RT (R → T) (*Lesart*, r70.2, H296). Jeder Eintrag der Matrix entsteht durch Komposition längs eines Pfads;
  benachbarte Paare Erzeuger·Inverses kürzen sich. Die Lage jedes Erzeugers wird geprüft (Bild von t_a = t_b).
- **Größenarten als Darstellungen:** `skalar` 1; `zeit` cosh y, `rate` 1/cosh y, `doppler` exp(−y), `zeit_z1` cosh 2y, `maske_mischung`
  exp(εW), `temperatur` (Konvention) nur auf reinen Schub-Pfaden (y = Summe der Rapiditäten), sonst *offen*; `feldenergie` als Kozyklus:
  Schub × b_C(t)/b_C(t′) (E·B invariant), Drehung × 1 (E² + B² invariant), J_B *offen*.
- **Status und Prämissen:** jeder Schritt bringt Status und Prämissen mit, das Ergebnis erbt den schwächsten (hergeleitet > gesetzt > Lesart
  > offen). Ein Pfad, der Schub und Drehung mischt, bekommt zusätzlich die Setzung „Frame = Höhe, neuer reiner Vertreter je Schritt“ (H285 B2).
- **Typen:** Ein `Wert` trägt (Frame, Größenart, Zahl, Status, Prämissen). Ein Werkzeug nimmt nur Werte in seinem Heimat-Frame und mit der
  registrierten Art (sonst Typfehler); `gib(ziel, pfad=…)` transportiert seine Ausgaben.
- **Standardmatrix** (`python -m framematrix matrix --art zeit`): R–M 1,1968 (gesetzt); M–T und R–T offen (kein kinematischer Faktor über
  J_B oder Drehung); alles mit P singulär außer Skalaren.

**Holonomie (Befunde, nicht geglättet; `python -m framematrix holonomie`; exakt nachgerechnet in
[`gegenprobe/`](../../tools/framematrix/gegenprobe/holonomie_gegenprobe_out.txt), nachträglich gefunden, Erkundung):**
1. **M → T über J_B oder über D_MT** sind verschiedene Transporte. Die Schleife D_MT⁻¹ ∘ J_B hält M fest und ist eine Spiegelung mit den
   Einträgen ±1/γ_L und 2β/(1 + β²) = 0,8440 (Multiplikator −1 an M; J_B kehrt die Orientierung um, die Drehung nicht). Sie ist genau der
   Unterschied „nur im Energiefluss E × B“ aus H297. Für die Feldenergie gibt D_MT den Faktor 1, über J_B ist er offen.
2. **R → T direkt (D_RT) gegen über M** (Schub, dann D_MT oder J_B): Die Schleife hält R fest und dehnt dort mit dem Multiplikator **+γ_L**
   (über D_MT) bzw. **−γ_L** (über J_B), exakt (Wolfram). Die Feldenergie am Ziel ist 1 (direkt) gegen γ_L (über M). Lesart: Der Frame als
   Höhe legt die Energiedichte nicht fest (passt zu H521); dieselbe Zahl γ_L erscheint als Holonomie am Ruheframe. Ob das mehr ist als die
   Umschreibung von u_M/u_R = γ_L, ist offen; ein Test bräuchte eine Vorab-Notiz.
3. **Die ±β-Lesart aus H319** (M und T gegeneinander mit 0,8440, Lorentz-Faktor γ_L) setzt T bei t = −β auf die Schub-Bahn. Auf der Höhenlinie
   von r70 liegt T bei 1/β; ein Schub bringt M nie dorthin. Diese Lesart ist daher kein Transport des Gruppoids; γ_L zwischen M und T bleibt
   Lesart unter Z1.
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
