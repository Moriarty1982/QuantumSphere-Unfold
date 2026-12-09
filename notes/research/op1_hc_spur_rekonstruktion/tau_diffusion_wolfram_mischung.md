# Wolfram-Suche für Kugeldiffusion und Viertelsprünge

Es wird dieselbe Kombination aus isotroper Diffusion und gleichverteilten Poisson-Viertelsprüngen für Register und Kappenrückfluss verwendet. Sei t die integrierte Kugeldiffusionszeit und q=λT/3 die Sprungzeit pro effektiver Vorzeichenwechselrate. Die beiden Generatoren kommutieren, weil der Kugel-Laplaceoperator rotationsinvariant ist. Die drei Terme der Oktant-Überlappung tragen daher die Faktoren exp[−l(l+1)t−2l q], l=1,2,3.

Für den Rückfluss wird nach der kontinuierlichen Diffusion über alle acht Vorzeichenklassen summiert. Ein anschließendes Sprungintervall kehrt jedes Vorzeichen mit Wahrscheinlichkeit (1−exp(−2q))/2 um. Die vier Klassen nach Anzahl positiver Vorzeichen wurden mit 26 Legendre-Moden und exakten Oktantenmomenten ausgewertet. Das ist eine Spektraltrunkierung; eine rigorose Gesamtfehlerschranke wird hier nicht behauptet.

Wolfram löst zwei Gleichungen für t und q: die normierte Oktant-Überlappung soll dem festen Registerwert 1/γ_L entsprechen, und der Rückfluss soll die Tau-Phase reproduzieren. Ergebnis: t=0,179256768859435 und q=0,001371659851775. Der Anteil q/(t+q) ist 0,00759382. Die erwartete Zahl der Viertelsprünge ist 3q=0,00411498, entsprechend 0,410652 Prozent Wahrscheinlichkeit für mindestens einen Sprung.

Für diese Lösung ergibt sich die Kovarianz orthogonaler Kanalausgänge (exp[−6t−4q]−exp[−4(t+q)])/12=−0,01219028. Die Einzelwahrscheinlichkeit beträgt 0,70114883. Die Kovarianz unterscheidet sich damit von der früheren Mischung gemeinsamer und unabhängiger kontinuierlicher Diffusion, obwohl beide Vergleichsmodelle denselben Register- und Tau-Wert treffen.

Die beiden Zeiten sind angepasst und werden durch das HC noch nicht ausgewählt. Die tabellierten Werte entlang der Registergleichung zeigen das Überschreiten des Ziels in der Umgebung der gefundenen Wurzel; eine globale Eindeutigkeit aller Lösungen wird nicht behauptet. In der ersten Auswertung war der Vergleichspunkt q=0 wegen einer Potenz 0^0 undefiniert. Im abgelegten Lauf wurde dort direkt die reine Kugeldiffusion eingesetzt. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
