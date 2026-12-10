# Zweikanal-Korrelation als unabhängige Auslese

Für zwei senkrechte Oktantkanäle werden in getrennten Kopien positive Ausgänge X,Y gelesen. Bei der zentrierten Ausgangsrichtung hat jeder Kanal die Wahrscheinlichkeit p=(1+exp(−2s)/√3)/2. Für den Produktanteil der beiden Koordinaten wirkt die gemeinsame Quadrupoldämpfung und die unabhängige Dipoldämpfung der beiden Kopien. Dadurch gilt

Cov(X,Y) = [exp(−(4+2r)s)−exp(−4s)]/12.

Die Normierung zum Frame-Register und die Überführung in die Tau-Phase bleiben genau wie im vorigen Vergleich. Für r=0, 0,5, 0,781013 und 1 sind die Kovarianzen 0; −0,00678122; −0,00999461 und −0,01226599. Beim aus Tau rückgerechneten r ist p=0,69836385 und die gemeinsame Wahrscheinlichkeit beider positiver Ausgänge 0,47771746 statt p²≈0,48771207. Der Pearson-Korrelationskoeffizient ist −0,0474461. Gemeinsame Diffusion ergibt hier negative Ausgangskorrelation, da die beiden Richtungen orthogonal sind.

Im bedingten Modell könnten s und r allein aus einer separaten Zweikanal-Auslese bestimmt werden: s=−log(√3(2p−1))/2 und r=−log[1+12 exp(4s) Cov]/(2s), sofern die Eingaben im Definitionsbereich der Formeln liegen. Dann bliebe die Tau-Masse als nachgelagerter Test. Es liegt bisher keine gemessene Zuordnung dieser Ausgänge zum HC vor. Die angegebene Kovarianz ist eine Modellvorhersage nach Tau-Kalibrierung, keine unabhängige Bestätigung.

Wolfram Language liefert die Werte und den symbolischen Nullrest der Kovarianzidentität. Eine Gatterimplementierung wurde nicht eingeführt.
