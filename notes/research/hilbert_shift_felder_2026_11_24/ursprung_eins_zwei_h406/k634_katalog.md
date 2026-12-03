# Katalog k634 (zu H406): Entstehung von Q und D_θ/G, Verbindungen der Hände

03.12.2026. Gehört zu `Vorab_H406.md`. Der Katalog führt **kein Urteil**. Abkürzungen: **H** = `notes/research/hilbert_shift_felder_2026_11_24/`,
**CL** = `sources/research/parts/v5-research-layers.tex`, **V490** = `sources/research/parts/v490-post-release-layers.tex`, **V4100** = `sources/research/parts/v4100-post-release-layers.tex`,
**LLM** = `notes/research/v4_10_0_r34_r47/llm/`. „gelesen“ = Wortlaut an der Stelle gelesen; „gerechnet“ = in `k634_out.txt` / `k634b_out.txt` nachgerechnet.
Der in der Vorab-Notiz genannte Pfad `llm/k76_test_h20.py` existiert nicht; das Skript liegt unter `LLM/k76_test_h20.py` (gelesen).

## Teil B1: Wie entsteht Q?

| Nr. | Stelle (Datei:Zeile) | Konstruktion | Wirkung (L, R, beide) |
|---|---|---|---|
| Q1 | V490:4752–4764 (r34 Konstruktion, gelesen); `LLM/k75_test_h19.py:2, 19–25` (gelesen) | Furey-Leiter α_a = ½(L_{e_a} + i L_{e₇e_a}), a = 4,5,6, auf ℂ⊗𝕆; N = Σ α_a†α_a, **Q = N/3**. Fermion-Relationen α² = 0, {α_a, α_b†} = δ_ab folgen aus den Clifford-Relationen der L_a (Rechnung k75, Abweichung ≤ 10⁻¹⁴; hier erneut Python und Wolfram exakt). | **Nur Linksmultiplikation** (L_{e_a}, L_{e₇e_a}); R tritt nicht auf. |
| Q2 | V490:4885 (r35.1(d), gelesen); `LLM/k76_test_h20.py:85–96` (gelesen) | Q = ½ − (i/6)L_{e₇} − (i/3)R_{e₇}. Gewonnen durch **Kleinste-Quadrate-Fit** des aus Q1 gewonnenen Q in der Basis {1, iL_{e₇}, iR_{e₇}} (Rest 2·10⁻¹⁶, Zeile 92). | Beide Hände, aber als Fit-Koeffizienten; Q selbst stammt aus der L-Leiter (Q1). |
| Q3 | V490:6438–6449 (r48 setting, gelesen) | 6Q = 3 − iL − 2iR, Sektoren P_s = ¼(1+ℓ iL)(1+r iR); die Sektoren sind durch die Vorzeichen (ℓ, r) von iL, iR auf ihnen gegeben. Äußere Einheit i; innere Einheit J = L_{e₇} wird nicht benutzt (Regel 7). | Beide (Eigenwert-Beschreibung). |
| Q4 | `formal/QSFormal/Ladungen.lean:14–17, 93–118` (gelesen) | Die vier Sektoren durch Vorzeichen (ℓ, r) von iL, iR beschrieben; „numerisch bestimmt in k75/k84; hier als Daten gesetzt“; 6Q = 3 − ℓ − 2r als Ganzzahl-Arithmetik; frameT: (ℓ, r) ↦ (−ℓ, −r). `conj_left_right` (r45): c L_{e₇} c = −R_{e₇}. | Beide (als Daten); Lean beweist weder die Leiter noch das Verhältnis 1 : 2. |
| Q5 | CL:12–40 (v5-r01.1, gelesen) | Anomalie-Auswahl aus 6Q = 3 − iL_{e₇} − 2iR_{e₇}; J ∈ {±iL, ±iR}. | Beide (Q3). |
| Q6 | V4100:1655–1661 (r13.1, gelesen), V4100:8672–8683 (r65, gelesen) | **Ladung auf 𝕊 ist Q_\* = Q^L_{e₈} = P₀(½ − (i/2)L_{e₈})P₀ + ⅔P₃ + ⅓P₃̄**, rückwärts gesucht (Kommutation mit ψ, su(3)_c, Q̄ = 1−Q, Spektrum {0,⅓,⅔,1}). Auf H_n steht **eine** Hand mit Gewicht ½, nicht 1 : 2. r65.4(a)–(c): zwei Typen Q^L_u und Q^R_u, „No criterion of H162 separates the types“; mit Q^R_u kommutieren die L_x auf den Leptonen, mit Q^L_u die R_x (r65.2). | Q^L: nur L; Q^R: nur R. Die Familie su(2) (R_{e₇}, R_{e₈}, R_{e₁₅}) liegt bei Q^L auf der **anderen** Hand. |
| Q7 | V4100 r65.3(a) (Z. 8708, gelesen) | Q^L_{e₇} auf 𝕆₀ ist die oktonionische Ladung Q₈ (Abweichung 0). | – |
| Q8 | `H/generationszahl_h138/Vorab_Notiz_H140_Kopien_als_Generationen.md:3–4, 12` (gelesen) | H140: Kopienladungen Q^(k) = ψ^k Q_S ψ^{−k} mit Q_S = Q(e₇) auf 𝕊; H140c sucht Q = α + βL_x + γR_x. | Beide, als Familie. |

## Teil B2: Wie entsteht D_θ / G?

| Nr. | Stelle | Konstruktion | Wirkung |
|---|---|---|---|
| G1 | CL:121 (v5-r04, H322/H247, gelesen); `H/zeit_feld_hc_h345/Ergebnis_H345_Zeit_Feld_HC.md:57–67` (gelesen) | D_θ = ∂₀ + Σ L(u_θ(e_i))∂_i + L(e₈)∂₈. Erzeuger G löst [X, L(e_i)] = L(e_{i+8}), [X, L(e₈)] = 0; Lösungen G + λ·1, antisymmetrisch nur G = −½L(e₈) − R(e₈) (gerechnet: Python 2·10⁻¹⁴, Wolfram x₁ = −½, x₂ = −1). | **Linksmultiplikation** in den Symbolen; **L und R** im Erzeuger (R durch die Verflechtung festgelegt, nicht eingesetzt). |
| G2 | `H/eingabe_halb_h288/Ergebnis_H288_Eingabe_Halb.md:21–40` (gelesen) | Teil B: die Verflechtung [G, L(e_i)] = L(e_i′), [G, L(e)] = 0 erzwingt in allen 28 nicht assoziativen Mustern (Dimension 8, 16, 32) in span{L(e), R(e)} eindeutig a = −½, b = −1. In Dimension 4 (assoziativ) ist nur a = −½ festgelegt. G = −L(e₈)(½ + J), J = L⁻¹R. | L-Verflechtung; die R-Gewichte folgen. |
| G3 | `H/hand_feldgleichung_h267/Ergebnis_H267_Hand_Feldgleichung.md:1–30` (gelesen) | T1: G = −3/2 L(e₈) auf dem Kern, +½ L(e₈) auf den Richtungen, Verhältnis −3 : +1. | – |
| G4 | `H/zeit_feld_hc_h345/…:40–46` (gelesen) | Urteil K5: „Die Hand von G ist die Hand der Feldgleichung (Linksmultiplikation), wie in H267“; gespiegelt Rechtsmultiplikation mit KGK. | L (Bestand), R (gespiegelt). |

## Teil B3: Stellen, die Q und D_θ/G aus derselben Wirkung oder demselben Objekt bauen

Gesucht ist eine Stelle im Bestand, an der **beide** aus einer Konstruktion stehen. Gefunden (Datei:Zeile):

1. **H334 Teil B** (`H/mechanismus_koide_reihe_h334/Erkundung_H334_Mechanismus_Koide_Reihe.md:42`, gelesen): Q(e₈) − ½ = (i/3)G, exakt. **Das ist eine Identität zwischen zwei getrennt definierten Operatoren**, keine gemeinsame Konstruktion; Q(e₈) ist die Q-Formel von r35.1(d) mit e₈ statt e₇ eingesetzt (k561c, `…/k561c_nachtrag_ladung.py:13–14`).
2. **r65.2, r65.4** (V4100:8672–8735, gelesen): Q^L (Ladung, Linksmultiplikation) neben der Familie R_x (Rechtsmultiplikation) auf H_n. Hier stehen Ladung und Familie auf **verschiedenen** Händen. Kein G, keine Feldgleichung.
3. **Sonst keine.** In v5-r01.1 (Q5), den Kantenströmen (H293/H295), der Chiralitätsauswahl, δ_CP (H325) und der Zeit-Einheit (H343/H404) kommen Q und D_θ nicht im selben Rechenweg vor. H343/H404 benutzen das abstrakte i der Ladung (k632_katalog A16, Z. 38, 76), nicht die Einheit als Operator.
4. **Nachträglich gefunden in dieser Rechnung (Teil A2, kein Bestandstext):** Die Q-Konstruktion Q1 (Furey-Leiter aus L allein) und die G-Verflechtung G1/G2 auf 𝕆 mit e = e₇ sind **dieselbe Gleichung**:
   - α_a ist Eigenoperator von ad_{G₈} mit G₈ := −½L(e₇) − R(e₇): [G₈, α_a] = +iα_a (a = 4,5,6; Python und Wolfram exakt). Die Partner der Leiter (e_a, e₇e_a) sind die Partner der Verflechtung [X, L(e_a)] = L(e_a′).
   - Nach Schur auf dem irreduziblen Fock-Raum (8-dim) folgt G₈ = −i(N − 3/2), also **Q = N/3 = ½ − (i/3)G₈** (Rest 0, Wolfram exakt `G8 == -i(N-3/2): True`).
   - Die Verflechtung auf 𝕆 mit dem Partner e_a e₇ (Reihenfolge wie e_{i+8} = e_i e₈ auf 𝕊) gibt X = −½L(e₇) − R(e₇) (Python, Wolfram; Rest 10⁻¹⁵); mit dem Partner e₇ e_a (Reihenfolge der Leiter) das Vorzeichen +. Die Reihenfolge der Partner entspricht i ↔ −i, also Q ↔ 1 − Q (r34.1(d)); das Gewichtsverhältnis L : R = 1 : 2 ist in beiden Reihenfolgen gleich.
   - Spiegel: die Leiter aus R allein gibt N_R = 3/2 − (i/2)R − iL, also Q'_Kc (3 − iR − 2iL)/6, und die Verflechtung mit R gibt K G K-artig L : R = 2 : 1.
   - Auf 𝕊 ist die Zählung nicht übertragbar: die 15 L(e_i) erfüllen keine Clifford-Relationen, G hat dort die Spektrum ±3/2 (×2), ±½ (×14), nicht ±7/2; Q(e₈) hat auf ℂ⊗𝕊 die Dimensionen 1, 7, 7, 1 (gerechnet), der Bestand Q_\* dagegen 2, 6, 6, 2.
   - Diese Aussage steht nirgends im Bestand (Suche nach „N =“, „Leiter“, „number operator“ in CL, V490, V4100, Notizen: Treffer nur r34, k75, k76, Ladungen.lean ohne Bezug zu G).

## Teil B4: Wird Q(e₈) außerhalb von H334 und H405 benutzt?

Treffer der Suche nach `Q(e_8)`, `Q(e8)`, `Q(e₈)` (Datei:Zeile):

| Fundstelle | Benutzung |
|---|---|
| CL:1568–1569 (v5-r04.26, gelesen) und `notes/research/v5_r04_hc_zeit_spiegel/rounds/v5_r04_round.tex:637–638` | **Berichtigung** zu H334: Q(e₈) hat das Spektrum von Q_\*, vertauscht mit ihm, stimmt aber nur auf dem Kern überein; „Charge = ½ ± H/3 holds for Q(e₈), not for Q_\*“. |
| `wiki/Forschungsstand.md:5, 615`, `wiki/Offene-Probleme.md:17` | Wiedergabe von H405 / H334. |
| `notes/research/Seed_Liste.md:38, 117` | S5 und Fortschreibung. |
| `paper/preprint-de/sections/d-aenderungen.tex:154` | Erwähnung der Berichtigung. |
| `H/s6_s7_eine_wahl_h404/k632_katalog.md:38, 76` (A16) | H404-Katalog führt die H334-Aussage mit abstraktem i. |
| `H/hand_konvention_h405/*` | H405. |
| `H/mechanismus_koide_reihe_h334/*` | Ursprung. |

Außerhalb von H334/H405 gibt es **keine Rechnung, die Q(e₈) benutzt**; alle Treffer sind Wiedergaben, Einordnungen oder die Berichtigung, dass Q(e₈) nicht der Ladungsoperator des Bestands ist. Der Ladungsoperator auf 𝕊 ist Q_\* = Q^L_{e₈} (Q6) mit einer Hand und Gewicht ½; auf 𝕆 ist es Q(e₇) (Q1–Q5). Q(e₇), als Operator auf 𝕊 mit der vollen Sedenionen-Multiplikation (Q8, H140), ist ein dritter Operator: [Q(e₇)_𝕊, G] = 1,49 (gerechnet).

## Teil B5: Bestandsabbildung 𝕆 → 𝕊 mit e₇ ↦ e₈

Gerechnet (`k634_out.txt`, Teil B-Hilfsrechnung):
- **Cayley-Dickson-Einbettung** ι: a ↦ (a, 0) ist ein Algebra-Homomorphismus (gerechnet) und erhält die Hand: L_𝕊(ι e₇)ι = ιL_𝕆(e₇), ebenso R (Rest 0). Aber ι(e₇) = e₇, **nicht** e₈. a ↦ (0, a) ist kein Homomorphismus.
- **Automorphismus von 𝕊 mit e₇ ↦ e₈:** Der Stabilisator in Der(𝕊) (Dimension 14 = g₂) hat Dimension 8 für e₇, e₁, e₉, e₁₅ und 14 für e₈. Aut(𝕊) = G₂ × S₃ (Standardaussage, hier nicht im Bestand nachgelesen; ψ aus r84.6): ein Automorphismus e₇ ↦ e₈ verlangte gleiche Stabilisatordimension. **Es gibt keinen.** e₈ ist G₂-fest, e₇ nicht.
- **Einbettung 𝕆 → 𝕊 mit e₇ ↦ e₈:** e₈ liegt in alternativen 8-dimensionalen Unteralgebren (z. B. ⟨e₈, e₁, e₂⟩, 84 von 91 Paaren aus e₈ und zwei weiteren Basiseinheiten erzeugen Dimension 8, alternativ in 30 Proben je); solche Unteralgebren sind abstrakt Oktonionen, aber **nicht** 𝕆₀ und **nicht** mit der Farbe des Bestands verträglich geprüft (die Farbe su(3) ist dort der Stabilisator von e₇ bzw. su(3)_c aus r13; Verträglichkeit mit den e₈-Unteralgebren hier nicht gerechnet). Ein Bestandstext, der so eine Einbettung benennt und Q(e₇) darauf überträgt, wurde nicht gefunden. Wer e₈ in einer solchen Unteralgebra als „e₇“ liest, bekommt eine neue Konstruktion, nicht eine des Bestands.
- Q(e₇) und Q(e₈) sind keine Bilder voneinander unter einer Bestandsabbildung. Gerechnet: |Q(e₇)_𝕊 − Q(e₈)| = 1,33.
- Der Bestand benutzt die Verdopplung außerdem so: V4100 r14.4 (Z. 1849–1851, gelesen) „The naive Cayley–Dickson embedding preserves colour but not charge.“ (für ℂ⊗𝕊 → ℂ⊗ℍ⊗𝕆 unter Q_\*).

## Teil D: Tabelle Weg × (Betrag 1 : 2 erzwungen? | Hand verbunden? | durch welche Konstruktion? | gesetzt/hergeleitet?)

„Betrag“ = das Betragsverhältnis |α + β| : |α − β| = 3 : 1 und damit {1 : 2, 2 : 1}. Kein Urteil.

| Weg | Betrag 1 : 2 erzwungen? | Hand verbunden? | Konstruktion | gesetzt / hergeleitet |
|---|---|---|---|---|
| (1) A: Familie αL + βR, Q-Spektrum 0,⅓,⅔,1 mit 1,3,3,1 (𝕆, e₇) | ja: {1:2, 2:1}, Punkte (±1, ±2), (±2, ±1) (Raster und Wolfram symbolisch) | nein: beide Reihenfolgen gleichberechtigt | Eigenwerte ±i(α+β) auf span{1,e}, ±i(α−β) auf e^⊥ | hergeleitet (Betrag); Reihenfolge offen |
| (2) A: Familie, Kern : Richtungen = 3 : 1 für −(αL(e₈)+βR(e₈)) auf 𝕊 | ja: Geraden β = 2α und α = 2β (Betrag); vorzeichenbehaftet −3 : +1 nur β = 2α | durch das Vorzeichen −3 : +1 bezüglich L nur die Reihenfolge 1 : 2, aber „bezüglich L“ ist die Hand der Gleichung | c_Kern = −(α+β), c_Dir = −(α−β) | hergeleitet |
| (3) Beide Mengen gleich (Betrag, bis auf Skala) | ja; Q fixiert zusätzlich die Skala |α+β| = 3, die Richtungsbedingung nur das Verhältnis | dieselbe Aufspaltung span{1,e} gegen e^⊥ (1/6-Faktor in Q, Gewicht ½ in G) | hergeleitet |
| (4) Identität Q(e) = ½ − (i/3)·½L(e)(1 + 2J_e) | ja (Spezialfall) | nein (algebraisch, für jedes e) | J_e = L⁻¹R, Eigenwerte +1/−1; (½ + J) hat 3/2, −½ | hergeleitet (Identität) |
| (5) Q auf 𝕆: Furey-Leiter (Q1) | Verhältnis folgt aus N = Σα†α mit L-Leiter (3 Moden), nachträglich nachgerechnet: N = 3/2 − (i/2)L − iR | Hand von Q = Hand der Leiter = Links | α_a = ½(L_a + iL_{e₇e_a}) | hergeleitet (Q aus L-Leiter); die Wahl „L-Leiter statt R-Leiter“ ist gesetzt (gespiegelt N_R gibt Q'_Kc) |
| (6) G auf 𝕆 und 𝕊: Verflechtung [X, L(e_i)] = L(e_i′) (H288, H345) | ja (H288: alle 28 nicht assoziativen Muster, a = −½, b = −1) | Hand von G = Hand der verflochtenen Operatoren (L) | Verflechtung | hergeleitet (Betrag und Gewichte); L statt R gesetzt (Spiegel K) |
| (7) Nachträglich: Q(e₇) = ½ − (i/3)G₈ mit G₈ = Verflechtungs-Erzeuger auf 𝕆, Schur auf Fock-Raum | ja | **ja, innerhalb von 𝕆**: dieselbe Gleichung [X, L(e_a)] = L(e_a′) liefert Leiter und Erzeuger; beide mit L | α_a ist Eigenoperator von ad G₈ | hergeleitet (Python, Wolfram); nicht im Bestand; die Linksbindung L ist in beiden gesetzt |
| (8) H334: Q(e₈) − ½ = (i/3)G auf 𝕊 | ja | nur als Identität zweier getrennter Definitionen; Q(e₈) ist nicht der Ladungsoperator (Q_\* ≠ Q(e₈)) | Einsetzen e₇ → e₈ in die Q-Formel | Identität exakt; Übertragung e₇ → e₈ gesetzt (H334-Erkundung) |
| (9) Bestandsabbildung 𝕆 → 𝕊 mit e₇ ↦ e₈ | – | nein: ι erhält die Hand, aber e₇ ↦ e₇; kein Automorphismus e₇ ↦ e₈ (Stabilisator 8 gegen 14) | – | nicht vorhanden |
| (10) Q_\* auf 𝕊 (r13.1, r65) | nein: Gewicht ½, eine Hand, auf H_n | nein; Q^L, Q^R beide zulässig, „no criterion separates“ | rückwärts gesucht | gesetzt (Achse e₈, Typ L oder R) |
| (11) Q(e₇) als Polynom in G, L(e₈), R(e₈) (C(2)) | – | nein: Algebra {G, L8, R8} hat Dimension 4 (kommutativ), L(e₇)_𝕊, R(e₇)_𝕊 liegen nicht darin (Rang 4 → 5) | – | Antwort: nein |
| (12) Q(e₇) in Algebra {G, L(e_i)} (𝕊) | – | **nicht auswertbar**: die Algebra ist ganz M₁₆(ℝ) (Dim 256); L(e₇) ab Grad 1, R(e₇) ab Grad 2; ebenso {G, R(e_i)}, nur L, nur R | – | trivial, bestimmt keine Hand |
| (13) Ergebnisse mit Q(e₇), die sich unter reiner Q-Spiegelung ändern (C(1)) | – | die anomaliefreie J-Wahl vertauscht L ↔ R; Ladungspaare und Koeffizienten bleiben; D_θ geht in keine solche Rechnung ein | – | siehe C(1) in `k634_out.txt` |

## Grenzen
- Katalog: Suche über `sources/research/parts/`, `notes/research/`, `formal/`, `wiki/`, `paper/` mit `grep`; nicht jede Fundstelle im Kontext neu gelesen (siehe „gelesen/gerechnet“). Andere Bezeichnungen (z. B. „Ladungsoperator“, „Charge“ ohne Formel) wurden nur stichprobenartig gelesen.
- B5: Die Suche nach Einbettungen 𝕆 → 𝕊 mit e₇ ↦ e₈ ist auf Paare von Basiseinheiten (e₈, e_i, e_j) beschränkt; Unteralgebren aus nicht-Basis-Einheiten wurden nicht erschöpft. Der Ausschluss eines Automorphismus stützt sich auf die Stabilisatordimension in Der(𝕊) (gerechnet) und Aut(𝕊)⁰ = G₂ (Annahme).
- (7) ist eine Rechnung dieser Sitzung, nicht im Bestand; sie ist nachträglich (nicht blind).
