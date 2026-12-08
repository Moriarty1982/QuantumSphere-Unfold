# Halbwertszeit der zweiten Spektralstufe

Im Paarfilter mit Vorzeichen misst q die Zeit in Einheiten des inversen ersten Spektralabstands. Mit q = ln 2 wird der zweite Modus vor der Subtraktion im ersten Durchlauf genau halbiert und im zweiten auf ein Viertel abgeschwächt. Der resultierende Differenzfilter ist für das normierte Spektralintervall d die dimensionslose Funktion w(d)=2^(1−2d)−2^(−d). Er hält das erste Paar fest und eliminiert das zweite. Die Halbwertskonvention ist hier eine zusätzliche, vom Zielwert unabhängige Wahl. Eine Auszeichnung dieser Konvention durch den HC ist nicht nachgewiesen.

| Zahl der berücksichtigten Paare | Fixpunkt bei Halbwertszeit | Rückwärts angepasstes q |
|---:|---:|---:|
| 15 | 1,861636655658 | 0,520841595318 |
| 25 | 1,861640863841 | 0,521891415031 |
| 40 | 1,861640979757 | 0,521947218075 |
| 60 | 1,861640981220 | 0,521948841428 |

Beim historischen μ≈1,86366225 ergibt die Halbwertskonvention mit 60 Paaren das Residuum −0,00085142012394. Die numerische Änderung der Wurzel von 40 auf 60 Paare ist 1,46·10⁻⁹. Das ist eine Abschneidekontrolle, keine rigorose Schranke für den unendlichen Rest.

Die Anpassung q am festen historischen Wert ist auf der endlichen betrachteten Leiter eindeutig. Für d>1 lässt sich der Betrag des negativen Gewichts schreiben als exp(−qd) mal der Quotient der Integrale ∫₀^(d−1) exp(−qs) ds und ∫₀¹ exp(qs) ds. Der Zähler fällt, der Nenner wächst und der Vorfaktor fällt für q>0. Da die logarithmischen Paarreste negativ sind, fällt ihr positiv gewichteter Korrekturbeitrag mit q streng. Die Bedingung, den historischen Wert zu reproduzieren, legt somit einen Filterparameter fest, der aus der Theorie noch herzuleiten wäre. Die Aussage unterscheidet sich von einer Eindeutigkeit aller μ-Wurzeln bei festem q.

Wolfram Language liefert die Wurzeln und die Abschneidekontrolle. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
