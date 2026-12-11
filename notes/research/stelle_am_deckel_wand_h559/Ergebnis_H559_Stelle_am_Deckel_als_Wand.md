# Ergebnis H559 (k828): Die Stelle am H74-Deckel ist die Wand u² = 0; η bleibt offen

**11.12.2026. Vorab-Notiz `Vorab_H559_Stelle_am_Deckel_als_Wand.md` (Commit 9f5fb9e0, vor der Rechnung; überwiegend nicht blind).
Skript `k828_test_h559.py`, Ausgabe `k828_out.txt` (14 von 15 Prüfungen bestanden; die fünfzehnte ist das Kriterium H559c und ist
nicht erfüllt). Gegenprobe `k828b_gegenprobe.wl`, Ausgabe `k828b_out.txt` (Wolfram, exakte Teile, stimmt überein).**

**Urteil: trägt teilweise** (H559a und H559b erfüllt, H559c nicht). Der Deckel der Stelle und die Wand u² = 0 sind ein Objekt, und der
Druck der Stelle zeigt dorthin. η wird dadurch nicht festgelegt: Am Deckel steht eine Gleichung für zwei Größen (η und ε).

## Befunde
**Teil a (exakt, nicht blind).** Die Zwei-Moden-Stelle mit M-Mode positiver und T-Mode negativer Energie (Lage von H74) hat die
Bewegungsmatrix D = (S/2)·1 + u mit u = (Δ/2)·j + ε·i, S = cosh² 2η + 1, Δ = sinh² 2η. i, j, k = j·i sind die Wandalgebra
(i² = −1, j² = k² = +1). u² = Δ²/4 − ε². Der H74-Deckel ε = ½ sinh² 2η ist genau u² = 0: u hat dort Rang 1, das System erster
Ordnung hat zum Eigenwert iω_w (ω_w² = S/2) einen Jordan-Block der Größe 2, die Lösungen wachsen linear (darunter beschränkt,
darüber exponentiell). Mit K_St := 4ε/Δ ist u = (Δ/2)(j + (K_St/2)·i), dieselbe Form wie u_eff = j + (K/2)·i der Kette, und der
Deckel ist K_St = 2.

**Teil b (Zwei-Moden-Stelle nicht blind, Vermittler blind).** Exakt gilt (ω₊ + ω₋)² = S + 2√(cosh² 2η + ε²) und
(ω₊ − ω₋)² = S − 2√(cosh² 2η + ε²). Beide steigen mit η, für alle 15 Werte ε der k771-Liste auf dem ganzen stabilen Bereich.
Am Deckel ist ω₊ = ω₋: Die Nullpunktsenergien der zwei gekoppelten Moden (eine positiv, eine negativ) heben sich dort exakt auf.
Mit Vermittler V (Kopplung wie k771 Variante b), V positiv oder negativ: Der Rand des oberen stabilen Bereichs ist in allen 30
Fällen ein Jordan-Punkt (zwei Frequenzen verschmelzen), und beide Energien steigen oberhalb des Rands mit η. Der Rand liegt mit
Vermittler an anderer Stelle als ε = ½ sinh² 2η (bei ε = 1: β = 0,563 mit V positiv, 0,675 mit V negativ, ohne Vermittler 0,518).

**Teil c (zweite Beziehung, Kriterium nicht erfüllt).**
- c1 (Spiegelstärke Δ/2 = 1, nicht blind): cosh 2η = √3, ε = 1, β = 0,5176. Nicht im Fenster (0,54907; 0,54978).
- c2 (dasselbe für den Erzeuger erster Ordnung, nicht blind): cosh² 2η = 5 + 4√2, β = 0,7287. Nicht im Fenster.
- c3 (Raste, blind bis auf das Intervall für s = +1): Für kein ε der Liste liegt η_min(ε) auf einem Punkt des Kettengitters oder im
  Fenster (0 Treffer bei 1755 Vergleichen; nächster Fall ε = 5/4 mit β = 0,55076, Abstand 1,3·10⁻³ zu β₄, außerhalb des Fensters).
  Die Raste (kleinster Gitterpunkt über dem Deckel) wählt k = 4 mit s = +1 für ε ∈ (0,5604; 1,2387], wenn nur die Familie s = +1
  zugelassen ist (5 von 15 Listenwerten), und für ε ∈ (0,6751; 1,2387], wenn beide Drehsinne zugelassen sind (4 von 15). Das
  m_W-Fenster selbst entspricht am Deckel ε ∈ (1,2357; 1,2417).

**Teil d (Bericht).** H74 liest die Stabilität als „M und T höchstens extrem schwach direkt gekoppelt“. Für ε → 0 läuft η_min → 0, und
die Raste wählt große k (ε = 0,1: k = 9; 0,01: k = 28). Die Auswahl k = 4 verlangt ε von der Ordnung 1 in Einheiten ω_T².

## Lesart
- **Hergeleitet (exakt, zwei Werkzeuge):** Die Bewegungsmatrix des M–T-Paars mit entgegengesetzten Energie-Vorzeichen ist ein Element
  der Wandalgebra; der Stabilitätsrand aus H74 ist u² = 0 mit Rang 1 und Jordan-Block; dort heben sich die gekoppelten
  Nullpunktsenergien exakt auf. Die Aussage von H74 „exakte Aufhebung und Stabilität schließen sich aus“ wird damit genauer: Sie
  treffen sich genau auf dem Rand, und der Rand ist die Wand.
- **Getragen unter Setzungen:** „u² = 0 ist der Ruhepunkt der Stelle“. Die Energie fällt zum Deckel hin (Rechnung). Dass die Stelle
  dorthin läuft, braucht eine Dämpfung oder Relaxation, die nicht im Bestand steht (wie H286), und ein festes ε. Gesetzt ist auch das
  negative Energie-Vorzeichen der T-Mode (H74-Lage) und die Zwei-Moden-Form; mit Vermittler bleibt die Art des Rands (Jordan-Punkt),
  aber nicht seine Lage.
- **Nicht hergeleitet:** η. Der Deckel gibt ε = ½ sinh² 2η, die zweite Beziehung fehlt. Die Kandidaten c1 und c2 liefern saubere
  Werte am falschen Ort, die Raste tauscht die Auswahl k = 4 gegen ein Intervall für ε. ε steht nicht im Bestand (k806: „das offene
  Datum“), und die Lesart von H74 (schwache Kopplung) spricht gegen ε von der Ordnung 1.
- **Nicht dasselbe wie die Kette:** K_St = 4ε/Δ ist ein Verhältnis von Kopplung zu Verstimmung, K der Kette eine Rate längs der
  Tiefe. Beide stehen an derselben Stelle der Wandalgebra; ein Wörterbuch, das sie gleichsetzt, ist nicht gebaut. Die Tiefe ½ ln 3
  kommt in der Stelle nicht vor.
- **Nachträglich (kein Befund):** ε = 5/4 der Liste gibt am Deckel β = 0,55076, 1,3·10⁻³ über β₄ und außerhalb des Fensters; k774
  hatte dieselbe Nähe als „≈ 1,247“ notiert (k806: Berichtigung auf 1,2386). Das ist kein Treffer.

## Bilanz
- **Seed-Liste:** Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); `Seed_Liste.md` nicht geändert. Register v5.13.0 unverändert.
- **H543:** bleibt offen. Weder (C) noch (T_U) ist getroffen; der Test hat sie nicht neu geprüft, sondern einen anderen Weg versucht
  (Rand statt Extremum). Das Stabilitäts-Kriterium (S) aus der Berichtigung zu H543 ist hier anders gefasst: Der Deckel ist ein
  einseitiger Ruhepunkt (Rand des stabilen Bereichs), kein Minimum.
- **Restannahmen der Wandkette:** unverändert. Für u² = 0 gibt es jetzt eine zweite, unabhängige Stelle im Bestand, an der dieselbe
  Bedingung als Stabilitätsrand auftritt; das ist eine Verbindung, keine Herleitung.
- **Offen, nicht gerechnet:** (1) ein Bestandsgrund für ε (dann legte der Deckel η fest; Zielwert am Deckel ε = 1,2387 für β₄, das
  Fenster verlangt ε auf 0,5 %); (2) ein Wörterbuch K_St ↔ K, das die Kette und die Stelle zu einem Aufbau macht (dann wären die
  Schließung der Kette und der Deckel zwei Gleichungen für η und ε); (3) der Vermittler am Deckel (Rand verschoben, Lage hängt am
  Vorzeichen von V).
- OP1 bis OP5 offen. Nächste freie Nummern: H560, k829, Runde v5-r81 (H558 und H559 noch in keiner Runde), Punkt 132.

## Kontrollen und Grenzen
Frame und Versatz: Einheiten ω_T = 1, ω_M/ω_T = cosh 2η als erklärte Abbildung M gegen T, T-Mode negativer Energie gesetzt (H74);
das Fenster ging nur als Vergleich in H559c ein. Grenzen: Zwei-Moden-Stelle exakt, Vermittler nur numerisch auf einem Gitter
(Schritt 10⁻⁴ in η, nur der obere stabile Bereich, Kopplung wie k771 Variante b); kein Zeitlauf mit Dämpfung; Kettengitter k ≤ 60,
beide Drehsinne. Die Wolfram-Gegenprobe deckt die exakten Teile a, b1–b3 und c ab, nicht die Gitterläufe b4/b5 und a8/a9.
Überwiegend nicht blind: Teil a, der Druck der Zwei-Moden-Stelle, c1, c2 und das Intervall für s = +1 standen vor der Rechnung fest
(in der Vorab-Notiz so vermerkt); blind waren der Vermittler (b5), die Treffersuche und die Tabelle der Raste (c3).
