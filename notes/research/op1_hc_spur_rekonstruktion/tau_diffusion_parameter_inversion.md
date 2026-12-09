# Was die Zweikanal-Auslese über den Transport bestimmt

Für die Mischung aus kontinuierlicher Diffusion t mit gemeinsamem Anteil r und Viertelsprüngen q setze S=t+q und R=r t. Der Registerfaktor vom Grad l ist exakt exp[−2l S−l(l−1)R]. Die Einzelwahrscheinlichkeit p=(1+exp(−2S)/√3)/2 und die Kovarianz C=exp(−4S)(exp(−2R)−1)/12 sind deshalb Funktionen derselben zwei Größen. Aus beiden folgt S=−log(√3(2p−1))/2 und R=−log(1+12 exp(4S) C)/2.

Damit gibt es im vorgeschlagenen Modell zwei unabhängige Informationen im Einzel-, Zweier- und Registerkanal zusammen. Hat man p und C bestimmt, sagt man die Dreifach-Registerauslese bereits voraus. Diese ist ein Konsistenztest, keine dritte unabhängige Bestimmung der drei Transportparameter. Der Kappenrückfluss hingegen hängt von t und q getrennt ab.

Ein synthetischer Test benutzt die zuvor berechnete Probe q=0,001 mit p=0,700366747564765 und C=−0,011568750063591. Wolfram rekonstruiert daraus S=0,182576264480464 und R=0,169951729794155. Die zusätzliche Rückflussgleichung bei festem S ergibt q=0,001, t=0,181576264480464 und r=0,935979877548588. Damit wird die lokale Umkehrbarkeit mit einer dritten Auslese numerisch demonstriert. Eine globale Eindeutigkeit der Rückflussgleichung wird nicht beansprucht.

Die lokale Rückflusssteigung bei festem S beträgt etwa 0,05975 je q-Einheit. Bei exakt bekannten Kanalausgängen ergäbe der aktuelle Tau-Fehler im linearen Vergleich allein σ(q)≈0,00265, größer als die im vorherigen Scan betrachteten Sprungzeiten. Das ist eine lokale Fehlerabschätzung; Randbedingungen wie q≥0 sind darin nicht eingerechnet. Die Eingaben sind synthetische Modellausgaben, keine gemessenen HC-Kanäle. Wolfram Language liefert Inversion und symbolische Identität. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
