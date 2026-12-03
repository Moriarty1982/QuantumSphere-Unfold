# Katalog k638 (zu H410): Zuordnung geladener Leptonen und ν zum Kern span{1, e₈} bzw. zu den Richtungen (e₇, e₁₅); Ergebnisse A und C; Tabelle D

03.12.2026. Gehört zu `Vorab_H410.md` (Commit 6123dca). Der Katalog führt **kein Urteil**. Abkürzungen: **H** = `notes/research/hilbert_shift_felder_2026_11_24/`,
**R** = `notes/research/`, **CL** = `sources/research/parts/v5-research-layers.tex`, **V4100** = `sources/research/parts/v4100-post-release-layers.tex`,
**V490** = `sources/research/parts/v490-post-release-layers.tex`. „gelesen“ = Wortlaut an der Stelle gelesen; „gerechnet“ = in `k638_out.txt` (Python) bzw. `k638b_out.txt`
(Wolfram, exakt) nachgerechnet. Status je Zuordnung: hergeleitet / gesetzt / Lesart / Erkundung (so wie die Stelle selbst es ausweist; wo sie nichts sagt, steht „Stelle nennt keinen Status“).
**Grenzen der Suche:** gezielte Suche (grep nach Lepton, Neutrino, ν, Elektron, Kern, Im-/Re-Sektor, Koide und Lesen der genannten Ergebnis-Notizen); Quellen H334, H379, H380, H392, H375, H325/H328, H247, H319,
H322, H340, H341, H393 (Katalog k621), v5-r07 (nur über H372–H377 und Seed-Liste, der Ordner `R/v5_r07_tiefe_wand_kern/` selbst nicht Zeile für Zeile), r13, r14.4, r34/r35 (über V490:4897–4902), r65. Nicht
gelesen: r14.4 im Wortlaut (V4100:1845–1854; nur über Fundstellen anderer Notizen), Ordner `v5_r13`/`r14` im Einzelnen. Andere Formulierungen können fehlen.
Notation: E₊ = +i-Eigenraum von I = sign(c)·R(e₈) auf ℂ⊗𝕊 (8 komplexe Dimensionen); Kern = span{1, e₈}, Richtungen = span{e₇, e₁₅} (im Leptonblock H_n = span{1, e₇, e₈, e₁₅}), farbig = Komplement von H_n.
Q^L_{±e₈}, Q^R_{±e₈} wie in H409 (N3). |G| = Betrag des G-Eigenwerts: 3/2 im Kern, ½ in den Richtungen und im farbigen Block (G² = −9/4 bzw. −¼).

## Teil B: Wo ordnet der Bestand geladene Leptonen oder ν dem Kern bzw. den Richtungen zu?

Vorbemerkung zum Befund: **Der Ein-Teilchen-Raum E₊ kommt im Bestand nicht vor** (H409; H410 Vorab). Alle Zuordnungen unten sind auf dem ganzen ℂ⊗𝕊 oder auf ℂ⊗𝕆 (Achse e₇) formuliert oder betreffen
Massenwurzeln, nicht Ladungseigenzustände.

| Nr. | Fundstelle (Datei:Zeile) | Aussage | Ordnet zu … | Status (laut Stelle) | Vermerk |
|---|---|---|---|---|---|
| z1 | V4100:1651–1665 (r13.1) | N = ker Q_* = span(1 + ie₈, e₇ − ie₁₅): neutrales Qubit; ψ|_N = diag(1, ω). „The axis e₈ is an assumption“ (CT-003). | **ν (q = 0) = Vektor im Kern (1 + ie₈) und Vektor in den Richtungen (e₇ − ie₁₅)**: N hat je eine Komponente in beiden Seiten | hergeleitet unter der gesetzten Achse e₈ (Rückwärtssuche; „bis auf zwei Vorzeichen“) | gelesen; in k637/k638 gerechnet (ker Q 2-dim, je ein Vektor Kern/Richtungen) |
| z2 | V4100:1676–1683 (r13.3) | Zwei Generationen auf ℂ⊗𝕊; „N is the space of two neutrino flavours“; ψ-Sektoren 1: ν, e⁺; ω: ν, u, d̄; ω̄: e⁺, u, d̄. | ν = N (zwei Flavours); e⁺ nicht einem Block zugeordnet | hergeleitet (Zählung); Zuordnung von ν zu N folgt aus q = 0 | gelesen |
| z3 | V490:4897–4902 (r35.1 Berichtigung) | Auf ℂ⊗𝕆 mit Achse e₇ (Q_S): „e₇ goes to the singlet Q = 0 (ν)“, e₄,e₅,e₆ zum Triplett u; Zuordnung wie bei Furey; mit P₊ das konjugierte Bild. | **ν ↔ die Richtung e₇** (nicht der Kern); Rahmenwahl P_± „is a frame choice“ | Lesart nach Furey; Vorzeichen (P_±) Rahmenwahl | gelesen. Auf ℂ⊗𝕆, Achse e₇, nicht auf 𝕊 mit Achse e₈ |
| z4 | CL:3706–3712 (H406/H405-Abschnitt (i), (ii)(a), (ii)(b)) | Auf 𝕆 ist die Ladung vom Typ G: Q(e₇) = ½ − (i/3)G₈ (exakt, nach dem Faktum gefunden); „no stock map 𝕆 → 𝕊 with e₇ ↦ e₈“; „No result hangs on the relative hand“; Q* = Q^L_{e₈} lässt Typ L/R „explicitly open“, „no result uses the hand there either“. | Ladung ↔ Kern bzw. Richtungen nur über „Kern : Richtungen = 3 : 1“ von G und die Ladungen 3 : 1 | hergeleitet (Struktur), nachträglich gefunden; Zuordnung 𝕆 → 𝕊 nicht vorhanden | gelesen. Behauptung „no result hangs“ gilt dort für die Hand relativ zu D_θ, nicht für E₊ |
| z5 | H247 (`spin_lift_kreis_h247/Ergebnis_H247_Spin_Lift_Kreis.md:99`) | „Die Ladungen 3 : 1 haben die Form des Verhältnisses der elektrischen Ladungen von geladenem Lepton und Down-Quark. Der Kern ist das G₂-Singulett, die sieben Ebenen sind die 7 von G₂. Nicht geprüft und nicht gewertet.“ | **geladenes Lepton ↔ Kern (G-Ladung 3/2), Down ↔ Richtungen (½)** als Verhältnis 3 : 1 gegen 1 : ⅓ | **Lesart** (die Stelle: nicht geprüft, nicht gewertet) | gelesen; als Tabelle D unten gegen E₊ gehalten (Beobachtung, kein Urteil) |
| z6 | H334 Plan (`mechanismus_koide_reihe_h334/Plan_H334_Mechanismus_Koide_Reihe.md:14`) und `Erkundung_…md:60`; H328 (`lepton_quark_spiegel_h328/Ergebnis_H328_Lepton_Quark_Spiegel.md:70–72`) | G = −I·H mit H = 3/2 (Kern), ½ (Richtungen); Leptonblock mit Kern, farbige Bilder ohne Kern; „Quarks sind Leptonen ohne Kern“; „Leptonen sitzen am J-festen Punkt (θ = 45°)“. | Leptonblock insgesamt (Kern + Richtungen) ↔ Leptonen; Kern ↔ Frequenz 3/2; **keine Zuordnung einzelner Spezies (ν, e⁺) zu Kern oder Richtungen** | H328 Struktur hergeleitet (blind); „Leptonen am J-festen Punkt“ Lesart (k376, Erkundung) | gelesen |
| z7 | H380 (`kern_hc_halb_h380/Ergebnis_H380.md:6–9, 17, 22, 44, 56`); H379 (`zwei_drittel_h379/Ergebnis_H379.md:5–8`); H384:32 | K = ⅔ ⇔ der Kern ist unter der Zeitumkehr C fair (½ : ½); „Datenkern“ cos²κ = 0,5000033 aus den **Messwerten der geladenen Leptonen**; Koide-Kern (1 ± e₈)/√2 nur mit Faktor i aus H318. | **Wurzelvektor der Massen der geladenen Leptonen ↔ Kern-Ebene {1, e₈}** (nicht Ladungseigenzustand) | „Datenkern fair auf 0,43σ“: **rückwärts bestimmt**; Z2 gesetzt; „Kern bei 45° = zu beiden Basen unverzerrt“ **nachträglich (Lesart)**; Faktor i **gesetzt** (H318 „t = it“, `tiefen_erzeuger_h318/Ergebnis_H318_Tiefen_Erzeuger.md:67`) | gelesen. Verbindet nicht mit q = 1 oder mit E₊ |
| z8 | H319 (`beta_grenzfaelle_h319/Ergebnis_H319_Beta_Grenzfaelle.md:129`) | Koide-Kern auf dem Lichtpunkt der Höhenlinie; „die Zuordnung Kern-Ebene ↔ Höhenlinie ist die aus r63“. | Koide-Kern ↔ Kern-Ebene | hergeleitet (exakt) gegeben die r63-Zuordnung (dort gesetzt/Lesart) | gelesen; r63 selbst nicht gelesen |
| z9 | H375 (`massenwand_nullmode_h375/Ergebnis_H375.md:6–12, 24–31, 38, 47`); H372–H377 in `R/Seed_Liste.md:78–83` | G als Masse: Nullmoden am Antikink = Kern (Rate 3/2·μ), am Kink = 14 Richtungen (Rate ½·μ); Jackiw–Rebbi, profilunabhängig. Gesetzt: Vorzeichenwechsel der Masse, dass die Raten zu Kink und Antikink gehören, β = η. | Kern ↔ Antikink-Nullmoden; Richtungen ↔ Kink-Nullmoden; **keine Spezies** (ν, e) zugeordnet | Spektrum hergeleitet (blind); Wandbild gesetzt | gelesen |
| z10 | v5-r07 (Massenwand von G) — Ordner `R/v5_r07_tiefe_wand_kern/`; Seed-Liste `R/Seed_Liste.md:78–83` (H372–H377) | Wand zu M, Tiefe, Massenwand von G: wie z9 und H377 (mit Querimpuls fallen Kern- und Richtungsrate auf ½ zusammen, η = 0; widerlegt für η = ½ ln 3). | Kern/Richtungen ohne Zuordnung zu Spezies | siehe z9 | nur über die Seed-Zeilen gelesen, nicht den Ordner |
| z11 | H392 (`kernblock_z2_h392/Ergebnis_H392.md:8–11, 21`) | Kerngruppe aus Fluss und Spiegelungen = D₄; Kopien-ℤ₃ wirkt auf dem Kern nur als ±1; Kernblock allein entscheidet Z2 nicht. | Kern ohne Spezies | hergeleitet (exakt) | gelesen |
| z12 | H340 (`steriles_teilchen_h340/Ergebnis_H340_Steriles_Teilchen.md:18–30`) | Ladung 0 hat in Kopie k genau ν_k = (e₀ + i·u_k)/√2; e₈ ist kopienfremd, ⟨e₈|Q_k|e₈⟩ = ½, e₈ kein Eigenvektor; G e₈ = (3/2) e₀ (Kern). | ν_k ↔ **Kern-Komponente e₀** plus i·(Kopienrichtung u_k) | hergeleitet (exakt, Python und Wolfram) für die Kopien-Ladungen Q_k; nicht für Q^L_{±e₈} | gelesen. Eine andere Ladung (Q_k) als in H409 |
| z13 | H322 (`postulat_tausch_h322/Ergebnis_H322_Postulat_Tausch.md:43`); H247 Grenzen (`…Ergebnis_H247…:104`) | „Die Neutrinos sind nicht einmal nahe am festen Punkt“; Re-Baum (Kern 90°, δ = π/6); Re-Sektor nur über Zirkulanten-Wurzeln mit festem Kern. | Neutrino-Massenwurzel ↔ Kern-Ebene (Winkel 90° bzw. 45° − …) | Lesart/Ablesung; Re-Baum gesetzt (Seed S-Zeilen), K_ν = ⅔ „im Bestand gesetzt“ (`H334 Erkundung:57–58`) | gelesen |
| z14 | H300 über k621-Katalog (`kern_triade_abbildung_h393/k621_katalog.md:23`); H341 (`generation_bildraum_h341/Ergebnis_H341_Generation_Bildraum.md:45–46`) | „Elektron auf der g-festen Richtung (n₀+n₁+n₂)/√3“ (Generationsbahn); „Einzelzustand e₇ liegt im Leptonblock“. | Elektron ↔ Generationsrichtung (nicht Kern/Richtungen {e₇, e₁₅} des Leptonblocks); e₇ als Einzelzustand ↔ Leptonblock | aus k621 übernommen; H341 hergeleitet (Zählung) | nur die Katalogzeile gelesen (H300 selbst nicht) |

**Befund B1 (ohne Urteil):** Eine Zuordnung „ν liegt im Kern“ oder „ν liegt auf den Richtungen e₇, e₁₅“ **als Aussage über Ein-Teilchen-Zustände** steht im Bestand nirgends. Es gibt (a) die Lage von ker Q_* = N im
ganzen ℂ⊗𝕊 mit je einem Vektor im Kern und in den Richtungen (z1, hergeleitet unter der gesetzten Achse), (b) die Furey-Zuordnung ν ↔ e₇ auf 𝕆 mit Achse e₇ (z3, Lesart/Rahmenwahl), (c) die Lesart
„geladenes Lepton ↔ Kern, Down ↔ Richtungen“ aus dem Verhältnis 3 : 1 (z5, ausdrücklich nicht geprüft und nicht gewertet), (d) die Massenablesung der geladenen Leptonen im Kern (z7: Koide-Datenkern,
rückwärts bestimmt, Faktor i gesetzt) ohne Bezug zu q, und (e) Kern/Richtungen ohne Spezies (z6, z9, z11).

## Teil B2: Hängt ein Ergebnis an „ν im Kern“ gegen „ν auf den Richtungen“?

| Nr. | Frage | Stelle | Befund | Vermerk |
|---|---|---|---|---|
| h1 | Hängt K = ⅔ / Koide / Z2 an der Seite von ν oder e⁺? | H380:6–9, H379:5–8, H392:8 | Nein ausgewiesen: Z2 ist „Kern fair unter C“ (Wurzelraum {1, e₈}); die Stellen fragen nicht nach q. | gelesen |
| h2 | Hängt die G-Wand (H375/H376/H377, v5-r07) an der Zuordnung? | H375:24–31, Seed-Liste:81–83 | Nein ausgewiesen: Kern und Richtungen bleiben Moden ohne Speziesetikett. | gelesen |
| h3 | Hängt eine Aussage am Typ L/R oder am Achsenvorzeichen? | CL:3706–3712; `H/ladungserhaltung_ct003_h409/k637_katalog.md` Teil B2 (t5, t6) | Beschriftung der ψ-Sektoren ω/ω̄ und die Gestalt von N hängen an Typ und Vorzeichen (V4100:1651–1665, 1676–1683); die Teilchenzahl nicht. „No result uses the hand there either“ (CL:3712). | gelesen |
| h4 | Hängt die Quark-Seite (H328/H335/H336) an ν/e⁺-Seiten? | H328:70–72, H336:22 | Nein ausgewiesen: Lepton-/farbiger Block als Ganzes. | gelesen |
| h5 | Frei-/Neutrinosektor (K_ν = ⅔, Re-Baum, δ_CP-Zeilen, `Seed_Liste`) | `H334 Erkundung:57–58`, H322:43 | K_ν gesetzt; die Neutrino-Ablesung am Kern-Winkel (90°) ist Lesart; keine Stelle bindet sie an |G| von ν. | gelesen (nur die genannten Zeilen) |

**Befund B2 (ohne Urteil):** Im durchsuchten Bestand hängt **kein** Ergebnis ausdrücklich an „ν im Kern“ gegen „ν auf den Richtungen“. Die Beschriftung ω/ω̄ von N und Gestalt von N hängen an Typ und Achsenvorzeichen (h3).

## Teil A/C (gerechnet): E₊, Vertauschung mit I, Spektren, Inhalt, |G|

Quelle: `k638_out.txt` (Python, numpy) und `k638b_out.txt` (Wolfram, exakt; sign(c) = ±1, alle vier Ladungen, beide Lesarten). Python und Wolfram stimmen in allen verglichenen Größen überein (keine Abweichung).

- **Bausteine (gerechnet):** R(e₈)² = −1, R(e₈) antisymmetrisch; **[G, R(e₈)] = 0 und [L(e₈), R(e₈)] = 0 auf ganz 𝕊** (nicht nur auf H_n); R(e₈) vertauscht mit ψ, P₀, P₃, P₃̄, su(3)_c. dim E₊ = 8 für beide sign(c): Kern 1, Richtungen 1, farbig 6.
- **A: ‖[Q, I]‖ = 0** für alle vier Ladungen und beide sign(c) (Python ≤ 1e-15; Wolfram exakt „True“); ebenso [A, I] = 0 mit A = Im Q (Q = ½ + iA, Re Q = ½).
- **Lesarten:** (2) Q mit äußerem i auf E₊; (1) Q_I = Re Q + I·Im Q = ½ + I·A (reeller Operator, A = Im Q reell antisymmetrisch). Weil [A, I] = 0, ist (Q_I − Q)·P_E = 0 (exakt): **beide Lesarten ergeben auf E₊ denselben Operator.** Außerhalb E₊ unterscheiden sie sich (ker Q_I ist für Q^R auf ganz ℂ⊗𝕊 4-dimensional, ker Q 2-dimensional).
- **Spektren auf E₊ (beide Lesarten, beide sign(c)):** Q^L_{±e₈}: {0, ⅓³, ⅔³, 1}; Q^R_{+e₈}: {⅓³, ⅔³, 1²} bei c > 0, {0², ⅓³, ⅔³} bei c < 0; Q^R_{−e₈}: umgekehrt.
- **Farbig:** auf E₊ liegen immer genau 3 Zustände in 3 mit q = ⅔ und 3 in 3̄ mit q = ⅓ (alle vier Ladungen, beide sign(c)); |G| = ½.

### Tabelle C: Inhalt auf E₊ je (Ladung, sign(c)), gleich in beiden Lesarten

Eine Generation = ν 1, e⁺ 1, u 3 (q = ⅔ im 3), d̄ 3 (q = ⅓ im 3̄).

| Ladung | sign(c) | neutral q = 0 | neutral q = 1 | 3, q = ⅔ | 3̄, q = ⅓ | = eine Generation |
|---|---|---|---|---|---|---|
| Q^L_{+e₈} | + | 1 | 1 | 3 | 3 | ja |
| Q^L_{+e₈} | − | 1 | 1 | 3 | 3 | ja |
| Q^L_{−e₈} | + | 1 | 1 | 3 | 3 | ja |
| Q^L_{−e₈} | − | 1 | 1 | 3 | 3 | ja |
| Q^R_{+e₈} | + | 0 | 2 | 3 | 3 | nein |
| Q^R_{+e₈} | − | 2 | 0 | 3 | 3 | nein |
| Q^R_{−e₈} | + | 2 | 0 | 3 | 3 | nein |
| Q^R_{−e₈} | − | 0 | 2 | 3 | 3 | nein |

### Lage der neutralen Zustände je Ladung (G-Eigenwert, ψ), nur die vier mit korrektem Inhalt

| Ladung | sign(c) | ν (q = 0): Block, \|G\|, ψ | e⁺ (q = 1): Block, \|G\|, ψ | ker Q ∩ E₊ (= ν): Dim, ψ |
|---|---|---|---|---|
| Q^L_{+e₈} | + | Richtungen, ½, ω | Kern, 3/2, 1 | 1, ω |
| Q^L_{−e₈} | + | Kern, 3/2, 1 | Richtungen, ½, ω | 1, 1 |
| Q^L_{+e₈} | − | Kern, 3/2, 1 | Richtungen, ½, ω̄ | 1, 1 |
| Q^L_{−e₈} | − | Richtungen, ½, ω̄ | Kern, 3/2, 1 | 1, ω̄ |

Die Paare (Q^L_{+e₈}, c > 0) und (Q^L_{−e₈}, c < 0) haben dieselbe Lage (ν auf den Richtungen, e⁺ im Kern), ebenso (Q^L_{−e₈}, c > 0) und (Q^L_{+e₈}, c < 0) (ν im Kern, e⁺ auf den Richtungen). ψ auf den Richtungen und
auf dem farbigen Block ist ω bei c > 0 und ω̄ bei c < 0, im Kern 1. Für Q^R: ker Q ∩ E₊ hat Dimension 0 (zwei e⁺) oder 2 mit ψ ∈ {1, ω} bzw. {1, ω̄} und gemischten |G|² = ¼ und 9/4.

## Tabelle D: (Typ, Achsenvorzeichen, sign(c)) × (Inhalt auf E₊ | ν bei |G| = | ψ auf N ∩ E₊ | ausgeschlossen durch | gesetzt oder hergeleitet)

| Typ | Achse | sign(c) | Inhalt auf E₊ | ν bei \|G\| = | ψ auf N ∩ E₊ | ausgeschlossen durch | gesetzt oder hergeleitet |
|---|---|---|---|---|---|---|---|
| L | +e₈ | + | Generation | ½ (Richtungen) | ω | – | Typ L: Konvention (H405, H406, CL:3710–3712; Stelle: offen/unbenutzt); +e₈: gesetzt (CT-003); ν in den Richtungen: nicht zugeordnet im Bestand (z1: N hat beide Komponenten; z3 Furey-Lesart ν ↔ e₇ auf 𝕆) |
| L | −e₈ | + | Generation | 3/2 (Kern) | 1 | – | Achsenvorzeichen gesetzt; ν im Kern: Lesart z5 ordnet dem Kern das geladene Lepton (e⁺ hier |G| = ½) zu, nicht ν |
| L | +e₈ | − | Generation | 3/2 (Kern) | 1 | – | dto. mit gekehrtem sign(c) (S6: c ≠ 0, Vorzeichen von c nicht festgelegt) |
| L | −e₈ | − | Generation | ½ (Richtungen) | ω̄ | – | dto. |
| R | +e₈ | + | 2 e⁺, kein ν | – | ker Q ∩ E₊ = 0 | Inhalt (E₊ trägt 0 ν) | Typ R: Konvention; hier durch den Inhalt auf E₊ nicht tragfähig (gerechnet) |
| R | −e₈ | + | 2 ν, kein e⁺ | ½ und 3/2 (je 1) | ω und 1 | Inhalt | dto. |
| R | +e₈ | − | 2 ν, kein e⁺ | ½ und 3/2 (je 1) | ω̄ und 1 | Inhalt | dto. |
| R | −e₈ | − | 2 e⁺, kein ν | – | 0 | Inhalt | dto. |

**Beobachtung (ohne Urteil):** Auf E₊ tragen genau die zwei Ladungen Q^L_{+e₈} und Q^L_{−e₈} (beide sign(c)) den Inhalt einer Generation; Q^R_{±e₈} nicht (zwei gleiche neutrale Zustände). Die Lesart z5
(geladenes Lepton ↔ Kern, 3 : 1) stimmt mit dem E₊-Befund überein für (L, +e₈, c > 0) und (L, −e₈, c < 0) (e⁺ im Kern mit |G| = 3/2, d̄ mit |G| = ½) und widerspricht ihm für (L, −e₈, c > 0) und (L, +e₈, c < 0).
Das Paar (sign(c), Achsenvorzeichen) bleibt die unabhängige Größe: Umkehr beider lässt die Lage fest; Umkehr nur eines der beiden vertauscht ν und e⁺ zwischen Kern und Richtungen. Im Bestand fand die Suche **keine** hergeleitete Zuordnung, die zwischen den zwei Lagen wählt; z5 ist eine nicht gewertete Lesart, z7 ordnet nur die Massenwurzel, nicht q.
