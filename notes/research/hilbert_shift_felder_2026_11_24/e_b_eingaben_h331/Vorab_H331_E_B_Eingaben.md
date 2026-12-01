# Vorab-Notiz H331 (k558): Elektrisches und magnetisches Feld als die zwei Eingaben des Kopplers

Stand 01.12.2026, vor der Rechnung. **Blind in den Zahlen, nicht blind in der Anlage** (siehe unten). Anlass: Autor, 01.12.2026, 18:48 MEZ:
„was ist wenn wir das magnetische und elektrische feld als eingaben nehmen?“ Lesart des Koordinators, hier übernommen: H330 scheiterte, weil
Quarks zwei unabhängige Zahlen je Sektor brauchen und der Koppler eine hatte; E und B sollen die zwei Eingaben sein. Bezug: OP3
(Quarkmassen). Nummern H331 und k558 gegen `main` und offene Zweige geprüft (frei).

## Vorwissen geprüft
- **H296 (k513), H297 (k514):** Der Feldtensor ist ein Erzeuger der Wandalgebra: f = ½(E + iB)·σ, f² = ¼s mit s = E² − B² + 2i·E·B.
  **B erzeugt Drehungen und liegt auf der Achse i, E erzeugt Schübe und liegt in der Ebene (j, k); u² = ¼(E² − B²).** Nullfeld (Licht):
  E ⊥ B und |E| = |B|. Die Frames sind elektrisch bzw. magnetisch dominant; J_B: z ↦ i·z̄ tauscht M und T (unter der Konvention aus H297).
- **HC-Photonik (01.12.2026):** z = E + iB, Koppler mit Ausgängen (E ± B)/√2; Dualitätsdrehung z ↦ e^(iα)z.
- **H330 (k557; widerlegt):** Erzeuger G + g·Ψ_k mit **einer** reellen Zahl g je Sektor; K höchstens 0,81, Up nie erreicht. Der Block der
  Kopie ist V_k = span(1, e₈, n_k, e_{n_k+8}), als Quaternionen mit i = e₈ und (j, k) = (n_k, e_{n_k+8}).
- **H325:** Zeit-Einheit I = R(e₈); G = −½L(e₈) − R(e₈). **H318:** Der Schub (Spiegel-Lesart) ist die Minkowski-Zeit, x₀ = it, also ein
  Faktor i an einer Drehung.
- **k374, k401:** Zielwerte (K, δ) und Massen von Up und Down. **H183 bis H194, H329, H330:** neun Versuche, keiner trägt die Quarkmassen.
- Ein Term mit E und B im Erzeuger der Kopien steht im Bestand **nicht**; er wird hier gesetzt.

## Modell (gesetzt, vor der Rechnung fest)
Im Block V_k trifft das Wörterbuch aus H296 genau die Struktur aus H330: Die Achse i ist e₈ (dort liegt B, eine Drehung), die Ebene (j, k)
ist die Richtungsebene der Kopie (dort liegt E, ein Schub). Der Erzeuger wird
**A = G + B·X + i·E·Ψ_k**, mit X = R(e₈) oder L(e₈) (Drehung um die Achse des Kerns, Stärke B) und Ψ_k = R(n_k) oder L(n_k) (der Spiegel aus
H328/H330; der Faktor i macht daraus einen Schub, wie in H318). Vier Kopplerfassungen (X, Ψ). Feld der Kopie:
F_k = exp(θ·A)·(1 + u(2πk/3, n_k)) an den festen Stellen θ = π/6 und θ = π/3; Ablesung a_k = ⟨1 + n_k, F_k⟩ (jetzt komplex),
m_k ∝ |a_k|². Für E = B = 0 und θ = π/6 ist das der Im-Baum. Suchbereich |E|, |B| ≤ 3.

## Zwei Tests mit Vorhersage
Zwei freie Zahlen (E, B) für zwei Verhältnisse je Sektor wären nur eine Umbenennung von (K, δ). Deshalb zwei Fassungen, die weniger Zahlen
haben als Daten:
- **T1, Lichtfall (eine Zahl je Sektor).** Licht ist das Nullfeld, |E| = |B|: E = σ·B mit σ = ±1. Dann bleibt eine Zahl B je Sektor. Sie
  wird an das große Verhältnis m₃/m₂ angepasst; m₂/m₁ ist die Vorhersage (wie H330).
- **T2, Up und Down als E/B-Spiegel (zwei Zahlen für vier Verhältnisse).** (E, B) wird an beide Verhältnisse von **Up** angepasst. Down
  bekommt dasselbe Feld unter einer festen Abbildung R: (E, B) ↦ (B, E) [J_B], (−B, E) [Dualitätsdrehung um 90°], (E, −B) [Konjugation],
  (−E, −B). Beide Verhältnisse von Down sind dann Vorhersagen. Die Stellen (θ_Up, θ_Down) durchlaufen alle vier Paare aus {π/6, π/3}.

## Aufbau (k558 Python, k558b Wolfram)
- **Teil A (Struktur, Kontrolle).** E = B = 0 gibt den Im-Baum; E = 0 gibt für B nur eine geänderte Rate längs G; Spektrum von A.
- **Teil B (Erreichbarkeit).** Je Kopplerfassung und θ: Gibt es (E, B) im Suchbereich, das beide Verhältnisse von Up trifft? Von Down?
  Raster mit Schritt 0,025, Nachschärfen mit einem Nullstellenlöser, Rest ≤ 10⁻⁸. Alle Lösungen werden gezählt.
- **Teil C (T1).** Je Kopplerfassung, θ, σ und Vorzeichen von B: B an m₃/m₂ angepasst, m₂/m₁ vorhergesagt, für Up und Down, PDG-Skalen und
  M_Z. Doppeltreffer = Up **und** Down auf je einen Faktor 2 in derselben Fassung und Skalenwahl.
- **Teil D (T2).** Für jede Lösung von Up aus Teil B, jede Abbildung R und jedes θ_Down: beide Verhältnisse von Down. Treffer = beide auf je
  einen Faktor 2, bei derselben Skalenwahl wie Up.
- **Teil E (Kontrolle).** Dieselben Zählungen mit verschobenen Zielen (m₂/m₁ in T1, beide Down-Verhältnisse in T2, je um ±1 und ±2 Dekaden).

## Entscheidungskriterien (fest)
- **K1 (zwei Eingaben reichen):** In mindestens einer Kopplerfassung gibt es (E, B) im Suchbereich für Up **und** (anderes) (E, B) für Down,
  die jeweils beide Verhältnisse treffen, bei PDG-Skalen oder bei M_Z.
- **K2a (T1):** mindestens ein Doppeltreffer, und die Kontrolle hat im Mittel weniger als halb so viele Doppeltreffer je verschobenem Ziel.
- **K2b (T2):** mindestens ein Treffer, und die Kontrolle hat im Mittel weniger als halb so viele Treffer je verschobenem Ziel.
- **Urteil:** *trägt*, wenn K1 und (K2a oder K2b) erfüllt sind. *Trägt teilweise*, wenn nur K1 erfüllt ist: Dann sind E und B zwei freie
  Zahlen je Sektor, also ein anderer Name für (K, δ), ohne Vorhersage. *Widerlegt*, wenn K1 scheitert.

## Was nicht blind ist
Die Anlage: Dass zwei Zahlen zwei Verhältnisse treffen können, ist zu erwarten (K1 erwartet erfüllt), und ich weiß aus H330, dass eine Zahl
nicht reichte. Auf Papier steht nur, dass der Block V_k und das Wörterbuch aus H296 zusammenpassen. **Blind** sind alle Zahlen: die
Erreichbarkeit im Suchbereich, die Zahl der Lösungen, T1, T2 und die Kontrolle. Ich habe für K2a und K2b keine begründete Erwartung; bei
vielen Lösungen und Fassungen sind Zufallstreffer möglich, deshalb entscheidet der Vergleich mit der Kontrolle. **Erwartung: trägt teilweise.**

## Folge, vorab festgelegt
Register v5.8.0 bleibt unverändert. Bei „trägt“ entsteht **keine** Registerzeile: Das Modell ist gesetzt; ein Treffer wäre ein Kandidat für
eine eigene Vorab-Notiz an einer unabhängigen Größe (CKM-Winkel). Keine Companion-Runde ohne Entscheidung des Autors. Meint der Autor mit
„E und B als Eingaben“ etwas anderes als einen Term im Erzeuger der Kopien, ist das ein anderer Test.

## Nachtrag vom 01.12.2026, nach dem ersten Lauf und vor dem zweiten (Suchverfahren, Kriterien unverändert)
Der erste Lauf von k558 (`k558_out_lauf1_unvollstaendig.txt`) fand für Up je Skala zwei Lösungen. Die Wolfram-Gegenprobe fand beim
Nachschärfen eine weitere Lösung dicht daneben (E = −0,00802, B = −2,42591 für Up bei PDG-Skalen), die das Raster von 0,025 mit der
Sprung-Sperre übersehen hatte. Die Suche in Teil B war also unvollständig, und damit auch die Zählung in Teil D. **Änderung nur am
Suchverfahren:** Raster 0,01; der Nullstellenlöser startet in jeder Zelle, in der m₃/m₂ das Ziel kreuzt (ohne Sprung-Sperre für m₂/m₁);
angenommen wird eine Lösung mit Rest ≤ 10⁻⁸ im Suchbereich, höchstens 0,05 vom Start entfernt. Kriterien, Modell, Abbildungen, Kontrolle und
Trefferregel bleiben, wie sie oben stehen. Der zweite Lauf ist in diesem Punkt **nicht blind**: Ich kenne das Ergebnis des ersten Laufs
(K1 erfüllt, keine Treffer in T1 und T2).

## Berichtigung zum Nachtrag (01.12.2026, nach dem zweiten Lauf)
Die im Nachtrag genannte „weitere Lösung“ aus Wolfram (E = −0,00802, B = −2,42591) ist **keine** Lösung. Im Wolfram-Skript stand für Up bei
PDG-Skalen das Ziel m₂/m₁ um den Faktor 10 zu groß (5893,5 statt 589,35); mit dem richtigen Ziel läuft Wolfram auf die Python-Lösung
(E = −0,025362, B = −2,425995). Der Anlass für den zweiten Lauf war also falsch. Die Suche des ersten Laufs war trotzdem unvollständig: Der
zweite Lauf findet 144 Lösungen für Up statt 4 (die Sprung-Sperre hatte fast alle Zellen verworfen). Der zweite Lauf bleibt der gültige;
die Kriterien sind unverändert.
