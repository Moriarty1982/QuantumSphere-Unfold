# Ergebnis H488 · An einer Einbahn-Wand ist der Kanal J_B der Kanal des Bestands, durch die Wand gesehen; die Einbahn und die Spiegel-Lesart bleiben gesetzt

Datum 06.12.2026. Vorab `Vorab_H488.md` (Commit d020c9c, vor der Rechnung, unverändert). Rechnung `k719_wand_kanal_h488.py` → `k719_out.txt`
(Python, sympy exakt, 12 s), Gegenprobe `k719b_gegenprobe.wl` → `k719b_out.txt` (Wolfram, exakt, über den Wolfram-Evaluator: K1, K2, K3 für
eine Wand und zwei Drei-Wand-Muster, Ränge aus K5; alle gemeinsamen Aussagen gleich). Fundstellen zu K7 in `k719_k4_fundstellen.md`.
Hypothese, Kriterium, Vorwissen und Urteil: Fable. Rechnung, Gegenprobe und Fundstellen: Sonnet-Subagent.

## Urteil: trägt teilweise
K1 bis K4 sind erfüllt, K7 nicht, und nach K5 und K6 lebt die Aussage nur in der Wand-Algebra mit der Spiegel-Lesart D1. Nach der
Vorab-Regel ist das „trägt teilweise“. Exakt gilt: An einer Einbahn-Wand bleibt die ruhende Seite im Kern, die andere Seite wird in eine
Richtung getragen, und der Kanal des Bestands (Kern +1, Richtungen −1) wirkt, auf die Kern-Ebene zurückgezogen, als der Tausch der
Kern-Ebene, also als J_B. Ohne Einbahn entsteht nur −1. Dass die Wand zu M eine Einbahn ist und dass die Zählung hinter der Wand liest,
steht nicht im Bestand.

## Befunde
| Teil | Befund | Status |
|---|---|---|
| K1 | In allen fünf Mustern (eine Wand; vier Muster mit drei Wänden): L(S) = R(S) = σ (Tausch) auf der Kern-Ebene (1, S); J_R^W = L(S)⁻¹R(S) ist +1 auf der Kern-Ebene und −1 auf dem Rest (2 gegen 2 bzw. 2 gegen 6), ohne Kopplung. G der Wand: ∓3/2 auf e±, ∓½ je dreifach auf den Null-Erzeugern. | erfüllt (drei Wände blind) |
| K2 | Φ_u = P_{ker L_u} + L_u. Für Einbahn-Erzeuger, die e₊ annullieren: (½ + J_R^W)Φ_u = Φ_u(½ + σ), Rest exakt 0; für die, die e₋ annullieren, mit −σ. Bei drei Wänden für das allgemeine Element des dreidimensionalen Eigenraums, alle vier Muster. Für u = A n₊ + B n₋ ist der Rest proportional zu A bzw. B; bei AB ≠ 0 passt keines von ±σ. | erfüllt (eine Wand nicht blind, drei Wände blind) |
| K3 | Alle J mit J_R^W L_u = L_u J auf der Kern-Ebene: bei der Einbahn eine zweiparametrige affine Menge, darin eine einparametrige Familie von Involutionen und J = −1; orthogonal sind genau −1 und ±σ (Vorzeichen nach der ruhenden Seite). Bei AB ≠ 0 ist J = −1 die einzige Lösung. Gleich in allen Mustern. | erfüllt (blind) |
| K4 | ½ + J_R^W hat auf Φ(ruhende Seite) den Wert 3/2 und auf Φ(andere Seite) den Wert −½; auf den k-ten Potenzen (3/2)^k und (−½)^k, Betragsverhältnis 3^{−k} (k = 1 … 5). G der Wand: Betrag 3/2 auf der ruhenden Seite, ½ auf dem getragenen Anteil. | erfüllt (folgt aus K2) |
| K5 | Oktonionen und Sedenionen: reell gibt es keine Richtung x mit x(1 ± e) = 0 (Rang 6 bzw. 14, voll). Komplex gibt es x mit x(1 ± i·e) = 0 (Nullraum 3 bzw. 7), x² = 0, ruhender Strahl (1, ±i), also die Eigenvektoren von G. Dort gilt die Gleichung aus K2 nicht mit ±J_B, sondern mit ±i·L(e) auf dem Kern (i mal Drehung); das ist die einzige unitäre Involution außer −1. | Aussage lebt reell nur in der Wand-Algebra |
| K6 | Wörterbuch DW: für reelle Kern-Zustände nur J = −1. Komplex ruht (1, ±i), und es entsteht wieder i mal Drehung, nicht der Tausch. | wie erwartet |
| K7 | „Hinter der Wand lesen“ kommt im Bestand nicht vor. Die Wand zu M als Einbahn, W′, D1 und „die Zählung findet an der lichtartigen Wand statt“ stehen überall als gesetzt (H277, H287, H479, H482, H487). | nicht erfüllt |
| Kontrolle | Σ_{k≥1} 2·3^{−k} = 1; ½ ln 3 = 0,5493061 im Fenster; Register 0,5494056. | bestanden |

## Was das heißt
1. **Zwei Lesarten aus H487 sind an der Einbahn eine.** „Seite gegen Seite im Kanal J_B“ und „Richtung gegen Kern im Kanal des Bestands“
   geben dieselben Gewichte, weil die Einbahn die nicht ruhende Seite in eine Richtung trägt. Die ruhende Seite behält die Ladung 3/2, der
   getragene Anteil hat ½. Der Faktor 1/3 je Stufe ist dann das Verhältnis „getragen : ruhend“ im G des Bestands, ohne ein zweites J.
2. **Die Einbahn zeichnet den Tausch aus.** Nur bei einer Einbahn gibt es außer −1 eine orthogonale Involution der Kern-Ebene, die mit dem
   Kanal des Bestands verträglich ist, und das ist der Tausch mit der ruhenden Seite als Achse. Bei jeder anderen Wand (AB ≠ 0) bleibt
   nur −1; dann haben beide Seiten dasselbe Gewicht und es gibt keine Zählung zwischen ihnen.
3. **Für eine Wand ist die Gleichung W′ in anderer Schreibweise.** L_n(1 + σ) = 0 heißt „e₊ ruht“. Neu gegenüber der Handrechnung sind die
   Eindeutigkeit (K3), die drei Wände und der Befund, dass ohne Einbahn nichts außer −1 entsteht.
4. **Die Lesart bleibt der Preis.** In den Sedenionen selbst gibt es keine reelle Einbahn zum 45°-Strahl. Komplex ruhen die Eigenvektoren von
   G, und der zurückgezogene Kanal ist i mal Drehung statt Tausch. Tausch und i mal Drehung unterscheiden sich um die Viertelphase (H484).
   Das ist derselbe Unterschied D1 gegen DW wie in H479.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt): J_R^W Φ = Φ σ genau an der Einbahn, in allen fünf Mustern; orthogonale Lösungen genau −1 und ±σ; ohne Einbahn
  nur −1; Gewichte (3/2)^k und (−½)^k auf ruhender und getragener Seite; keine reelle Einbahn zum 45°-Strahl in 𝕆 und 𝕊.
- Gesetzt: die Wand zu M ist eine Einbahn (u² = 0, W′); die Spiegel-Lesart D1; die Zählung liest den Zustand hinter der Wand (Φ); die
  Wahl „orthogonal“ unter den Involutionen; die Normierung „Summe = 1“ (H487); β = Tiefe.
- Nur umbenannt: für eine Wand ist K2 die Aussage W′.
- Nachträglich: i mal Drehung als Kanal in den Sedenionen (nach dem Fehlstart mit ±J_B als Kandidat ergänzt); der Bezug zur Viertelphase
  aus H484.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag folgt aus den übrigen. Vermerk bei S2: In der Alternativlesart
½ ln 3 ist der Kanal J_B keine eigene Setzung mehr neben W′; er folgt aus der Einbahn (W′, D1) und dem Lesen hinter der Wand. Das Register
bleibt beim Zählpostulat mit Casimir-Fläche.

## Grenzen
Wand-Algebra aus H276–H278, nicht der Kernblock der Sedenionen. Wolfram hat K4, K6 und die Wiederholung von K2/K3 im komplexen Nullraum
(K5) nicht gerechnet, dort steht nur Python. Die Wolfram-Ausgabe ist aus dem Rückgabetext des Evaluators übertragen (Brüche in Zeilenform
umgeschrieben, Werte unverändert; Hinweise `Symbol::undefined2` und `Solve::svars` ohne Folgen). In K5 passte der zuerst geprüfte Kandidat
±J_B nicht; i·L(e) wurde danach als Kandidat ergänzt. K4 ist auf Sym^k eine Folge von K2 und kein eigener Test. K7 ist eine Textprüfung mit
15 Fundstellen.

## Mögliche nächste Frage (nicht gerechnet)
Die Kette H485 bis H488 braucht für ½ ln 3 jetzt: Einbahn mit Spiegel-Lesart (W′), Lesen hinter der Wand, Normierung. Das Register braucht
S2 mit Casimir-Fläche. Zu prüfen wäre, ob beide Zählungen dieselbe Kette mit zwei Gewichten sind (einseitige Rate gegen Casimir, H471:
w = 0 gegen w = 1), und ob eine Messgröße außer m_W sie trennt.
