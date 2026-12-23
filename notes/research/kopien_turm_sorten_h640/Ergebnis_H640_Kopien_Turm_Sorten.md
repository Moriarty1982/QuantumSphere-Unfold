---
test: H640
blind: partial
not_blind: [Satz und Beweis der Teile 1 bis 5 (vor der Vorab-Notiz von Hand geführt, Kriterium a), die angesagten Zahlen als Ergebnis zweier Handrechnungen (die Ansage selbst ist vorab festgeschrieben), Bahnen 1, 2, 7 auf den Stufen 4 bis 6 (k913c aus H638), 81 = 3^4 Kopien in der Sorte der Standard-Kopie (folgt aus Teil 5), die nach dem Gegenlesen geschlossenen Lücken L1 bis L3 und die Kleinigkeiten (nach der Vorab-Notiz geschrieben)]
---
# Ergebnis H640 (k915): Die Sorten von Kopien im Turm als Satz

**Stand:** 23.12.2026. Vorab-Notiz `Vorab_H640_Kopien_Turm_Sorten.md` (Commit 74c0575, vor jeder Rechnung). Satz und Beweis:
Rundentext `notes/research/v5_r157_kopien_turm_sorten/rounds/v5_r157_round.tex` (Commit f9ff826, vor der Rechnung eingecheckt;
die nach dem Gegenlesen geschlossenen Lücken im Commit mit dieser Notiz; englisch, Runde v5-r157). Wahl des Autors vom
23.12.2026 auf der Karte nach H639: „Sorten von Kopien je Stufe als Satz“. Bild: `k915_sorten.png` (Skript `k915_bild.py`).

## Urteil

**Trägt nach Wortlaut der Vorab-Regel** (a mit geschlossenen Lücken, b1 bis b6 und c erfüllt). Der Test war teilweise blind:
blind war die ganze Rechnung auf Stufe 7 (b1 bis b6) und die Gegenprobe (c), nicht blind der Beweis (a).

- **a (Beweis): erfüllt, mit geschlossenen Lücken.** Der Rundentext beweist die Teile 1 bis 5 für alle n ≥ 4. Der erste
  Gegenleser fand keinen Fehler und drei schließbare Lücken (L1 bis L3, unten einzeln genannt). Sie sind geschlossen; der zweite
  Gegenleser fand an den geänderten Stellen keinen Fehler und keine offene Lücke und bestätigte, dass keine angesagte Zahl
  und keine Aussage geändert ist (Teil 1 nennt jetzt die Ordnungen ausdrücklich, wie schon die Vorab-Notiz). Eine vom zweiten
  Gegenleser vorgeschlagene Vereinfachung des Schritts zu L3 ist übernommen und von einer dritten Instanz gelesen.
- **b (Stufe 7 direkt in der Algebra): erfüllt.** b1: alle acht Erzeuger erhalten alle Basisprodukte von A₇ (0 Verletzungen
  bei 128 × 128 Produkten je Erzeuger), Ordnungen 2 und 3, jede der 65 535 Kopien geht auf eine Kopie. b2: 111 Bahnen. b3: je
  r = 1 bis 8: 1, 7, 7, 20, 14, 32, 14, 16. b4: alle 19 Paare (r, Bahnlänge) wie angesagt. b5: Gruppenordnung 1296, Wirkung
  jedes Erzeugers auf jeder Kopie wie in Teil 2 (0 Abweichungen). b6: Bahn der Standard-Kopie 81 Kopien = affine Phase = genau
  die Kopien aus alternativen Elementen.
- **c (zweites Werkzeug): erfüllt.** Wolfram reproduziert b1 bis b4 mit eigener Umsetzung, die abstrakte Bahnzählung gibt
  1, 2, 7, 111, die Fixpunktsummen sind 12, 108, 1728, 145 152 und 4 365 695 232. Python und Wolfram stimmen in 78 von 78
  Wertepaaren überein (64 in der QAM-Akte, 14 in `vergleich_rest.json`, Lauf `k915d_out.txt`).
- **d (Stufe 8, kein Kriterium): bestätigt.** Formel und zweiter Weg geben 561 431 Sorten, davon 6194 oktonionische.
- **e (Literatur, kein Kriterium): kein Fund.** In den durchsuchten Quellen steht keine Zählung von Bahnen oder
  Konjugationsklassen achtdimensionaler Unteralgebren für n ≥ 5. Das ist kein Nachweis, dass das Ergebnis neu ist.

Die Erwartung der Vorab-Notiz („trägt“) ist eingetreten; bei der Literatur war „Teilresultate“ erwartet, gefunden wurde zur
Zählung selbst nichts.

Die schwächste Stelle ist wieder a: Den Beweis hat das Modell geschrieben, das auch die Kriterien gesetzt hat; gelesen haben
ihn weitere Modell-Instanzen. Kein Mensch hat den Beweis geprüft. Dagegen steht, dass die Zahlen für Stufe 7 vor der Rechnung
angesagt waren und alle eintrafen.

## Zahlen

### Der Satz (für alle n ≥ 4; k = n − 3, d = k − 1, R = 2^d)

Unter der Setzung „Kopie = O_v“ (H138) und mit dem Zählsatz aus H638 (Kopien ↔ Tupel in {0, 1, ω, ω̄}^R ohne das Nulltupel):

1. Browns Abbildungen ε_t, ψ_t sind Automorphismen von A_t (Ordnungen 2 und 3 für t ≥ 2, ε ψ ε = ψ⁻¹); ihre Hebungen nach A_n
   ebenso. Die Hebungen mit 4 ≤ t ≤ n erzeugen Σ_n.
2. Σ_n wirkt auf den Tupeln treu als Γ_k ≅ S₃^k (Ordnung 6^k): Verschieben der Vorzeichenliste, gemeinsames Konjugieren
   mit σ ↦ −σ, Multiplikation mit ω^{A(σ)} für affines A. Als Paar (Träger S, Phase t): (S, t) ↦ (τS, s·(t∘τ) + A).
3. Zwei Kopien sind von derselben Sorte genau dann, wenn S′ = τS und t′ − s·(t∘τ) auf S′ affin ist.
4. Zahl der Sorten N(n) = 6^{−k}(T₁ + T₂ + S₊ + S₋) − 1 (Formeln im Rundentext), auch aufgeteilt nach r.
5. r = 1: eine Sorte (3R Kopien). r = 2: 2^d − 1 Sorten zu je 9·2^{d−1} Kopien. Die Sorte der Standard-Kopie besteht aus den 3^k
   Kopien mit vollem Träger und affiner Phase; mit Morenos Theorem 3.3 sind das genau die Kopien aus alternativen Elementen.
6. Folgerung mit zitiertem Satz: Ist Aut(A_n) = G₂ × Σ_n, sind die Sorten die Bahnen der ganzen Automorphismengruppe.

| n | Kopien | T₁ | T₂ | S₊ | S₋ | Summe | Sorten | davon r = R |
|---|---|---|---|---|---|---|---|---|
| 4 | 3 | 6 | 6 | 0 | 0 | 12 | 1 | 1 |
| 5 | 15 | 36 | 36 | 18 | 18 | 108 | 2 | 1 |
| 6 | 255 | 486 | 432 | 378 | 432 | 1728 | 7 | 2 |
| 7 | 65 535 | 73 224 | 20 736 | 20 088 | 31 104 | 145 152 | 111 | 16 |
| 8 | 4 294 967 295 | 4 297 969 674 | 15 925 248 | 17 088 246 | 34 712 064 | 4 365 695 232 | 561 431 | 6194 |

Stufe 8 je r = 1 bis 16: 1, 15, 35, 165, 359, 1301, 3665, 11 890, 29 315, 62 426, 99 645, 126 490, 114 835, 75 570, 29 525, 6194.

### b, Stufe 7 direkt (Python `k915_kopien_turm_sorten.py`, Ausgabe `k915_out.txt`)

Angesagt und gerechnet (alle gleich):

| r | Sorten | Größen der Sorten (Kopien je Sorte × Zahl der Sorten) |
|---|---|---|
| 1 | 1 | 24 × 1 |
| 2 | 7 | 36 × 7 |
| 3 | 7 | 216 × 7 |
| 4 | 20 | 54 × 6, 108 × 6, 162 × 1, 648 × 7 |
| 5 | 14 | 648 × 7, 1296 × 7 |
| 6 | 32 | 324 × 7, 648 × 22, 1296 × 3 |
| 7 | 14 | 648 × 1, 1296 × 13 |
| 8 | 16 | 81 × 1, 162 × 4, 324 × 6, 648 × 4, 1296 × 1 |

Weitere Werte: `b1_verletzungen_summe = 0`, `b1_ordnungen_ok = 8`, `kopien_n7 = 65535`, `b1_bilder_keine_kopie = 0`,
`b5_abweichungen_teil2 = 0`, `b5_gruppenordnung_n7 = 1296`, `b6_bahn_standard = 81`, `b6_alternative_kopien = 81`,
`b6_alternative_gleich_bahn = 1`, `k915_fail_gesamt = 0`. Stufen 4 bis 6 im selben Lauf: 1, 2, 7 Bahnen, Gruppenordnungen 6,
36, 216. Laufzeit 115 s, Spitzenspeicher 659 MB. Ein zweiter Lauf gab dieselbe Ausgabe.

### c, Gegenprobe (Wolfram `k915b_gegenprobe.wl`, Ausgabe `k915b_out.txt`)

Vier Aufrufe des MCP-Werkzeugs: Automorphismus-Prüfung der acht Erzeuger auf A₇; Bahnen auf den 65 535 Kopien mit Längen;
abstrakte Bahnen von Γ_k für k = 1 bis 4 und Fixpunktsummen für k = 1 bis 5 (für k ≤ 3 zusätzlich direkt gezählt); zweiter
Weg über das Kriterium aus Teil 3 (k = 1 bis 4: 1, 2, 7, 111; Stufe 8: 561 431, davon 6194 mit r = 16). Alle Werte gleich der
Ansage. Der erste Gegenleser hat zusätzlich mit eigenen Skripten die Tabelle für k = 1 bis 5 und die rohen Bahnen für k = 1 bis
4 nachgerechnet, der zweite die Zahlen je r für n = 7 und n = 8.

### e, Literatur (`Literatur_H640.md`)

Gefunden: Brown 1967 (Aut(A_n) = Aut(A_{n−1}) × S₃ für n = 4, 5, 6), Eakin und Sathaye 1990 (für alle n; nur aus zweiter Hand,
über Moreno und über Aryapoor, Bäck und Pautrel, arXiv:2606.27798), Moreno (arXiv:math/0404395, alternative Elemente),
Wilmot (arXiv:2512.07210, widerspricht Brown für die Sedenionen; hier nicht bewertet). Keine Quelle zählt Bahnen von
Oktonionen-Unteralgebren für n ≥ 5. Drei Zitate (Moreno; Aryapoor und andere; Wilmot) sind an der Quelle nachgeprüft.

## Geschlossene Lücken (Kriterium a)

Vom ersten Gegenleser gefunden (`gegenlesen/Gegenlesen_1_Beweis.md`), alle ohne Änderung einer Zahl:

- **L1:** Dass die Abbildungen γ(s, τ, A) Bijektionen sind und eine Gruppe bilden, stand ohne Inverse da. Ergänzt: die Inverse
  ist γ(s, τ, −s·(A∘τ)).
- **L2:** Der Satz nannte nur ε² = 1 und ψ³ = 1, nicht die genauen Ordnungen. Ergänzt: ε_t ≠ 1, ψ₁ = 1, ψ_t ≠ 1 für t ≥ 2; die
  Hebung θ ↦ θ ⊕ θ ist injektiv, also haben die Hebungen dieselben Ordnungen. Das ist die einzige Stelle, an der sich der
  Wortlaut des Satzes ändert; die Vorab-Notiz nannte die Ordnungen schon.
- **L3:** Morenos Beweis von Theorem 3.3 verweist für einen Schritt auf sein Theorem 2.3, das erst ab Dimension 16 formuliert
  ist, während 3.3 ab den Oktonionen behauptet wird. Der fehlende Schritt für Oktonionen ist ausgeschrieben: Für linear
  unabhängige imaginäre a, b gibt es ein ℓ mit (aℓ)b ≠ a(ℓb). Die Endfassung braucht nur das Lemma zum Kreuzprodukt aus H638
  (Vorschlag des zweiten Gegenlesers; die erste Fassung benutzte zwei weitere Standardtatsachen, die die Vorab-Notiz nicht
  zuließ).

Kleinigkeiten ohne Schluss-Inhalt (Bezeichnungen, ein Zitat, die Begründung „nicht abelsch“, die Ersetzungsregel in Teil 4)
sind ebenfalls eingearbeitet. Berichte: `gegenlesen/Gegenlesen_1_Beweis.md`, `Gegenlesen_2_Aenderungen.md`,
`Gegenlesen_3_Schritt_j3.md`.

## Was das heißt

- Die Frage „wie viele Sorten von Kopien gibt es je Stufe“ hat unter den Symmetrien des Turms eine geschlossene Antwort:
  1, 2, 7, 111, 561 431 für die Stufen 4 bis 8.
- Auf der Stufe des Modells (Sedenionen, n = 4) gibt es genau eine Sorte: Die drei Kopien gehen durch ψ₄ ineinander über, keine
  ist durch die Algebra ausgezeichnet. Das war bekannt (H138, Brown, Chan und Đoković) und passt zu B4: Die Zuordnung
  Generation → Kopie bleibt eine Wahl. Hergeleitet wird davon nichts.
- Ab Stufe 5 gibt es mehrere Sorten. Die Sorte der Standard-Kopie ist die einzige, deren Kopien nur aus alternativen
  Elementen bestehen (3^k Kopien); das verallgemeinert den Nachtrag k913c (27 Kopien auf Stufe 6).
- Der Satz sagt nichts dazu, warum „Kopie“ die Setzung aus H138 ist, warum Stufe 4 die richtige ist und warum eine Kopie eine
  Generation sein soll (P3 bleibt gesetzt).

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet:** Teile 1 bis 5 des Satzes (Wirkung, Kriterium, Zählformel, besondere Sorten), auf der Grundlage des
  Zählsatzes aus H638; die Zahlen der Tabelle.
- **Zitiert, nicht bewiesen:** Morenos Theorem 3.3 (nur letzter Satz von Teil 5; ein Schritt für Oktonionen selbst ergänzt;
  auf Stufe 7 nachgerechnet); der Satz über die volle Automorphismengruppe (nur Teil 6).
- **Gesetzt:** „Kopie = O_v“ (H138); „Sorte = Bahn unter Σ_n“ (Definition dieses Tests).
- **Nur umbenannt:** nichts.
- **Nachträglich:** die Schließung von L1 bis L3 und die Lücke in Morenos Beweis für Oktonionen (beim Gegenlesen gefunden).
- **Rückwärts bestimmt:** nichts; es gehen keine Messwerte ein.

## Mängel der Vorab-Notiz

- Teil 1 des Rundentexts (f9ff826) blieb hinter dem Wortlaut der Vorab-Notiz zurück (Ordnungen nicht bewiesen). Lehre:
  Den Rundentext vor dem Einchecken Satz für Satz gegen den vorab festgeschriebenen Wortlaut halten.
- Die Vorab-Notiz führte Morenos Theorem 3.3 als Zitat, ohne dessen Beweis für den kleinsten Fall gelesen zu haben. Lehre:
  Bei einem zitierten Satz den Geltungsbereich der im Beweis benutzten Hilfssätze prüfen.
- Kriterium e erwartete „Teilresultate“, ohne zu sagen, was als Teilresultat zur Zählung zählt.

## Prüfungen und Grenzen

- Python-Skript und Wolfram-Skript sind Zeile für Zeile gelesen; der Python-Lauf ist wiederholt (gleiche Ausgabe), die vier
  Wolfram-Aufrufe sind ein zweites Mal ausgeführt (gleiche Werte). Gegenkontrolle: ein gedrehtes Vorzeichen in ψ₄ gibt 378
  verletzte Basisprodukte.
- Die Wolfram-Ausgabe in `k915b_out.txt` ist von Hand aus dem MCP-Werkzeug übertragen (kein lokales `wolframscript`); der
  Wertevergleich prüft diese Abschrift.
- „Sorte“ ist die Bahn unter Σ_n. Dass G₂ × Σ_n die ganze Automorphismengruppe ist, ist für n ≥ 7 ein zitierter Satz (Eakin
  und Sathaye), dessen Quelle nicht zugänglich war; ein Vorabdruck (Wilmot) widerspricht Brown. Gäbe es weitere
  Automorphismen, könnten Sorten verschmelzen; mehr können es nicht werden.
- Stufe 8 ist nicht direkt in der Algebra gerechnet (4 294 967 295 Kopien), nur über die Formel und den zweiten Weg.
- Alternative Elemente sind auf Stufe 7 direkt geprüft; für alle Stufen hängt die Aussage an Morenos Theorem 3.3.
- Kein Mensch hat den Beweis geprüft. Kein Lean. Die Literatursuche ist kein Nachweis von Neuheit.
- Frames: reine Algebra im festen Blockrahmen der Verdopplung, keine Frame-Abbildung, keine Messwerte, nichts nach M zu
  übersetzen. Werkzeuge: Python (exakt, ganze Zahlen), Wolfram (Gegenprobe und abstraktes Zählen); Qiskit nicht eingesetzt
  (keine Schaltung). Freier Arbeitsspeicher vor den Läufen geprüft (15 GB).

## Seed-Liste

Unverändert: 6 Zahlen, 1 Bit, 8 Setzungen. Kein Eintrag konnte fallen; P3 (Kopie = Generation) und B4 bleiben gesetzt.
Register v5.16.0 unverändert, OP1 bis OP5 offen.

## Mögliche Folgetests

- Den Satz über die volle Automorphismengruppe für n ≥ 7 an der Quelle prüfen oder selbst beweisen (macht Teil 6 unbedingt).
- Teile 1 bis 4 in Lean (schließt an H639 an).
- Morenos Theorem 3.3 in der hier gebrauchten Form selbst beweisen.
