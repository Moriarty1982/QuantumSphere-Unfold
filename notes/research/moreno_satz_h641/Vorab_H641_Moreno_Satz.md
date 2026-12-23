# Vorab-Notiz H641: Morenos Satz über alternative Elemente selbst beweisen

**Stand:** 23.12.2026, vor dem Ausschreiben des Beweises, vor jeder Rechnung, vor der Gegenprobe und vor dem Gegenlesen
festgelegt. Wahl des Autors vom 23.12.2026 (14:53 UTC) auf der Karte nach H640: „Morenos Satz selbst beweisen“ (den zitierten
Satz über alternative Elemente selbst beweisen; dann steht die Sorte der Standard-Kopie ohne fremde Quelle). Nummern: H641,
k916 (gegen main 800ecf5 geprüft, keine offenen PRs), Runde voraussichtlich v5-r158. Modell: Claude Fable 5.2 (Cloud-Thread)
für Satz, Beweis, Kriterien und Urteil; Rechnung, Gegenprobe, Gegenlesen und Buchführung durch Subagenten (Sonnet, das
Gegenlesen mit Opus) und Wolfram.

**Blindheit (offen gesagt): überwiegend nicht blind.** Die Aussage ist bekannt (Moreno 2004, Theorem 3.3). Morenos Beweis wurde
vor dieser Notiz gelesen (§ 1 bis § 3). Der Beweisweg unten ist **vor dieser Notiz von Hand skizziert**, ohne Rechner; er
weicht von Morenos Weg ab (siehe „Beweisweg“). Nicht blind ist auch die Zahl 16 in Ansage A1 (Handrechnung). **Blind sind:**
ob die ausgeschriebene Fassung das Gegenlesen besteht, alle Rechenproben, und die Zahlen der Ansage A2 (Stufen 4 und 5), die
noch nie gerechnet wurden.

**Angehaltener Strang:** keiner berührt. Reine Algebra hinter H638 bis H640.

## Frage

H640 (Runde v5-r157) zeigt: Die Sorte der Standard-Kopie besteht aus den 3^k Kopien mit vollem Träger und affiner Phase. Dass
das genau die Kopien aus alternativen Elementen sind, hängt dort an einem zitierten Satz (Moreno, arXiv:math/0404395,
Theorem 3.3), dessen Beweis für den kleinsten Fall eine Lücke hat (H640, L3). Hier soll der Satz im Bestand selbst bewiesen
werden, für alle Stufen und ohne fremde Quelle.

## Vorwissen geprüft

- **H640** (`notes/research/kopien_turm_sorten_h640/`, Runde v5-r157): Zitat des Satzes, Lücke L3 (Morenos Theorem 2.3 ist erst
  ab Dimension 16 formuliert), Ergänzung des Schritts für Oktonionen aus Lemma v5-r155.5; alternative Elemente direkt geprüft
  auf Stufe 7. Folgetest „Morenos Theorem 3.3 selbst beweisen“ in der Ergebnis-Notiz.
- **H638, Nachtrag k913c**: auf Stufe 6 bestehen genau 27 der 81 oktonionischen Kopien aus alternativen Elementen.
- **Literatur** (`Literatur_H640.md`, Frage 5, und erneuter Abruf des Volltexts am 23.12.2026): Moreno beweist 3.3 über
  L²_(a,b)(x, y) = (A x − S ȳ, A y + S x̄) mit A = L_a² + R_b², S = (a, ·, b) und über sein Theorem 2.3 („(a, x, b) = 0 für alle x
  ⇒ a, b linear abhängig“, die Vermutung von Yiu; andere Beweise bei Eakin und Sathaye 1990 und Khalil und Yiu 1997, beide
  nicht gelesen). Theorem 2.3 braucht bei ihm Lemma 1.1 bis 2.1 und Fallunterscheidungen nach dem Anteil längs ẽ₀; Lemma 2.1
  gilt nur für n ≥ 4. Flexibilität und L_a schiefsymmetrisch zitiert er (Schafer 1954; Moreno 1998).
- **Bestand:** Lemma v5-r155.3 (Bilinearität, Eins, Konjugation als Anti-Involution, x x̄ = |x|², Basisprodukte ±e_{x⊕y}).
  Flexibilität und die Adjunktionsregel ⟨xy, z⟩ = ⟨y, x̄z⟩ stehen **nicht** im Bestand (Suchmuster „flexib“, „Yiu“ über
  `notes/`, `sources/research/parts/`, `formal/`, `wiki/` ohne einschlägigen Treffer). H588/H591 (Assoziator in den
  Unteralgebren, Lean) betreffen nur Basis-Tripel der Sedenionen.
- **Seed-Liste:** kein Eintrag betroffen. P3 und B4 bleiben.

## Bezeichnungen (wie in H638)

A₀ = ℝ, A_{k+1} = A_k × A_k mit (a, b)(c, d) = (ac − d̄ b, da + b c̄) und conj(a, b) = (ā, −b). Rein (imaginär): x̄ = −x.
(x, y, z) = (xy)z − x(yz). L_a x = ax, R_a x = xa. x heißt **alternatives Element**, wenn (xx)y = x(xy) für alle y.
In A_n = A_{n−1} × A_{n−1}: u = (0, 1), ã = au, D = {1, u}^⊥ (beide Komponenten rein).

## Satz (Behauptung)

**Satz A (Moreno, Theorem 3.3).** Sei n ≥ 3 und seien a, b ∈ A_n rein. Dann ist (a, b) genau dann ein alternatives Element
von A_{n+1}, wenn a und b alternative Elemente von A_n und linear abhängig sind.

**Satz B (Hilfssatz; Vermutung von Yiu für reine Elemente).** Sei n ≥ 3 und seien a, b ∈ A_n rein mit (a, x, b) = 0 für alle
x ∈ A_n. Dann sind a und b linear abhängig.

**Folgerung C.** Der letzte Satz von Teil (5) des Satzes v5-r157.2 gilt ohne Zitat.

## Beweisweg (von Hand skizziert, vor dieser Notiz)

Zugelassen sind nur: die Verdopplungsformel, Lemma v5-r155.3 und elementare lineare Algebra. **Nicht** benutzt werden sollen
F1 (𝕆 alternativ), F2, Lemma v5-r155.5 und jede Literatur.

1. **G1 (Adjunktion):** ⟨xy, z⟩ = ⟨y, x̄z⟩ = ⟨x, zȳ⟩ in jedem A_k (Induktion). Folgen: L_a, R_a schief für reines a;
   Re(pq) = −⟨p, q⟩ und pq + qp = −2⟨p, q⟩ für reine p, q.
2. **G2 (Flexibilität):** (xy)x = x(yx) in jedem A_k (Induktion über die Verdopplung; gebraucht: Quadrate reiner Elemente und
   Antikommutatoren reiner Elemente sind reell). Linearisiert: (x, y, z) = −(z, y, x). Folge: b(bc) = (cb)b für reines b.
3. **G3 (Spur):** R_{e_k} ist eine vorzeichenbehaftete Permutation der Basis, also orthogonal; daher
   Σ_k |a e_k|² = 2^n |a|² für jedes a ∈ A_n.
4. **U (Regeln für u):** (zu)w = −(zw)u für w ∈ D; daraus w(uz) = −u(wz) für w ∈ D; z(wu) = u(zw) für z, w ∈ D; (zu)u = −z;
   mit u vertauschen genau die Elemente von ℝ1 + ℝu.
5. **Formel:** Für reine a, b und x = (a, b): L_x²(c, d) = (A c + S d̄, A d − S c̄) mit A = L_a² + L_b², S = (a, ·, b). Also:
   x alternativ ⇔ A = −(|a|² + |b|²) und S = 0.
6. **Satz B:** V = span{a, b} sei zweidimensional. Dann S_{v,w} = 0 für alle v, w ∈ V. Wähle a ∈ V ∩ D mit |a| = 1 und
   b ∈ V, b ⊥ a, |b| = 1, b = b′ + q u. Aus (a, u, b) = 0 folgt ab′ = s u, aus (a, a, b) = 0 dann b = −s ã + q u. Für
   x ∈ {1, a, ã, u}^⊥ ist (a, x, ã) = −2 u(a(ax)) und (a, x, u) = −2 u(ax), also s·a(ax) = q·ax; mit L_a schief folgt ax = 0.
   Auf span{1, a, ã, u} erhält L_a die Norm. Also Σ |a e_k|² = 4, gegen G3 für n ≥ 3.
7. **Satz A** aus 5 und 6.

Abweichung von Moreno: keine Kette Lemma 1.1 bis 2.1, keine Fallunterscheidung nach dem Anteil längs u (die Wahl a ∈ V ∩ D
ersetzt sie), die Spur ersetzt sein Lemma 2.1, und der Fall n = 3 ist mit erfasst.

## Ansagen (für die Rechnung)

- **A1 (nicht blind, Handrechnung):** Für n = 3 ist ‖S_{a,b}‖² := Σ_k |(a, e_k, b)|² = 16·(|a|²|b|² − ⟨a, b⟩²) für alle reinen
  a, b.
- **A2 (blind):** Für n = 4 und n = 5 ist ρ(a, b) := ‖S_{a,b}‖² / (|a|²|b|² − ⟨a, b⟩²) auf linear unabhängigen reinen Paaren
  nach unten durch eine positive Zahl beschränkt (Satz B und Kompaktheit). Die Werte von Minimum und Maximum sind nicht
  vorhergesagt; sie werden gerechnet und aufgezeichnet.
- **A3 (blind in den Zahlen):** exakte Proben (ganzzahlige Zufallsvektoren, feste Saat 641) geben keine Abweichung.

## Kriterien (vorab)

- **a (Beweis):** Die Runde enthält einen Beweis von Satz A und Satz B für alle n ≥ 3, jeder Schritt ausgeschrieben, gestützt
  nur auf die Verdopplungsformel, Lemma v5-r155.3 und elementare lineare Algebra. Zwei unabhängige Gegenleser
  (Modell-Instanzen) finden am Ende keinen Fehler und keine Lücke. Regel für gefundene Lücken wie in H639/H640: eine Lücke,
  die ohne Änderung der Aussage und ohne weitere Hilfsmittel geschlossen wird, lässt a erfüllt („mit geschlossenen Lücken“),
  wird aber einzeln genannt. Braucht die Schließung ein weiteres Hilfsmittel (etwa F1 oder ein Zitat), ist a nur teilweise
  erfüllt. Ein nicht behebbarer Fehler oder ein Gegenbeispiel: a nicht erfüllt.
- **b (exakte Proben, k916):** mit ganzzahligen Zufallsvektoren, exakt gerechnet, je mindestens 200 Stichproben:
  b1 G1 und G2 für k = 1 bis 6; b2 G3 für n = 3 bis 6; b3 die Regeln U und die zwei Assoziator-Formeln aus Schritt 6 für
  n = 3 bis 6; b4 die Formel aus Schritt 5 für n = 3 bis 5; b5 Satz A direkt für n = 3, 4, 5: (i) a alternativ und b = λa:
  Alternator von (a, b) exakt null auf allen Basiselementen; (ii) a, b linear unabhängig: Alternator ≠ 0; (iii) b = λa mit
  nicht alternativem a (n ≥ 4): Alternator ≠ 0. Erfüllt, wenn es in keiner Probe eine Abweichung gibt.
- **c (Ansagen):** A1 exakt bestätigt (Polynomidentität auf Zufallsvektoren, 0 Abweichungen). A2: das numerische Minimum von ρ
  über mindestens 200 Starts je Stufe liegt über 10⁻³. Ein Minimum unter 10⁻⁸ wäre ein Gegenbeispiel zu Satz B.
- **d (Gegenprobe):** Wolfram rechnet b2, b4, b5 (auf denselben, aus der Python-Ausgabe übernommenen Vektoren) und A1, A2
  unabhängig nach (eigene Implementierung der Verdopplung); alle verglichenen Werte gleich, A2 auf 6 Stellen.

**Urteil:** *trägt*, wenn a, b, c und d erfüllt sind. *Trägt teilweise*, wenn a nur teilweise erfüllt ist oder der Beweis nur
einen Teil (etwa nur n ≥ 4 oder nur eine Richtung) deckt. *Widerlegt*, wenn a nicht erfüllt ist oder b, c ein Gegenbeispiel
liefern.

## Seed-Liste

Kein Eintrag kann durch diesen Test fallen (reine Algebra; 6 Zahlen, 1 Bit, 8 Setzungen bleiben). Gewinn bei „trägt“: eine
zitierte Voraussetzung von v5-r157.2 Teil (5) entfällt.

## Frames und Werkzeuge

Kein Frame berührt (Algebra des Turms, wie H638 bis H640; Frame-Werkzeug-Matrix: nicht anwendbar). Werkzeuge: Python (exakte
ganze Zahlen; numpy/scipy nur für A2) als Hauptrechnung, Wolfram Language als Gegenprobe. Qiskit ist ungeeignet (keine
Schaltung). Lean: nicht Teil dieses Tests; als Grenze genannt.

## Grenzen (vorab)

- Der Satz deckt nur Paare (a, b) mit reinen a, b. Elemente mit Anteil längs u (Morenos Proposition 3.1) sind nicht Teil der
  Behauptung; H640 braucht sie nicht.
- Kein Mensch prüft den Beweis. Morenos Beweis war bekannt; der Weg ist also nicht unabhängig gefunden.
- Die Proben b und c zeigen keine Allgemeinheit; sie können nur Fehler finden.
