# Solarer Mischungswinkel nach dem gemeinsamen W–Tau-Fit

Im gemeinsamen Massenfit wird nichts geändert. Für die H9-Lesart aus k527 gilt sin²θ₁₂ = [(γ_L−1)/(γ_L+1)]/[1−sin²θ₁₃]. Wie in k527 wird sin²θ₁₃ = 0,02248 als Eingabe gehalten. Die Rechnung prüft diese Beziehung und nicht die vollständige PMNS-Auslese.

| Variante | sin²θ₁₂ | Abstand zu JUNO |
|---|---:|---:|
| Gemeinsamer W–Tau-Fit | 0,308643425 | +0,788 σ |
| Register | 0,308788115 | +0,811 σ |
| W-Zentralwert | 0,308814389 | +0,815 σ |
| Historischer Fixpunkt | 0,308529355 | +0,770 σ |
| Differenzfilter q=1/2 | 0,308918314 | +0,831 σ |

Der Vergleich verwendet die neue JUNO-Auswertung 0,3036 ± 0,0064 ([JUNO, arXiv:2609.37895](https://arxiv.org/abs/2609.37895)). Gegen NuFIT 6.1 (0,3088, oberer Fehler 0,0067 und unterer 0,0066) liegt der gemeinsame Fit rund 0,024 σ darunter. NuFIT dient hier nur als zweite Referenz und wird wegen der gemeinsamen Datengrundlage nicht als unabhängige Zusatzmessung mit JUNO verrechnet. Die Eingabe für θ₁₃ stammt aus dem Neutrinosektor, wurde aber nicht auf θ₁₂ angepasst.

Das Profilintervall des Massenfits überträgt sich auf [0,3085742; 0,3087126] bei festem θ₁₃. Die Unsicherheit von sin²θ₁₃ trägt linear rund 0,000180 zusätzlich bei, soweit sie separat angesetzt wird. Die Verschiebung zwischen Register und gemeinsamem Massenfit beträgt nur −0,000145 und ist relativ zum JUNO-Fehler klein. Keine Modellvariante wird durch diesen Vergleich bevorzugt. Wolfram Language liefert die Ausgaben; Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
