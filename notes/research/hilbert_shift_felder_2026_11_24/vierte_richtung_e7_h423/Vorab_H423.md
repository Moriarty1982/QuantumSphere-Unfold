# H423 · Legt der Bestand die vierte Richtung auf die Leptonachse e₇? Vorab

04.12.2026, vor der Rechnung festgeschrieben. Auftrag: Marc, 04.12.2026, „prüfe beides“ (Punkt 3 der Weggabel nach H421: Beobachtung (ii)
aus H420). Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H423, k653 (gegen
`origin/main` und alle offenen Zweige geprüft).

## Ausgangslage
- H420 (ii): Für n₃ = ±e₇ (192 von 1344 (N)-Fällen) trägt R₄ = span{n₃, n₃e₈} unter Q_* = Q^L_{e₈} (und Q^R_{e₈}) je ½ auf q = 0 und q = 1.
  Für n₃ ∈ {±e₁, …, ±e₆} trägt R₄ dagegen ⅓ und ⅔.
- Bau von Q_* (`op3_family_su2_right_action_2026_11_14.py`, r65): Der neutrale Block HN (P₀, Rang 4) und die Farbtripel (P₃, P̄₃) kommen aus
  der su(3), die e₇ festlässt. Die Werte q = 0 und 1 auf span{e₇, e₁₅} sind also im Bau angelegt.
- H407, H408: Nur die Achse e₈ vertauscht mit der Uhr G. Die Kopienachse e₇ ist kopientreu, aber nicht G-verträglich. Die Felder U_k und
  Kantenströme liegen im kanonischen Fall auf q = ⅓ und ⅔.
- H300: g lässt span{Σn_k, Σ Ströme, n₃} fest, im kanonischen Fall auch e₇ = n₃. τ = ψ∘g, und Q_* vertauscht mit ψ.

## Vorab-Analyse (auf Papier, teilweise nicht blind)
- Ist [Q_*, ψ] = 0 und vertauscht Q_* mit g, dann auch mit τ. Mit g vertauscht Q_* vermutlich genau dann, wenn g den Block HN festlässt,
  also g e₇ = ±e₇. Weil e₇ eine Basisrichtung ist und der g-feste Raum (Σn, ΣStröme, n₃) ist, wäre das genau n₃ = ±e₇.
- Erwartet: „Die Ladung ist für alle drei Generationen gleich“ ([Q_*, τ] = 0) wählt n₃ = ±e₇. Offen ist, ob diese Forderung im Bestand
  steht und was sie in Lage (G) zulässt.

## Hypothese
Eine Forderung, die im Bestand steht, legt die vierte Richtung auf die Leptonachse: n₃ = ±e₇, R₄ im neutralen Block. Die drei
Generationsrichtungen liegen dann im Farbraum span{e₁, …, e₆}. Lässt dieselbe Forderung in Lage (G) keinen Fall zu, dann folgt S4 (Lage
„keine Gerade“).

## Forderungen (vor der Auswertung gelistet)
- (c1) [Q_*, τ] = 0 und [Q_*, g] = 0: gleiche Ladung für die Bahn der Generationen. Fundstelle gesucht (r65.3, H408 „kopientreu“).
- (c2) Alle U_k und alle Kantenströme K_a liegen auf q ∈ {⅓, ⅔} (H407, im kanonischen Fall gefunden).
- (c3) Q^R_{e₈} statt Q^L_{e₈} (beide G-verträglich, H407): gleiche Auswahl?
- (c4) Bericht: Lesart von R₄ ⊂ HN als Leptonzustand (q = 1 geladen, q = 0 neutral) gegen H409 (geladenes Lepton im Kern).

## Tests
Rahmen: Bausteine aus `k650_vierter_bereich_h420.py` und `k651_bruecke_h421.py`. Ladungen aus `op3_family_su2_right_action_2026_11_14.py`.
Alle 1344 (N)-Fälle und alle (G)-Fälle (mit allen dort zulässigen g, H300).
- **T1:** Für jeden Fall [Q_*, g], [Q_*, τ], [Q^R_{e₈}, τ] (Normen). Welche Fälle erfüllen (c1)? Ist das genau n₃ = ±e₇? Wie viele (G)-Fälle?
- **T2:** (c2) je Fall: Ladungsverteilung von U_k und K_a. Welche Fälle erfüllen (c2)?
- **T3:** Fundstellen für (c1) und (c2) als Forderungen (grep in `notes/research`, `sources/research/parts`). Als „im Bestand“ zählt nur
  eine Stelle, die die Forderung als Regel oder Postulat führt, kein bloßer Befund.
- **T4 (Bericht):** Für n₃ = ±e₇: R₄-Zustände mit q = 0 und q = 1, G-Frequenz, Vergleich mit dem Kern (H409).
- **Gegenprobe Wolfram:** kanonischer Fall (n₃ = e₇) und ein Fall mit n₃ = e₃: [Q_*, g] exakt.

## Urteil (vor der Rechnung festgelegt, in dieser Reihenfolge geprüft)
- **trägt:** Eine Forderung aus (c1)–(c3) steht mit Fundstelle als Regel im Bestand, wählt in (N) genau n₃ = ±e₇ und lässt in (G) keinen
  Fall zu. Dann folgt S4 aus ihr, und die Seed-Liste sinkt um 1.
- **trägt teilweise:** Eine Forderung wählt n₃ = ±e₇ in (N). Sie steht aber nicht als Regel im Bestand (neue Setzung), oder sie lässt auch
  (G)-Fälle zu. Netto 0, gegebenenfalls +1, falls sie neu gesetzt werden müsste und nichts ersetzt (dann wird sie nicht aufgenommen).
- **widerlegt:** Keine der Forderungen unterscheidet n₃ = ±e₇ von den übrigen Fällen. Netto 0.

## Welcher Eintrag könnte sinken
S4 (Lage ⇔ SÂ).

## Vorwissen geprüft
H420 (ii), H418 (vierte Richtung = Etikett für S4), H407, H408 (Ladungsachse, Kopientreue gegen G), H409 (geladenes Lepton im Kern, CT-003),
H300 (g, τ, fester Raum), r65.3 (Wahl der Ladungsachse), `op3_family_su2_right_action_2026_11_14.py` (Bau von Q_*).

## Werkzeuge
Python `k653_e7_h423.py` → `k653_out.txt`; Wolfram `k653b_gegenprobe.wl` → `k653b_out.txt`. Qiskit ungeeignet.
