# Transfer auf die 25 Registerzeilen des k525-Modells

Es wird die bestehende Funktion rows zweimal mit identischen Eingaben außer β aufgerufen. Aus dem Register und dem gemeinsamen W–Tau-Fit ergeben sich die jeweiligen β-Werte aus β²=(γ_L−1)/(γ_L+1). Von den 25 ausgelesenen Zeilen ändern sich vier: H15 m_W, H102 m_τ, H96 Ω_m und H9 sin²θ₁₂. Die restlichen Werte sind in beiden Python-Auswertungen identisch, einschließlich der H227-Neutrinomassen und der vollständigen PMNS-Auslese des k525-Modells. Das Ergebnis gilt für den getesteten Netzstand, nicht für beliebige spätere Umdeutungen der Abhängigkeiten.

Die H9-Zeile verwendet hier die ursprüngliche k525-Eingabe sin²θ₁₃=0,02215. Deshalb unterscheidet sich der ausgegebene absolute Wert leicht von der vorherigen Transfertabelle mit 0,02248. Die relative Verschiebung zwischen beiden Versatzwerten ist praktisch dieselbe.

H227 gibt die Tau-Masse in einer separaten Koide-Lesart mit 1776,969027 MeV aus, unabhängig von β. H102 liegt am Registerwert bei 1777,134155 MeV und nach dem gemeinsamen Fit bei 1776,957049 MeV. Die zwei Lesarten liegen deshalb nach dieser Anpassung nur noch 0,0120 MeV auseinander, vorher 0,1651 MeV. Da der Fit die gemessene Tau-Masse verwendet und beide Lesarten Eingaben teilen können, wird die Annäherung nicht als unabhängiger Test gewertet.

Python verwendet die vorhandene Registerimplementierung. Wolfram Language prüft unabhängig die algebraischen Differenzen für Ω_m und H9 und berechnet aus den vorhandenen Massenausgaben die Differenz der zwei Tau-Lesarten. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
