---
test: H642
blind: partial
not_blind: [Satz A, Folgerung B, Folgerung C und der Beweisweg (vor der Vorab-Notiz von Hand geführt, Kriterium a und a′), die Proben b1 bis b5 (prüfen Aussagen, die der Beweis schon gibt), die Ansage A1 (Dimension 14 folgt aus dem Satz), die Zahlen 1344 und 2688 der Ansage A2 (Bestand), die nach dem Gegenlesen eingearbeiteten Änderungen im Wortlaut]
---
# Ergebnis H642 (k917): die volle Automorphismengruppe im Turm, selbst bewiesen

**Stand:** 23.12.2026. Vorab-Notiz `Vorab_H642_Automorphismen_Turm.md` (Commit 0a1b87b, vor jeder Rechnung). Satz und Beweis:
`beweis_v5_r159.tex` (erste Fassung Commit 59f0f51, nach dem Gegenlesen e6d17eb; englisch, wörtlich als Abschnitt v5-r159.2 in
den Rundentext übernommen). Wahl des Autors vom 23.12.2026 auf der Karte nach H641: „Automorphismen ab Stufe 7 beweisen“.

## Urteil

**Trägt nach Wortlaut der Vorab-Regel** (a, a′, b, c und d erfüllt). Der Test war überwiegend nicht blind: Der Beweisweg stand
vor der Vorab-Notiz von Hand. Blind waren die Zahlen 5376 und 10 752 der Ansage A2 (Stufen 5 und 6), die vier Dimensionen der
Ansage A1 als Rechnung und die Gegenprobe.

- **a (Beweis für n ≥ 4): erfüllt.** Der Text beweist Satz A für alle n ≥ 4 und daraus die Folgerungen B und C nur mit den
  zugelassenen Mitteln (Verdopplungsformel, Lemma v5-r155.3, Lemmata v5-r157.3 und v5-r157.4, Satz v5-r158.3 mit seinen
  Lemmata, lineare Algebra, F1). Zwei unabhängige Gegenleser (Modell-Instanzen) fanden keinen Fehler und keine Lücke. Der
  zweite hat den Beweis gezielt angegriffen (unten).
- **a′ (Fall n = 3, Sedenionen): erfüllt, auf zwei Wegen.** Lemma v5-r159.10 (Eigenräume von τ = εφεφ⁻¹, verdrehtes Produkt)
  ist der vorab geplante Weg. Beide Gegenleser bemerkten unabhängig, dass der Beweis von Lemma v5-r159.8 den Fall n = 3 schon
  abdeckt: n ≥ 4 wurde dort nur für „u′ und p + u′ sind alternativ“ gebraucht, und das ist für n = 3 gerade F1. Das hatte ich
  vor der Vorab-Notiz nicht gesehen. Lemma .8 ist jetzt für n ≥ 3 formuliert, Lemma .10 bleibt als zweiter, unabhängiger
  Beweis stehen. Der Satz hängt nicht an Lemma .10.
- **b (exakte Proben): erfüllt.** Python, ganze Zahlen und ℚ(√3), Saat 642, je Probe 200 Stichproben (b4 (e) vollständig über
  168 Basis-Tripel): b1 (Alternator und Antikommutator mit L_u, n = 3, 4, 5), b2 (Gestalt der alternativen Elemente und die
  Menge 𝒩 = ℝu), b3 (Behauptung in Lemma .8), b4 (Oktonionen-Regeln und verdrehtes Produkt; die rechte Seite ist in 199 von
  200 Stichproben ungleich null), b5 (Automorphismen ε^e ψ^k (g ⊕ g) der Stufen 4, 5, 6 gebaut, (e, k, g) nach dem Verfahren
  des Beweises zurückgewonnen, alle sechs Paare (e, k) kommen vor, Gegenkontrolle wird abgelehnt). Zusammen mit c 79
  Teilproben, keine Abweichung.
- **c (Ansagen): erfüllt.** A1: Der Raum der Derivationen hat auf den Stufen n = 3, 4, 5, 6 die Dimension 14, 14, 14, 14
  (exakt über ℚ und modulo zweier Primzahlen; jede Lösung in die Leibniz-Regel eingesetzt). A2: Es gibt 1344, 2688, 5376,
  10 752 Automorphismen, die Basis-Einheiten bis auf Vorzeichen permutieren (vollständige Rückverfolgung). Ab Stufe 4 bildet
  genau die Hälfte u auf +u und die Hälfte auf −u ab, keiner auf etwas anderes. Die Zahlen für die Stufen 5 und 6 waren
  blind angesagt.
- **d (zweites Werkzeug): erfüllt.** Wolfram mit eigener Verdopplung: A1 für n = 3, 4, 5, b1 und b4 auf denselben Vektoren,
  A2 für n = 3, 4 mit der Aufteilung ±u. 128 von 128 Wertepaaren gleich.

Die Erwartung der Vorab-Notiz („trägt“) ist eingetreten.

Die schwächste Stelle ist wie in H638 bis H641 Kriterium a: Den Beweis hat das Modell geschrieben, das auch die Kriterien
gesetzt hat; gelesen haben ihn weitere Modell-Instanzen. **Kein Mensch hat den Beweis geprüft.** Die Aussage selbst steht in
der Literatur (Brown 1967 für die Stufen 4 bis 6, Eakin und Sathaye 1990 allgemein); beide Beweise habe ich nicht gelesen
(nicht zugänglich). Neu ist hier nur, dass die Aussage im Bestand ohne Zitat steht.

## Was bewiesen ist

Turm A₀ = ℝ, A_{k+1} = A_k × A_k mit (a, b)(c, d) = (ac − d̄b, da + bc̄), 𝕆 = A₃, u = (0, 1). ε(a, b) = (a, −b), ψ ist Browns
Abbildung der Ordnung 3 (Drehung um 120° in jeder Ebene aus (p, 0) und (0, p), p imaginär).

- **Satz A (n ≥ 3).** Jeder Automorphismus von A_{n+1} ist eindeutig ε^e ψ^k (g ⊕ g) mit e ∈ {0, 1}, k ∈ {0, 1, 2} und einem
  Automorphismus g von A_n. Also Aut(A_{n+1}) ≅ Aut(A_n) × S₃.
- **Folgerung B (m ≥ 4).** Aut(A_m) ≅ Aut(𝕆) × S₃^(m−3). Jeder Automorphismus ist eindeutig die Hebung eines Automorphismus
  der Oktonionen mal ein Element von Σ_m (der Gruppe aus den Hebungen von Browns ε_t, ψ_t aus H640).
- **Folgerung C.** Teil 6 des Satzes v5-r157.2 (H640) gilt ohne Zitat: Für jedes n ≥ 4 sind die Sorten von Kopien genau die
  Bahnen der vollen Automorphismengruppe. Die Zahlen 1, 2, 7, 111, 561 431 für n = 4 bis 8 hängen an keinem Zitat mehr.

Der Weg in einem Satz je Schritt:

1. Automorphismen sind Isometrien (rein ⇔ Quadrat negativ reell).
2. Alternative Elemente mit u-Anteil: (a, β + b′) ist alternativ genau dann, wenn (a, b′) es ist. Mit Morenos Satz (H641)
   sind die alternativen imaginären Elemente von A_{n+1} genau [p; z] + βu mit p alternativ.
3. Die Elemente, die man zu jedem alternativen Element addieren darf, ohne die Alternativität zu verlieren, sind genau ℝu.
   Also φ(u) = ±u.
4. Nach Abspalten von ε erhält φ die Menge der [p; z] und ist ℂ_u-linear. Aus der Additivität folgt eine gemeinsame Phase:
   φ(P₀) = P₀z₀.
5. Die Produktregel erzwingt z₀³ = 1. Das ist die Potenz von ψ, der Rest ist g ⊕ g.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet:** Satz A, B, C. Benutzt ist F1 (Oktonionen alternativ) und Morenos Satz in der Form von H641. Nicht benutzt:
  F2, Lie-Theorie, die Struktur von G₂, Literatur. Aut(𝕆) tritt nur als Gruppe auf.
- **Gesetzt:** nichts Neues. Die Setzung „Kopie = O_v“ (H138) steht hinter der Zählung der Sorten, nicht hinter diesem Satz.
- **Nachträglich:** dass Lemma .8 auch n = 3 abdeckt (Hinweis beider Gegenleser, nach der Vorab-Notiz). Die Aussage und das
  Urteil ändern sich dadurch nicht, der Fall n = 3 ist nur doppelt bewiesen.

## Gegenlesen

- **Gegenleser 1** (`gegenlesen/Gegenlesen_1_Beweis.md`): jeden Schritt nachgerechnet, kein Fehler, keine Lücke. Sechs
  Hinweise zum Wortlaut.
- **Gegenleser 2** (`gegenlesen/Gegenlesen_2_Angriff.md`, Skript und Ausgabe daneben): Angriff mit eigener Implementierung.
  Derivationen 14 auf den Stufen 3, 4, 5, alle töten u und haben die Form D′ ⊕ D′. Numerische Suche nach Automorphismen der
  Sedenionen: 1068 Lösungen aus drei Startreihen, alle von der behaupteten Form, alle sechs Klassen (e, k) kommen vor. Mit
  vorgeschriebenem φ(u) = cos t·u + sin t·e₁ gibt es nur bei t = 0 eine Lösung. Kein Fehler, keine Lücke, vier Hinweise zum
  Wortlaut.
- **Eingearbeitet** (ohne Änderung einer Aussage des Satzes): Lemma .5(c) und Lemma .8 für n ≥ 3 formuliert; Lemma .10 als
  zweiter Beweis gekennzeichnet; gesagt, wo F1 eingeht (schon in Lemma .5(c)); Satz v5-r157.2 in die Liste der Hilfsmittel;
  ein Halbsatz zu „g vertauscht mit der Konjugation“ in Lemma .7; ein Satz zu Im 𝕆 = ⊕U_λ in Lemma .10. Vor dem Gegenlesen
  hatte ich selbst drei Stellen nachgeschärft (hermitesche Form in Lemma .10, Eindeutigkeit in A, inneres direktes Produkt
  in B). Die geänderten Stellen hat eine dritte Instanz gegen die Berichte gelesen (`gegenlesen/Gegenlesen_3_Aenderungen.md`): alle acht Änderungen richtig,
  kein Fehler, keine Lücke, Lemma .8 für n = 3 neu hergeleitet. Von ihren drei weiteren Hinweisen zum Wortlaut sind zwei
  eingearbeitet (wo F1 und Satz v5-r158.3 eingehen); diese letzten zwei Änderungen am Wortlaut sind nicht erneut gelesen.

## Zahlen

| Größe | Stufe 3 | Stufe 4 | Stufe 5 | Stufe 6 |
|---|---|---|---|---|
| Dimension der Derivationen (A1) | 14 | 14 | 14 | 14 |
| Automorphismen als Vorzeichen-Permutationen (A2) | 1344 | 2688 | 5376 | 10 752 |
| davon u ↦ +u / u ↦ −u / anderes | – | 1344 / 1344 / 0 | 2688 / 2688 / 0 | 5376 / 5376 / 0 |

Python: PASS = 79, FAIL = 0 (`k917_out.txt`, Laufzeit 582 s). Wolfram: 128 von 128 Wertepaaren gleich (`k917b_out.txt`,
`vergleich.json`).

## Grenzen

- Kein Mensch hat den Beweis geprüft.
- Die Beweise von Brown und von Eakin und Sathaye habe ich nicht gelesen; ich kann nicht sagen, ob der Weg hier derselbe ist.
- Ein Preprint von 2025 (Wilmot, arXiv:2512.07210) behauptet für die Sedenionen eine größere Struktur. Die exakt gerechnete
  Dimension 14 der Derivationen und der Satz widersprechen dem. Wo sein Argument abweicht, ist nicht geklärt (nur Auszüge
  gelesen).
- Die numerische Suche von Gegenleser 2 ist stochastisch und kein Vollständigkeitsbeweis. Die Zählung A2 erfasst nur
  Automorphismen, die Basis-Einheiten bis auf Vorzeichen permutieren. A2 für Stufe 6 lief nur mit dem Schnitt über die
  Assoziator-Invariante (für die Stufen 3 bis 5 mit und ohne Schnitt gleich).
- Die zitierten Lemmata aus H638, H640 und H641 sind hier nicht erneut geprüft.
- Absicherung der Mathematik im Bestand, keine neue Physik. Der Satz sagt nichts über die Auswahl einer Kopie (B4).

## Seed-Liste

Kein Eintrag fällt, keiner kommt dazu: **6 Zahlen, 1 Bit, 8 Setzungen, gleich geblieben.** Register v5.16.0 unverändert,
OP1 bis OP5 offen.

## Frames

Reine Algebra der Cayley–Dickson-Stufen, kein Frame-Wechsel, keine Größe wird zwischen Frames verglichen.
