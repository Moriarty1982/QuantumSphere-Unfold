# H369 · Haben der Versatz 5/4 aus H274 und das Spinor-Gewicht 3/2 dieselbe Herkunft?

02.12.2026, vor der Rechnung. Anlass: H368 (trägt teilweise). Die flache Gleichung erster Ordnung auf dem Zylinder ℝ × S³ legt das Gewicht w* = 3/2 fest; der Kern sieht (k+1)² + 5/4. Zieht man den Versatz 5/4 aus H274 ab (J = −G² − 5/4, auf dem Kern J = +1), steht (k+1)² da. Auftrag des Autors „ja“ (2.12.2026, 22:23) zur Empfehlung aus H368. Nummern H369, k597 (Wolfram, Hauptrechnung), k597b (Python, Gegenprobe), gegen main und die offenen Zweige geprüft. Arbeitsteilung nach der Regel des Autors vom selben Tag: Hypothese, Kriterium und Urteil schreibt das starke Modell, die Gegenprobe ein kleineres.

## Die zwei Zahlen

- **G-Seite (Bestand, exakt):** G = −½L(e₈) − R(e₈), L und R vertauschen, L² = R² = −1. Also −G² = ¼ + 1 − LR = 5/4 + J. Auf dem Kern ist J = +1, also |G| = ½ + 1 = 3/2; auf den Richtungen J = −1, |G| = 1 − ½ = ½. Die 3/2 am Kern ist die Summe der Gewichte von L und R im Spin-Lift, die 5/4 die Summe ihrer Quadrate.
- **Zylinder-Seite (H368):** w* = (d − 1)/2 aus {x̸, K} = (d − 1) x̸ in d flachen Dimensionen; für d = 4 (drei Querrichtungen der Kugel S³ plus Tiefe) ist w* = 3/2.

## Hypothese

Beide 3/2 sind dieselbe Zahl: Es gibt eine native Verbindung, die w* mit |G| am Kern gleichsetzt, sodass J = +1 auf dem Kern der Grund für p₈² = 1 und damit für (k+1)² ist.

## Teilweise nicht blind

Analytisch absehbar: w*(d) = (d − 1)/2 hängt von der Zahl der flachen Richtungen ab, |G| am Kern nicht. Die Gleichheit gilt dann nur bei d = 4. Dass d = 4 aus G folgt, ist nicht absehbar; ebenso nicht, ob ein Gewicht aus der ganzen Algebra ℝ[G] = span{1, L(e₈), R(e₈), L(e₈)R(e₈)} (H274) die Rolle von w* übernehmen kann, und ob die nachträgliche Beobachtung aus H368 (auf Kern und Austauschträger steht n(n+2) − G²) für andere d hält.

## Vorwissen geprüft

H247 (Spin-Lift, Ladungen 3/2 : ½), H270 (Symbol, Versatz ½), H274 (J = −G² − 5/4 einzige Involution aus G, ℝ[G] ≅ ℂ ⊕ ℂ), H288 (−G² = 2C + ¼, |G| = j + ½), H290/H295 (G = −3i/2 am Kern, −i/2 auf den Richtungen), H367, H368. Ordner `j_eindeutig_h274`, `op2_dirac_nativ_h270`, `eingabe_halb_h288`, `tiefe_radius_h368`. Zurückgestellte Ideen I1–I8 gesichtet, keine greift direkt.

## Rechnung

1. Für d = 2 … 8 (Tiefe e₈ plus d − 1 Querrichtungen; je d alle Teilmengen bis zu einer festen Zahl, mindestens die Fano-Gerade und eine Nicht-Gerade, wo möglich): Zahl c mit {x̸, K} = c x̸; Kompression C (K − c/2)² C; Spektrum von A (K − c/2)² A auf harmonischen Polynomen vom Grad n = 1, 2.
2. Bei d = 4: allgemeines Gewicht W ∈ ℝ[G] (vier Koeffizienten) mit {x̸, K − W} = 0. Gibt es außer W = 3/2 eine Lösung, insbesondere eine mit W = |G| oder W² = −G²?
3. Prüfung der Beobachtung „Kompression = n(n + d − 2) − G²“ auf Kern und Austauschträger für jedes d.

## Kriterien

- **Trägt:** Ein nicht-skalares W ∈ ℝ[G] erfüllt {x̸, K − W} = 0 und ist auf dem Kern 3/2, oder die Gleichheit w* = |G|_Kern folgt für jedes zulässige d aus einer Identität (d = 4 erzwungen durch G). Dann wäre J = +1 der Grund für (k+1)², und in S2/C2 fiele die Setzung p₈² = 1 weg.
- **Trägt teilweise:** Nur skalares W; die Gleichheit gilt bei d = 4 als Operator-Identität auf Kern und Austauschträger (n(n+2) − G²), aber d = 4 ist gesetzt (Kugel S³ = SU(2)).
- **Widerlegt:** Nur skalares W, und die Beobachtung aus H368 ist eine reine Zahlengleichheit (sie bricht für jedes d ≠ 4 auf mindestens einem der beiden Teile, ohne eine Regel, die d = 4 auszeichnet).

**Seed-Liste:** Bei „trägt“ würde die in H368 umbenannte Setzung p₈² = 1 hergeleitet (Zahl der Einträge gleich, aber S2 enger). Sonst Zahl gleich. Kein Parameter wird an β angepasst.
