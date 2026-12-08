# Transfer der W-Kalibrierung auf Tau-Masse und Materieanteil

Der Parameter des vorzeichenbehafteten Spektralfilters bleibt q=0,51617, mit den zuvor verwendeten 60 Nullstellenpaaren. Verwendet wird der damit berechnete Wert γ_L=1,864805152537005. Es wird keine Eingabe an Tau- oder Kosmologiewerte angepasst. Ausgewertet werden H102 und H96 wie in k525/k527. Die Tau-Lesart setzt weiterhin γ_M=γ_L ln 2/(π√3) und die gemessenen Elektron- und Myonmassen ein.

| Variante | m_τ in MeV | Ω_m |
|---|---:|---:|
| W-kalibriert | 1777,16632613 | 0,3018722414 |
| Register | 1777,13415546 | 0,3018465583 |
| Historischer Fixpunkt | 1776,81749380 | 0,3015936149 |

Für m_τ verwendet PDG 2026 1776,93 ± 0,09 MeV. Die W-Kalibrierung liegt zentral um +0,236326 MeV bzw. 2,626 reine Tau-Messfehler darüber; das Register um +0,204155 MeV. Überträgt man die vorab bestimmte W-basierte Unsicherheit σ(γ_L)=0,000820722, erhält man zusätzlich σ(m_τ)≈0,25054 MeV. In Quadratur mit dem Tau-Messfehler entspricht die Differenz rund 0,888 Standardabweichungen. Die beiden Aussagen beantworten verschiedene Fragen: zentraler Vergleich bei festem q und Vergleich unter Fortpflanzung der Kalibrierunsicherheit.

Für Ω_m schiebt die W-Kalibrierung den Registerwert nur um +0,00002568. Gegen DESI DR2 BAO in flachem ΛCDM (0,2975 ± 0,0086) liegt sie +0,508 Messfehler, gegen Planck 2018 in Basis-ΛCDM (0,315 ± 0,007) −1,875 Messfehler entfernt. Beide Referenzen werden getrennt geführt. Die aus W übertragene Unsicherheit beträgt rund 0,00020.

Die Tau-Werte wurden über die bestehende Python-Implementierung und unabhängig mit Wolfram Language geprüft. Eine erste Wolfram-Nullstellensuche sprang auf einen falschen Ast; sie wurde verworfen und durch Bisektion auf dem ursprünglichen k525-Intervall [0,45;0,55] ersetzt. Die gespeicherten Werte sind die korrigierte Ausgabe. Die fehlende rigide Abschneideschranke des spektralen Ansatzes bleibt bestehen. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
