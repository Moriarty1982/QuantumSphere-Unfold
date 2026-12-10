# Von einer Punktierung zum ganzen Horizont

Für diesen Vergleich werden unabhängige und gleich verteilte Punktierungsflächen mit Mittel m und Varianz v angenommen. Bei fester Anzahl N gilt für die Summe N m als Mittel und N v als Varianz. Die relative Standardabweichung ist √v/(m√N). Diese Unabhängigkeit ist ein Vergleichsmodell; die Zählung mit globalen Horizontbedingungen wird damit nicht ersetzt.

Für den scharfen Abschnitt beträgt der Vorfaktor 0,4980603, für den breitesten glatten Abschnitt 0,5045022. Bei N=10^6 liegen die relativen Schwankungen bei 4,98060·10⁻⁴ bzw. 5,04502·10⁻⁴. Die Differenz ist 6,44193·10⁻⁶. Ein hypothetisches N=10^122 ergibt eine relative Differenz von 6,44193·10⁻⁶⁴. Diese Größenordnung ist eine Rechenprobe, keine aus H528 übernommene gemessene Punktierungszahl.

Bei exakt vorgegebener Gesamtfläche hat dieselbe Fläche im festen Ensemble keine Varianz. Falls stattdessen sukzessiv unabhängige Punktierungen bis zu einer Flächengrenze aufgenommen werden, sagt die asymptotische Erneuerungsrechnung Var N(A) ≈ v A/m³ voraus. Die Koeffizienten v/m³ sind 0,1889254 und 0,1935025. Diese Aussage betrifft eine spezifische Stoppregel und ist kein Nachweis für das mikrokano­nische Zählmodell. Kein direktes Messverfahren für N wird in dieser Untersuchung behauptet.

Wolfram Language liefert die Skalierungen. Die Ausgabe enthält zusätzlich die grobe Schätzung von rund 20459 unabhängigen, näherungsweise normalverteilten Horizontproben für eine Trennung der beiden Varianzen bei 3σ, wenn eine Varianz exakt als Referenz bekannt ist. Diese Schätzung benutzt den Normalfehler der Varianz und ist kein experimenteller Plan. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
