# Ergebnis H326 (k553): Das Blockvorzeichen von H125 ist „L gegen R“ dreimal; relativ zum Fluss von G dreht die Familie auf Leptonen und Quarks gegensinnig; S1 bleibt eine eigene Setzung

**Datum:** 2026-12-01. **Vorab:** `Vorab_H326_S1_Zeiteinheit.md` (Commit 4708265b, vor der Rechnung).
**Urteil: trägt teilweise** (K1 und K3 erfüllt, K2 nur auf dem Leptonblock, K4 nicht; so erwartet). **Teilweise nicht blind:** K1, K3 und das
Scheitern von K4 waren auf Papier skizziert. **Blind** waren der Tafelvergleich, Teil C (Seitenwahlen), die Abzählung über alle 35 Tripel
und die Beziehung der Familien-Erzeuger zur Zeit-Einheit. OP4 bleibt offen, das Register bleibt, wie es veröffentlicht ist.

## Werkzeuge und Prüfungen
- `k553_test_h326.py` → `k553_out.txt` (Python: numpy, scipy `expm` und `polar`; Sedenionen wie k552; Vergleichstafel aus
  `op3_sedenion_reference_2026_11_13.py`, dem Modul hinter H125). Keine Warnungen.
- `k553b_gegenprobe.wl` → `k553b_out.txt` (Wolfram Language, exakt: eigenes Produkt, alle Teile symbolisch bzw. rational, Fluss symbolisch
  in t). Ein Lauf. Alle gemeinsamen Aussagen stimmen mit Python überein.
- Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung, kein endlicher Such- oder Guard-Ablauf).
- Grenzen: Es wird nur die Struktur verglichen (Stufe A von H125). Ein Mischungsmodell für Quarks im Kopien-Wörterbuch gibt es im Bestand
  nicht; deshalb kann dieser Test das Vorzeichen von J_CKM nicht aus einer Matrix ablesen.

## Antwort auf die Frage
**Nein, es ist nicht dieselbe Aussage, aber es ist dieselbe Algebra.** Beide Befunde stehen im selben Raum mit derselben Tafel, und das
Blockvorzeichen von H125 ist exakt das Produkt dreier Vorzeichen „L gegen R“ der Art, die H325 für e₈ benutzt. Gebunden an den Fluss von G
dreht die Familie auf Leptonen und Quarks gegensinnig. Die Phase der Richtungsfelder, aus der H325 das Lepton-Vorzeichen liest, ist dagegen
auf allen Richtungen gleich. Das Lepton-Vorzeichen aus H325 legt das Quark-Vorzeichen deshalb nicht fest; die Brücke S1 bleibt gesetzt.

## Was gerechnet ist
1. **Ein Raum (Teil A).** Die Tafel aus k552 und die Tafel des Familien-Moduls stimmen Eintrag für Eintrag überein (Abweichung 0).
   e₇e₈ = +e₁₅. L und R von e₇, e₈, e₁₅ lassen Leptonblock H_n = span(1, e₇, e₈, e₁₅) und farbigen Block fest; G ist blockdiagonal.
2. **Die Identität (Teil B, exakt).** T_a = −L(e_a)R(e_a) ist +1 auf span(1, e_a) und −1 sonst, für alle a (H266 ist der Fall a = 8).
   Mit [R₇, R₈] = −2 Σ R₁₅ gilt **Σ = T₇T₈T₁₅**: +1 auf dem Leptonblock, −1 auf dem farbigen. Für die Linkswirkung gilt
   [L₇, L₈] = +2 Σ L₁₅, also auf jedem Block das umgekehrte Vorzeichen von R (das ist k361).
   **Blind, ohne Kriterium:** Unter den 35 Tripeln mit e_a e_b = ±e_c gilt die Identität genau für die sieben Tripel durch e₈,
   (a, 8, a + 8) mit a = 1…7. Für die sieben Oktonion-Geraden ist Σ ein Vorzeichenoperator, aber ein anderer; für die übrigen 21 ist Σ kein
   Vorzeichenoperator. Die Identität hängt also an e₈, nicht an e₇: Jede Richtung a hat ihren eigenen „Leptonblock“ span(1, e_a, e₈, e_{a+8}).
3. **Die Seite (Teil C).** Zeit-Einheit des Blocks = Polarfaktor von G auf dem Block = R(e₈) auf beiden Blöcken (H = ½ und 3/2 auf dem
   Leptonblock, ½ auf dem farbigen).
   - **Leptonblock:** Von den acht Seitenwahlen schließen nur (L, L, L) und (R, R, R) zu einer su(2). Nur (R, R, R) hat die Zeit-Einheit als
     e₈-Erzeuger. **Für Leptonen folgt die Seite R aus der Zeit-Einheit.**
   - **Farbiger Block:** Alle acht Wahlen schließen. Vier haben die Zeit-Einheit als e₈-Erzeuger: (R, R, R) und (L, R, L) mit λ = +2,
     (L, R, R) und (R, R, L) mit λ = −2. **Für Quarks legt die Zeit-Einheit die Seite nicht fest.** Es bleibt eine Wahl: e₇ und e₁₅ auf
     derselben Seite (dann λ = +2, entgegengesetzt zu den Leptonen) oder auf verschiedenen (dann λ = −2, gleich wie die Leptonen).
4. **Orientierung relativ zum Fluss (Teil D, exakt).** S(θ) R₇ S(θ)⁻¹ = cos(wθ) R₇ + sin(wθ) R₁₅ mit **w = −2 auf dem Leptonblock und
   w = +1 auf dem farbigen Block**. Im Spiegelzweig (−θ) kehren beide um. Bargmann-Invariante wie in k252: 1/4 − i/4 und 1/4 + i/4.
   Dazu (Teil E): I·R₇ = +R₁₅ auf dem Leptonblock, −R₁₅ auf dem farbigen, mit I = R(e₈).
5. **Die Brücke (Teil E).** Unter dem Fluss läuft die Phase der Richtungsfelder u(φ, e_i) für alle i = 1…7 gleich, −θ/2 bezüglich I, auch für
   die Richtung e₇ mit Partner e₁₅, die im Leptonblock liegt. Die Familie dreht mit −2 bzw. +1. Die beiden Größen haben verschiedenes
   Blockverhalten.

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A | Tafeln gleich (Abweichung 0), Blöcke fest | K1 | erfüllt (blind) |
| B | Σ = T₇T₈T₁₅ exakt; gilt genau für die 7 Tripel durch e₈ | K1 | **erfüllt** (Identität nicht blind, Abzählung blind) |
| C | Leptonblock: nur (R, R, R) mit Zeit-Einheit. Farbiger Block: vier Wahlen, λ = ±2 | K2 | **nicht erfüllt** (Leptonen ja, Quarks nein; blind) |
| D | w = −2 (Leptonen), +1 (farbig), je einheitlich; Spiegelzweig kehrt beide um | K3 | **erfüllt** (nicht blind) |
| E | Richtungsphase −θ/2 auf allen Richtungen; Familie −2 und +1; keine Rechnung im Bestand bindet beide | K4 | **nicht erfüllt** (so erwartet) |

## Urteil nach den festen Kriterien
- **K1 erfüllt.** Ein Raum, eine Tafel, und Σ ist das Produkt der drei Vorzeichen „L gegen R“.
- **K2 nicht erfüllt.** Die Seite folgt für Leptonen, für Quarks nicht.
- **K3 erfüllt.** Relativ zum Fluss von G ist die Familie auf den Blöcken gegensinnig orientiert.
- **K4 nicht erfüllt.** S1 ist nicht ersetzt.
- **trägt teilweise.**

## Was davon Fortschritt ist und was nicht
- **Fortschritt:** Das relative Vorzeichen von H125 braucht keine gemeinsame abstrakte Einheit i mehr. Es lässt sich an den Fluss von G
  binden: Längs der Zeit des Zweigs dreht die Familie der Leptonen mit −2, die der Quarks mit +1. Das ist eine Aussage ohne Konvention; der
  Spiegelzweig kehrt beide um.
- **Fortschritt (blind):** Für Leptonen ist die Seiten-Setzung aus k361 keine eigene Setzung mehr, wenn man Setzung (a) aus H325 annimmt
  (die Zeit läuft längs des Flusses von G). Für Quarks bleibt sie, in schärferer Form: e₇ und e₁₅ auf derselben Seite.
- **Fortschritt (blind):** Die Identität Σ = T T T ist an e₈ gebunden. Die Achse, die in H325 die Zeit-Einheit trägt, ist dieselbe, die in
  H125 das Blockvorzeichen möglich macht.
- **Kein Fortschritt:** S1 bleibt. Der Grund ist benannt: H325 liest das Vorzeichen aus der Phase der Richtungsfelder im Kopien-Wörterbuch
  (Generationen = drei Richtungen), H125 aus der Orientierung des Familien-Dubletts (Generationen = Dublett der Rechtswirkung). Die Phase
  unterscheidet die Blöcke nicht, die Orientierung schon. Zwischen den beiden Wörterbüchern gibt es im Bestand keine Abbildung.
- **Nachträglich, zählt nicht:** Die Regel „Vorzeichen der CP-Phase = Drehsinn der Familie längs der Zeit“ gäbe sin δ_PMNS < 0 und
  J_CKM > 0. Das ist dieselbe Übereinstimmung wie in H325 Teil E, anders geschrieben (Quote ½). Die Regel selbst ist S1 in neuer Form.
- **Ohne Deutung:** Das Verhältnis −2 : 1 der Drehgeschwindigkeiten. Es folgt aus G = −½L(e₈) − R(e₈): Auf dem Leptonblock vertauscht
  L(e₈) mit der Familie, auf dem farbigen ist L(e₈) = −R(e₈).

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| Gleiche Tafel, Σ = T₇T₈T₁₅, Gegenstück für L | **hergeleitet** (exakt) |
| Identität nur für die 7 Tripel durch e₈ | **hergeleitet** (exakt, blind gefunden) |
| Leptonen: Seite R aus der Zeit-Einheit | **hergeleitet unter Setzung (a) aus H325** |
| Quarks: Seite (e₇ und e₁₅ gleich oder verschieden) | **gesetzt** (k361, jetzt enger gefasst) |
| Drehsinn der Familie längs des Flusses, −2 und +1 | **hergeleitet** (exakt; nicht blind) |
| S1 (CP entsteht in beiden Sektoren gleich aus der Familienstruktur) | **gesetzt** (H125, unverändert) |
| Abbildung zwischen Kopien-Wörterbuch und Familien-Wörterbuch | **fehlt im Bestand** |
| Regel „CP-Vorzeichen = Drehsinn der Familie“, Übereinstimmung beider Vorzeichen | **nachträglich**, Quote ½ |

## Festschreibung (unverändert)
Register v5.8.0, Zeile `Full-delta`, und die Vorhersage von H125 (sin δ_PMNS < 0, Frist 31.12.2035) bleiben, wie sie sind. H326 fügt keine
Vorhersage hinzu und ändert keine Zahl. Keine Companion-Runde aus diesem Test ohne Entscheidung des Autors.

## Offene Stelle, genau benannt
Um S1 zu ersetzen, fehlt eine Abbildung zwischen den zwei Wörterbüchern für Generationen (drei Richtungen gegen Familien-Dublett). Das ist
dieselbe Lücke wie in OP3 („nur zwei Generationen im Dublett“, Grenze in H125). Eine neue Frage dazu bräuchte eine eigene Vorab-Notiz.

## Bilanz
H324, H325 und H326 trugen teilweise. Die gemeinsame Bilanz folgt nach H327 (so in der Vorab-Notiz festgelegt).

## Nummern
H326, k553, k553b. Nächste freie Nummern: H327, k554 (vor Vergabe gegen `main` und offene Zweige prüfen).
