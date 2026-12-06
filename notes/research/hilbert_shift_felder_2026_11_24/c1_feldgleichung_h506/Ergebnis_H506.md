# Ergebnis H506 · Die Feldgleichung erster Ordnung koppelt die Generationsfelder in der Lage der Daten nicht; Lesart C1 folgt nicht aus ihr. Kein Operator der Gleichung erzeugt T oder C

Datum 06.12.2026. Anlass: Wahl des Autors nach H505 (06.12.2026, 11:39 MEZ, Karte „Lesart C1 aus der Feldgleichung (H506)“). Vorab `Vorab_H506.md` (Commit b6d2486 auf dem
Thread-Zweig, vor der Rechnung; unverändert). Rechnung `k737_c1_feldgleichung_h506.py` mit Ausgabe `k737_out.txt` und `k737_err.txt` (leer; Python, numpy, sympy),
Gegenprobe `k737b_gegenprobe.wl` mit Ausgabe `k737b_out.txt` (Wolfram Language über den Wolfram-Evaluator, von Hand übertragen; (N) und (G+)), Fundstellen
`k737_fundstellen.md`. Hypothese, Kriterien, Vorwissen und Urteil: Opus. Rechnung, Gegenprobe, Fundstellen: Sonnet-Subagent. H506 gehört zu keiner Runde (nächste v5-r32).

## Urteil: widerlegt (nach der Vorab-Regel, Klausel „S-Anteil null für L(V) und R(V)“)
- In der Lage der Daten (N) (Lage „keine Gerade“, S4) ist die Kompression des Symbols der Feldgleichung, L(V) und ebenso R(V), auf die drei Generationsfelder **exakt null**,
  für jedes δ (sympy, δ symbolisch; Wolfram gleich). Grund: Das Dreierprodukt n_a·(n_b × n_c) verschwindet, weil die drei Richtungen auf keiner Fano-Geraden liegen.
  Das Produkt U_a U_b liegt in der dritten Kopie bei n_a × n_b, also außerhalb des Raums der Generationsfelder (H295: Ströme auf der Kern-Geraden, Generationen auf
  drei der vier Komplement-Richtungen). Die Feldgleichung erster Ordnung erzeugt die Kopplung C1 deshalb nicht.
- Nach dem Wortlaut der Vorab-Regel ist das „widerlegt“. In der Sache bleibt aus H505 bestehen: Wo die Gleichung überhaupt koppelt, koppelt sie nur über Ströme (siehe unten).

## Befunde
| Teil | Befund | Status |
|---|---|---|
| K0 | L(x)ᵀ = L(x̄), R(x)ᵀ = R(x̄) (Rest 0); [G, L(eᵢ)] = L(e_{i+8}) für i = 1…7 (Rest 0; für i = 0 nicht); Kovarianz S(θ)L(eᵢ)S(−θ) Rest 2·10⁻¹⁶; U_k wie k736 (Gram-Rest ≤ 1,1·10⁻¹⁶). G = −L(e₈)/2 − R(e₈) wie k554. | exakt |
| K1 (N) | Kompression von L(V(u)), R(V(u)) und einzeln L(U_c): **0** für δ = π/12, π/12 − φ, 0. S-Anteil null. | exakt, Wolfram gleich; blind |
| K1 (G±) | Kompression exakt antisymmetrisch; u-linearer Teil: S 0,5556, Zirkulante Ũ 0,4444, T, C ≤ 7·10⁻³², Rest ≤ 2·10⁻³¹ (allgemeine 2×2-Abbildung J); mit orthogonalem J S 0,4444, Rest 0,1111. Einzeln V = U_c: S-Gerade 2/3 + Ũ 1/3. Nicht äquivariant unter dem Umlauf der Kopien (Ũ-Koeffizient mit fester Richtung 150° in der u-Ebene; Rest 1,0 bis 1,4). Anteile unabhängig von δ (Norm ∝ cos 3δ). | exakt, Wolfram gleich ((G+)); blind |
| K2 | G, L(e₈), R(e₈): Kompression 0 (≤ 3·10⁻¹⁷); S(π/6), S(π/3): Vielfache der Eins (0,9659 bzw. 0,8660). | exakt, blind |
| K3 (Bericht) | Zweite Ordnung, auch in (N): L(U_a)L(U_b) mit a ≠ b gibt S 2/3 + Ũ 1/3, T und C ≤ 3·10⁻³²; L(U_a)² gibt nur die Eins (für alle a gleich). {L(V(u)), G} = 0; L(V(u))²: Singulett nur Eins, Dublettteil 0. | blind |
| K4 Fundstellen | H264 Z. 33: „Kantenströme mit Kommutatoren ist eine Lesart; ihre Herleitung aus der Feldgleichung fehlt.“ H272 (`Setzung_Haendigkeit_2026_11_29.md`:15–16): die Kopplung der Kopien an den Kern als künftige Aufgabe der Feldgleichung („Platzhalter“). Keine Stelle nennt die Kopplung als Kompression ⟨U_a, Op U_b⟩ oder die Störungsrichtung als Feld V(w). | Wortlaut |

## Was das heißt
1. **C1 folgt nicht aus der Feldgleichung erster Ordnung.** Das Symbol L(V) von D_θ verbindet die drei Generationsfelder der Lage (N) gar nicht untereinander. In der
   Lage (G) (Quaternion-Tripel, gegen die Daten, H293) täte es das, mit Strom und Ũ, aber nicht äquivariant.
2. **Kein Operator der Gleichung erzeugt T oder C.** In allen geprüften Fällen (erste Ordnung, G, Kernmultiplikationen, Fluss S(θ), zweite Ordnung) sind die T- und C-Anteile
   null (≤ 10⁻³¹). Was die Gleichung an Kopplung liefert, ist immer Strom plus Zirkulante. Das ist dieselbe Aussage wie H505, jetzt für Operatoren der Gleichung statt für
   Produkte von Feldern: Linksmultiplikation mit imaginären Elementen ist antisymmetrisch.
3. **In (N) koppelt erst die zweite Ordnung.** L(U_a)L(U_b) mit zwei verschiedenen Generationsfeldern verbindet die Generationen über die vierte Richtung, wieder nur mit
   Strom und Ũ. Ein solcher Term, in dem zwei Generationsfelder verschiedener Kopien nacheinander wirken, steht nicht in D_θ (eine Kopie je θ, erste Ordnung) und wäre
   eine neue Eingabe. Das ist nur Bericht (K3 geht nach der Vorab-Regel nicht ins Urteil ein).
4. **Stand der Kette H503–H506:** „Nur Ströme“ ist gleichbedeutend mit „Kopplung aus Produkten orthonormaler Generationsfelder“ (H505). Diese Lesart C1 hat in der
   Feldgleichung erster Ordnung keine Quelle; sie bleibt Lesart. Die Feldgleichung schließt T und C aber nirgends ein.
5. OP4 bleibt offen und wird nicht als geschlossen dargestellt.

## Hergeleitet / gesetzt / nur umbenannt / rückwärts bestimmt / nicht blind
- Hergeleitet (exakt): Kompression null in (N) (Fano-Grund); Antisymmetrie und S + Ũ in (G); Nullkompression von G, L(e₈), R(e₈); T, C null in allen Ordnungen.
- Gesetzt (für den Test): Kompression auf die Generationsfelder als Lesart der Kopplung, V(u) = Σ ⟨u, u_c⟩ U_c, Übertragung A ↦ iA (S8).
- Nur umbenannt: nichts Neues.
- Rückwärts bestimmt: nichts.
- Nicht blind: K0 und die Antisymmetrie in K1. Blind: Lage (N) null, (G)-Zerlegung, K2, K3.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag fällt, keiner kommt hinzu. Lesart C1 und „nur Ströme“ bleiben ohne eigenen Eintrag. Register unverändert.

## Grenzen
- Geprüft ist die Kompression auf span{U_0, U_1, U_2}; andere Lesarten der Kopplung (etwa über die vierte Richtung, über Ströme als eigene Felder oder über die Wirkung W1/W2)
  sind nicht geprüft.
- Wolfram deckt (N) und (G+) bei δ = π/12 ab, nicht (G−) und nicht K3.
- Ein erster Lauf ohne den Abschnitt „K1-Zusatz“ (Äquivarianz) wurde mit gleichen übrigen Zahlen überschrieben.

## Mögliche nächste Frage (nicht gerechnet)
Gibt es im Bestand einen Term mit zwei Generationsfeldern verschiedener Kopien (etwa aus der Wirkung W1/W2 oder aus dem Leck über die vierte Richtung), der die
Kopplung L(U_a)L(U_b) in der Lage (N) liefert?
