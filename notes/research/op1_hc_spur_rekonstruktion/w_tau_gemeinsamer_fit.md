# Gemeinsamer Versatz aus W- und Tau-Masse

Numerischer Ein-Parameter-Fit mit H15 und H102 aus den vorigen Rechnungen. Sämtliche anderen Modellwerte bleiben gleich. Als Gewichte dienen für W die in Quadratur kombinierte PDG-Unsicherheit und der übertragene Z-Eingangsfehler, für Tau die PDG-Unsicherheit von 0,09 MeV. Die beiden Fehler werden als unabhängig behandelt. Zusätzliche Theoriefehler und unbekannte Korrelationen sind nicht eingerechnet.

Das Minimum liegt bei γ_L=1,864119526555581, entsprechend β=0,549276906837240. Das Profilintervall Δχ²=1 ist [1,863842053352617; 1,864396992116429]. Es folgen m_W=80,3558981853 GeV, m_τ=1776,9570489140 MeV und Ω_m=0,3017051204. Die standardisierten Massendifferenzen sind rund −0,84 und +0,30; χ²=0,78882482 bei einem Freiheitsgrad. Für den W-einzeln kalibrierten Wert und das Register ergibt dieselbe Zielfunktion rund 6,895 und 5,162.

Der vorzeichenbehaftete Differenzfilter benötigt zur Wiedergabe des gemeinsamen Fitwerts q=0,545259423367 mit 60 Paaren. Bei 25 bzw. 40 Paaren lautet die Rückrechnung 0,545214602273 bzw. 0,545258290074. q verwendet damit beide Massen und ist kein unabhängiger Test an Tau. Die Vorhersage des Materieanteils ändert sich gegenüber dem W-einzeln kalibrierten Wert um nur −0,00016712. Die kosmologischen Vergleichswerte wurden in diesem Fit nicht verwendet.

Die erste Wolfram-Auswertung lieferte korrekt das Minimum und das Profilintervall; die nachgelagerte Ausgabe der Vergleichswerte warnte wegen eines falsch geklammerten Präzisionsarguments. Die abgelegte Fassung korrigiert dies und rechnet den Fit vollständig neu. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
