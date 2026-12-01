# Ein partieller Weyl-Partner aus Generationenrichtungen und Strömen

01.12.2026. Analytische Erkundung nach [H300](bilder_zusammen_h300/Ergebnis_H300_Bilder_Zusammen.md), mit Python und exakter Wolfram-Gegenprobe. Der Träger ist der Richtungsraum ℂ⁷. In der komplexen Konvention von H300 wirkt Θ=ωg mit ω=exp(2πi/3) und g³=1. Das Modell liefert ein orthonormales geordnetes Richtungstripel n_k mit g n_k=n_(k+1), k modulo 3.

## Schranke auf dem ganzen Träger

Die gewünschte Relation lautet ZΘ=ωΘZ. Für invertierbares Z ergibt die Determinante 1=ω⁷, im Widerspruch zur Ordnung drei. Ein Weyl-Paar auf einem Θ-invarianten Unterraum benötigt gleich große Teilräume aus allen drei Θ-Eigenräumen, weil Z die Eigenräume zyklisch verschiebt. Für Eigenraumdimensionen (d₀,d₁,d₂) ist die maximale Dimension 3 min(d₀,d₁,d₂). Die obere Schranke ist als lineare Konstruktion erreichbar, indem man gleich große orthonormale Teilbasen zyklisch verbindet.

## Konstruktion mit den Strömen

Setze m_k=n_(k+1)×n_(k+2), wobei × das reelle oktonionische Kreuzprodukt bezeichnet. Dies sind die reellen Richtungen der drei Ströme. Ihre komplexen Phasen ändern die verwendeten Projektoren nicht. Die m_k sind orthonormal. Je zwei teilen sich einen Kreuzproduktfaktor bis auf Vorzeichen, und das Kreuzprodukt mit einem festen Einheitsvektor wirkt isometrisch auf dessen orthogonalem Komplement. Wegen der alternierenden Dreiform gilt ⟨n_j,m_k⟩=φδ_jk mit φ=⟨n₀,m₀⟩. Deshalb sind die Räume W_k=span_ℂ(n_k,m_k) untereinander orthogonal. Der Automorphismus g erhält das Kreuzprodukt und führt W_k nach W_(k+1). Dasselbe gilt für Θ, da die globale Phase W_k als Unterraum erhält.

Mit P_k als orthogonalem Projektor auf W_k und P=ΣP_k ergibt sich

    Z = Σ ω^k P_k,
    ZΘ = ωΘZ,     Z†Z = P,     Z³ = P.

Für einen reellen Einheitsvektor v ist sein Linienprojektor I+(v×·)² auf ℂ⁷. Für |φ|<1 erhält man P_k als Summe der Linienprojektoren von n_k und (m_k−φn_k)/√(1−φ²). Für |φ|=1 genügt der Linienprojektor von n_k. So nutzt die Konstruktion das Kreuzprodukt und das gegebene Richtungstripel. Der gewählte Bahnursprung ändert Z um eine gemeinsame dritte Einheitswurzel.

| H300-Lage | Θ-Eigenräume zu 1, ω, ω² | Rang aus Richtungen und Strömen | Maximaler Weyl-Rang allein aus Θ |
|---|---|---|---|
| Ohne Gerade (N), φ=0 | (2,3,2) | 6 | 6 |
| Auf der Geraden (G), g-Fixraum Dimension 1 | (3,1,3) | 3 | 3 |
| Auf der Geraden (G), g-Fixraum Dimension 3 | (2,3,2) | 3 | 6 |

Der Zusatzrang in (N) kommt aus dem zweiten Tripel der Ströme. In (G) liegen die Stromrichtungen bereits in den Generationslinien. Die Relation gilt in beiden Lagen auf dem jeweiligen Träger. Das Rangkriterium unterscheidet die Lagen, eine Forderung nach Rang 6 wäre eine zusätzliche Modellannahme. Daten wie Θ und C=f(Θ), die unter Θ invariant sind, liefern bei einer äquivarianten Konstruktion einen mit Θ kommutierenden Operator. Die hier benutzten Projektoren setzen das gegebene Richtungstripel voraus. Z ist ein linearer Operator, der außerhalb seines Trägers null ist. Ein Automorphismus der ganzen Algebra oder eine physische Observablenkopplung wurde dafür nicht hergeleitet.

Python verwendet das Kreuzprodukt in der Cayley–Dickson-Konvention von H300 und kontrolliert Relation, Kubus und Norm. Für die Wirkung außerhalb der G-Generationslinien kommen die orthogonalen Normalformen der beiden H300-Spektralprofile zum Einsatz. Wolfram prüft die Matrizen in Bahnkoordinaten exakt. `True` steht für ein identisch verschwindendes Residuum. `Null` ist der Rückgabewert von Print. Qiskit wurde nicht benötigt, da hier keine Quantenschaltung vorliegt. OP4 und die Wahl der Lage bleiben offen.
