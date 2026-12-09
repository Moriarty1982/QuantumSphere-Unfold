# Phasenprobe mit der ursprünglichen Startauswahl

Für die drei Zustände aus der ersten Phasenprobe wurde ein Vollkreis in 8192 gleich große Schritte geteilt. Wie bei der Auswahl in Punkt 93 wurden nur Zustände mit J(t₀) > 0, H(t₀) > 0 und positiver Anfangsbeschleunigung zugelassen. Winkel sind relativ zur Originalphase.

| Lauf | Zugelassene Rasterpunkte | Äußerste zugelassene Winkel |
|---|---:|---:|
| 17 | 422 | −9,89° bis +8,61° |
| 22 | 436 | −1,58° bis +17,53° |
| 42 | 363 | −6,55° bis +9,36° |

Je Lauf bilden die zugelassenen Rasterpunkte einen zusammenhängenden Abschnitt. Auf dem groben Raster der ersten Phasenprobe erfüllt jeweils nur die Originalphase das Kriterium. Insbesondere liegt der Versatz von +45° bei Lauf 22 außerhalb der Startauswahl.

Die symbolische Gegenprobe in Wolfram Language liefert für die Beschleunigungsbedingung nach Multiplikation mit 9J² den Ausdruck −2J′² + 3JJ″ + 4J²/t² − 2JJ′/t. Der Erwartungswert eines festen hermiteschen Operators bei Variation einer einzelnen Komponentenphase ist affin in Sinus und Kosinus. Die Winkeltabelle stammt aus dem numerischen Raster, ihre Randwinkel sind Rasterpunkte.

An beiden äußersten zugelassenen Winkeln je Lauf wurde das Kopplungsraster aus der ersten Phasenprobe bis t = 16 mit 25 Sekunden Zeitgrenze je Integration erneut geprüft. Ausgaben stehen in `k_lambda_phase_start_out.txt`. Die erste Spalte je Ergebniszeile ist die Laufnummer, die zweite der Phasenversatz in Einheiten von π/4096. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.

| Lauf | Unterer Randwinkel | Oberer Randwinkel |
|---|---|---|
| 17 | Übergang in [73,57; 74,51] | Hält an allen sechs Rasterpunkten |
| 22 | Integration offen | Übergang in [315,89; 319,92] |
| 42 | Übergang in [64,00; 64,82] | Übergang in [413,16; 419,11] |

Damit ändert die Phase den Ausgang auch unter der ursprünglichen Startauswahl. Bei Lauf 42 stimmen die ausgegebenen Werte von J(t₀) an beiden Rändern überein. Die Intervalle stammen aus Raster und Bisektion für das Ereignis J = 10⁻⁶ bis t = 16. Die globale Eindeutigkeit eines Übergangs und seine Stabilität bei Änderung von Lösertoleranz oder Beobachtungszeit sind offen.
