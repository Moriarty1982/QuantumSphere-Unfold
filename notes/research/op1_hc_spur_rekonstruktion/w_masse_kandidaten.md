# Messvergleich der OP1-Kandidaten am W-Boson

Für den Ein-Parameter-Vergleich wird die Registerbeziehung H15 aus `notes/research/abhaengigkeiten_modellgroessen_k525/k525_modell.py` benutzt: m_W = m_Z γ_L/√(1+γ_L²). Für alle Kandidaten bleibt der Registereingang m_Z = 91,1880 ± 0,0020 GeV fest. Als Messvergleich dient der PDG-Weltmittelwert 80,3625 ± 0,0077 GeV ([PDG 2026](https://pdgprod.lbl.gov/pdgprod/pdgLive/DataBlock.action?node=S043M)). Für die σ-Spalte sind Messfehler und über die Formel übertragener m_Z-Fehler wie in k527 in Quadratur kombiniert. Den spektralen Ansatzvarianten wird keine eigene Unsicherheit zugewiesen. Die σ-Angaben sind standardisierte Abstände in diesem bedingten Modellvergleich und kein globaler Ausschluss.

| Variante | γ_L | m_W in GeV | Abweichung in MeV | Abstand in σ |
|---|---:|---:|---:|---:|
| Historischer Fixpunkt | 1,86366225 | 80,35149 | −11,01 | −1,39 |
| Register | 1,86469976 | 80,36149 | −1,01 | −0,13 |
| Erstes Paar | 1,85790551 | 80,29581 | −66,69 | −8,44 |
| Differenzfilter q=1/2 | 1,86522209 | 80,36651 | +4,01 | +0,51 |
| Differenzfilter q=1 | 1,85932366 | 80,30956 | −52,94 | −6,70 |
| Halbwertszeit | 1,86164098 | 80,33199 | −30,51 | −3,86 |
| Reelle Phase | 1,87412071 | 80,45164 | +89,14 | +11,28 |
| Registerdrehung | 1,88113294 | 80,51806 | +155,56 | +19,69 |
| Volle Xi-Auslese | 1,76614878 | 79,35134 | −1011,16 | −128,09 |
| Mittelwert der sechs spektralen Varianten | 1,86655765 | 80,37935 | +16,85 | +2,13 |

Der in die Formel eingesetzte Mittelwert ist der Mittelwert der sechs γ-Werte, nicht der resultierenden Massen. Die Varianten sind verwandte Rechnungen und keine unabhängigen Messungen. Die Ableitung am Register beträgt 9,62591 GeV pro Einheit γ_L. Rückwärts ergibt die zentrale W-Masse bei unverändertem m_Z γ_L = 1,86480516117. Diese Inversion ist eine anhand derselben Messung bestimmte Referenz, keine Vorhersage.

Als zusätzlicher Transportwert ist in der Rohrechnung Ω_m = (γ_L−1)/(γ_L+1) ausgegeben, ohne Vergleich mit kosmologischen Daten. Wolfram Language liefert Rechnung und Rohwerte. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
