# Photonische Dreifachauslese der HC-Feldinvariante

01.12.2026. Erkundung eines idealen optischen Messnetzes mit drei logischen Ausgängen. Ausgangspunkt ist die [kohärente HC-Auslese](../../../qam/examples/hc-return.tex). Festgelegt sind getrennt und kohärent kodierte reelle E- und B-Komponenten in gleichen Einheiten und kalibrierte 50:50-Koppler. Drei Detektoren und eine ideale Auswerte- und Weichensteuerung bilden die Referenz. Die Ausgänge können einen separat verzögerten Lichtpuls steuern. Die Klassifikation selbst ist in diesem Prototyp digital.

## Mapping und Messnetz

Mit z=E+iB und s=z·z wird eine feste Dualitätskalibrierung z′=exp(iα)z auf die Eingangskanäle angewendet. Es gilt s′=exp(2iα)s. Ein orientierter Referenzeingang legt die gemeinsame Achse und das Pluszeichen fest. Das Mapping verkleinert den Imaginärteil für Eingänge nahe dieser Achse auf beiden Zweigen. Es erhält |s|. Eine je Eingang neu gewählte Phase könnte die beiden Vorzeichen vertauschen. Die HC-Involution J_B:z↦i z̄ selbst sendet s auf −s̄ und erhält Im(s).

Der erste balancierte Koppler erzeugt u±=(E′±B′)/√2. Die Hälfte der Leistung in jedem Zweig geht an die Detektoren p±. Die beiden übrigen Hälften werden kohärent gemischt. Der Summenausgang liefert p_E, der Differenzausgang kann in einer Senke enden. Damit gilt in der gewählten Leistungsnormierung:

    n = 2(p_+ + p_-) = |E|² + |B|²,
    s′ = 4p_E − n + 2i(p_+ − p_-).

Bei einer positiven Leistung über der Mindestschwelle ergibt |s′|/n ≤ ε den Nullausgang. Außerhalb dieser Nullscheibe liefert ein Realteil jenseits ±ε und ein Imaginärteil im Toleranzband den Plus- oder Minusausgang. Alle übrigen Fälle sperren die drei Ausgänge. Die Toleranz betrifft die skalierte Invariante. Ein Signal unter der Leistungsschwelle wird gesondert als leer gemeldet.

## Gegenproben

Python simuliert die Kopplermatrizen sowie die Klassifikation. Wolfram prüft den Rekonstruktionsrest, die Leistungsbilanz und die Feldnorm exakt. In einem gesetzten Beispiel mit 15° Eingangsversatz und −14,4° Kalibrierung fällt |Im(s)| für die beiden reellen Referenzzweige von 1,5 auf 0,062827. Das entspricht 95,81 % Reduktion bei 0,6° Restwinkel auf den Feldamplituden. Der normierte Nullfall, stark nichtreelle Fall und Dunkelfall bleiben unterscheidbar. Das ist eine Kontrolle an gesetzten Eingaben. Sie schätzt keinen allgemein erreichbaren Unterdrückungsfaktor für einen realen HC.

Vom Repository-Stamm aus:

```sh
python notes/research/hc_photonik_2026_12_01/dreifach_auslese.py
python notes/research/hc_photonik_2026_12_01/dreifach_auslese.py --electric 2 0 0 --magnetic 0 1 0
```

Qiskit wird für dieses klassische Modell kohärenter Amplituden nicht benötigt. Eine einzelne freie ebene Maxwell-Welle liefert bereits s=0 und regt die beiden anderen Ausgänge nicht an. Die getrennte physische Kodierung oder Kopplung der E/B-Kanäle sowie die rein optische Schaltwirkung bleiben offen. OP1–OP5 bleiben offen.
