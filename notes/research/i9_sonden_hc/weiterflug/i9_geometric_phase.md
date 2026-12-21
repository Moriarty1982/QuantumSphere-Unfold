# I9 – Legt die Spinorverklebung die Phase am Mittelpunkt fest?

Lokale Erkundung auf 32a6bf22, nicht blind. Der Wert 13,9354° wurde zuvor
durch Rückwärtssuche nach dem Betrag 1/2 gefunden. Das untersuchte
Argument für einen Zwang ist widerlegt. OP5 und die Zuordnung zum
Messapparat bleiben offen.

## Exakter Anteil

H349 (k576, K2 und K3) legt bei Wahl der Dualitätsnaht eine Vierteldrehung
der reellen Feldkomponenten an den äußeren Punkten fest. Die Bedingung
K S = π/2 modulo π bezieht sich auf die gedrehte Spiegelwand entlang der
Schleife. Eine Gleichsetzung mit der H512-Phase am Kern steht dort nicht.

Wir verwenden wie bisher J=L=B C16, W(q)=exp(iqD), q=1/(8ε²) modulo 2π.
Aus J²=−I und JD=−DJ folgt für jedes q

    (J W(q))² = −I,
    J W(q) = W(−q/2) J W(q/2).

Die Naht mit zusätzlicher D-Phase hat somit für alle q dieselben
Eigenwerte. Dies ist eine Aussage über die Nahtoperation, keine
Behauptung, dass der gesamte H512-H561-Transport diese Operation sei.
P± J=J P∓. Ein einseitiger J-Abgleich vor der festen Minusauslesung
vergleicht verschiedene lokale Ports. Ein passiver Wechsel aller Basen
einschließlich der Detektoren würde die Messwerte erhalten.

Auf den einzelnen Quellen f und l=Jf hat D die Eigenwerte +1 und −1.
Der reine D-Zyklus W(q) mit 0≤q≤2π erzeugt hier keine geometrische
Phase. Allgemein ist diese bei normalisiertem Eingang −2π〈D〉 modulo
2π. Das Argument eines einzelnen Kreuzterms ist von den anfänglichen
Phasenkonventionen abhängig. Es ist keine eigenständige geometrische Phase.

## Offene Arme, P2-quarter aus i9_full_detector.md

Wie zuvor Endpunkte ±1, umgekehrter Lauf für den Gegenarm, ω=1, κ²=8,
Breite 0,6, Profilwinkel π/2 und D1-Zentrierung. Die Wand in der
Feldbasis steht zwischen beiden H512-Flügen. Im Wechselwirkungsbild
steht dort W(q)† H W(q). Die normierte Minusüberlappung wird zwischen
den inneren Moden x,y gebildet. Als Alternative wird y vor der Projektion
mit J ausgerichtet. Die äußere Naht wird als Referenz für den
Phasenvergleich benutzt, nicht als zusätzlicher dynamischer Wandterm.

Die Gleichung 4 |〈P−x,P−y〉|² − ‖P−x‖² ‖P−y‖² = 0 hat in den numerischen
Matrizen zwei Lösungen im ganzen Zyklus, 13,93541° und 321,04381°.
Die Fouriergrade reichen bis 8. Alle Nullstellen auf dem Einheitskreis
wurden über das Polynom aus 17 Werten gesucht und durch Einsetzen
geprüft. Der kleine Winkel beträgt für drei innere Startabstände
0,0125 / 0,00625 / 0,003125 jeweils 13,93482° / 13,93534° / 13,93541°.
Bei 15° ist der Betrag 0,497085. Mit dem zusätzlichen J-Abgleich liegt
das numerische Maximum des Minusvergleichs unter 0,161, am kleinen
Winkel beträgt er 0,139937. Eine stärkere Forderung, dass x parallel
zu Jf und y parallel zu J⁻¹l sein sollen, scheitert über alle q.
Die maximalen quadrierten Überlappungen bleiben unter 0,100 und 0,076.
Die Interpolationsgrenzen gelten für die integrierten Matrizen, ohne
Intervallschranke für die Integration oder Rundung.

## Geometrische Phase der vollständigen Strahlen

Zusatzkonvention für einen offenen Weg mit normierter Richtung ψ
und festem Endvergleich über die Naht. Die orthogonale Projektion
auf den Minusport wird mit der kürzesten Strahlverbindung ohne weiteren
Phasenbeitrag ergänzt. Als Referenzen dienen Jf und J⁻¹l. Die
dimensionslose Phase im Bogenmaß ist

    γ = arg〈Referenz,P−ψ_end〉 − ∫ Im〈ψ,dψ〉/〈ψ,ψ〉   (mod 2π).

Die Normierung im Integranden berücksichtigt den nichtunitären räumlichen
Transfer. Die Rampe und beide Zentrierungsstücke werden einzeln
integriert. Bei einer anderen räumlichen Verbindung kann sich der endliche
Anteil ändern. Es wird keine adiabatische Eigenzustandsbewegung postuliert.

Für q_n=q+2πn, ε_n=1/√(8q_n) bleibt der zentrale Phasenfaktor W gleich.
In der Variablen u=1/(8t²) hat die H512-Gleichung nach Ausklammern von
W(u) eine Restentwicklung von Ordnung u^(−3/2). Die zusätzliche ganze
Windung trägt im Grenzwert zum Verbindungsintegral einwärts 2πμ_in
und auswärts −2πμ_out bei. Dabei sind μ_in und μ_out die normierten
D-Erwartungen vor und nach dem Einsatz in der Grenzrechnung. Die
Änderung der Anfangsdaten für den Ausflug zwischen n und n+1 ist
O(n^(−3/2)), ihr Beitrag über den O(n) langen u-Bereich verschwindet.
Die Beiträge von Wand und Endvergleich konvergieren bei nicht
verschwindender Endüberlappung. Damit gilt

    γ(n+1)−γ(n) → 2π(μ_out−μ_in)   (mod 2π).

Am kleinen Treffer ergibt das rechts −66,88°, links +36,39° und für
links minus rechts +103,27°. Direkte Integration liefert für die
relative Änderung bei n=8,32,128 rund 105,50°, 104,54°, 103,93°.
Am zweiten Treffer beträgt die asymptotische Änderung +50,32°.
Die relative geometrische Phase konvergiert auf diesen Folgen selbst
modulo 2π nicht. Eine weitere Regularisierungsregel wäre eine zusätzliche
Annahme.

## Reproduktion

Aus dem Projektstamm python -B notes/research/i9_sonden_hc/weiterflug/i9_geometric_phase.py sowie
python -B notes/research/i9_sonden_hc/weiterflug/i9_geometric_phase_path.py. Die gleichnamigen txt-Dateien
enthalten die Ausgaben. SymPy prüft die Nahtidentitäten. NumPy und SciPy
prüfen die Winkel im bisherigen Modell. Die zweite Rechnung integriert
den Verbindungsbeitrag direkt entlang der beiden endlichen Wege.
Die Skripte importieren notes/research/i9_sonden_hc/weiterflug/i9_full_detector.py. Die lokale Wolfram Engine
ist nicht aktiviert. Die Winkel 22,5° und artanh(1/2) erfordern zusätzlich
die Zeigerinterpretation, die jeweilige Faktorisierung bzw. Lorentz-Zuordnung.
