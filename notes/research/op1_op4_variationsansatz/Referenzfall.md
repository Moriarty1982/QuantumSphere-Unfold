# Angepasster Referenzfall für Zustand und Auslese

30.11.2026. Analytische Erkundung nach Familienoperator.md und Winkelbindung.md. Zielwert ist der bereits festgeschriebene Registerwert β = 0,5494056. Er wird zur Kalibrierung eingesetzt. Es gehen keine neuen Messdaten ein.

Wir setzen gleich starke Beträge der beiden Kopplungen und die Zuordnung des geladenen Leptonprojektors aus dem Familienoperator voraus. Dann ist x = |U_e2|² = b² für den ganzen Modellzweig. Bei festem S > 0 gilt X = (1+x)/(1−x) mit 0 ≤ x < 1. Für diesen homogenen Zweig wählen wir

    V(x) = K/2·[X(x)−1]² − g x,   K > 0.

Der erste Term begünstigt x = 0. Der zweite begünstigt für g > 0 größere Überlappungen und verwendet die affine Struktur aus Winkelbindung.md. Das Vorzeichen −g und das Minimum des ersten Terms bei X = 1 werden als Modellwahl eingesetzt. Die Koeffizienten sind nicht aus W2 berechnet. Insbesondere setzt der erste Term innerhalb der früheren Form aX+cX² das Verhältnis a/c = −2. Als freier Kalibrierparameter bleibt g/K, neben der für die Lage des Minimums unerheblichen Energieskala.

    V′(x)/K  = 4x/(1−x)³ − g/K,
    V″(x)/K = 4(1+2x)/(1−x)⁴ > 0.

Weil V′(0) = −g und V′ gegen den oberen Rand divergiert, gibt es für jedes g > 0 genau ein globales Minimum auf diesem Zweig. Für x* = β² = 0,301846513311 erhält man g/K = 3,548080143390. Damit ergeben Zustandswahl und angenommene Familienauslese am Minimum denselben Zielwert.

Die lokale logarithmische Empfindlichkeit von β gegenüber g/K ist (1−x)/(2(1+2x)) ≈ 0,21767. Änderungen um −1 % und +1 % ergeben β = 0,548202876 und 0,550594757. Der Referenzfall verwendet eine Kopplungszahl von moderater Größe und hat ein konvexes Minimum. Die präzise Übereinstimmung mit dem Register ist das Ergebnis der Kalibrierung. Die Stabilitätsaussage betrifft ausschließlich die homogene Variation auf dem festgelegten Zweig.

Python invertiert die Variationsgleichung numerisch und berechnet die Empfindlichkeit. Wolfram prüft die Krümmung und den Variationsrest am gewählten Punkt exakt. Die Null beim Variationsrest ist eine exakte Auswertung nach Einsetzen des angepassten g. Das letzte Null ist der Rückgabewert von Print. Der Aufbau enthält keine Quantenschaltung oder Bandsteuerung.
