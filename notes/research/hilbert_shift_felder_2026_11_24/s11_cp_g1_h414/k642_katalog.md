# Katalog k642 (Teil B zu H414, blind): Antilineare Abbildungen im Bestand, Re-Sektor = c = 0 oder q = 0, Träger des neutralen Felds

04.12.2026. Gehört zu `Vorab_H414.md` (ea3aa24), Teil B. Reine Bestandsaufnahme, **kein Urteil**. `HSF/` = `notes/research/hilbert_shift_felder_2026_11_24/`,
`V48/` = `notes/research/v4_8_0_r03_r12/llm/`. Zeilen sind die des Stands dieses Zweigs (nach ea3aa24). Die Rechnung zu den Zeilen steht in `k642_out.txt`, `k642b_out.txt`.

## Suche und Umfang
- Gelesen (mit Umgebung): `V48/Vorab_Notiz_H8…md`, `V48/Ergebnis_H8…md`, `V48/k22`–`k26`; `HSF/setzungen_k262/README.md`, `k262_setzungen.py`; `HSF/mischung/README.md`, `k256_…py`;
  `HSF/zeitrichtung_dtheta_h327/Ergebnis_H327…md`, `k554_test_h327.py`; `HSF/s6_s7_eine_wahl_h404/k632_katalog.md`, `Ergebnis_H404.md`; `HSF/kern_hc_halb_h380/Ergebnis_H380.md`;
  `HSF/z2_w_gemeinsam_h385/Ergebnis_H385.md`; `HSF/delta_h168`, `delta_h169`, `delta_h170` (Ergebnisse); `HSF/ladungserhaltung_ct003_h409/Ergebnis_H409.md`, `k637_test_h409.py`;
  `HSF/lepton_im_kern_h411/Ergebnis_H411.md`; `HSF/s3_s11_rand_h413/k641_katalog.md`, `k641_test_h413.py`; `HSF/generation_bildraum_h341/k568_test_h341.py` (Automorphismen).
- Gesucht (rg, ohne Zählung der Wiederholungen in Wiki und Companion-Kopien): „antilinear“, „Cayley–Dickson-Involution“, „z̄“, „Konjugation“, „Zeitumkehr“, „Ladungskonjugation“, „CP“ in `HSF/`, `V48/`.
- **Nicht gelesen:** siehe letzter Abschnitt.

## A. Antilineare Abbildungen

Spalte „Status“: **Symmetrie** = hergeleitete Symmetrie einer Gleichung; **Lesart** = als Bedeutung gesetzt; **Struktur** = Baustein ohne dynamische Rolle.

| Nr. | Abbildung | Stelle (Datei:Zeile) | Wirkt auf | antilinear bezüglich | Status laut Stelle |
|---|---|---|---|---|---|
| A1 | Cayley–Dickson-Involution auf 𝕆, p + qℓ ↦ p − qℓ (e₁,e₂,e₃ fest, e₄…e₇ negiert); auf dem Triplett z ↦ X z̄, X = −1 | `V48/Vorab_Notiz_H8_CP_Cayley_Dickson.md:8–11`; `V48/k25_test_h7.py:57–69` (K20.2); `V48/k26_test_h8.py` (X = −1) | Generationen-Triplett (e₄,e₅,e₆) mit komplexer Struktur L(e₇); Basis = vorzeichenfreier Triolen-Lift (g₃ zyklisch) | L(e₇) (Ladungsrichtung e₇) | **Struktur, als CP gelesen.** Hypothese H8 „CP der Neutrinos = Cayley–Dickson-Involution“; Urteil „Spannung“ (`V48/Ergebnis_H8…md`, Status). Keine Herleitung als Symmetrie einer Feldgleichung. |
| A2 | C = diag(1⁸, −1⁸) (x₈…x₁₅ gespiegelt), = Cayley–Dickson-Involution auf 𝕊 mit ℓ = e₈ | `HSF/zeitrichtung_dtheta_h327/k554_test_h327.py` (Z. „C = np.diag“, Teil C); `Ergebnis_H327…md:39–49` | Felder auf 𝕊; Kopien: θ ↦ −θ | R(e₈), L(e₈) (C R(e₈) C = −R(e₈)); L(e₇) linear | **Symmetrie** der Feldgleichung D_θ (zwei der vier Symmetrien, je mit Koordinatenspiegelung). |
| A3 | Spiegelung aller Koordinaten x ↦ −x mit c ↦ −c (Z = 1) | `Ergebnis_H327…md:39–49`; `k554_test_h327.py` Teil C | Argument der Felder, Komponenten unverändert | nur über S6-Label i = sign(c)·R(e₈) | **Symmetrie**; „antilinear“ nur durch die Bindung i ↔ sign(c) (H404). |
| A4 | C mit x₈ ↦ −x₈, θ ↦ −θ, G ↦ −G, c ↦ −c; und C mit x₀…x₇ gespiegelt, θ ↦ −θ, G ↦ −G, c fest | `Ergebnis_H327…md:39–49` | wie A2 | siehe `k642_out.txt` Teil C (S6: erstere linear, letztere antilinear; fest R(e₈): beide antilinear) | **Symmetrie**. |
| A5 | K₀ (Konjugation von 𝕊) | `k554_test_h327.py` (K0-Kontrolle: K₀ L(a) K₀ = R(ā)); `Ergebnis_H327…md:17, 49` | – | – | **keine Symmetrie** (macht aus links rechts). |
| A6 | K ∘ S₀ = Oktonion-Konjugation ∘ Kopienspiegelung | `HSF/mischung/README.md:6, 31, 39`; `k256_restsymmetrie_mischung.py` Teil (e) | V_w = ⟨1, w f₀, w f₀⊥⟩, Kopienbasis g_k | linear auf V_w (reelle Spiegelung); K allein ist Antiautomorphismus | **Struktur/Lesart:** „TM1 hält genau K∘S₀“; Neutrinos „würden K∘S₀ achten“ (Z. 39, Konjunktiv). |
| A7 | Ungerade Elemente der S₄ aus k260 (24 Elemente (R, M)): auf s linear, auf v mit −A, d. h. auf z = s + iv antilinear (Ladungskonjugationen) | `HSF/setzungen_k262/README.md:22–23, 38–39`; `k262_setzungen.py` (Teil 1, Z. 36–55) | Träger z_k = s_k + i v_k (Platz k, Kopie ρᵏe₇) | i von z (Ladungsrichtung) | **Struktur** (Gruppe aus k260); in Lesart A (H131) für Neutrinos benutzt, ergibt J = 0 (README:24–26). |
| A8 | Tausch J_B = i·z̄ (Frame-Tausch) = L8·C auf dem Kern | `HSF/z2_w_gemeinsam_h385/Ergebnis_H385.md:8, 24, 30` | Kern span{1, e₈} | i := L(e₈) (B6) | **Struktur/Lesart**; „nur eine Seite“, „nicht definiert“ auf Spinor- und Skalarmoden (r83). |
| A9 | Zeitumkehr C (auf dem Kern diag(1,−1)); zweite Zeitumkehr X_T | `HSF/kern_hc_halb_h380/Ergebnis_H380.md:6–17` | Kern; HC der Ablesung | – | **Struktur**: K = ⅔ ⇔ Kern fair unter C; „der Bestand erzwingt diese Fairness aber nicht“. |
| A10 | Zeitumkehr unter S6: i = sign(c)·R(e₈) (äußeres i an die Uhr gebunden) | `HSF/s6_s7_eine_wahl_h404/Ergebnis_H404.md:14–19`; `k632_katalog.md` A2, A6; `HSF/ladungserhaltung_ct003_h409/Ergebnis_H409.md` (Weggabel: „Konjugation des äußeren i bei fester Uhr“ nicht geprüft) | Ein-Teilchen-Raum | Definition der Einheit | **hergeleitet** aus S6 (c ≠ 0, Fluss von c·G); S6 selbst gesetzt. |
| A11 | Konjugation des äußeren i auf Q: Q̄ = 1 − Q; Q^L_{−e₈} = conj(Q^L_{+e₈}) | `HSF/ladungserhaltung_ct003_h409/Ergebnis_H409.md:19–20, 48`; `k637_test_h409.py` (Z. 31–33 REF) | ℂ⊗𝕊 | äußeres i | **Konvention** („Qbar eintragsweise Konjugation“); Bit „Vorzeichen der Achse“ offen (H409/H410). |
| A12 | Ladungskonjugation als Real-/Imaginärteil derselben Form (σ-Parität: c = 0 gerade, c = 1 ungerade) | `HSF/delta_h169/Ergebnis_H169…md:1–10`; `delta_h170/Ergebnis_H170…md:34`; `delta_h168/Ergebnis_H168…md:22–24` | Spin-1-Term der quadratischen Form; Massenwurzeln | σ = Konjugation in der Familie 1 + c·e₇ | **Lesart** unter H99 („neutral heißt c = 0, geladen heißt c = 1“, H168:24). Betrifft Formen, keine Zustände (H411:32). |

Fehlend im Bestand (gesucht, nicht gefunden): eine Stelle, die A1 oder A7 als **Symmetrie der Feldgleichung** herleitet; eine Stelle, die die Wirkung einer H327-Symmetrie auf den
Träger z_k (Platzbasis) oder auf N̂ ausrechnet; eine Stelle, die A1 mit den Symmetrien aus H327 vergleicht. (`k641_katalog.md` Abschnitt 3 stellt fest: „keine Stelle ... CP als Einschränkung auf N̂ operationalisiert“.)

## B. Wo der Re-Sektor mit c = 0 oder q = 0 verknüpft ist

**Befund zur Begrifflichkeit (wichtig für H414):** Im Bestand stehen zwei verschiedene „c“.
1. **c der Ladungsmischung** in der Familie 1 + c·e₇ (H168/H169/H170): c = 0 neutral, c = 1 geladen. Dort ist „Re-Sektor = c = 0“ Lesart (H99).
2. **c der Rate** in D_θ f + c·G f = 0 (H327, S6, H343, H404): „c ist frei, auch c = 0“ (`Ergebnis_H327…md:34`); S6 verlangt c ≠ 0.
Eine Zusammenführung beider c steht in den gelesenen Stellen nicht. Die Vorab-Notiz benutzt „c = 0“ für beides.

| Nr. | Stelle | Wortlaut / Inhalt | Status |
|---|---|---|---|
| B1 | `HSF/delta_h168/Ergebnis_H168…md:22–24, 46` | „Lesart: neutral heißt c = 0, geladen heißt c = 1.“ Neutrino- und Lepton-Phase aus H99, „für die es bisher keine Herleitung gab“. Tabelle Z. 46: „warum c = 0 und 1“ offen. | **Lesart** (Ladungsmischung c) |
| B2 | `HSF/delta_h169/Ergebnis_H169…md:1–10` | c = 0 und c = ±1 sind die Fälle fester σ-Parität (gerade/ungerade); der Projektor erzwingt c = 1 nicht (widerlegt). | hergeleitet für die Parität; die Zuordnung neutral ↔ c = 0 bleibt Lesart |
| B3 | `HSF/delta_h170/Ergebnis_H170…md:34` | Realteil der holomorphen Form = neutraler Term (c = 0), Imaginärteil = geladener (c = 1). | Lesart (Form), keine Zustände |
| B4 | `HSF/lepton_im_kern_h411/Ergebnis_H411.md:32, 35` | „Real- und Imaginärteil bezüglich I liegen stets im selben q-Eigenraum. Die Lesart ‚neutral = Realteil, geladen = Imaginärteil‘ (H99, H168–H170) betrifft Massenwurzeln und quadratische Formen, keine Ladungszustände auf E₊.“ „Die Kopplung Sektor ↔ Re/Im ist Lesart unter H99.“ | Lesart |
| B5 | `HSF/ladungserhaltung_ct003_h409/Ergebnis_H409.md:19–25` | Neutralität q = 0: auf dem neutralen Block ist jede der 16 Ladungslösungen = Q^L_{±e₈}, Q^R_{±e₈}; Ladungsachse e₈. | **hergeleitet** unter S6 und „Ladungserhaltung ist Grundsatz“ (Abgrenzung der Vorab-Notiz H409) |
| B6 | `HSF/vorzeichenbit_s6_h410/` (Ergebnis) | geladenes Lepton im Kern (CT-003 auf ein Bit verkleinert) | gesetzt (Bit) |
| B7 | `AGENTS.md` (Namen der Frames und Sektoren) | Re-Sektor = neutrale Leptonen, c = 0; Im-Sektor c = 1, „nur für Leptonen und als Lesart unter H99“ | Namensregel/Lesart |
| B8 | `HSF/zeitrichtung_dtheta_h327/Ergebnis_H327…md:34` | c (Rate) „ist frei, auch c = 0“ | – |
| B9 | `HSF/s3_s11_rand_h413/k641_katalog.md` Abschnitt 3 | Bedingungen an Phasen von N̂: „Keine Stelle gefunden, die ‚Majorana: komplex-symmetrisch‘ als allgemeinere Form durchrechnet.“ | – |

## C. Träger des neutralen Felds

| Nr. | Stelle | Festlegung | Status |
|---|---|---|---|
| C1 | `HSF/setzungen_k262/README.md:4, 22–23, 38–43, 49, 54` | Träger s (Realteil, ohne Ladungsrichtung) statt z = s + iv; Lesart B. „Offen blieb, ob die Algebra den Träger festlegt“ (Z. 54); „Gesetzt bleibt: … der Träger (z oder s)“ (Z. 49). Begründung nur: „Ein Majorana-Neutrino ist ungeladen, das spricht für s“ (Z. 54). | **gesetzt** (Setzung wie Lesart A) |
| C2 | `HSF/mischung_h173/Ergebnis_H173…md:14, 25` | N = Ein-Feld-Form mit reellem Triplett s; „eine Setzung, keine Herleitung“. | **gesetzt** (S11) |
| C3 | `HSF/s3_s11_rand_h413/k641_katalog.md:Abschnitt 1` | S11 „N̂ reell“ in zwei Rollen R1 (Zweig), R2 (Form); „Nicht gefunden: eine Stelle, die die reelle Form aus einem anderen Eintrag ableitet.“ | gesetzt |
| C4 | `HSF/konfigurationen_k374/Ergebnis…md:61` (laut `k641_katalog.md`) | „Neutrinos: reelle Form auf s, nicht zirkulant“ | Aufbau |
| C5 | `V48/k26_test_h8.py` | H8: Triplett (e₄,e₅,e₆) mit komplexer Struktur L(e₇); Majorana-m mit hᵀ m h = m und Xᵀ m X = m*, X = −1. | Hypothese H8 |

Die zwei Träger (C1 gegen C5) sind in k262 als „zwei Träger derselben Gruppe“ bezeichnet (`k262 README:43`); eine explizite Abbildung zwischen dem 𝕆-Triplett von H8 und dem Albert-Träger von k262 steht nicht im Bestand. `k642_out.txt` (Abschnitt H8-Träger) rechnet nur die Gruppenidentität (g₃, h) ↔ (T, A).

## D. Zuordnung Platzbasis ↔ Generationen-Träger, die k642 benutzt (nicht vom Bestand ausgerechnet, sondern aus den Skripten abgelesen)
- **Platzbasis** = die Basis von k262/k368/k641: T = [[0,0,1],[−1,0,0],[0,−1,0]] (ℤ₃ der geladenen Leptonen), A = [[0,0,−1],[0,1,0],[−1,0,0]] (ungerade ℤ₂), N̂ = {{f,b,c},{b,d,−b},{c,−b,f}}.
- **Träger:** k262 (`k262_setzungen.py` Z. 21–60): Platz k = Schlitz pos[k] der Albert-Matrix, z_k = s_k + i v_k mit s_k Skalaranteil und v_k Anteil längs ρᵏe₇ (Ladungsrichtung der Kopie k, ρ = Drehung (eᵢ, eᵢ₊₈) um 2π/3).
- T und A sind Elemente der k262-Gruppe: T = (R#17, M = ρ), A = (R#21, M = refl·ρ), refl = C (Rechnung `k642_out.txt`). Damit ist A = C ∘ (Kopienverschiebung ρ) ∘ Würfeldrehung R#21 auf dem Träger, nicht C selbst.
- Kopien ↔ Plätze: π = id („Kopie = Generation“, H265 `HSF/kopie_generation_h265/Ergebnis…md`, nicht erneut geprüft).
- Für H8 wurde die Basis des vorzeichenfreien Triolen-Lifts (lifts3[3], g₃ zyklisch) benutzt; sie geht aus der k262-Platzbasis durch eine Vorzeichen-Diagonalmatrix D = diag(−1,1,−1) hervor, wobei A_k262 = ±h für ein TM1-h (`k642_out.txt`).

## Nicht gelesen
- `V48/Ergebnis_H1…H13` außer H8; `training/` unter `V48`.
- H131 (`mischung_h131/`), H128/k283 (nur als Bibliothek geladen), H258/k475 (Zuordnung Ort → Kopie), H255, H260 (k260-Gruppe selbst).
- Companion-Text (`sources/research/parts/*.tex`), `paper/`, `wiki/`: nicht durchsucht; Treffer dort sind laut den Katalogen k632/k641 Wiedergaben der oben genannten Stellen.
- H343/H345 (Uhr, Erzeuger) nur über `k632_katalog.md`; H328 (Spiegel) nur über `k632_katalog.md` A14.
- Ob ein Fundort die beiden „c“ (Ladungsmischung und Rate) gleichsetzt: nur die hier genannten Dateien durchsucht, keine Volltextsuche über das ganze Repo.
