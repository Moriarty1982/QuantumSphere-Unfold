# Ergebnis H345 (k572): Ein HC-Ausgang ist ein Schritt in die Tiefe der Feldgleichung; er erzeugt Richtung und ein zweites Feld, aber nicht die Rate

**Datum:** 2026-12-02. **Vorab:** `Vorab_H345_Zeit_Feld_HC.md` (Commit 54ff519, Nachtrag e70b6fe; beide vor dem ersten Lauf).
**Urteil: trägt teilweise** (K1, K2, K3 erfüllt, K4 nicht; so erwartet). **Hand von G (K5): Folge der Feldgleichung, aber
spiegelbildlich**, also kein eigener Grund. **Teilweise nicht blind:** κ = c·σ·(½ + T₈), die Form von K₊F₀, die Kette als
Doob-Transformation und das Vertauschen von HC und Fluss waren vorab auf Papier; der Nachtrag zu K3 ist nicht blind. **Blind** waren die
Reste auf dem Feld, die drei Fassungen des HC auf dem ganzen Feld, die Zahlen der Kette und der Lösungsraum in Teil E.
OP4 bleibt offen; OP1 und OP2 sind nur berührt. Register und die Vorhersage von H125 bleiben unverändert; keine neue Vorhersage.

## Werkzeuge und Prüfungen
- `k572_test_h345.py` → `k572_out.txt` (Python: numpy/scipy für Feld und Feldgleichung, mpmath mit 40 Stellen für die exakte Verteilung
  der Kette bis n = 960, Simulation mit 100 000 Läufen). Der erste Lauf brach in Teil E an einer fehlerhaften Hilfszeile ab (Nullraum der
  antisymmetrischen Lösungen falsch zerlegt); sie wurde berichtigt, die Teile A bis D sind unverändert. Abgelegt ist der zweite Lauf, ohne
  Warnungen.
- `k572b_gegenprobe.wl` → `k572b_out.txt` (Wolfram Language, exakt: Teil A symbolisch in c, x₀, x₈, a, b; Teil B symbolisch in m; Kette
  symbolisch in μ für n ≤ 6; Lösungsraum in Teil E mit `Solve`). Alle gemeinsamen Aussagen stimmen. Meldungen (Symbol::undefined2,
  zweimal Solve::svars wegen des freien Vielfachen der Eins) stehen in der Ausgabedatei; kein Wert ist betroffen.
- `k572c_nachtrag.py` → `k572c_out.txt` (nach der Hauptrechnung: Abgleich mit der Frame-Leiter aus H276 und der Drehsinn abseits der Wand).
- Qiskit nicht eingesetzt: Der HC als Schaltung ist in H324 geprüft; hier geht es um seine Wirkung auf Lösungen der Feldgleichung.
  HDL-Vergleich nicht einschlägig.
- Grenzen: Lösungen von D_θ, die in x₁…x₇ homogen sind; der HC als Messung auf den zwei Drehsinnen (H324); die Wahrscheinlichkeiten des
  HC kommen aus seiner Normierung, nicht aus der Feldgleichung.

## Antwort auf die drei Lesarten des Autors

**„Der HC ist die Zeit“: Nein. Er ist ein Schritt in die Tiefe, nicht in der Zeit.**
Für Lösungen von D_θ, die in x₁…x₇ homogen sind, gilt ∂₈f = L(e₈)·∂₀f. Zerlegt man eine Lösung in ihre zwei Drehsinne A und B, dann wirkt
eine Verschiebung um σ in der Tiefe x₈ exakt als A ↦ e^{κ}A, B ↦ e^{−κ}B mit κ = c·σ·(½ + T₈): auf dem Kern κ = +3cσ/2, auf den
Richtungen κ = −cσ/2. Das ist bis auf die Normierung der Kraus-Operator eines HC-Ausgangs der Stärke m = tanh(2|κ|); z ändert sich wie
(z ± m)/(1 ± mz) (Rest 2,6·10⁻¹⁴, Wolfram symbolisch). Die zwei Ausgänge des HC sind die zwei Richtungen der Tiefe.
**Die Feldgleichung enthält den HC also schon: als Schritt quer zur Wand.** Was sie nicht enthält, sind seine Wahrscheinlichkeiten.

**„Zeit ist ein Feld, das der HC erzeugt, sobald er Licht spaltet“: In dieser Form ja, mit zwei Präzisierungen.**
- Das reelle Feld ist die stehende Welle aus zwei gleich starken Drehsinnen (H327: zwei gegenläufige lichtartige Anteile). Der HC macht
  daraus Ψ ∝ F₀ ∓ i·ε·I·F₀ mit I = R(e₈) und ε = tanh(μ/2). Er erzeugt also ein zweites Feld Π = ∓ε·I·F₀, das vorher null war. Es steht
  senkrecht auf F₀, liegt ganz in der zweiten Hälfte 𝕆·e₈ von 𝕊 (ungerade unter der Zeitumkehr) und ist die Tangente des Flusses,
  Π = (ε/H)·G·F₀. In der Bahn ist Π die Geschwindigkeit: Ψ = F + i·H⁻¹Ḟ/c. Für den Schritt von M ist |Π|/|F| = β_sym (Identität: so ist
  m in H324 erklärt; es ist dieselbe Zahl wie |B|/|E| = β_sym in der Lesart von H296).
- Als Feld über dem Ort steht die „Zeit-Größe“ η = artanh z in der Feldgleichung: aus dem reellen Feld bei x₈ = 0 folgt
  **η = +3c·x₈ auf dem Kern und η = −c·x₈ auf den Richtungen** (z = tanh η; Wolfram: Tanh[3c·x₈] und −Tanh[c·x₈]). η ist null genau dort,
  wo das Feld reell ist, wechselt mit der Seite der Wand das Vorzeichen und hat für Kern und Richtungen das Verhältnis −3 : 1 (die Zahlen
  aus H267). „In welche Richtung die Zeit fließt“ ist damit „auf welcher Seite der Wand“ (H327), jetzt mit Mechanismus.
- Additiv unter zwei HC-Schritten ist η auf dem ganzen Feld nur in der Fassung „gleich stark längs I“ (Rest 0); in der Fassung der Tiefe
  ist es je Sektor additiv, auf einem gemischten Feld nicht (Rest 2,5·10⁻²). Ein einziges η für Kern und Richtungen zugleich gibt die
  Feldgleichung nicht.

**„Der HC erzeugt die Zeit“: Er erzeugt die Richtung und eine Uhr, aber nicht die Rate.**
- Die Kette aus dem reellen Feld ist exakt ein Gemisch zu gleichen Teilen aus zwei unabhängigen Folgen mit Trefferwahrscheinlichkeit
  (1 ± m)/2 (Rest 10⁻⁴¹ bis n = 60; Wolfram symbolisch bis n = 6). **(1 + z)/2 ist exakt die Wahrscheinlichkeit, im Zweig „+“ zu sein.**
  Das beantwortet die Ausgangsfrage dieses Threads schärfer: „erst 50 %, dann nach und nach festgelegt“ und „von Anfang an festgelegt, aber
  unbekannt“ sind in der Kette nicht zu unterscheiden; z ist das Maß, wie sicher die Richtung ist, und nach H343 zugleich der Netto-Strom.
- Im Zweig wächst η im Mittel exakt um m·μ je Schritt. An η lässt sich die Schrittzahl ablesen; für den Schritt von M mit Streuung 2,8
  bei n = 20 und 4,9 bei n = 60. Bei kleinem m dauert es (m = 0,2: bei n = 60 noch 3 % Überlapp der Zweige, P(η = 0) = 3 %).
- Die Rate c erzeugt der HC nicht: K± und der Fluss S(θ) vertauschen exakt, und in der Feldgleichung ist κ ∝ c. Bei c = 0 bewirkt keine
  Tiefe etwas. Der HC braucht den Fluss, um überhaupt zwei Drehsinne zu haben. K4 ist nicht erfüllt.

## Hand von G (Option 3 aus H343)
- Der Erzeuger der Familie D_θ ist eindeutig: Die Gleichungen [X, L(e_i)] = L(e_{i+8}), [X, L(e₈)] = 0 haben genau die Lösungen
  G + λ·1; antisymmetrisch ist nur G (Wolfram exakt). Seine Zeit-Einheit ist R(e₈), auf Kern und Richtungen dieselbe.
- Für die gespiegelte Gleichung (Rechtsmultiplikation) ist der Erzeuger KGK, seine Einheit −L(e₈), ebenfalls gemeinsam. Bezüglich der
  jeweils anderen Einheit sind beide gespalten. In der Familie αL(e₈) + βR(e₈) ist die Einheit genau für |β| > |α| gemeinsam (2000 von
  2000 Stichproben).
- **Urteil K5:** Die gemeinsame Uhr ist eine Folge davon, dass G die Familie D_θ erzeugt, und die Aussage spiegelt sich mit der Gleichung.
  Sie begründet die Hand nicht; die Hand von G ist die Hand der Feldgleichung (Linksmultiplikation), wie in H267.
- Nachträglich (k572c): Abseits der Wand läuft die Mehrheit von Kern und Richtungen bezüglich L(e₈) gleichsinnig (−3/2, −1/2) und
  bezüglich R(e₈) gegensinnig. Welche Einheit „gemeinsam“ ist, hängt also davon ab, ob man den reinen Fluss oder die Lage in der Tiefe
  ansieht. Auch das spricht gegen die gemeinsame Uhr als Grund.

## Kriterien
| Kriterium | Ergebnis |
|---|---|
| K1 HC = Verschiebung in der Tiefe | **Erfüllt.** Rest der Lösung 0, Rest der Wirkung 1,9·10⁻¹⁴, z nach Verschiebung = z nach HC-Ausgang 2,6·10⁻¹⁴; symbolisch wahr. Nicht blind in der Form, blind als Rechnung auf dem Feld. |
| K2 Zeit-Feld | **Erfüllt.** Π ≠ 0, ⟨F₀, Π⟩ = 0, Anteil in der C-geraden Hälfte 0, \|Π\|/\|F\| = ε (Fassung längs I, je Sektor exakt); η additiv in der Fassung längs I. |
| K3 Uhr | **Erfüllt** (dritter Teil in der Fassung des Nachtrags). Gemisch und bedingte Wahrscheinlichkeit: Rest ≤ 2,3·10⁻⁴¹; E[η_n \| Zweig] = n·m·μ: Rest ≤ 2,9·10⁻³⁹. E\|η_n\|/(n·m·μ) für m = 0,2: 1,0316 (n = 60), 1,00015 (240), 1,000000 (960); für M: 1,000000 ab n = 20. |
| K4 Rate | **Nicht erfüllt.** [K±, S] = 0; κ ∝ c. |
| K5 Hand | Folge der Feldgleichung, spiegelbildlich; kein eigener Grund. |

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, mit Gegenprobe):** ∂₈ = L(e₈)∂₀ auf homogenen Lösungen und daraus HC-Ausgang = Schritt in der Tiefe; η(x₈) je
  Sektor; das erzeugte Feld Π; die Kette als Gemisch und z als Wahrscheinlichkeit des Zweigs; Eindeutigkeit des Erzeugers G.
- **Gesetzt (bleibt):** Es gibt den Fluss mit c ≠ 0, und er ist die Zeit ((a′) aus H343). Dazu positive Frequenz und ℂ-lineares
  Wörterbuch für das Vorzeichen von δ_CP. Neu benannt, nicht neu gesetzt: Die Wahrscheinlichkeiten des HC ((1 ± mz)/2) stehen nicht in der
  Feldgleichung; sie sind die Regel des HC aus H324.
- **Nachträglich gefunden:**
  - Abgleich mit H276: Dort liegt P bei Tiefe 0 und R im Unendlichen, hier R bei 0 und P im Unendlichen. Beides ist dieselbe Leiter:
    1/cosh μ = tanh η_b = 1/γ_L = 0,536279, gleichbedeutend mit sinh μ · sinh η_b = 1 (die Identität aus H275 A3). Für M ist μ = 2·artanh β_sym.
  - Drehsinn abseits der Wand bezüglich L(e₈) und R(e₈) (siehe oben).
  - Teil F (Bericht): Die Tiefe zum Schritt von M ist c·σ = 2·artanh β_sym = 1,2351 (Richtungen) bzw. ein Drittel davon, 0,4117 (Kern).
    Kein Wert der vorab festen Liste (½ ln 3, −ln β_sym, artanh β_sym, β_sym) wird getroffen; die erste Zahl ist eine Identität. Keine
    neue Zahl für OP1.

## Bilanz der Setzungen (Fortsetzung zu H343)
| Test | Gesetzt | Hergeleitet | Wohin die offene Wahl wanderte |
|---|---|---|---|
| H343 | (a′) Fluss von G = Zeit, (b), (c), Lesart „Schritt = später“ | Träger z, Pfeil, relative Vorzeichen | in (a′) |
| H345 | (a′) mit c ≠ 0, (b), (c); Regel des HC für die Gewichte | HC-Ausgang = Schritt in der Tiefe; η(x₈); Π; Kette = Gemisch | Lesart „Schritt = später“ fällt weg (der Schritt ist räumlich, quer zur Wand); offen bleibt c ≠ 0 und, neu sichtbar, woher die Gewichte des HC kommen |

Für das Vorzeichen von δ_CP ändert sich nichts: Die Richtung der Zeit ist die Seite der Wand, und die wählt weder die Feldgleichung
(H327) noch der HC (beide Ausgänge gleich wahrscheinlich). Der Strang „Vorzeichen aus der Struktur“ ist damit an derselben Stelle wie nach
H343. Neu ist ein Zusammenhang, der drei bisher getrennte Stücke verbindet: HC, Tiefe der Wand und Richtung der Zeit.

## Weggabel für den Autor
1. **Prüfen, ob die Gewichte des HC aus der Feldgleichung folgen (Empfehlung).** Die Feldgleichung gibt die zwei Ausgänge als Schritte
   +σ und −σ in der Tiefe, aber ohne Wahrscheinlichkeit. Frage für einen blinden Test: Gibt es in D_θ eine erhaltene Größe (Strom quer zur
   Wand), deren Aufteilung die Gewichte (1 ± mz)/2 ist? Wenn ja, wäre der HC keine eigene Zutat mehr. Bezug OP1.
2. **Den Zusammenhang als Companion-Runde festhalten** (H324–H327, H343, H345: Zeit, HC und Tiefe), mit der Setzung c ≠ 0 offen benannt.
3. **Strang anhalten.** Für das Vorzeichen von δ_CP ist seit H325 nichts dazugekommen; H125 bleibt die datierte Vorhersage.

H345, k572, k572b, k572c. Nächste freie Nummern: H346, k573 (vor Vergabe gegen `main` und offene Zweige prüfen; H344/k571 laufen im
Thread „Zwei-Sonden-Bild der Gravitation“).
