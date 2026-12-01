# Vorab-Notiz H326 (k553): Sind die Struktur aus H125 und die Zeit-Einheit R(e₈) aus H325 dieselbe Aussage?

Stand 01.12.2026, vor der Rechnung. **Teilweise nicht blind** (siehe unten). Anlass: Weggabel 2 aus H325; der Autor wählt am 01.12.2026
beide Alternativen, nacheinander, je als eigene Hypothese (H326, danach H327). Bezug: OP4 (Vorzeichen von δ_CP), Setzung S1 aus H125.
Nummern H326 und k553 gegen `main` und die offenen Zweige geprüft (frei).

## Vorwissen geprüft
- **H125 (k252, r14.4):** Familien-su(2) aus R(e₇), R(e₈), R(e₁₅). [R₇, R₈] = −2R₁₅ auf dem Leptonblock H_n = span(1, e₇, e₈, e₁₅), +2R₁₅ auf
  dem farbigen Block (12 Richtungen). Bargmann-Invariante 1/4 ∓ i/4. Brücke zur CP-Phase: Setzung S1 (CP entsteht in beiden Sektoren gleich
  aus der Familienstruktur); mit J_CKM > 0 folgt sin δ_PMNS < 0.
- **H162, Erkundung k361 (r65):** Das relative Vorzeichen von H125 hängt nicht an Ladungsachse und Ladungstyp, aber an der Setzung, dass
  **dieselbe Seite der Multiplikation** (R auf beiden Sektoren) die Familie trägt. Mit verschiedenen Seiten sind beide Sektoren gleich
  orientiert. Stufe B hängt an S1 **und** an dieser Setzung.
- **H266, H267:** L(e₈) = R(e₈) auf dem Kern span(1, e₈), L(e₈) = −R(e₈) auf den 14 Richtungen. G = −½L(e₈) − R(e₈).
- **H325 (k552):** G = −I·H mit I = R(e₈) und H positiv (3/2 Kern, ½ Richtungen); relativ zu I ist sin δ_CP < 0 unter den Setzungen
  (a) Zeit längs des Flusses von G, (b) positive Frequenz, (c) ℂ-lineares Wörterbuch. Die Phase der Richtungsfelder ist −θ/2 für **jede**
  Richtung. H325 rechnet im Kopien-Wörterbuch (Generationen = drei Richtungen n_k), H125 im Familien-Wörterbuch (Generationen = Dublett der
  Rechtswirkung).
- Suche nach „Kommutant“, „Seite der Multiplikation“, „Präzession“ zusammen mit G: kein Vorbefund für die Verbindung unten.
- Zurückgestellte Ideen I1 bis I7: kein Auslöser trifft zu.

## Frage, genauer
„Dieselbe Aussage“ wird in vier Stufen geprüft:
1. Liegen beide Befunde im selben Raum, und ist das Blockvorzeichen von H125 durch die Beziehung „L gegen R“ aus H266/H325 ausdrückbar?
2. Folgt die Setzung „dieselbe Seite“ (k361) aus der Zeit-Einheit: Muss die Familie die Seite R tragen, wenn ihr e₈-Erzeuger die Zeit-Einheit
   des Blocks ist?
3. Hat die Familie relativ zum Fluss von G auf beiden Blöcken eine eindeutige, entgegengesetzte Orientierung (das wäre das relative
   Vorzeichen von H125, gebunden an den Anker Zeitrichtung statt an eine gemeinsame abstrakte Einheit i)?
4. Ist die Brücke S1 damit ersetzt: Sind die Phase der Richtungsfelder (H325) und die Orientierung der Familie (H125) durch eine Rechnung im
   Bestand verbunden, sodass das Lepton-Vorzeichen aus H325 das Quark-Vorzeichen ohne eigene Regel festlegt?

## Aufbau (k553 Python, k553b Wolfram exakt)
- **Teil A (gemeinsamer Raum).** Sedenion-Tafel aus k552 (`mul_rek`) gegen die Tafel des Familien-Moduls aus H125
  (`op3_family_su2_right_action_2026_11_14.py`): gleich, oder durch eine angegebene vorzeichenbehaftete Umbenennung der Basis gleich. Blöcke
  H_n, farbig; Kern, Richtungen.
- **Teil B (Identität).** T_a = −L(e_a)R(e_a) (also L_a = T_a R_a). Σ aus [R₇, R₈] = −2 Σ R₁₅. Prüfen: Σ = T₇T₈T₁₅ auf ganz 𝕊; Gegenstück für
  die Linkswirkung. Ohne Kriterium: dieselbe Identität für alle Tripel (a, b, c) aus e₁…e₁₅ mit e_a e_b = ±e_c (Anzahl, wo sie gilt).
- **Teil C (Seite).** Für jede der 8 Seitenwahlen (X₇, X₈, X₁₅) ∈ {L, R}³ und jeden Block: Schließt [X₇, X₈] = λX₁₅ (zyklisch) zu einer
  su(2)? Zeit-Einheit des Blocks = Polarfaktor von G auf dem Block. Welche schließenden Wahlen haben X₈ gleich der Zeit-Einheit?
- **Teil D (Orientierung relativ zum Fluss).** Ad_{S(θ)} X = S(θ) X S(−θ) für X = R₇ auf beiden Blöcken: Drehung in der Ebene (R₇, R₁₅),
  Drehsinn und Winkelgeschwindigkeit je Block; Bild unter dem Zeitumkehr-Spiegel C. Dazu die Bargmann-Invariante je Block wie k252.
- **Teil E (Brücke).** Phase der Richtungsfelder u(φ, n) unter S(θ) für n im Leptonblock (e₇, e₁₅) und im farbigen Block; Vergleich mit dem
  Drehsinn aus Teil D. Prüfgleichung aus H325 (Ströme als Kommutatoren, Flavor-i = I) für die Familien-Erzeuger selbst: [X₇, X₁₅] gegen I·X.

## Entscheidungskriterien (fest)
- **K1 (ein Raum, eine Identität):** Die Tafeln stimmen überein (gegebenenfalls nach angegebener Umbenennung), und Σ = T₇T₈T₁₅ gilt exakt
  (Rest ≤ 10⁻¹²).
- **K2 (Seite hergeleitet):** Auf beiden Blöcken ist unter den schließenden Seitenwahlen, deren e₈-Erzeuger die Zeit-Einheit des Blocks ist,
  genau die Wahl (R, R, R).
- **K3 (Orientierung relativ zum Fluss):** Ad_{S(θ)} dreht die Ebene (R₇, R₁₅) auf jedem Block mit einem einheitlichen Drehsinn, und der
  Drehsinn ist auf Leptonblock und farbigem Block entgegengesetzt; im Spiegelzweig kehren beide um.
- **K4 (S1 ersetzt):** Die Phase der Richtungsfelder unter dem Fluss hat auf den beiden Blöcken dasselbe Vorzeichenverhältnis wie der
  Drehsinn der Familie (also entgegengesetzt auf Lepton- und Farbblock), **oder** die Prüfgleichung aus H325 bindet beide in einer Rechnung.
  Dann legt das Lepton-Vorzeichen aus H325 das Quark-Vorzeichen fest, ohne eigene Regel.
- **Urteil:** *trägt*, wenn K1 bis K4 erfüllt sind (S1 wäre keine eigene Setzung mehr). *Trägt teilweise*, wenn K1 und K3 erfüllt sind und K4
  nicht; die Ergebnis-Notiz sagt dann, was von S1 und von der Seiten-Setzung übrig bleibt. *Widerlegt*, wenn K1 oder K3 scheitert.

## Was nicht blind ist
Auf Papier vor dieser Notiz skizziert (mit der Oktonion-Regel für H ⊕ Hℓ, nicht in den Sedenionen nachgerechnet): T_a ist +1 auf span(1, e_a)
und −1 sonst, also T₇T₈T₁₅ = +1 auf H_n und −1 auf dem farbigen Block (K1 erwartet erfüllt); auf dem farbigen Block ist G = −½R(e₈), auf dem
Leptonblock vertauscht L(e₈) mit der Familie, also Ad_S R₇ = cos 2θ·R₇ − sin 2θ·R₁₅ (Leptonen) und cos θ·R₇ + sin θ·R₁₅ (farbig): K3 erwartet
erfüllt, Verhältnis −2 : 1. Aus H325 ist bekannt, dass die Phase der Richtungsfelder für jede Richtung −θ/2 ist: **K4 erwartet nicht
erfüllt.** **Blind** sind: der Tafelvergleich, Teil C (Schließen gemischter Seiten auf dem farbigen Block), die Abzählung über alle Tripel,
die Prüfgleichung für die Familien-Erzeuger. **Erwartung: trägt teilweise.**

## Folge, vorab festgelegt
Register v5.8.0 und die Vorhersage von H125 (sin δ_PMNS < 0, Frist 31.12.2035) bleiben unverändert. Bei „trägt“ würde S1 in der nächsten
Version als hergeleitet geführt; das entscheidet der Autor. Bei „trägt teilweise“ wird benannt, welcher Teil von S1 bleibt. Keine
Companion-Runde aus diesem Test ohne Entscheidung des Autors. Bilanz-Regel: H324 und H325 trugen teilweise (Bilanz in H325); trägt auch H326
nur teilweise, folgt nach H327 eine gemeinsame Bilanz.
