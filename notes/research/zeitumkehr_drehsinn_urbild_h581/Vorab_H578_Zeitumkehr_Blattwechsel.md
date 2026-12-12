# Vorab-Notiz H578 (k851): Die Zeitumkehr C auf der Wand, Blattwechsel oder Umkehr des Drehsinns

Stand: 11.12.2026, vor jeder Rechnung festgeschrieben. Auftrag des Autors (Karte nach H577): „C als Blattwechsel prüfen“.
Nummern: H578 und k851 (gegen main a36b08b5 und offene PRs geprüft, kein offener PR).

## Frage

H577 fand nachträglich: in allen 288 Zuordnungen des Rasters erscheint die Zeitumkehr C = C16 auf der Wand als Konjugation Ad(x) mit x ∈ {i, j, k}. Die Wand der Kette ist u(θ) = s·i + cos θ·j + sin θ·k mit Drehsinn s (Bit H540). Die drei Konjugationen wirken darauf verschieden: Ad(i) lässt s fest und schiebt θ um π (das ist die Monodromie Ad_d(π) aus k787/H551, der Blattwechsel als Halbverschiebung), Ad(j) und Ad(k) kehren s um. Frage: Kehrt die Zeitumkehr des Bestands, auf die Wand getragen, den Drehsinn um? Dann wäre das Bit H540 die Zeitrichtung (die konjugierte Familie β⁻ = 0,4587 wäre die zeitgespiegelte Kette). Oder ist C nur die Monodromie und lässt den Drehsinn stehen?

## Seed-Eintrag

Kein Eintrag der Seed-Liste kann durch diesen Test fallen (H540 ist eine Restannahme der Wandkette, kein Seed-Eintrag; das Bit der Liste ist B4). Im besten Fall würde die Restannahme „Drehsinn“ als „Zeitrichtung“ erkannt, das wäre eine Gleichsetzung zweier Wahlen, keine Herleitung. Erwartung: Zahl bleibt gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Vorwissen geprüft

- H577 (k850, `woerterbuch_kern_richtungen_h577/`): Klein-äquivariante Wörterbücher (Dimension 16), mit D·C = A″·D Dimension 8 für A″ = Ad(k) und für A″ = Ad(i); C als Ad(x) in allen 288 Zuordnungen (7 Klassen Ad(i), 12 Ad(j), 12 Ad(k)), nachträglicher Befund ohne Vorab-Notiz. Dort als möglicher Folgetest (ii) genannt.
- H575 (k848): C mit κ linear trennt D1 nicht von DW; C und J_B antikommutieren auf dem Kern.
- k776 (Blattvertauschung = Konjugation mit k), k777 P6 (−j = k·j·k), k787 P1 (Ad_d(θ) als einzige Drehfamilie der (j, k)-Ebene, Monodromie Ad_d(π)), H551 (Zustandswirkung der Monodromie d(±π), Drehsinn fest). Hinweis aus H547: Konjugation mit k (k776) und Ad_d(π) (k787) unterscheiden sich auf k. In der Konvention von k820 ist d(θ) = exp(−θ·i/2), also Ad_d(π) = Ad(i).
- H546 (Reihenfolge-Umkehr kehrt in E2 einen Sektor um, σ_rel), H557 (Ad(j) und Transposition kehren den Drehsinn gleich gut um, die Kette entscheidet nicht), H550 (Drehsinn = relative Orientierung von Algebra-Fluss und Ring-Geometrie, kein Wörterbuch Ring ↔ Algebra, H363), k788 (Bit H540, Messvorschrift V8).
- H380 (Kern 45° ⇔ fair unter Zeitumkehr), H534–H538 (Zeitpfeil im OP5-Sonden-Lauf, kein Anschluss an die Wandkette laut Abgleich vom 11.12.), r51/r81 (Tachyon-Abbildung ≠ Zeitumkehr).
- Kein früherer Test hat geprüft, ob C auf der Wand den Drehsinn umkehrt (Suche nach „Zeitumkehr“ zusammen mit „Drehsinn“ in den Wandketten-Ordnern: nur H557, dort Ad(j) gegen Transposition, ohne C).

## Frame und Versatz

Materie-Frame an der Wand zu M, Sedenionen ohne Frame-Abbildung, kein Messwert, kein Fenster. C ist C16 = diag(1⁸, −1⁸) (Zeitumkehr des Bestands, Automorphismus der Cayley–Dickson-Stufung), nicht die Tachyon-Abbildung z ↦ iz und nicht κ. Invariant: die algebraischen Relationen; übersetzt wird nichts.

## Aufbau

- Sedenionen und Operatoren wie in k850 (L8, R8, C, J_B, X, J_L, G; dazu L_a = L(e_a), R_a = R(e_a) für a = 1 … 15).
- Wandalgebra wie in k848/k850. Kräusel-Erzeuger: K_w = ad(i)/2 (also Ad_d(θ) = exp(−θ·K_w) bis auf die Vorzeichen-Konvention von d, die die Rechnung festhält). Drehsinn-Wirkung einer Wand-Abbildung A: ς(A) = +1, wenn A·i = i·A-Bild +i ist, −1 bei −i (für Ad(i) +1, für Ad(j), Ad(k) −1).
- Räume: V_i = {D Klein-äquivariant, D·C = Ad(i)·D}, V_k = {D Klein-äquivariant, D·C = Ad(k)·D} (je Dimension 8 nach H577a), dazu die 31 Klassenvertreter aus k850 (insbesondere die reellen Klassen K23 bis K31).

## Teile und Kriterien

**H578a (exakt, nicht blind; von Hand vor der Rechnung):**
1. Ad(i) = Ad_d(π): s fest, θ ↦ θ + π. Ad(k): s ↦ −s, θ ↦ π − θ. Ad(j): s ↦ −s, θ ↦ −θ. Unter s ↦ −s geht die Schließgleichung der Kette in die der konjugierten Familie über (τ₀ ↦ −τ₀, β⁺(k = 4) ↔ β⁻(k = 4)).
2. Im Dreh-Typ (e₈ ↦ ±i) muss C den Drehsinn umkehren (C e₈ = −e₈ verlangt i ↦ −i), im Spiegel-Typ (e₈ ↦ j) ist beides möglich: Ad(i) (ς = +1) oder Ad(k) (ς = −1).
3. V_i und V_k sind auf dem Kern gleich (α = β, D1) und unterscheiden sich nur um ein Vorzeichen auf einem der 7er-Sektoren; dasselbe D, das C als Ad(i) trägt, trägt C·J_L als Ad(k) (denn J_L ↦ L(j)·R(j) = Ad(j) und Ad(i)·Ad(j) = Ad(k) bis auf ein Vorzeichen der Konjugation). Die Wahl „C ist Monodromie“ gegen „C kehrt den Drehsinn um“ ist im Spiegel-Typ also die Wahl, ob C oder C·J_L die Zeitumkehr der Wand heißt.
4. Der Fluss von G erscheint über D als exp(t·G_j·A″): Drehung mit Rate 3/2 in der Ebene (1, j) und mit Rate 1/2 in der Ebene (i, k); der Umlaufsinn in (i, k) relativ zu (1, j) ist in V_i und V_k entgegengesetzt. Der Fluss von G ist in keinem der beiden Räume die Kräuselung (die dreht in der Ebene (j, k)).
H578a ist erfüllt, wenn 1 bis 4 exakt bestätigt werden (zwei Werkzeuge).

**H578b (blind): Hat die Kräuselung ein Urbild im Bestand, und wie wirkt C darauf?**
Gesucht sind Operatoren Y auf den Sedenionen mit D·Y = c·K_w·D (c ≠ 0 reell) für ein D mit Rang 4 und Kern-Rang 2 aus V_i, aus V_k, aus dem 16-dimensionalen Klein-Raum und aus den reellen Klassenvertretern. Kandidaten für Y, vorab festgelegt:
- (Y1) die Algebra, die L8, R8 und C erzeugen (nach dem Blocksatz erwarte ich hier keine Lösung im Spiegel-Typ, weil K_w die Kern-Achse j in die Richtung k dreht);
- (Y2) einzelne Multiplikationen x·L_a + y·R_a mit einer Einheit e_a, a ∈ {1 … 7, 9 … 15}, (x : y) frei;
- (Y3) Summen über ein Kopien-Tripel bzw. über alle sieben a derselben Hälfte mit gleichen (x : y) (untere Hälfte a ≤ 7, obere Hälfte a ≥ 9).
Da C ein Automorphismus ist, gilt C·L_a·C = +L_a für a ≤ 7 und −L_a für a ≥ 9: ein Urbild aus der unteren Hälfte ist C-gerade (C lässt den Drehsinn der Kräuselung fest), eines aus der oberen Hälfte C-ungerade (C kehrt ihn um).
Kriterium: H578b ist erfüllt, wenn es Urbilder gibt und alle gefundenen Urbilder (über alle Räume mit Lösung) dieselbe C-Parität haben und diese Parität zu ς(A″) des Raums passt (Konsistenz: D·C·Y·C = A″·c·K_w·A″·D). Nicht erfüllt, wenn es kein Urbild gibt oder beide Paritäten vorkommen.

**H578c (blind): Trennt eine Bestandsforderung V_i von V_k?**
Vorab festgelegte Forderungen, je für V_i und V_k ausgewertet (Dimension des Teilraums, der sie erfüllt, mit Rang 4 und Kern-Rang 2):
- (F1) reell (D bildet reelle Sedenionen in die reelle Wandalgebra ab);
- (F2) W′ (Strahlen wie in k850);
- (F3) Kopien-Verträglichkeit: D·ψ = P·D für die Kopien-Drehung ψ (aus k840/k844) mit einem P aus dem Raster 𝔄 ∪ {exp(±(2π/3)·K_w)};
- (F4) kleinster Multiplikativitäts-Defekt: min über D (normiert, D(1) invertierbar) von Σ_{a} ‖D(e_a·e₈) − D(e_a)·D(1)⁻¹·D(e₈)‖² (numerisch, 200 Starts, Saat 578); „trennt“ heißt Verhältnis der Minima > 10 oder ein Minimum exakt 0 und das andere nicht.
Kriterium: H578c ist erfüllt, wenn mindestens eine von F1 bis F3 genau einen der zwei Räume zulässt oder F4 trennt.

## Urteilsregel

- **trägt:** H578b erfüllt mit C-ungeradem Urbild in allen Räumen mit Lösung, und H578c lässt nur den dazu passenden Raum (V_k bzw. Dreh-Typ) zu. Dann kehrt die Zeitumkehr des Bestands den Drehsinn um, H540 = Zeitrichtung (als Gleichsetzung; H540 bleibt eine Wahl).
- **trägt teilweise:** H578b erfüllt (eine Parität), aber H578c trennt nicht; oder H578c trennt, aber die Kräuselung hat kein Urbild.
- **nur umbenannt:** beide Wirkungen kommen vor (V_i und V_k, bzw. Urbilder beider Paritäten), und die Wahl ist „C oder C·J_L als Zeitumkehr der Wand“ bzw. „Kräuselung aus der unteren oder oberen Hälfte“; keine Bestandsforderung wählt.
- **widerlegt:** C lässt in allen Räumen mit Urbild den Drehsinn fest (C ist dort nur Monodromie), oder die Handrechnung a1 bis a3 ist falsch.

## Erwartung (offen gesagt)

Nur umbenannt. Ich erwarte, dass V_i und V_k durch eine umkehrbare Abbildung ineinander übergehen, die mit der Klein-Gruppe vertauscht, dass (Y1) keine Lösung hat und dass unter (Y2) Urbilder beider Hälften vorkommen. Nicht sicher bin ich bei F3 und F4 und bei den reellen Klassen: im reellen Dreh-Typ ist ς = −1 erzwungen (a2), dort könnte H578b eindeutig ausfallen.

## Werkzeuge und Grenzen

Python (sympy exakt für a und für die Lösungsräume, numpy für F4 und die (x : y)-Suche), Wolfram als unabhängige Gegenprobe für a1 bis a4 und für die gefundenen Urbilder. Qiskit passt nicht (keine Schaltung), HDL-Vergleich entfällt. Arbeitsspeicher vor dem Lauf prüfen. Grenzen: nur die genannten Kandidaten Y1 bis Y3, nur ℂ-lineare D in eine Kopie der Wandalgebra, S ∈ {i, j, k} (keine gedrehte Achse χ), Kräuselung als ad(i)/2 gesetzt (H280, K = 2 geht nicht ein, nur die Ebene). Die Lesart „Urbild der Kräuselung im Bestand“ ist selbst gesetzt (H550: es gibt kein Wörterbuch Ring-Geometrie ↔ Algebra); ein „trägt“ stünde unter diesem Vorbehalt.
