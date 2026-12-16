# HC – Paralleltransport, Interferenz und erste Schwellenüberschreitung

16.12.2026 · OP1 · Erkundung nach #1000, nachträglich, nicht blind.
Keine neue H-Nummer. Register, Seeds und Manuskript unverändert.

## Reproduktion

Python 3 mit SymPy, NumPy und Qiskit (getestet mit Qiskit 2.6.2).
Im Ordner ohne Optimierungsflag ausführen. Die Skripte benötigen keine Eingabedateien.

- `python kato_energy.py` prüft die reellen Matrizen aus #998, Kato-Transport, Rangkosten, Energie, H359 und den Vergleich mit H552.
- `python interference.py` prüft die kontrollierte Messung und ihre Nullkalibrierung in Anlehnung an k779.
- `python first_passage.py` berechnet die Erstpassagen und kontrolliert sie mit Brüchen, Qiskit und Polynomwurzelisolation.

## Geltungsbereich

Für P = (1+C)/2 gilt [[G,P],P] = G und PGP = 0. Konjugation mit exp(tG)
überträgt dies auf die ganze Bahn. Die kürzesten blockweisen Rückwege aus #998
ergeben auf dem acht-dimensionalen Ausgangsraum H₁ = −J_L und H₂ = J_L.
Der Rang von 1−H ist bei t = π/2, 3π/2, 5π/2, 7π/2 der Reihe nach 1, 7, 7, 1.
Andere Rückwege ändern die Ränge. Die Kostenwahl ist kein Satz der QAM.

Für eine kontrollierte Sonde mit Kerngewicht w ergeben sich am kalibrierten
Referenzport die Wahrscheinlichkeiten 1−w und w. Zwei identische Transporte
haben dieselbe Tensorwirkung für beide Vorzeichen. Eine gemeinsame Phase
verschwindet durch Division der komplexen Sichtbarkeit durch die Nullmessung,
eine zusätzliche Phase π nur im Messarm vertauscht die Ergebnisse.
Qiskit berechnet ideale Zustandsvektoren ohne Hardware oder Stichproben.

Die sieben eingeschränkten Linksoperatoren erzeugen die volle 8×8-Algebra.
Invarianz unter allen wäre hinreichend für Gleichgewichtung, ist aber keine
Symmetrie des Generators. H_S = RG = 1/2 + P_K. Die Familie
ρ = w P_K/2 + (1−w)(1−P_K)/14 ist stationär für beliebiges w zwischen 0 und 1.
Das gemischte Photon-Dublett aus H114 allein legt w nicht fest.
Passivität würde w ≤ 1/8 liefern, ist hier keine Annahme des Bestands.

## Messhistorie

Modellannahmen: maximal gemischter Eingang, wiederholte Kraus-Schritte nach
H359 mit fester Tiefe u = cσ, keine zusätzliche Sektormischung.
m_K = tanh(3u), m_D = −tanh(u). Die nichtselektive Abbildung erhält P_K und
H_S im Heisenbergbild (die Kraus-Operatoren kommutieren mit beiden).
Selektiv ist w das bedingte Kerngewicht. Der Wechsel bezeichnet nur das
Überschreiten von w > 1/2 bei den angenommenen Portkosten, keine beobachtete
physikalische Umschaltung. Die Identifikation mit dem Sondeneingang bleibt bedingt.

Bei n Ausgängen mit vorzeichenbehafteter Summe j lautet das Verhältnis der
Pfadwahrscheinlichkeiten K/D nach Mittelung über beide Drehsinne

    cosh(3uj)/cosh(uj) × (cosh(u)/cosh(3u))^n.

Es muss 7 übersteigen. Das Maximum liegt bei |j| = n. Für t = tanh(u)
ist das Verhältnis höchstens [(1+t)²/(1+3t²)]^n ≤ (4/3)^n.
Daher kein Treffer vor Schritt 7. Die Schranke wird als Schrittzahl bei t = 1/3 erreicht.
Für die Rekursion genügt wegen der symmetrischen Barriere je Sektor eine
Drehrichtung. Getroffene Pfade werden absorbiert. Wegen der Martingaleigenschaft
von w ist die Trefferwahrscheinlichkeit höchstens 1/4. Die noch ausstehende
Wahrscheinlichkeit ist höchstens ein Viertel der überlebenden bedingten K-Masse.
Das ist eine Schranke für den Abbruchfehler, nicht für Gleitkommarundung.
Die Mittelwerte im Skript sind auf Treffer bis zum Abbruch bedingt.

| Zuordnung | Frühester Treffer | Trefferwahrscheinlichkeit gerundet |
|---|---:|---:|
| t = 1/2 (Kontrolle) | 8 | 0,240348 |
| t = 0,549405641 (Kontrolle) | 9 | 0,233865 |
| u = 2 artanh(β)/3 (Kern erreicht M) | 7 | 0,241611 |
| u = 2 artanh(β) (Richtungen erreichen M) | 25 | 0,241749 |

H345 setzt für M den Wert β = 0,549405641 ein. Die Zeile mit 9 ist keine
M-Vorhersage. Die beiden M-Zeilen laufen über 1000 Schritte. Die drei
rationalen Kontrollen 1/2, 1/3 und 0,549405641 laufen zusätzlich exakt bis
250 Schritte und über alle 512 neunstelligen Qiskit-Folgen. Für M prüft
Qiskit den jeweils extremalen gleichgerichteten Pfad.

## Grenze des Anschlusses an die Wand

Im mitgedrehten H552-Rahmen gilt U² = 0. Für die HC-Tiefe gilt in jedem
Eigenblock H² = (ax/2)² 1 mit a = 1 oder 3. Aus UT = TH folgt für x ≠ 0
durch Quadrieren T = 0. Das schließt einen konstanten linearen Transport
dieser Generatoren aus. Ein singulärer Grenzübergang wäre gesondert herzuleiten.
OP1, die Wahl der Orientierung und die unabhängige Bestimmung von β bleiben offen.
