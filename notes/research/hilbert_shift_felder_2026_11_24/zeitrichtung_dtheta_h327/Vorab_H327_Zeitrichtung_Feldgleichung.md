# Vorab-Notiz H327 (k554): Gibt die Feldgleichung D_θ selbst eine Zeitrichtung längs G vor?

Stand 01.12.2026, vor der Rechnung. **Überwiegend nicht blind** (siehe unten). Anlass: Weggabel 3 aus H325; der Autor wählt am 01.12.2026
beide Alternativen, H326 ist gerechnet (trägt teilweise), dies ist die zweite. Angegriffen wird Setzung (a) aus H325: „Der Stoß ist der Fluss
von G aus dem reellen Feld, und die Zeit des Zweigs läuft längs dieses Flusses.“ Bezug: OP4 (Vorzeichen von δ_CP), am Rand OP1.
Nummern H327 und k554 gegen `main` und die offenen Zweige geprüft (frei).

## Vorwissen geprüft
- **H267 (k484):** G = −½L(e₈) − R(e₈) heißt dort „Kopienwechsel-Erzeuger der Feldgleichung“; −(3/2)L(e₈) auf dem Kern, +(1/2)L(e₈) auf den
  Richtungen.
- **H318 (k542; trägt teilweise):** D_θ f = ∂₀f + Σ L(u_i(θ))∂_i f + L(e₈)∂₈f, u_i(θ) = cos θ·e_i + sin θ·e_{i+8}. Die acht Einheiten
  erfüllen die Clifford-Bedingung; D_θ ist elliptisch, mit x₀ = it wird es eine Wellengleichung. Lichtartige Mode längs der Tiefe hat die
  Polarisation 1 ∓ i·e₈. D_θ unterscheidet t und it nicht. Die Tiefe x₈ als Wand zu M ist Lesart aus H276.
- **H317 (trägt teilweise), H322 (widerlegt als Symmetrie des ganzen Feldes):** „t = it“ als Tausch; im Bestand eine Spiegelung
  (S(π/3)∘C), kein Faktor i; kehrt den Tiefen-Erzeuger nur um. **H320 (widerlegt):** Der Tiefen-Erzeuger ist unter J nicht ungerade.
  Diese drei Tests fragten nach u² = 0 und dem Koide-Kern. Sie werden hier nicht umbenannt und nicht neu gedeutet; H327 fragt nur nach der
  Richtung der Zeit längs G.
- **H324 (k551):** Der Zeitumkehr-Spiegel C lässt alle Beträge fest; C·S(θ) = S(−θ)·C. **H325 (k552):** G = −I·H, I = R(e₈), H = 3/2 und ½.
- Suche nach „Kovarianz“ von D_θ unter S(θ), „Massenterm“ mit G, „θ als Zeit“: kein Vorbefund für die Rechnung unten.
- Zurückgestellte Ideen I1 bis I7: kein Auslöser trifft zu.

## Frage, genauer
θ ist in D_θ ein Parameter der Einheiten, keine Koordinate. „Die Feldgleichung gibt eine Zeitrichtung längs G vor“ wird so gefasst:
1. Ist G der Erzeuger der Familie D_θ (Kovarianz), sodass der Fluss von G in der Feldgleichung überhaupt vorkommt?
2. Gibt es Lösungen von D_θ f = 0, deren Entwicklung in x₀ der Fluss von G ist, f(x₀ + τ) = S(cτ) f(x₀), auch aus dem reellen Feld?
3. Unterscheidet die Feldgleichung c > 0 von c < 0, also die Richtung?

## Aufbau (k554 Python, k554b Wolfram exakt)
- **Teil A (Kovarianz).** S(θ) L(e_i) S(−θ) gegen L(u_i(κθ)) für i = 1…7 und gegen L(e₈); κ bestimmen. Vertauscht G mit L(e₈)?
- **Teil B (Fluss als Zeitentwicklung).** Ansatz f = S(c·x₀) F(x₈), homogen in x_i: Welche Gleichung erfüllt F, welche Raten in der Tiefe
  haben Kern und Richtungen? Rest von D_θ f an Zufallspunkten. Dasselbe mit Minkowski-Zeit (x₀ = it): Wellenzahlen in der Tiefe,
  Laufrichtung von Kern und Richtungen für Polarisationen mit I·F₀ = ±i·F₀; Vergleich mit der Polarisation 1 ∓ i·e₈ aus H318.
  Gleichwertige Fassung: θ läuft mit x₀ (θ = c·x₀); dann erfüllt g = S(−c·x₀) f die Gleichung D₀g + c·G·g = 0 (nur wenn Teil A trägt).
- **Teil C (Richtung).** Aufzählung: Vorzeichenoperatoren Z aus der Gruppe, die C (Kopienhälfte), die Sedenion-Konjugation K₀ und ihre
  Produkte erzeugen, zusammen mit allen 2⁹ Spiegelungen der Koordinaten (x₀, x₁…x₇ gemeinsam als ein Vorzeichen je Koordinate, x₈):
  Welche Paare lassen D_θ in ±D_θ′ übergehen (θ′ = ±θ), und was machen sie mit G? Gibt es eine Symmetrie mit G ↦ −G? Dazu das
  Beschränktheits-Kriterium: Sind für ein Vorzeichen von c Kern **und** Richtungen auf einer Seite der Wand (x₈ > 0) abklingend?
- **Teil D (was die Richtung dann festlegt, Bericht).** Für jede Symmetrie mit G ↦ −G: welche andere Orientierung sie umkehrt.

## Entscheidungskriterien (fest)
- **K1 (G erzeugt die Familie):** S(θ) L(e_i) S(−θ) = L(u_i(κθ)) für alle i mit einem festen κ ≠ 0, und S(θ) L(e₈) S(−θ) = L(e₈)
  (Rest ≤ 10⁻¹²).
- **K2 (Fluss ist Zeitentwicklung):** Für jedes c ≠ 0 und jeden Anfangswert, auch das reelle Feld, gibt es eine Lösung von D_θ f = 0 mit
  f(x₀ + τ) = S(cτ) f(x₀) (Rest ≤ 10⁻¹²).
- **K3 (Richtung):** Keine der aufgezählten Symmetrien der Feldgleichung führt G in −G über, **und** das Beschränktheits-Kriterium wählt
  genau ein Vorzeichen von c.
- **Urteil:** *trägt*, wenn K1, K2 und K3 erfüllt sind (Setzung (a) wäre hergeleitet). *Trägt teilweise*, wenn K2 erfüllt ist und K3 nicht:
  Dann kommt der Fluss von G als Zeitentwicklung in der Feldgleichung vor, seine Richtung aber nicht; die Ergebnis-Notiz nennt, woran die
  Richtung hängt. *Widerlegt*, wenn K2 scheitert (der Fluss von G ist keine Zeitentwicklung von Lösungen).

## Was nicht blind ist
Auf Papier vor dieser Notiz: L(e₈) und R(e₈) vertauschen (H266), also vertauscht G mit L(e₈). Mit dem Ansatz aus Teil B bleibt
∂₈F = c·L(e₈)G·F = c(½ + T₈)F, also Rate +3c/2 auf dem Kern und −c/2 auf den Richtungen: K2 erwartet erfüllt, und für kein Vorzeichen von c
klingen beide auf derselben Seite ab. C ist ein Automorphismus der Sedenionen (Vorzeichen der zweiten Hälfte), also C·L(e_i)·C = L(e_i),
C·L(e₈)·C = −L(e₈), C·G·C = −G: Zusammen mit x₈ ↦ −x₈ und θ ↦ −θ ist das eine Symmetrie mit G ↦ −G. **K3 erwartet nicht erfüllt.**
**Blind** sind: κ und die Kovarianz als Rechnung (K1), die vollständige Aufzählung in Teil C, die Laufrichtungen mit Minkowski-Zeit und der
Vergleich mit H318. **Erwartung: trägt teilweise.**

## Folge, vorab festgelegt
Register v5.8.0 und die Vorhersage von H125 bleiben unverändert. Bei „trägt“ würde Setzung (a) aus H325 als hergeleitet geführt; das
entscheidet der Autor. Bei „trägt teilweise“ oder „widerlegt“ bleibt (a) gesetzt, mit der genaueren Fassung aus Teil D. Keine
Companion-Runde aus diesem Test ohne Entscheidung des Autors. Danach folgt die gemeinsame Bilanz der Setzungen für H324 bis H327 (Regel in
AGENTS.md).
