# Die 98 als Länge eines Eulerkreises, 14.12.2026

Erkundung, Vorab 28abd78d. Bezug auf H570, Sektoren.md, Gewichtung.md und
Schritte.md. Die Zielzahl 98 ist aus dem Vergleich mit φ rückwärts bestimmt.
Der Graph ist eine vorgeschlagene Darstellung in gewählten Basen. Die
QAM-Prüfschnittstelle in qam/README.md legt diese Dynamik nicht fest.

## Ein möglicher Durchlauf

Nummeriere beide Basen A_i,D_j modulo 7. Für j=0,...,6 durchlaufe jeweils
i=0,...,6 mit A_i → D_(i+j) → A_(i+1). Die Differenzen Ziel minus Quelle
sind j bzw. 1−j. Beide laufen durch alle Reste und jede gerichtete Kante
erscheint genau einmal. A_0 wird nach jedem 14er-Block erreicht. Erst die
Wiederkehr der Startkante im gewählten Ablauf markiert den vollständigen
Zyklus. Allgemein liefert dieselbe Konstruktion 2n² für zwei n-Basen.

Bei festem Start A_0 → D_0 und unterscheidbaren Knoten gibt es
7^12 (6!)^14 ≈ 1.393 · 10^50 Touren. Herleitung: Die letzten Ausgänge
der Nichtstartknoten bilden einen zum Start gerichteten Spannbaum.
Der Laplace-Minor ergibt 7^12. Pro Nichtstartknoten sind die sechs
übrigen Ausgänge frei zu ordnen, am Start ist der erste fest. Jede solche
Ordnung verbraucht alle Kanten: Ein vorzeitiges Ende wäre nur am Start
möglich. Im unbenutzten ausgeglichenen Rest hätte jeder Knoten mit
Restausgang auch seine letzte Baumkante übrig, also entlang des Baums
schließlich der Start einen Restausgang, im Widerspruch zum Ende.

Die L8,R8,C-Algebra wirkt im gepaarten Rahmen auf dem Sektorlabel und
als Identität auf dem Index. Eine von ihr allein abgeleitete lokale
Nachfolgerregel müsste unter gemeinsamer Umnummerierung invariant sein.
Nach A_0 → D_0 bleibt nur A_0 unter allen 720 Permutationen der übrigen
Indizes fix. Auch der nächste Schritt müsste zurückführen. Die obige
Indexordnung ist Zusatzstruktur. Das Argument schließt andere Operatoren
oder ein externes Programm nicht aus. Eindeutigkeit der Tour wäre für
eine reine Summe über alle Kanten ohnehin unnötig.

## Phase

- Reziproke Kantenbeiträge löschen sich bei jeder Tour, selbst für
  verschiedene Phasen pro Kantenpaar. Gleich orientierte skalare Beiträge
  liefern 98Ω, aber nur eine globale Phase auf einem einzigen Weg.
- Beim vollständigen Wechsel J=2G auf den Paaren ist J²=−I und JZ=−ZJ.
  Deshalb (JU)²=−I für U=exp(iΩZ/2). Nach 98 Schritten bleibt −I.
  Indexpermutationen, die mit dem Sektorlabel kommutieren, ändern diese
  Rechnung nicht. Der signierte Summenwert 98Ω aus Gewichtung.md ist eine
  andere Auswertung als eine solche Zustandsentwicklung.
- Nachtrag: Die 98 Matrixeinheiten |Ziel⟩⟨Quelle| ergeben im Tourprodukt
  nur den Rang-eins-Projektor auf den Start, keinen unitären Takt.

## Zusatzmodell als Funktionskontrolle

Nachträglich wurde die geordnete Kantenliste als zyklischer Speicher mit
98 Positionen und unabhängigem Zweizustandssystem simuliert. Pro Schritt
wirkt U mit Kantenladung ±1 auf dieses System. Erst nach dem Umlauf folgt
die Auslesung V(π/2) auf N+. Bei reziproken Ladungen ist p_A=1/2, bei
durchgehend +1 ergibt sich (1−sin(98Ω))/2, also 0.4823188020 im Register
und 0.4802109281 bei k=4. Eine andere Reihenfolge ändert die Summe nicht.
Diese Konstruktion setzt einen separaten Phasenträger, die gleichsinnige
Kopplung und die Regel der vollständigen Kantenabdeckung voraus. Sie
verifiziert die Implementierbarkeit, leitet die 98 nicht dynamisch her.

Reproduktion: python euler.py. SymPy zählt mit dem Laplace-Minor, direkte
Enumeration für n=1,2,3 ergibt 1,4,5184. Wolfram Alpha bestätigt die Zahl
für n=7. Qiskit prüft Sektorwechsel und Schlussauslesung, NumPy den
Kantenspeicher. Rohdaten in euler_out.txt. Keine Registeränderung.
Seed unverändert (6 Zahlen, 1 Bit, 8 Setzungen), OP1 und Z2 offen.
