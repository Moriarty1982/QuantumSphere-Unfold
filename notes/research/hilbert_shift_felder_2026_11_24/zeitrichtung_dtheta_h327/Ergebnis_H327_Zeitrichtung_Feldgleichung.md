# Ergebnis H327 (k554): G erzeugt die Familie D_θ, und sein Fluss ist eine mögliche Zeitentwicklung; die Richtung gibt die Feldgleichung nicht vor, sie ist die Orientierung der Tiefe x₈

**Datum:** 2026-12-01. **Vorab:** `Vorab_H327_Zeitrichtung_Feldgleichung.md` (Commit 74be49b8; vor dem Umsetzen des Zweigs auf `main`
7f00514a, gleicher Inhalt; vor der Rechnung).
**Urteil: trägt teilweise** (K1 und K2 erfüllt, K3 nicht; so erwartet). **Überwiegend nicht blind:** Die Tiefenraten und die Symmetrie mit C
standen auf Papier. **Blind** waren die Kovarianz mit κ als Rechnung, die vollständige Aufzählung der Symmetrien, die Laufrichtungen mit
Minkowski-Zeit und der Vergleich mit H318. Setzung (a) aus H325 bleibt gesetzt. OP4 und OP1 bleiben offen, das Register bleibt unverändert.
H317, H318, H320 und H322 behalten ihre Urteile; sie fragten nach u² = 0 und dem Koide-Kern, nicht nach der Richtung.

## Werkzeuge und Prüfungen
- `k554_test_h327.py` → `k554_out.txt` (Python: numpy, scipy `expm`; Sedenionen und D_θ wie k542). Keine Warnungen.
- `k554b_gegenprobe.wl` → `k554b_out.txt` (Wolfram Language, exakt: Kovarianz symbolisch in θ, Lösungen symbolisch in c, x₀, x₈ mit
  allgemeinem Anfangswert, Symmetrien exakt). Alle gemeinsamen Aussagen stimmen. Zwei Zeilen wurden wegen unlesbarer Ausgabe einzeln neu
  gerechnet; das steht in der Ausgabedatei.
- Qiskit nicht einschlägig (keine Schaltung). HDL-Vergleich nicht einschlägig (kein Such- oder Guard-Ablauf der Maschine); die Aufzählung in
  Teil C ist eine endliche Liste von 4 × 512 × 4 Fällen und in beiden Werkzeugen unabhängig durchlaufen.
- Grenzen: D_θ ohne Massenterm und ohne Kopplung; Lösungen homogen in x₁…x₇; Symmetrien nur aus C, der Konjugation K₀ und
  Koordinatenspiegelungen; die Tiefe x₈ als Wand zu M ist Lesart aus H276.

## Antwort auf die Frage
**Die Feldgleichung enthält den Fluss von G, aber keine Richtung.** G ist exakt der Erzeuger der Familie D_θ, und jede Lösung lässt sich so
bauen, dass sie sich in x₀ längs des Flusses von G entwickelt. Ob vorwärts oder rückwärts, entscheidet die Gleichung nicht: Zwei ihrer
Symmetrien kehren den Fluss um, und beide kehren dabei die Tiefe x₈ um. „Die Zeit läuft längs G“ ist deshalb gleichbedeutend mit einer
Orientierung der Tiefe, und die ist im Bestand ebenfalls nicht festgelegt.

## Was gerechnet ist
1. **G erzeugt die Familie (Teil A, exakt).** S(θ)·L(e_i)·S(−θ) = L(u_i(θ)) für i = 1…7 mit κ = +1, und S(θ)·L(e₈)·S(−θ) = L(e₈).
   Also D_θ = S(θ)·D₀·S(−θ). Infinitesimal: [G, L(e_i)] = L(e_{i+8}). Der Name „Kopienwechsel-Erzeuger“ aus H267 ist damit eine exakte
   Kovarianz.
2. **Der Fluss als Entwicklung in x₀ (Teil B, exakt).** Für jedes c und jeden Anfangswert F₀, auch das reelle Feld, löst
   f = S(c·x₀)·exp(c·x₈·(½ + T₈))·F₀ die Gleichung D_θ f = 0 (T₈ = +1 auf dem Kern, −1 auf den Richtungen). Der Preis ist ein Profil in der
   Tiefe: Kern e^(+3c·x₈/2), Richtungen e^(−c·x₈/2). Das sind die Zahlen 3/2 und ½ aus H325, als Raten quer zur Wand.
   Gleichwertig: Läuft θ mit x₀ (θ = c·x₀), dann erfüllt g = S(−c·x₀)f die Gleichung **D₀g + c·G·g = 0**. „Zeit längs G“ ist also ein
   Zusatzterm c·G. In D_θ, wie es steht, kommt er nicht vor; c ist frei, auch c = 0.
3. **Mit Minkowski-Zeit (Teil B).** f = S(c·t)·exp(−i·c·x₈·(½ + T₈))·F₀. Für den Anteil mit I = +i (positive Frequenz bei c > 0, I = R(e₈)):
   Kern e^(−i(3c/2)(t + x₈)), Richtungen e^(−i(c/2)(t − x₈)). **Kern und Richtungen laufen lichtartig in entgegengesetzte Richtungen durch
   die Tiefe**, der Kern nach −x₈, die Richtungen nach +x₈. Für I = −i umgekehrt. Die Polarisation 1 − i·e₈ aus H318 ist genau der Kern mit
   I = +i. Ein reelles Feld enthält beide Anteile zu gleichen Teilen und ist in der Tiefe eine stehende Welle.
4. **Richtung (Teil C, exakt).** Unter 4 × 512 × 4 Kandidaten hat die Feldgleichung vier Symmetrien dieser Art:

   | Operator | gespiegelt | θ | G | Fluss c |
   |---|---|---|---|---|
   | 1 | nichts | θ | G | c |
   | 1 | x₀, x₁…x₇, x₈ | θ | G | **−c** |
   | C | x₈ | −θ | −G | **−c** |
   | C | x₀, x₁…x₇ | −θ | −G | c |

   Beide Symmetrien mit c ↦ −c kehren die Tiefe um; die vierte kehrt G und x₀ um und lässt c und die Tiefe fest. Das Produkt
   „Vorzeichen von c mal Orientierung von x₈“ ist unter allen vier fest. Die Konjugation K₀ ist keine Symmetrie (sie macht aus der
   Linkswirkung eine Rechtswirkung).
   Beschränktheit: Für kein Vorzeichen von c klingen Kern und Richtungen auf derselben Seite der Wand ab (elliptische Lesart). Das wählt
   nichts aus.

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A | D_θ = S(θ)D₀S(−θ), κ = +1, L(e₈) fest | K1 | **erfüllt** (blind als Rechnung) |
| B | Lösung mit f(x₀ + τ) = S(cτ)f(x₀) für jedes c und jeden Anfangswert; Tiefenraten +3c/2 und −c/2 | K2 | **erfüllt** (nicht blind) |
| B | Minkowski: Kern und Richtungen gegenläufig lichtartig; H318-Polarisation = Kern mit I = +i | – | blind |
| C | Zwei Symmetrien mit c ↦ −c, beide mit x₈ ↦ −x₈; Beschränktheit wählt kein Vorzeichen | K3 | **nicht erfüllt** (Aufzählung blind) |
| D | Richtung des Flusses ⇔ Orientierung der Tiefe | Bericht | – |

## Urteil nach den festen Kriterien
- **K1 erfüllt.** G ist der Erzeuger der Familie D_θ.
- **K2 erfüllt.** Der Fluss von G ist eine mögliche Entwicklung in x₀, für jede Rate und Richtung.
- **K3 nicht erfüllt.** Die Gleichung hat Symmetrien, die den Fluss umkehren, und kein Kriterium des Bestands wählt ein Vorzeichen.
- **trägt teilweise.**

## Was davon Fortschritt ist und was nicht
- **Fortschritt (blind):** Die Kovarianz D_θ = S(θ)D₀S(−θ) ist exakt. Damit ist klar, was „Zeit längs G“ in der Feldgleichung heißt: θ läuft
  mit x₀, oder gleichwertig steht ein Term c·G in der Gleichung.
- **Fortschritt:** Die Richtung ist genau an eine andere Orientierung gebunden, die der Tiefe. Setzung (a) aus H325 lässt sich deshalb
  schärfer fassen: „Der Kern mit positiver Frequenz läuft nach −x₈, die Richtungen nach +x₈.“
- **Fortschritt (blind):** Die lichtartige Mode aus H318 mit Polarisation 1 − i·e₈ und die Zeit-Einheit aus H325 passen zusammen: Sie ist der
  Kern-Anteil mit I = +i. Das verbindet zwei Befunde, ohne einen von beiden herzuleiten.
- **Kein Fortschritt:** (a) ist nicht hergeleitet. Die Feldgleichung enthält weder die Rate c noch ihr Vorzeichen. Und weil die Symmetrie mit
  C die Tiefe und G zusammen umkehrt, kann auch die Orientierung der Tiefe nicht aus dieser Gleichung folgen. Das ist dieselbe Symmetrie wie
  der Spiegelzweig aus H324.
- **Ohne Deutung:** Die gegenläufige Bewegung von Kern und Richtungen in der Tiefe ist das Verhältnis −3 : 1 aus H267 in anderer Gestalt.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| D_θ = S(θ)D₀S(−θ), κ = +1 | **hergeleitet** (exakt, blind) |
| Lösungen mit Entwicklung längs G; Tiefenraten 3c/2 und −c/2; Zusatzterm c·G | **hergeleitet** (exakt) |
| Vier Symmetrien; Vorzeichen von c mal Orientierung von x₈ ist fest | **hergeleitet** (im aufgezählten Bereich) |
| θ läuft mit x₀ (c ≠ 0) | **gesetzt** (das ist (a) aus H325; in D_θ steht es nicht) |
| Vorzeichen von c, gleichbedeutend Orientierung der Tiefe | **gesetzt** (aus dieser Gleichung nicht herleitbar) |
| x₈ ist die Wand zu M; x₀ ist die Minkowski-Zeit | **gesetzt** (H276, H318; unverändert) |
| Positive Frequenz legt i fest | **gesetzt** ((b) aus H325; unverändert) |

## Bilanz der Setzungen H324 bis H327 (Regel in AGENTS.md; vier Tests in Folge trugen teilweise)

| Test | gesetzt | hergeleitet | wohin die offene Wahl gewandert ist |
|---|---|---|---|
| H324 | Drehsinn des Stoßes | 50:50 ist zulässig; der Spiegelzweig ändert nur das Vorzeichen von δ_CP | „am Anfang steht eine Entscheidung“ |
| H325 | (a) Zeit längs des Flusses von G, (b) positive Frequenz, (c) ℂ-lineares Wörterbuch | Zeit-Einheit I = R(e₈); relativ dazu sin δ_CP < 0 in beiden Zweigen | von „Vorzeichen nicht festgelegt“ zu (a) und (c) |
| H326 | S1; Seite der Familie bei Quarks | Σ = T₇T₈T₁₅; Familie dreht längs des Flusses mit −2 und +1; Seite R bei Leptonen | zur fehlenden Abbildung zwischen Kopien-Wörterbuch und Familien-Wörterbuch |
| H327 | θ läuft mit x₀; Orientierung der Tiefe | G erzeugt D_θ; Fluss ist mögliche Zeitentwicklung; Richtung ⇔ Orientierung der Tiefe | von „Richtung der Zeit“ zu „Orientierung der Tiefe“ |

- **Muster:** Jeder Test hat das offene Vorzeichen an eine andere Orientierung gebunden (Drehsinn, Zeit-Einheit, Drehsinn der Familie,
  Tiefe). Keiner hat einen absoluten Anker geliefert. Das deckt sich mit der Drehsinn-Reihe vom 24.11.: Messbar ist nur ein Drehsinn relativ
  zu einer zweiten orientierten Größe. Die Kette dieser Größen ist jetzt länger und exakt, aber sie endet nicht.
- **Ist das Ziel selbst eine gesetzte Eingabe?** Nein. Das Vorzeichen von δ_CP ist messbar und noch nicht gemessen; die Vorhersage steht
  seit H125.
- **Entsteht die Frage nur in einer gewählten Zerlegung?** Zum Teil. „Zeit längs G“ setzt voraus, dass θ als Zeit gelesen wird; in D_θ ist θ
  ein Parameter. Und „Tiefe“ ist die Auflösung nach x₈ aus H276.
- **Stillschweigende Weggabel, hier offen vorgelegt:** Seit H325 wird θ als Zeit des Zweigs gelesen. Die Feldgleichung erlaubt das, verlangt
  es aber nicht. Wer es beibehält, setzt einen Term c·G mit Vorzeichen; das ist dann eine Setzung des Modells, kein Befund.
- **Für OP1** (u² = 0, β) trägt keiner der vier Tests etwas bei; dieser Strang bleibt angehalten.

## Festschreibung (unverändert)
Register v5.8.0, Zeile `Full-delta`: |δ_CP| = 101,5°, Vorzeichen „not fixed by the model“, Kandidaten 101,5° und (mit H125) 258,5°. Die
Vorhersage sin δ_PMNS < 0 steht seit H125 (24.11.2026, Frist 31.12.2035). H327 fügt keine Vorhersage hinzu und ändert keine Zahl. Keine
Companion-Runde aus diesem Test ohne Entscheidung des Autors.

## Weggabel für den Autor
1. **Den Strang „Zeitrichtung“ hier anhalten (Empfehlung).** Beide Alternativen aus H325 sind gerechnet. Es bleiben zwei Stützen für
   sin δ_PMNS < 0 (H125 über die Quarks, H325 über die Zeit-Einheit), beide mit benannten Setzungen. Eine weitere Rechnung an derselben Stelle
   verschiebt das Vorzeichen nur an eine nächste Orientierung.
2. **Die Wörterbücher verbinden:** eine Abbildung zwischen den drei Richtungen (Kopien) und dem Familien-Dublett suchen. Das ist die Lücke
   aus OP3 und die einzige Stelle, an der S1 fallen könnte. Eigene Frage, eigene Vorab-Notiz, größerer Aufwand.
3. **„θ läuft mit x₀“ als Setzung des Modells festhalten** (Term c·G mit c > 0): Dann ist (a) keine Lesart mehr, sondern Teil der
   Feldgleichung. Das entscheidet der Autor; es ändert keine Registerzeile.

## Nummern
H327, k554, k554b. Nächste freie Nummern: H328, k555 (vor Vergabe gegen `main` und offene Zweige prüfen).
