# H404 · Sind S6 („Fluss von G = Zeit“) und S7 („positive Frequenz“) eine einzige Wahl? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, Karte „S6 ↔ S7: eine Wahl?“ nach der Erkundung „Nächstes Ziel auf der Seed-Liste“
(`../seed_ziel_erkundung/`). Hypothese, Kriterium und Urteil schreibt das starke Modell. Katalog, Rechnung und Gegenprobe macht das kleine Modell.

## Ausgangslage
- **S6** (Seed-Liste, H343): c ≠ 0, und der Fluss S(θ) = exp(θG) mit θ = c·t ist die Zeitentwicklung.
  - Das Vorzeichen von c ist gleichbedeutend mit der Orientierung der Tiefe x₈. Die Feldgleichung legt es nicht fest (H327 Teil C).
  - Unter allen vier Symmetrien ist sign(c) · Orientierung(x₈) fest.
- **S7** (H325 (b), H343): „Positive Frequenz legt fest, was i heißt.“ H325 nennt das „übliche Quantenmechanik, im Bestand neu“.
- **H325 Teil B:** Die Polarzerlegung von G ist eindeutig, G = −I·H mit I = R(e₈) und H > 0 (3/2 auf dem Kern, ½ auf den Richtungen).
  - Relativ zu I gilt sin δ_CP < 0 in beiden Zweigen.
- **H345:** R(e₈) ist die gemeinsame Uhr von Kern und Richtungen. In der Familie αL + βR ist die Einheit genau für |β| > |α| gemeinsam.
- **H401:** Liest man W mit L, läuft es auf den Richtungen bezüglich dieser Uhr mit negativer Frequenz. Benannt wurde das als Spannung zu S6/S7.
- **H327 Teil B:** Mit Minkowski-Zeit x₀ laufen die Anteile I = ±i lichtartig gegenläufig durch die Tiefe. Die H318-Polarisation 1 − i·e₈ ist der Kern mit I = +i.

## Vorab-Analyse (nicht blind)
- **Eindeutigkeit:** Hat ein reeller, antisymmetrischer Erzeuger G keinen Nullraum, dann gibt es genau eine orthogonale komplexe Struktur J mit [J, G] = 0, für die −J·G positiv definit ist, nämlich J = G·|G|⁻¹. Das ist die Positive-Frequenz-Struktur (Segal, Ashtekar–Magnon).
  - Kehrt man die Zeit um (c ↦ −c), wird J zu −J.
  - Unter S6 legt „positive Frequenz“ das i also eindeutig fest, und mit sign(c) dreht es mit. Dieser Teil ist Lehrbuch, H325 hat ihn auf 𝕊 schon gerechnet.
- **Offen und blind sind zwei Punkte:**
  - (i) ob jede Verwendung von S7 im Bestand genau diese Struktur meint, oder ob irgendwo „positive Frequenz“ bezüglich eines anderen Erzeugers oder einer anderen Zeit verwendet wird (Minkowski-x₀ in H327/H318, W-Ablesung H401, Ladung H343);
  - (ii) ob S7 irgendwo ein Vorzeichen trägt, das nicht an sign(c) hängt.

## Hypothese
S7 ist keine eigene Setzung. Unter S6 (Zeit = Fluss von c·G, c ≠ 0) ist das i der Quantenmechanik die Polar-Einheit J₊ = sign(c)·G/|G| = sign(c)·(−R(e₈)) bzw. die in H325 benutzte Einheit I.
- „Positive Frequenz“ ist dann die Spektralbedingung der Quantenmechanik (Energie ≥ 0). Sie ist keine Modellwahl.
- Jede Verwendung von S7 im Bestand ist diese Einheit.
- Es gibt kein Vorzeichen in S7, das nicht schon in S6 (mit der Orientierung der Tiefe) steht.

Dann lassen sich S6 und S7 zu einem Eintrag zusammenlegen, und die Zahl der strukturellen Setzungen sinkt von 11 auf 10.

## Vorwissen geprüft
- H325 (`delta_cp_vorzeichen_h325/`: Polarzerlegung, Setzungen (a)–(c)).
- H327 (`zeitrichtung_dtheta_h327/`: Kovarianz, vier Symmetrien, Minkowski-Zeit, sign(c) · Orientierung fest).
- H343 (`zeit_fliessen_h343/`: Strom j ∝ c·z, Vorzeichen bezüglich der eigenen Einheit, Ladungs-i ≠ Zeit-Einheit).
- H345 (`zeit_feld_hc_h345/`: Uhr R(e₈), Familie αL + βR, Nachtrag k572c).
- H318 (Polarisation 1 − i·e₈).
- H401 (`l_statt_r_h401/`: L gegen R, Spannung zu S7).
- H403 (`w_ohne_sonden_h403/`: W außerhalb der Kette nicht gebraucht).
- Seed-Liste S6/S7.
- Katalog `../seed_ziel_erkundung/Katalog_Seed_Ziele.md` (S7: kein direkter Test; V1, V2).

## Test
- **A (nicht blind, exakt) · Eindeutigkeit auf ganz 𝕊 und auf S:**
  - Alle orthogonalen J mit J² = −1 und [J, G] = 0: Für welche ist −J·G positiv (semi)definit?
  - Ist das genau ±G/|G|, und gilt G/|G| = −R(e₈) auf dem ganzen 𝕊 (16-dim)?
  - Zusätzlich Lage G der Sedenionen-Konvention, soweit im Bestand definiert.
  - Abhängigkeit von sign(c): Mit c·G statt G kehrt sich J um.
  - Hat G auf 𝕊 einen Nullraum?
- **B (blind) · Katalog:** Jede Stelle im Bestand, an der S7, „positive Frequenz“, „positive frequency“, „Zeit-Einheit“, I = R(e₈) oder „i durch die Zeit festgelegt“ verwendet wird. Je Stelle festhalten:
  - der Erzeuger, bezüglich dessen die Frequenz positiv ist (cG, Minkowski-∂₀, anderes);
  - ob das Vorzeichen an sign(c) hängt;
  - ob S6 an dieser Stelle gilt.
  - Besonders: H318/H327 (Minkowski-x₀: Fällt dort „positive Frequenz bezüglich x₀“ mit J₊ zusammen, wenn θ = c·x₀?), H343 (Ladung), H401 (W-Ablesung).
- **C (blind, rechnend) · Minkowski-Fall:** Für die Lösungen aus H327 Teil B (f = S(c·t)·exp(−i·c·x₈·(½ + T₈))·F₀) prüfen:
  - Ist der Anteil mit positiver Frequenz bezüglich ∂_t derselbe wie der Anteil mit J₊ = +i, für beide Vorzeichen von c und beide Orientierungen der Tiefe?
  - Gibt es eine Lösung, bei der sich beide Begriffe unterscheiden?
- **D:** Tabelle Verwendung × (Erzeuger | hängt an sign(c)? | = J₊? | braucht S7 über S6 hinaus?).

## Kriterium
- **trägt:** Alle drei Bedingungen sind erfüllt.
  - A: J₊ ist eindeutig, ohne Nullraum, und = sign(c)·G/|G|.
  - B: Jede Verwendung von S7 im Bestand ist bezüglich c·G bzw. einer Zeit, die nach S6 der Fluss von c·G ist.
  - C: Minkowski-Frequenz und J₊ fallen für alle Fälle zusammen, und kein Vorzeichen in S7 ist unabhängig von sign(c).
  - Dann folgt S7 aus S6 und der Spektralbedingung der Quantenmechanik. S6 und S7 werden ein Eintrag, und die Zahl sinkt auf 10 strukturelle Setzungen.
- **trägt teilweise:** A gilt, aber eine Verwendung braucht mehr als S6. Beispiele:
  - eine positive Frequenz bezüglich eines Erzeugers, der nicht der Fluss von c·G ist;
  - ein Vorzeichen, das nicht an sign(c) hängt;
  - eine Stelle, an der S7 ohne S6 benutzt wird.
  - Dann bleibt S7 in eingeschränkter Fassung, oder es wird nur umbenannt. Die Zahl bleibt gleich.
- **widerlegt:** A scheitert. G hat auf 𝕊 einen Nullraum, die Positive-Frequenz-Struktur ist dort nicht eindeutig, oder die im Bestand benutzte Einheit I ist nicht die Polar-Einheit von G.

## Seed-Liste
- **Senken könnte der Test S7:** Bei „trägt“ werden S6 und S7 zusammengelegt, und die Zahl sinkt von 7 Zahlen, 2 Bits, 11 Setzungen auf 7, 2, 10.
- **Die Spektralbedingung** (Energie ≥ 0) gilt als Axiom der Quantenmechanik und nicht als Eintrag der Liste, ebenso wie die Born-Regel nicht als Eintrag zählt, solange S10 sie trägt. Diese Abgrenzung ist hier vorab festgelegt.

## Werkzeuge
- Katalog `k632_katalog.md`.
- Python `k632_test_h404.py` → `k632_out.txt`, für A und C. Sedenionen, G, S, L8, R8 kommen aus `../l_statt_r_h401/k629_test_h401.py` bzw. `../delta_cp_vorzeichen_h325/`.
- Wolfram-Gegenprobe `k632b_gegenprobe.wl` → `k632b_out.txt` (Eindeutigkeit symbolisch, Minkowski-Fall).
- Kein Qiskit.
