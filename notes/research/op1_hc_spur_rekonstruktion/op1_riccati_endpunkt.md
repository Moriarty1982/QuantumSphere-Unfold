# OP1: Stabiler Endpunkt des dokumentierten Frame-Flusses

Basis 94211556. H296 A5 gibt für die Höhe x=|B|/|E| den Fluss x'=(a+b)+(a−b)x² mit Drehanteil a und Schubanteil b. Die Gegenprobe behandelt einen autonomen Schritt konstanter Koeffizienten von R (x(0)=0) an. Geprüft wird die zusätzliche Deutung „M ist sein positiver asymptotischer Endpunkt“.

Für b>0 und −b<a<0 steht x'=A−Bx² mit A=a+b>0 und B=b−a>0. Die Lösung aus R ist x(s)=sqrt(A/B) tanh(s sqrt(AB)). Sie steigt streng zum stabilen Endpunkt x_*=sqrt(A/B)∈(0,1). Sein Lorentz-Faktor ist (1+x_*²)/(1−x_*²)=−b/a. Der Endpunkt hängt nur vom Verhältnis der beiden Generatoranteile ab. Jeder positive Faktor größer als 1 kann so realisiert werden; Zeitnormierung und Stabilität wählen keinen einzelnen aus.

Für den Nullgenerator a=b>0 ist x'=2b und für a=−b<0 ist x'=−2b x² mit x(0)=0. Beide liefern aus R keinen positiven stabilen Endpunkt. Insbesondere wäre die in H296 formulierte Nullfeld-Lesart einer Wand zum Materiepunkt nur als endlicher Übergang, anderer variabler Generator oder mit ergänzender Auswahl mit dieser Endpunktidee vereinbar.

Ein lokales, zeitmaßstabinvariantes Prüfkriterium folgt direkt aus der dokumentierten Differentialgleichung: x'(0)=A, x'''(0)=−2BA² und deshalb x_*²=−2 x'(0)^3/x'''(0). Für den Registerwert müsste der Quotient −x'''(0)/(2 x'(0)^3)≈3,312941534 sein. Dies ist ein rückwärts bestimmter Solltest, kein aus dem Register unabhängiges Ergebnis. Ein nativer Wand- oder Kaskadenoperator könnte die beiden Ableitungen am R-Punkt liefern und den Endpunkt damit ohne Langzeitintegration bestimmen. Wolfram prüft Lösung, Generatorgrenzen und Jet-Identität exakt. Der Satz vereinheitlicht die Diagnose für diese autonome Route; ein Beleg der nativen Generatoranteile bleibt nötig.
