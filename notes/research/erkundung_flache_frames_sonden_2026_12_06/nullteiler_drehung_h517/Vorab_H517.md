# Vorab-Notiz H517: Setzt sich aus Nullteilerpaaren eine Drehung zusammen, bei der der Austritt gleich dem Eintritt ist?

**06.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, Karte „Nullteiler-Drehung testen (H517)“ (23:46 UTC). Skript `k748_nullteiler_drehung_h517.py`,
Gegenprobe `k748b_gegenprobe.wl`. Nummern gegen `origin/main` und offene PRs geprüft (H517 und k748 frei, keine offenen PRs).

## Frage (Marcs Bild, Punkt 13)
„In 16 Dimensionen findet sich immer eine Kopplung: Drehung über eine Bahn aus ≥ 3 Sonden, Austrittsbahnen = Eintrittsbahnen; Sonden dürfen sich nicht treffen ⇒
mindestens 240 Nullteiler.“ Punkt 13 zählte 84 Nullteiler-Diagonalen e_i ± e_j, 42 Assessoren (Einheitenpaare {p, q}) und 336 Paare x·y = 0; beteiligt sind nur
14 Einheiten (nicht e₀, e₈). Offen blieb, ob diese Nullteiler eine **Drehung über ≥ 3 Sonden** tragen, die die Sonde auf ihre eigene Bahn zurückbringt.

## Lesart (gewählt, so geprüft)
- Sonde = Basisrichtung e_p (16 Sonden, Index 0–15, Kern e₀, e₈).
- Erlaubte Kante p → q: {p, q} ist ein Assessor (e_p ± e_q ist ein Nullteiler). Das ist der Graph der 42 Assessoren auf den 14 Einheiten.
- Jede Kante bewegt die Sonde mit einer **Vierteldrehung**, wie in Punkt 29: X = L(e_{p⊕q}) (linke Kanten, Regel aus Punkt 31; L(e_k)² = −1, L(e_k) e_p = ±e_q).
- Umlauf über einen Kreis p₁ → p₂ → … → p_n → p₁ (n = 3 oder 4, Knoten verschieden): Operator H = X_n ⋯ X₂ X₁. Wegen p₁ ⊕ … Summe der Schritte = 0 bildet H jede
  Basisrichtung auf ± sich selbst ab (diagonal).
- **Austritt = Eintritt** heißt: H e_{p₁} = +e_{p₁} (die Sonde kommt in derselben Richtung auf ihrer Bahn an, nicht umgekehrt).
- „Sonden treffen sich nicht“: kein Schritt führt auf den Bahnpartner (Index ⊕ 8) der Startsonde; wird mitgezählt, nicht als Kriterium.

Vergleich (Nullhypothese): dieselbe Rechnung für alle Kreise der Länge 3 und 4 auf denselben 14 Einheiten ohne die Assessor-Bedingung (vollständiger Graph),
und für alle 16 Sonden.

## Kriterien
- **K1 (es gibt sie):** mindestens ein Assessor-Kreis der Länge 3 oder 4 hat H e_{p₁} = +e_{p₁}.
- **K2 (Nullteiler wählen aus):** der Anteil der Kreise mit Austritt = Eintritt unter den Assessor-Kreisen weicht um mindestens 0,10 vom Anteil im vollständigen Graph
  (gleiche Länge, gleiche 14 Einheiten) ab, für mindestens eine der Längen 3, 4.
- **K3 (ganze Bahn zurück):** es gibt einen Assessor-Kreis, auf dem H auf **allen** Sonden des Kreises +1 ist (jede beteiligte Sonde tritt in ihrer Eintrittsrichtung aus).

## Urteil (Regel)
trägt: K1, K2, K3 erfüllt. trägt teilweise: K1 und genau eines von K2, K3. widerlegt: K1 nicht erfüllt, oder K1 allein.

## Nicht blind / Kontrollen
- Punkt 29: für die Vierer-Kreise der Kummer-Struktur (Kanten d und 8) gab „alle links“ H = −1 auf allen 16 Richtungen. Die Assessor-Kanten enthalten keinen Schritt um 8
  (e_i ± e_{i+8} ist kein Nullteiler), die Kreise hier sind also andere; das Ergebnis ist vor der Rechnung nicht bekannt.
- Kontrollen: L(e_k)² = −1 für alle k; jede Kante bildet e_p auf ±e_q ab; Anzahl der Assessoren 42 (Punkt 13); H diagonal für jeden Kreis.
- Gegenprobe in Wolfram: Sedenion-Produkt unabhängig per Cayley-Dickson, Zählungen und Vorzeichen für alle Kreise.
- Nachträglich (nicht Teil des Urteils): dasselbe mit rechten und gemischten Kanten.

## Vorwissen geprüft
Punkt 13 (`k_nullteiler_out.txt`: 84/336/42, 14 Einheiten), Punkt 22 (i·L(Nullteiler) = 4 OP5-Kopien + 4 Nullmoden), Punkte 28/29 (Zeitmatrix = Vorzeichen, Drehung
statt Vorzeichen, einseitig −1), Punkt 31 (Kanten links gesetzt); H277 Teil C und H287 (Nullteiler = Drehung mit ruhendem Unterraum, L_xL_y nilpotent bei x·y = 0),
H289 (Leck-Scherung). Keine frühere Rechnung zu Umläufen über Assessor-Kreise gefunden (`git grep -n "Assessor"`: nur Punkt 13).

## Seed-Liste
Kein Eintrag kann durch diesen Test fallen (Struktur-Frage der Erkundung). Erwartet: Zahl der Einträge gleich (6/1/8).
