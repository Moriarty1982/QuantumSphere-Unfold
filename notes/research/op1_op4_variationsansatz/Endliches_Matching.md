# Endlicher Ein-Schleifen-Beitrag an der Seesaw-Schwelle

30.11.2026. Fortsetzung der Erkundung in Seesaw_Schwelle.md. Ein schweres Majorana-Singulett, zwei reelle Familien, konstante Flavon-Hintergründe. Das Matching wird in der MS-bar-Konvention bei führender Ordnung in der inversen schweren Masse ausgewertet. Beiträge zur geladenen Auslese, die durch Dimension sechs unterdrückt sind, weitere schwere Felder und die Flavon-Rückwirkung gehören nicht zu dieser Rechnung.

## Welche Eigenrichtung sich dreht

[Zhang und Zhou, Abschnitt 5.1, Gleichungen (87)–(88)](https://arxiv.org/pdf/2107.12133#page=20) geben das Ein-Schleifen-Matching in der Links-rechts-Konvention. Hier sind A=Y_eY_e† und N=Y_νY_ν† die Matrizen auf dem gemeinsamen linksseitigen Familienraum. Sie entsprechen A und N der früheren Rechnung nach Wechsel der Yukawa-Konvention. Bezeichne den einzelnen reellen Yukawa-Spaltenvektor mit y. Dann sind N=yyᵀ und der Weinberg-Koeffizient auf Baumebene C₅=yyᵀ/M. Alle Beiträge in (88) sind für ein reelles Singulett proportional zu C₅, weil NC₅=C₅Nᵀ=tr(N)C₅. In der berechneten Ordnung bleibt seine Eigenrichtung erhalten.

Beim geladenen Yukawa-Term setze L=ln(μ²/M²) in der renormierten Formel. Bis auf Terme proportional zur Higgs-Masse im Verhältnis zu M² gilt

    ΔY_e = [−(1+2L) tr(N)Y_e/4 + (5+6L)NY_e/8]/(16π²).

Damit erhält A beim Übergang von der Theorie oberhalb zur Theorie unterhalb die Korrektur

    ΔA = [−(1+2L) tr(N) A/2 + (5+6L){N,A}/8]/(16π²).

Der erste Term ändert keine Richtung. Für a_e<a_μ, N=nP₂ und x=tr(PₑP₂) ergibt die Nebendiagonale des zweiten Terms

    Δx(L) = [(5+6L)/(4·16π²)] n (a_e+a_μ)/(a_e−a_μ) · x(1−x).

Bei μ=M ist L=0. Der Sprung ist für 0<x<1, n>0 und nicht entartete geladene Eigenwerte negativ. Die Drehung stammt vollständig aus der geladenen Eigenbasis. Der skalenabhängige Sprung ist ein Matchingeffekt zwischen zwei Beschreibungen. Er stellt keine Diskontinuität einer physikalischen Messgröße dar.

Als unabhängige Konventionskontrolle wird die Matching-Skala variiert. Der logarithmische Teil von Δx liefert pro ln μ den Beitrag +3 n(a_e+a_μ)x(1−x)/[(16π²)(a_e−a_μ)]. Dieser hebt die entsprechende Differenz der Steigungen ober- und unterhalb aus Seesaw_Schwelle.md exakt auf. Veränderungen der eingesetzten Parameter beim Ableiten des Ein-Schleifen-Terms zählen zur nächsten Ordnung.

## Zahlenbeispiel und Kalibrierung

Die illustrativen Eingaben und Skalenintervalle aus Seesaw_Schwelle.md werden übernommen. Oberhalb steht an der Schwelle x=0,301553473633. Der endliche Beitrag senkt den Überlapp um 2,29884·10⁻⁵ auf x=0,301530485278 unmittelbar unterhalb. Mit dem anschließenden Ein-Schleifen-Lauf im eingeschränkten Leptonsektor ergibt sich am unteren Punkt x=0,301414523824. Beim bloßen Baum-Matching waren es 0,301437510581.

Für den Zielwert β_sym² am unteren Punkt muss oben x=0,302278853979 eingestellt werden. Mit dem Modell aus Zwei_Flavons.md entspricht das g=0,695298321516. Die früheren Werte waren 0,696490018213 bei Kalibrierung nur oben und 0,695361821605 bei Lauf mit Baum-Matching. Die endliche Korrektur ist für dieses Zahlenbeispiel kleiner als der kombinierte Skalenlauf, hat jedoch dasselbe Vorzeichen. Der numerische Vergleich benutzt frei gewählte Yukawa-Werte und keine Messdaten.

## Prüfung

Python verwendet dieselben Integratoren wie die vorangegangene Erkundung und kontrolliert den Sprung mit der Ableitung aus einer direkten Zweimal-zwei-Diagonalisierung. Wolfram prüft den Rang-eins-Rest, die Formel des Sprungs, das Vorzeichen und die Aufhebung der Matching-Skalenabhängigkeit auf dieser Ordnung. Nullmatrizen und Nullen sind symbolische Prüfreste. Das abschließende Null ist der Rückgabewert von Print. Keine Quantenschaltung oder Bandsteuerung. OP1 und OP4 bleiben offen.
