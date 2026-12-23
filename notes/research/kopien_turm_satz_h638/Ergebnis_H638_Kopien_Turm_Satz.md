---
test: H638
blind: partial
not_blind: [Satz und Beweisidee (seit H637 als Handrechnung S1 bis S6, vor der Vorab-Notiz von Hand durchgegangen), Zahlen 3, 15, 255, 65 535 und 3, 9, 81, 6561 (H637), Kriterium a (der Beweis folgt dem vorab festgelegten Plan), Prüfungen c1, c2 und c5 sowie c3 für n = 4 und 5 (in k912 schon nachgerechnet), Erwartung zum Urteil („trägt“ stand in der Vorab-Notiz)]
---
# Ergebnis H638 (k913): Die Zählung der Kopien im Turm als Satz

**Stand:** 23.12.2026. Vorab-Notiz `Vorab_H638_Kopien_Turm_Satz.md` (Commit ea2b6ee, vor Lean-Bau, Literatursuche,
Nachrechnung und Beweisprüfung). Ausführung: Commit eb58bc4 (Lean-Datei, Nachrechnung, Literatur) und Commit aae6f87 (Nachtrag
k913c). Satz und Beweis: Rundentext `notes/research/v5_r155_kopien_turm_satz/rounds/v5_r155_round.tex` (Commit efd830f, vier
Formulierungen nach dem zweiten Gegenlesen im Commit mit der Runde; englisch, zehn Seiten im Satz; Runde v5-r155). Wahl des
Autors vom 23.12.2026 auf der Karte nach H637: „Zählung im Turm beweisen“. Bild: `k913_kopien_turm.png` (Skript
`k913_bild.py`).

## Urteil

**Trägt nach Wortlaut der Vorab-Regel** (a, b und c erfüllt). Der Test war überwiegend nicht blind. Blind waren der Lean-Bau im
geplanten Umfang, c3 für n = 6, c4, c6 und die Literatursuche.

- **a (Beweis): erfüllt.** Der Rundentext enthält den Satz mit sieben Teilen, vier Hilfssätze und einen Beweis je Teil für alle
  n ≥ 4. Jeder Schritt ist ausgeschrieben oder einer von zwei Standardtatsachen zugeordnet: F1 (𝕆 ist alternativ) und F2
  (Im 𝕆 ist unter G₂ irreduzibel, und nur Vielfache der Eins vertauschen mit G₂). F3 wird nicht gebraucht. Eine Lücke ist
  nicht bekannt, und weder die Lean-Datei noch die Nachrechnung widerspricht einem Schritt.
- **b (Lean): erfüllt.** P1, P2 und P3 sind für n = 4, 5, 6 im CI-Lauf `lean` gebaut, ohne `sorry`, `admit`, `native_decide`
  und nur mit Standardaxiomen.
- **c (Nachrechnung): erfüllt.** c1 bis c6 sind ohne Abweichung, Python und Wolfram stimmen in 61 von 61 Wertepaaren überein.
- **d (Literatur, kein Kriterium): Teilresultate.** Die Zahl drei für n = 4 und die Automorphismengruppen stehen in der
  Literatur. Die Zählung 4^R − 1 und 3^R für allgemeines n und die Richtungsalgebra als multikomplexe Zahlen wurden in den
  durchsuchten 19 Quellen nicht gefunden.

Die schwächste Stelle des Urteils ist a. Ob ein geschriebener Beweis vollständig ist, haben das Modell beurteilt, das ihn
geschrieben hat, und zwei weitere Modell-Instanzen als unabhängige Gegenleser (die zweite las die Stellen, die nach dem ersten
Gegenlesen geändert wurden). Kein Mensch hat den Beweis geprüft. Lean deckt die Stufen 4 bis 6 und zwei Induktionsformeln für
alle Stufen ab, nicht den Satz als Ganzes.

Die Erwartung der Vorab-Notiz („trägt“, Literatur „Teilresultate“) ist eingetreten.

Der Satz sagt, wie viele Kopien es unter der Setzung „Kopie = O_v“ aus H138 gibt. Er sagt nicht, warum diese Setzung die
richtige ist, und er leitet die Zahl der Generationen nicht her. „Kopie = Generation“ bleibt gesetzt (P3).

## Zahlen

### Der Satz (für alle n ≥ 4)

Bezeichnungen wie in der Vorab-Notiz: A₀ = ℝ, A_{k+1} = A_k ⊕ A_k mit (a, b)(c, d) = (ac − d̄ b, da + b c̄), A₃ = 𝕆,
HS(n) = A_n. m = 2^(n−3) ist die Zahl der Blöcke, R = m/2 = 2^(n−4). A_n = 𝕆 ⊗ ℝ^m mit e_{8a+i} = e_i ⊗ f_a, Kern
C_n = 1 ⊗ ℝ^m, O_v = ℝ·1 ⊕ Im 𝕆 ⊗ v. Eine Kopie ist ein unter dem Produkt abgeschlossenes O_v (Setzung aus H138).

1. **Struktur.** (p ⊗ v)(q ⊗ w) = −⟨p, q⟩ · 1 ⊗ K_n(v, w) + (p × q) ⊗ M_n(v, w) für p, q ∈ Im 𝕆, mit den Rekursionen der
   Vorab-Notiz für M_n und K_n. M_n ist symmetrisch, und K_n(v, v) = |v|² f₀.
2. **Richtungsalgebra.** M_n(f_a, f_b) = (−1)^(Zahl der Bits in a ODER b) · f_{a XOR b}. Das ist das Produkt (x, y) ↦ (xy)† in
   den multikomplexen Zahlen ℂ_(n−3). Die R Charaktere χ_σ bilden ℝ^m reell-linear und bijektiv auf ℂ^R ab, mit
   χ_σ(M_n(x, y)) = conj(χ_σ(x) χ_σ(y)) und Σ_σ |χ_σ(v)|² = R |v|².
3. **Abschluss.** O_v ist genau dann abgeschlossen, wenn M_n(v, v) ∈ ℝ v, und das gilt genau dann, wenn es ein reelles μ ≠ 0
   gibt mit χ_σ(v) ∈ μ·{0, 1, ω, ω̄} für alle σ (ω = e^{2πi/3}).
4. **Zählung.** Jede Gerade ℝ v mit abgeschlossenem O_v enthält genau ein u ≠ 0 mit M_n(u, u) = u. Diese u entsprechen genau
   den Tupeln aus {0, 1, ω, ω̄}^R ohne das Nulltupel. Es gibt also 4^R − 1 Kopien, davon (R über r)·3^r mit r belegten
   Komponenten.
5. **Typ.** Für |v| = 1 ist M_n(v, v) = λ v mit λ² = R/r, und O_v ist isomorph zu ℝ ⊕ Im 𝕆 mit dem Produkt
   (a, p)(b, q) = (ab − ⟨p, q⟩, aq + bp + λ p × q). O_v ist genau für r = R alternativ und dann isomorph zu 𝕆; das sind 3^R
   Kopien. Zwei Kopien sind genau dann isomorph, wenn sie dasselbe r haben; es gibt R Isomorphieklassen.
6. **Produktregel.** Für u, u′ wie in 4 ist χ_σ(M_n(u, u′)) = conj(χ_σ(u) χ_σ(u′)). Die Menge dieser u zusammen mit 0 ist
   unter M_n abgeschlossen. Für n = 4 ist das M₄(u_j, u_l) = u_{−(j+l)}, die ℤ₃-Regel aus H241.
7. **Einordnung der Definition (Präzisierung zu H138).** Ein achtdimensionaler G₂-stabiler Teilraum W ∋ 1 ist ein O_v oder
   liegt im Kern C_n (das geht erst ab n = 6). Für n = 4 und 5 sind die Kopien alle unitalen G₂-stabilen achtdimensionalen
   Unteralgebren. Für n = 6 kommt genau eine dazu, der Kern selbst (isomorph zu 𝕆, G₂ wirkt auf ihm trivial). Für n ≥ 7 liegen
   im Kern unendlich viele. Der Satz aus H138 „G₂-Stabilität und Unitalität zwingen die Form O_v“ gilt also nur für n ≤ 5.

| Stufe | R | Kopien 4^R − 1 | davon oktonionisch 3^R | Aufteilung nach r (Zahl; λ² = R/r) |
|---|---|---|---|---|
| HS(4) = 𝕊 | 1 | 3 | 3 | r = 1: 3 (1) |
| HS(5) | 2 | 15 | 9 | r = 1: 6 (2); r = 2: 9 (1) |
| HS(6) | 4 | 255 | 81 | r = 1: 12 (4); r = 2: 54 (2); r = 3: 108 (4/3); r = 4: 81 (1) |
| HS(7) | 8 | 65 535 | 6561 | r = 1 bis 8: 24, 252, 1512, 5670, 13 608, 20 412, 17 496, 6561 (λ² = 8/r) |

Der Anteil der oktonionischen Kopien fällt mit jeder Stufe: 100 %, 60 %, 32 %, 10 %. Das Bild `k913_kopien_turm.png` zeigt
links diese Anteile je Stufe und rechts die Bahnen der Stufe 6 aus dem Nachtrag k913c.

### b, Lean

Datei `formal/QSFormal/Kopienturm.lean` (1109 Zeilen, nur Lean-Kern, kein Import; endliche Aussagen mit `decide +kernel`,
symbolische mit `grind`). CI-Lauf `lean` zum Commit eb58bc4: „Built QSFormal.Kopienturm (98s)“, Bau erfolgreich (9066 Jobs),
kein `sorry`, `admit`, `native_decide`; die 35 Hauptaussagen hängen nur an `propext`, `Quot.sound` und `Classical.choice`
(Auszug `lean_ci_out.txt`). Die Lean-Datei ist seit diesem Commit unverändert.

- **P1** (über ℤ; n = 4, 5, 6; alle Blöcke a, b; alle i ≠ j aus 1 bis 7): die Strukturformel
  (e_i ⊗ f_a)(e_j ⊗ f_b) = (−1)^(Bits in a ODER b) · (e_i e_j) ⊗ f_{a XOR b} im wirklichen Produkt; (e_i ⊗ f_a)(e_i ⊗ f_b)
  hängt nicht von i ab, liegt im Kern, ist für a = b gleich −1 und für a ≠ b schiefsymmetrisch in (a, b).
- **P2** (über ℤ[√3], mit den skalierten Richtungen U = m·u): Die aus den Tupeln erzeugten Listen haben die Längen 3, 15, 255.
  Für jede gelistete Richtung gilt M_n(U, U) = m·U und im wirklichen Produkt (e₁ ⊗ U)(e₂ ⊗ U) = m · e₃ ⊗ U. Je zwei sind
  nicht proportional. Genau 3, 9, 81 haben die Norm der oktonionischen Kopien; die Aufteilung nach der Norm ist 6 + 9 und
  12 + 54 + 108 + 81.
- **P3** (über jedem Körper): das Lemma zu einer Komponente (conj(z²) = μ z) in Real- und Imaginärteil, mit Umkehrung; über
  jedem kommutativen Ring χ_σ(M_n(v, w)) = conj(χ_σ(v) χ_σ(w)) für n = 4, 5, 6; und aus M_n(v, v) = μ v die Gestalt jeder
  Komponente: b_σ = 0 und a_σ ∈ {0, μ}, oder 2a_σ = −μ und 4b_σ² = 3μ².
- **Kür:** die vollen Abschlusstafeln aller gelisteten Richtungen, K_n(U, U) auf den Listen, Zeugen der Nicht-Alternativität
  (alle sechs Geraden mit r = 1 für n = 5, eine Gerade für n = 6).
- **Abweichung, offen gesagt:** Die Vorab-Notiz schloss die Induktion über n in Lean aus. Die Datei enthält sie für zwei
  Formeln, auf jeder Stufe und für jeden Koeffiziententyp: `struktur` ((x ⊗ v)(y ⊗ w) = z ⊗ M_n(v, w) für imaginäre Oktonionen
  mit xy = −yx = z) und `quadrat` ((x ⊗ v)(x ⊗ w) = (−e) ⊗ K_n(v, w) bei xx = −e). P1 und der Abschluss in P2 folgen in der
  Datei aus diesen zwei Sätzen und aus endlichen Auswertungen von M_n und K_n, weil die geplante dichte Kern-Auswertung auf
  den Stufen 5 und 6 nicht durchführbar war. Die ganze Stufe 4 und Stichproben auf den Stufen 5 und 6 sind zusätzlich direkt
  im dichten Produkt ausgewertet. Es ist mehr bewiesen als geplant, und keine geplante Aussage fehlt.
- **Nicht in Lean:** die Vorzeichenformel aus Teil 2 für allgemeines n, die Bijektivität von χ (dass jede Lösung in der Liste
  liegt, ruht als Aussage über A_n auf dem geschriebenen Beweis), die Symmetrie von M_n und K_n(v, v) = |v|² f₀ für
  allgemeines v, die Bilinearität des Produkts, die Teile 5 und 7 im Allgemeinen und das Zusammensetzen der Teile.

### c, Nachrechnung

Python (k913, exakt in ganzen Zahlen und ℤ[√3], eigenes Produkt) und Wolfram (k913b, eigenes Produkt, Gröbner-Basen): 61 von 61
Wertepaaren gleich (`vergleich.json`).

- **c1.** Rekursion für M_n und K_n gegen das wirkliche Produkt für n = 4 bis 8 (196, 784, 3136, 12 544, 50 176 Basisfälle),
  Vorzeichenformel, Symmetrie und K_n(v, v) = |v|² f₀: keine Abweichung.
- **c2.** χ multiplikativ, χ(x†) = conj χ(x), Normidentität, exakt für n = 4 bis 8: keine Abweichung.
- **c3 (blind für n = 6).** Der Restklassenring von M_n(u, u) = u über ℂ hat die Dimension 4, 16, 256 für n = 4, 5, 6
  (n = 4, 5 in beiden Werkzeugen, n = 6 in Wolfram). Alle Lösungen sind reell und genau die vorhergesagten Tupel
  (256 = 1 + 12 + 54 + 108 + 81).
- **c4 (blind).** Stufe 7, Newton-Suche aus 1000 reellen und 1000 komplexen Zufallsstarts (Saat 638): alle konvergiert, 1956
  verschiedene Lösungen, alle in der vorhergesagten Menge (größter Abstand 3,8·10⁻¹²), keine nicht reelle. Verteilung nach
  r = 0 bis 8: 1, 1, 21, 71, 166, 279, 366, 473, 578.
- **c5.** Für x = e₁ ⊗ u und y = e_j ⊗ u gilt xx = −(r/R)·1 und x(xy) = −y auf allen 3, 15, 255 Geraden und auf 1424 Geraden
  der Stufe 7 (alle 24 mit r = 1, je 200 für r = 2 bis 8), also λ² = R/r. Der Alternator verschwindet genau für r = R
  (3 von 3, 9 von 15, 81 von 255, 200 von 1424). Für r = R ist die Tafel der sieben Einheiten die Oktonionen-Tafel. Die
  Produktregel hält für alle geordneten Paare (9, 225, 65 025 Paare für n = 4, 5, 6; das Produkt ist in 0, 18, 1890 Fällen
  null und liegt nie außerhalb der Menge).
- **c6 (blind).** Die 14 Erzeuger von g₂ haben auf A₄, A₅, A₆ einen Kommutanten der Dimension 8, 32, 128 (= 2m²) und auf 𝕆
  selbst die Dimension 2. Der Kern von HS(6) ist abgeschlossen, links- und rechtsalternativ (512 Tripel, davon 168 nicht
  assoziativ) und wird von allen 14 Erzeugern annulliert.

### d, Literatur (kein Kriterium)

Ergebnisklasse **Teilresultate** (`Literatur_H638.md`, 19 Quellen, je Quelle ist vermerkt, was gelesen wurde).

- Die Zahl drei für n = 4 steht bei Chan und Đoković 2006 (Proposition 9.1: eine achtdimensionale Divisions-Unteralgebra der
  Sedenionen aus alternativen Elementen ist 𝕆, μ(𝕆) oder μ²(𝕆)). Dass das die drei O_v sind, ist eigene Zuordnung.
- Die Automorphismengruppen stehen bei Brown 1967 (Theorem 1: Aut(A_t) = Aut(A_{t−1}) × S₃ für t = 4, 5, 6). Die Aussage für
  alle t wird Eakin und Sathaye 1990 zugeschrieben; diese Arbeit konnte nicht gelesen werden.
- Die Zählung 4^R − 1 und 3^R für allgemeines n und die Richtungsalgebra als multikomplexe Zahlen mit dem Vorzeichen
  (−1)^(Bits in a ODER b) wurden in den durchsuchten Quellen nicht gefunden. Allgemeine Beschreibungen des Turms als
  verdrehte Gruppenalgebra geben Albuquerque und Majid 1999 und Ren und Zhao 2023. Zählungen von Basis-Unteralgebren (Cawagas
  2004 und 2009, Wilmot arXiv:2505.11747) zählen etwas anderes.
- Kein Widerspruch zu den Teilen 1 bis 7. Eine Suche zeigt nie, dass etwas neu ist.

### Nachträglich (kein Befund der Vorab-Regel)

**k913c, alternative Elemente und Bahnen.** Die Vorab-Notiz ließ die Bahnen der Kopien unter Aut(A_n) ausdrücklich
unbestimmt; diese Rechnung geht darüber hinaus. Ein Element x heißt alternatives Element von A_n, wenn (xx)y = x(xy) für alle
y aus A_n gilt (Moreno, arXiv:math/0404395). Das ist stärker als die innere Alternativität aus Teil 5, und Automorphismen
erhalten es.

| Stufe | Kopien | oktonionisch | davon aus alternativen Elementen | Bahnen unter Browns Automorphismen (r: Länge) |
|---|---|---|---|---|
| HS(4) | 3 | 3 | 3 | 1 Bahn (r = 1: 3) |
| HS(5) | 15 | 9 | 9 | 2 Bahnen (r = 1: 6; r = 2: 9) |
| HS(6) | 255 | 81 | 27 | 7 Bahnen (r = 1: 12; r = 2: 18, 18, 18; r = 3: 108; r = 4: 27 und 54) |

Die Automorphismen ε_t und ψ_t von Brown erhalten alle Basisprodukte exakt und haben die Ordnungen 2 und 3; die von ihnen
erzeugte Gruppe wirkt auf den Geraden mit der Ordnung 6, 36, 216. Keine Bahn mischt r. Auf Stufe 6 gilt die Phasenregel
k₊₊ + k₋₋ ≡ k₊₋ + k₋₊ (mod 3) genau für die 27. Ohne Browns Satz folgt daraus schon: Die Standard-Kopie besteht aus
alternativen Elementen. Für die sieben Einheiten ist das in k913c gerechnet. Jedes p ⊗ f₀ mit |p| = 1 ist das Bild von
e₁ ⊗ f₀ unter einem Automorphismus g ⊗ 1 (mit F3, der Transitivität von G₂ auf der Einheitssphäre von Im 𝕆; diese
Standardtatsache braucht der Satz oben nicht). Und (xx)y − x(xy) ändert sich nicht, wenn man zu x ein reelles Vielfaches der
Eins addiert, und ist in x homogen vom Grad 2. Jede der 54 oktonionischen Kopien außerhalb der 27 enthält ein Element, das
nicht alternativ ist. Also bildet kein Automorphismus von A₆ die Standard-Kopie auf eine dieser 54 ab, obwohl alle 81 als
Algebren zu 𝕆 isomorph sind. Mit Browns Theorem 1 (zitiert, nicht neu bewiesen) sind die 7 Bahnen die Bahnen der vollen
Automorphismengruppe.

**k913d, Zusatzprüfung der Beweisschritte (nur Python).** Exakt nachgerechnet sind die Schritte des geschriebenen Beweises,
die c1 bis c6 nicht abdecken: die Hilfssätze zum Turm und zum Kreuzprodukt an Zufallsvektoren, die acht
Vorzeichen-Automorphismen und ihr Mittel, die Einbettung des Kerns für n = 4 bis 8, die Strukturformel für allgemeine
Vektoren, die Algebra 𝔸_λ mit der Alternatorformel für sechs rationale λ, die Familie von Unteralgebren im Kern von A₇ an sechs
rationalen Punkten und det(2L_u − 1) = (−3)^r an allen 4^R Lösungen für n = 4, 5, 6. 66 Prüfungen, keine Abweichung.

## Was das heißt

- Die Zählung aus H637 ist jetzt ein Satz mit Beweis für alle Stufen ab den Sedenionen. Vorher war sie eine Handrechnung mit
  Nachrechnung bis Stufe 7.
- Die Zahl drei auf der Stufe der Sedenionen ist der Fall R = 1 von 4^R − 1. Sie folgt aus der Algebra, sobald „Kopie“ als
  abgeschlossenes O_v gesetzt ist. Warum die Stufe 4 die richtige ist und warum eine Kopie eine Generation sein soll, sagt der
  Satz nicht.
- Die Definition aus H138 ist präzisiert: „unital, G₂-stabil, achtdimensional“ erzwingt die Form O_v nur bis Stufe 5. Auf
  Stufe 6 kommt der Kern als weitere solche Unteralgebra dazu, ab Stufe 7 unendlich viele.
- Nachträglich: Ab Stufe 6 sind die oktonionischen Kopien nicht mehr alle gleichwertig. Von den 81 liegen nur 27 in der Bahn
  der Standard-Kopie. Auf den Stufen 4 und 5 bilden die oktonionischen Kopien je eine einzige Bahn.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet:** die Teile 1 bis 7 des Satzes, insbesondere 4^R − 1 und 3^R, λ² = R/r, die Produktregel und die Liste der
  achtdimensionalen G₂-stabilen Unteralgebren mit 1.
- **Ohne Beweis benutzt (Standardtatsachen):** F1 und F2. c6 rechnet F2 in dieser Realisierung nach.
- **Gesetzt:** „Kopie“ als abgeschlossenes O_v (H138), „Kopie = Generation“ (P3), die Verdopplungsformel des Turms.
- **Nur umbenannt:** nichts.
- **Rückwärts bestimmt:** nichts. Es gehen keine Messwerte ein.
- **Nachträglich:** k913c (alternative Elemente, Bahnen) und k913d (Zusatzprüfung). Die Herleitung des Kriteriums „e_i ⊗ v ist
  genau für reine Tensoren v ein alternatives Element, das sind 3^(n−3) Kopien“ aus Morenos Theorem 3.3 ist eine
  Handrechnung, hier nicht ausgeschrieben und nur bis n = 6 nachgerechnet.

## Mängel der Vorab-Notiz

1. Der Umfang von Lean war zu klein angesetzt. Die Induktion über die Stufe steht für zwei Formeln in der Datei; die geplante
   dichte Auswertung auf den Stufen 5 und 6 war dagegen nicht durchführbar.
2. Der Beweisplan für Teil 7 nannte ein Bahnargument mit F3. Der Beweis benutzt stattdessen eine ausgeschriebene Familie von
   Quaternionen-Unteralgebren und ein Mittel über acht Vorzeichen-Automorphismen; F3 wird nicht gebraucht.
3. Der Plan für die Invariante in Teil 5 nannte den Eigenwert von L_x². Der Beweis benutzt die Norm des Kreuzprodukts; c5
   prüft den Eigenwert.
4. F1 enthielt die Kreuzprodukt-Identität als Teil der Tatsache. Der Beweis leitet sie aus der Alternativität her, benutzt
   also weniger.
5. Die multikomplexen Zahlen waren in der Vorab-Notiz nur durch Erzeuger und Relationen beschrieben; das legt die Algebra
   nicht fest. Der Rundentext definiert sie auf der Basis. „Idempotent“ war nicht definiert (zählt 0 mit?); der Rundentext
   legt u ≠ 0 fest. Der Satz selbst ist unverändert.
6. Kriterium a legte nicht fest, wer die Vollständigkeit des Beweises beurteilt. Der unabhängige Gegenleser war nicht
   vorgesehen und kam dazu. Lehre: Bei einem Beweis-Test vorab festlegen, wer gegenliest und welche Teile maschinell geprüft
   sein müssen.

## Prüfungen und Grenzen

- **Eigene Prüfung:** Der Beweis ist fünfmal vollständig von Hand durchgegangen, viermal vor dem Einarbeiten der Befunde des
  Gegenlesers und einmal danach; beim letzten Durchgang ist jede Formel der Hilfssätze und der Beweise der Teile 1 bis 7
  noch einmal nachgerechnet. Der Rundentext ist mit pdfLaTeX gesetzt (zehn Seiten, keine Fehler).
- **Unabhängige Gegenleser:** Eine zweite Modell-Instanz (Claude Opus) hat nur den Rundentext und die Vorab-Notiz bekommen,
  ohne Kenntnis der eigenen Prüfungen, mit dem Auftrag, den Beweis zu brechen. Sie hat jede Formel mit eigenen exakten
  Skripten nachgerechnet. Ergebnis: kein Fehler und keine Lücke in einem Beweisschritt; eine ungenaue Definition (die
  multikomplexen Zahlen) und Formulierungen, alle eingearbeitet. Eine dritte Modell-Instanz (Claude Opus) hat danach die
  geänderten Stellen gelesen (Definition der multikomplexen Zahlen, Beweise der Teile 1, 2, 4 und 7, dazu die Hilfssätze und
  die Teile 3, 5 und 6, auf die sie sich stützen), wieder mit eigenem exaktem Skript. Ergebnis: kein Fehler und keine Lücke
  im Satz und im Beweis; ein fehlender Schritt in der nachträglichen Bemerkung zur Standard-Kopie (außerhalb des Satzes) und
  drei Formulierungen, alle eingearbeitet (Commit mit der Runde).
- **Maschinell:** Lean wie oben, Nachrechnung in zwei Werkzeugen, Zusatzprüfung k913d (deren Skript vollständig gelesen ist).
- **Grenzen.** Kein Mensch hat den Beweis geprüft. Der Beweis stammt von dem Modell, das auch die Kriterien gesetzt hat. Lean
  deckt nicht den Satz als Ganzes ab; die Lean-Datei definiert den Turm selbst (mit der Verdopplungsformel aus
  `Sedenion.lean`) und ist mit jener Datei nicht durch einen Satz verbunden. „Kopie“ ist die Setzung aus H138: Unteralgebren,
  die nur farbstabil (su(3)) sind, und Unteralgebren des Kerns werden nicht gezählt. Die Literatursuche kann Neuheit nicht
  zeigen; Schafer 1954 und Eakin und Sathaye 1990 wurden nicht gelesen, mehrere Quellen nur in Teilen. Browns Theorem ist
  zitiert, nicht neu bewiesen; ein Vorabdruck von Wilmot (arXiv:2512.07210) widerspricht ihm, das ist nicht ausgewertet.
  k913d hat keine Wolfram-Gegenprobe.
- **Frame:** reine Algebra im festen Blockrahmen der Verdopplung, keine Frame-Abbildung, keine Messwerte.
- **Werkzeuge:** Lean 4.35.0 (Kern), Python (exakte Arithmetik; numpy nur für die Suche c4), Wolfram Language. Qiskit nicht
  eingesetzt (keine Schaltung, keine Messung). QAM-Akte und MMA-Quittung im Unterordner `qam/`.

## Seed-Liste

Unverändert: 6 Zahlen, 1 Bit, 8 Setzungen. Kein Eintrag konnte durch diesen Test fallen. Die Zahl der Kopien ist kein Eintrag;
die ungezählte Prämisse P3 (Kopie = Generation) bleibt gesetzt, das Bit B4 ist unberührt. Register v5.16.0 unverändert.
OP1 bis OP5, C5 und C6/T2 bleiben offen.

## Mögliche Folgetests

1. **Bahnen der Kopien für alle Stufen als Satz.** Nachträglich gefunden und nur bis Stufe 6 gerechnet: Die Kopien aus
   alternativen Elementen sind 3^(n−3) viele und bilden die Bahn der Standard-Kopie. Offen ist der Beweis für alle n und die
   Zahl der Bahnen (1, 2, 7, …).
2. **Drei Kopien nur mit Farbe.** Dieselbe Zählung mit su(3) statt G₂ (H130 fand in den Sedenionen fünf abgeschlossene
   Teilräume, drei davon oktonionisch).
3. **Klasse 0 und Generation (Bit B4).** Die Handrechnung aus H637 zum Bezug zwischen HC-Achse und Kopie als Test.
4. **Den Rest des Satzes in Lean.** Vorzeichenformel für allgemeines n und Bijektivität von χ, damit die Zählung als Ganzes
   maschinell geprüft ist.
