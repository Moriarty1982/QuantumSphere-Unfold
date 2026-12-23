# Vorab-Notiz H638: Die Zählung der Kopien im Turm als Satz

**Stand:** 23.12.2026, vor Beweisprüfung, Lean-Bau, Literatursuche und Nachrechnung festgelegt. Wahl des Autors vom 23.12.2026
auf der Karte nach H637: „Zählung im Turm beweisen“ (Beweis der Zählung 3, 15, 255 als Satz, untere Stufen in Lean, Literatur).
Nummern: H638, k913 (gegen main 7b31064 und alle entfernten Zweige geprüft, keine offenen PRs), Runde voraussichtlich v5-r155.
Modell: Claude Fable 5.2 (Cloud-Thread) für Satz, Beweis, Kriterien und Urteil; Bestandssuche, Lean-Datei, Literatursuche,
Nachrechnung und Buchführung durch Subagenten (Sonnet) und Wolfram.

**Blindheit (offen gesagt):** überwiegend nicht blind. Der Satz und die Beweisidee stehen seit H637 fest (dort S1 bis S6 als
Handrechnung, in k912 nachgerechnet); die Zahlen 3, 15, 255, 65 535 und 3, 9, 81, 6561 sind bekannt, ebenso dass alle
vorhergesagten Geraden für n = 4 bis 7 abgeschlossen sind und dass genau die mit r = R oktonionisch sind. Der Beweis ist vor
dieser Notiz von Hand durchgegangen worden. Blind sind: ob die Lean-Datei im vorgesehenen Umfang baut (b), die exakte Lösung
des Gleichungssystems für n = 6 über ℂ (c3), die Suche auf Stufe n = 7 (c4), die Kommutanten-Dimension (c6) und das Ergebnis
der Literatursuche (d).

**Angehaltener Strang:** keiner berührt. Der Test betrifft die reine Algebra hinter der Zahl der Kopien (H138, H637), nicht die
angehaltene „Lage der Generationen“.

## Frage

H637 hat gezählt: Auf der Stufe HS(n) gibt es 4^R − 1 abgeschlossene Kopien O_v mit R = 2^(n−4), davon 3^R oktonionisch. Das
stand dort als Handrechnung mit Nachrechnung bis n = 7. Hier soll es ein Satz mit Beweis für alle n ≥ 4 werden, die unteren
Stufen sollen in Lean geprüft werden, und es soll nachgesehen werden, ob der Satz in der Literatur schon steht.

## Vorwissen geprüft

- **H138** (`notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/`): „Eine Kopie ist eine unitale, G₂-stabile,
  achtdimensionale Unteralgebra. G₂-Stabilität und Unitalität zwingen die Form O_v“ (Vorab-Notiz, Zeile 26; die erzwungene Form
  ist behauptet, nicht ausgeführt). 𝕊: Abschluss ⇔ t₂(3t₁² − t₂²) = 0 ⇔ Im z³ = 0, drei Geraden; exakt in Wolfram mit kurzer
  Handbegründung. HS(5): 15, davon 9, exakt gelöst, kein Strukturbeweis. HS(6): ≥ 207, ≥ 79, nur Suche.
- **H130/k259** (`…/drei_kopien_k259/`): unter su(3) allein fünf abgeschlossene Teilräume in 𝕊, drei oktonionisch (Reduce).
- **H237:** 15 achtdimensionale Basis-Unteralgebren von 𝕊, 8 oktonionisch, 7 Quasi-Oktonionen (Aufzählung; die meisten sind
  nicht G₂-stabil). **H241:** ℤ₃-Regel k₁ + k₂ + k₃ ≡ 0. **H477:** drei Kopien ab ℍ. **H586:** ℍ ⊕ ℍ·l abgeschlossen für ein
  Kontinuum von l (ohne G₂-Stabilität). **H591:** `formal/QSFormal/Sedenion.lean`, Kern-`decide`, ohne Mathlib.
- **H637** (`notes/research/hc_klassen_kopien_h637/`, Runde v5-r154): Strukturformel e_{8j+1}·e_{8k+2} =
  (−1)^(Bits in j ODER k)·e_{8(j XOR k)+3} für n = 4 bis 8, Richtungsalgebra = multikomplexe Zahlen mit Gesamtkonjugation,
  Zählung 4^R − 1 und 3^R, λ² = R/r, HS(6): 255 = 12 + 54 + 108 + 81, alle bis n = 7 direkt nachgerechnet. Der Kern von HS(6)
  wurde dort als Zusatz angesehen und ausdrücklich nicht mitgezählt.
- **Automorphismen im Bestand:** Aut(𝕊) = G₂ × S₃ aus der Literatur übernommen, nicht neu bewiesen (`…/hs4/README.md` „Brown
  1967“; `…/sedenion_symmetrien_k384/`; v480-Schicht mit Gillard und Gresnigt). k254b: genau sechs Automorphismen von 𝕊
  vertauschen mit G₂, sie vertauschen die drei Kopien. `…/hs4/README.md` nennt Eakin–Sathaye („jede weitere Verdopplung ein
  weiteres S₃“) ohne bibliographische Angabe und ohne Nachrechnung.
- **Externe Sedenionen-Arbeiten** (`notes/research/sedenion_abgleich_externe_paper_2026_12_12/`): Tang und Tang 2024 (drei
  Oktonion-Unteralgebren von 𝕊), Gillard und Gresnigt 2019 (drei ℂ ⊗ 𝕆 in ℂ ⊗ 𝕊). Keine Klassifikation höherer Stufen.
- **Kein Fund vor H637:** multikomplexe oder bikomplexe Struktur des Turms, „Richtungsalgebra“, 4^R, 3^R, 65 535, 6561,
  Idempotente im Turm (Suchmuster über das ganze Repo, auch `paper/`, `analysis/`, `tools/`, alle Schichtdateien, `formal/`).
  Im Bestand steht also für n = 4 ein exaktes Argument, für n = 5 eine exakte Lösung, darüber nichts als Satz.
- **Seed-Liste:** P3 „Kopie = Generation“ (gesetzt, ungezählt), B4. Die Zahl der Kopien ist kein Eintrag.

## Bezeichnungen (gesetzt)

Cayley–Dickson wie in `formal/QSFormal/Sedenion.lean`: A₀ = ℝ, A_{k+1} = A_k ⊕ A_k, (a, b)(c, d) = (ac − d̄ b, da + b c̄),
conj(a, b) = (ā, −b). A₃ = 𝕆, HS(n) = A_n. G₂ = Aut(𝕆) wirkt blockweise auf A_n. m = 2^(n−3) ist die Zahl der Blöcke,
A_n = 𝕆 ⊗ ℝ^m mit Blockbasis f₀, …, f_{m−1} (e_{8a+i} = e_i ⊗ f_a; höchstes Bit von a = jüngste Verdopplung), Kern
C_n = 1 ⊗ ℝ^m. Für n ≥ 4 ist R = m/2 = 2^(n−4). Für v ∈ ℝ^m, v ≠ 0: O_v = ℝ·1 ⊕ Im 𝕆 ⊗ v. Für p, q ∈ Im 𝕆 ist
pq = −⟨p, q⟩ + p × q. ℂ_k = ℝ[i₁, …, i_k] mit i_a² = −1, alle vertauschend (multikomplexe Zahlen, k = n − 3), † kehrt das
Vorzeichen aller Einheiten um; f_a ≙ ∏ i_j über die gesetzten Bits j von a. Für σ ∈ {±1}^(k−1) ist χ_σ : ℂ_k → ℂ der
Homomorphismus mit i₁ ↦ i, i_j ↦ σ_j i (j ≥ 2). ω = e^{2πi/3}.

## Satz (zu beweisen, für alle n ≥ 4)

1. **Struktur.** Es gibt bilineare K_n, M_n : ℝ^m × ℝ^m → ℝ^m mit
   (p ⊗ v)(q ⊗ w) = −⟨p, q⟩ · 1 ⊗ K_n(v, w) + (p × q) ⊗ M_n(v, w) für alle p, q ∈ Im 𝕆 und v, w ∈ ℝ^m.
   K₃ = M₃ = Produkt in ℝ, und mit v = (v, v′), w = (w, w′):
   M_{n+1} = (M_n(v, w) − M_n(w′, v′), −M_n(w′, v) − M_n(v′, w)),
   K_{n+1} = (K_n(v, w) + K_n(w′, v′), K_n(w′, v) − K_n(v′, w)).
   M_n ist symmetrisch, und K_n(v, v) = |v|² f₀.
2. **Richtungsalgebra.** (ℝ^m, M_n) ist isomorph zu ℂ_(n−3) mit dem Produkt (x, y) ↦ (xy)†. χ = (χ_σ) ist ein Isomorphismus
   auf ℂ^R mit dem Produkt (z, w) ↦ conj(zw) in jeder Komponente, und |v|² = (1/R) Σ_σ |χ_σ(v)|².
3. **Abschluss.** O_v ist genau dann eine Unteralgebra, wenn M_n(v, v) ∈ ℝ v, und das gilt genau dann, wenn es ein reelles
   μ ≠ 0 gibt mit χ_σ(v) ∈ μ·{0, 1, ω, ω̄} für alle σ.
4. **Zählung.** Es gibt genau 4^R − 1 Geraden ℝ v mit abgeschlossenem O_v, davon genau (R über r)·3^r mit r Komponenten ≠ 0.
   Jede enthält genau ein u ≠ 0 mit M_n(u, u) = u. Zahlen: 3, 15, 255, 65 535 für n = 4, 5, 6, 7.
5. **Typ.** Für |v| = 1 ist M_n(v, v) = λ v mit λ² = R/r (nach Wahl des Vorzeichens von v λ > 0), und O_v ist isomorph zu
   ℝ ⊕ Im 𝕆 mit dem Produkt (a, p)(b, q) = (ab − ⟨p, q⟩, aq + bp + λ p × q). O_v ist genau für r = R alternativ und dann
   isomorph zu 𝕆: das sind 3^R Kopien (3, 9, 81, 6561). λ² ist eine Isomorphie-Invariante; es gibt R Isomorphieklassen.
6. **Produktregel.** Für Idempotente u, u′ von M_n ist χ_σ(M_n(u, u′)) = conj(χ_σ(u) χ_σ(u′)); die Idempotente bilden mit 0 eine
   unter M_n abgeschlossene Menge (für n = 4 die ℤ₃-Regel aus H241).
7. **Einordnung der Definition (Präzisierung zu H138).** Ein achtdimensionaler G₂-stabiler Teilraum W ∋ 1 von A_n ist entweder
   ein O_v (Typ I) oder liegt im Kern C_n (Typ II; nur für n ≥ 6 möglich). Für n = 4 und 5 sind die Kopien aus 4 also alle
   unitalen G₂-stabilen achtdimensionalen Unteralgebren. Für n = 6 kommt genau eine dazu, der Kern selbst (isomorph zu 𝕆,
   G₂ wirkt auf ihm trivial). Für n ≥ 7 gibt es im Kern unendlich viele. Der Satz „G₂-Stabilität und Unitalität zwingen die
   Form O_v“ aus H138 gilt damit nur für n ≤ 5.

**Zugelassene Standardtatsachen:** F1: 𝕆 ist alternativ; für p, q ∈ Im 𝕆 gilt p × (p × q) = ⟨p, q⟩ p − |p|² q. F2 (nur für 7):
Im 𝕆 ist eine irreduzible reelle Darstellung von G₂ mit End_{G₂}(Im 𝕆) = ℝ. F3 (nur für 7, n ≥ 7): G₂ ist zusammenhängend und
wirkt transitiv auf der Einheitssphäre von Im 𝕆. Alles andere wird ausgeschrieben.

## Beweisplan

- **L1** (Teil 1): Induktion über n aus der Verdopplungsformel; conj(q ⊗ w) = −q ⊗ w für q ∈ Im 𝕆. Keine Darstellungstheorie.
- **L2** (Teil 2): Induktion mit (v, v′) ↦ v + i_neu v′; der Exponent des Vorzeichens ist (Bits in a UND b) +
  (Bits in a XOR b) = (Bits in a ODER b). χ ist auf der Basis multiplikativ, vertauscht † mit der Konjugation und ist bis
  auf den Faktor √R eine Isometrie (Charaktersumme).
- **L3** (Teil 3, erste Hälfte): Abschluss von O_v aus Teil 1 mit p = e₁, q = e₂; Vergleich der Blöcke.
- **L4** (Lemma in ℂ): conj(z²) = μ z ⇔ z = 0 oder (μ ≠ 0 und z ∈ μ·{1, ω, ω̄}).
- **L5** (Teil 4): Abzählen der Tupel; in einer Geraden liegt höchstens ein Idempotent ≠ 0.
- **L6** (Teile 5, 6): λ aus der Gram-Identität; Alternator x(xy) − (xx)y = (1 − λ²)·…; λ² als Eigenwert von L_x² auf dem
  Komplement.
- **L7** (Teil 7): Zerlegung nach isotypischen Komponenten mit F2; Kern = Fixpunktalgebra ≅ A_(n−3); für n ≥ 7 Bahn einer nicht
  G₂-stabilen achtdimensionalen Unteralgebra von 𝕊 ⊂ C_n unter Aut(𝕊) ⊃ G₂ (F3).
- **Nebenbemerkung (kein Beweisschritt):** M_n(u, u) = u sind m quadratische Gleichungen in m Unbekannten; die Bézout-Zahl
  2^m = 4^R ist genau die Zahl der Lösungen mit u = 0.

## Lean (untere Stufen n = 4, 5, 6)

Neue Datei `formal/QSFormal/Kopienturm.lean`, nur Lean-Kern (kein Mathlib-Import, wie `Sedenion.lean`), ohne `sorry`, `admit`,
`native_decide`; eingetragen in `formal/QSFormal.lean`; Hauptaussagen in der Axiom-Liste von `lean-build.yml`.

- **P1 (Strukturformel am wirklichen Produkt, über ℤ).** Für alle Blöcke a, b < m und alle i ≠ j aus 1…7:
  (e_i ⊗ f_a)(e_j ⊗ f_b) = (−1)^(Bits in a ODER b) · (e_i e_j) ⊗ f_{a XOR b}; für alle i: (e_i ⊗ f_a)(e_i ⊗ f_b) =
  (e₁ ⊗ f_a)(e₁ ⊗ f_b), dieses Produkt liegt im Kern, ist für a = b gleich −1 und für a ≠ b schiefsymmetrisch in (a, b).
  Pflicht: n = 4 und 5 für alle i, j; n = 6 mindestens für (i, j) = (1, 2) und (1, 1), alle i, j falls die Bauzeit es zulässt.
- **P2 (Abgeschlossenheit und Anzahl, exakt über ℤ[√3]).** Die aus den Tupeln {0, 1, ω, ω̄}^R ∖ {0} über χ⁻¹ erzeugte Liste
  ganzzahlig skalierter Richtungen U hat die Länge 3, 15, 255; für jede gilt im wirklichen Produkt
  (e₁ ⊗ U)(e₂ ⊗ U) = N · e₃ ⊗ U mit dem festen Skalenfaktor N; je zwei sind nicht proportional; genau 3, 9, 81 haben die
  Norm der oktonionischen Kopien.
- **P3 (Vollständigkeit auf der Ebene der Richtungsalgebra, über jedem Körper).** M_n wird über die Vorzeichen aus P1
  definiert. Aus M_n(v, v) = μ v folgt für jede der R Komponenten (a_σ, b_σ) (Real- und Imaginärteil von χ_σ(v) als
  ausgeschriebene Linearformen): (b_σ = 0 und (a_σ = 0 oder a_σ = μ)) oder (2a_σ = −μ und 4b_σ² = 3μ²). Dazu L4 als eigenes
  Lemma.
- **Kür:** volle Abschlusstafeln (alle i, j) für die Geraden, Produktregel, Zeuge der Nicht-Alternativität, Umkehrformel für χ.

Nicht in Lean: die Induktion über n, die Bilinearität des Produkts (aus der Definition) und das Zusammensetzen der Teile; sie
stehen im geschriebenen Beweis.

## Nachrechnung (k913 Python, k913b Wolfram)

Eigene Umsetzung des Produkts in beiden Werkzeugen, exakte Arithmetik (ganze Zahlen, ℚ(√3)); Wertevergleich in
`vergleich.json` (höchstens 64 Paare).

- **c1:** Rekursion für M_n und K_n gegen das wirkliche Produkt für n = 4 bis 8 (alle Blockpaare), K_n(v, v) = |v|² f₀ an
  50 ganzzahligen Zufallsvektoren je Stufe (Saat 638). Zahl der Abweichungen 0.
- **c2:** χ multiplikativ, χ(x†) = conj χ(x), Gram-Identität, exakt für n = 4 bis 8. Abweichungen 0.
- **c3 (blind für n = 6):** Wolfram löst M_n(u, u) = u exakt über ℂ für n = 4, 5, 6. Erwartet: Dimension des
  Restklassenrings (Lösungen mit Vielfachheit) 4, 16, 256; alle Lösungen reell und genau die vorhergesagten Tupel. Python:
  dasselbe mit sympy für n = 4, 5.
- **c4 (blind):** Stufe n = 7, Newton-Suche nach Lösungen von M₇(u, u) = u aus 1000 reellen und 1000 komplexen Zufallsstarts
  (Saat 638): jede konvergierte Lösung liegt in der vorhergesagten Menge (Komponenten in {0, 1, ω, ω̄} auf 10⁻⁸, also auch
  keine nicht reelle Lösung). Berichtet wird die Zahl der verschiedenen gefundenen Lösungen.
- **c5:** Typ. Für alle Geraden n = 4 bis 6 und 200 je Klasse r für n = 7: L_x² hat auf dem Komplement den Eigenwert −R/r
  (x = e₁ ⊗ v, |v| = 1); Alternator null genau für r = R; für r = R erfüllt e_i ⊗ v die Oktonionen-Tafel. Produktregel für alle
  Paare von Idempotenten n = 4, 5, 6.
- **c6 (blind):** Die 14 Erzeuger von g₂ (Ableitungen von 𝕆, blockweise) haben auf A_n für n = 4, 5, 6 einen Kommutanten der
  Dimension 2m² = 8, 32, 128 (das ist F2 in dieser Realisierung). Der Kern von HS(6) ist abgeschlossen, alternativ und wird
  von allen 14 Erzeugern annulliert.

## Literatur (Protokoll)

Gesucht wird, ob (i) die Zahl drei für n = 4, (ii) die Zählung 4^R − 1 oder 3^R für allgemeines n, (iii) die Struktur
„Richtungsalgebra = multikomplexe Zahlen mit Konjugation“ oder (iv) die Automorphismengruppen der A_n in der Literatur stehen.
Pflichtquellen (jeweils die Aussage im Wortlaut suchen, nicht aus dem Gedächtnis zitieren): Schafer 1954, Brown 1967,
Eakin und Sathaye 1990, Moreno 1998, Cawagas 2004 und Cawagas u. a. 2009, Chan und Đoković 2006, Biss, Dugger, Isaksen 2008,
Gillard und Gresnigt 2019, Tang und Tang 2024. Dazu freie Suche (arXiv, Web) nach G₂-invarianten Unteralgebren der
Cayley–Dickson-Algebren, Oktonion-Unteralgebren der Trigintaduonionen, multikomplexen Zahlen und Cayley–Dickson. Je Quelle wird
vermerkt, ob Volltext, Zusammenfassung oder nur Metadaten gelesen wurden. Ergebnisklassen: **bekannt** (ii oder iii steht
ausdrücklich da), **Teilresultate** (nur i oder iv), **kein Fund**. Eine Suche zeigt nie, dass etwas neu ist; berichtet wird
„in den durchsuchten Quellen nicht gefunden“.

## Frame und Werkzeuge (Frame-Werkzeug-Matrix)

Reine Algebra im festen Blockrahmen der Verdopplung. Keine Frame-Abbildung, keine Messwerte, keine Größe der Frames M, T, P.
Lean (Kern, `decide` und `grind`) für die endlichen Stufen und die Körper-Lemmata; Wolfram für exakte Lösung, Gröbner-Basen
und Gegenprobe; Python für Aufzählung und Suche. Qiskit nicht eingesetzt (keine Schaltung, keine Messung).

## Kriterien

**a (Beweis).** Erfüllt, wenn die Runde einen vollständigen Beweis der Teile 1 bis 7 für alle n ≥ 4 enthält, in dem jeder
Schritt ausgeschrieben oder einer der Tatsachen F1 bis F3 zugeordnet ist, und wenn weder b noch c einem Schritt widerspricht.
Lücken werden einzeln genannt; mit einer Lücke in den Teilen 1 bis 4 ist a nicht erfüllt.

**b (Lean).** Erfüllt, wenn P1, P2 und P3 für n = 4, 5, 6 im CI-Lauf `lean` gebaut sind, ohne `sorry`, `admit`,
`native_decide` und nur mit Standardaxiomen. Teilweise erfüllt, wenn eine Stufe oder ein Punkt fehlt (wird genannt).

**c (Nachrechnung).** Erfüllt, wenn c1 bis c6 ohne Abweichung sind und Python und Wolfram in allen Wertepaaren übereinstimmen.

**d (Literatur, kein Kriterium des Urteils).** Berichtet wird die Ergebnisklasse mit Quellenliste.

## Urteil nach Wortlaut

- **trägt:** a, b und c erfüllt.
- **trägt teilweise:** a erfüllt (höchstens mit benannter Lücke in den Teilen 5 bis 7), b oder c nur teilweise.
- **widerlegt:** ein Gegenbeispiel oder ein Fehler im Satz, wie er hier steht (falsche Zahl, falsche Kennzeichnung), oder eine
  Lücke in den Teilen 1 bis 4.

Das Urteil betrifft den Satz, nicht seine Lesart: „Kopie = Generation“ bleibt gesetzt (P3). Steht der Satz schon in der
Literatur, wird das gesagt und zitiert; am Urteil über den Beweis ändert es nichts.

**Erwartung:** trägt. Literatur: Teilresultate (n = 4, Automorphismengruppen); ob die allgemeine Zählung dasteht, ist offen.

## Grenzen (vorab)

- „Kopie“ ist die Setzung aus H138. Der Satz sagt, wie viele es unter dieser Setzung gibt, nicht, warum sie die richtige ist.
  Teil 7 zeigt, dass der Wortlaut „unital, G₂-stabil, achtdimensional“ ab n = 6 mehr zulässt als die Form O_v.
- Lean prüft die endlichen Stufen und die Lemmata, nicht die Induktion über n.
- Die Symmetriegruppe der Zählung (Bahnen der Kopien unter Aut(A_n)) wird nicht bestimmt.
- Unteralgebren, die nur farbstabil (su(3)) sind, werden nicht gezählt.

## Seed-Liste

Kein Eintrag kann durch diesen Test fallen. Die Zahl der Kopien ist kein Eintrag; berührt ist nur die ungezählte Prämisse P3
(Kopie = Generation), die gesetzt bleibt.

## Werkzeuge

Lean 4.35.0 (lokal, nur Kern; im CI mit dem Projekt gebaut), Python (sympy, numpy), Wolfram Language. Freier Arbeitsspeicher
vor dem Lauf geprüft (15 GB). Große Ausgaben in Dateien.
