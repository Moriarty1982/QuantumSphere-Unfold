# I9 – Wandkontakt und bedingte Überlappung

Lokale Erkundung, nicht blind, Quellstand 32a6bf22. Grundlage sind v5-r136,
i9_quaternion.py und das bedingte Zeigermodell i9_dephasierung.py.
Reproduktion mit python -B notes/research/i9_sonden_hc/weiterflug/i9_phase_overlap.py aus dem Projektordner.

In der orthonormalen Quaternionenbasis U sind die ersten beiden Spalten W.
A und H bezeichnen die H561-Kernkontakte für die beiden Wandrichtungen.
Für d = UᵀDU und R = exp(ixd) gilt d² = I. Gleichverteilung von x modulo π
liefert Φ(F) = Mittel(R†FR) = (F+dFd)/2. Das ergibt

    M = Φ(A†A) = Φ(H†H) = diag(7,7,1,1)/56
    C = Φ(A†H)
    J = M^(-1/2) C M^(-1/2),   J† = J,   J² = I,   Spur J = 0.

Für einen gemeinsamen Eingang ψ und dieselbe mitgeführte Phase in beiden
Alternativen ist die normierte Überlappung der Kontaktprofile ψ†Cψ/(ψ†Mψ).
Diese Rechnung verwendet das Skalarprodukt im Raum der phasenabhängigen
Kernamplituden. Sie bildet eine mögliche Auslesung. Das Modell bestimmt
keine vollständige Messwechselwirkung einschließlich der Nichtkontakte.

Auf W ist A†H als eingeschränkte Form bereits vor der Mittelung null.
Bei fester Wand und den beiden HC-Eingängen sind dagegen die nicht
verschwindenden Ausgänge bei festem x parallel. Das gemittelte komplexe
Kreuzprodukt ist null, da das Nebendiagonalelement von M null ist.
Die Mittelung der Beträge wäre ein anderes Experiment.

Setze y = M^(1/2)ψ/||M^(1/2)ψ||. Für eine der beiden Einheitsrichtungen
u von W ist Ju orthogonal zu W und hat dieselbe HC-Parität wie u.
Für y = cos(θ)u + sin(θ)Ju gilt y†Jy = sin(2θ). Jede reelle Überlappung
von −1 bis +1 ist möglich, auch innerhalb einer HC-Parität. Die positive
Hälfte verlangt im ersten Quadranten θ = 15° oder 75°. Das sind Winkel
der mit M gewichteten Präparation, keine Zeigerwinkel.

Im Wechselwirkungsbild des singulären Terms bleibt R†TR/√15 mit Norm 1.
Sein Propagator besitzt auf jeder Seite des Nullpunkts wegen der Schranke
||U(t)-U(s)|| ≤ |t-s| einen unitären Grenzwert. Daher keine universelle
Zustandsauswahl durch die Singularität. Für fest vorgegebenen Startzustand
kann der Grenzwert von der Startzeit abhängen. R selbst hat im Allgemeinen
keinen Grenzwert. Die Phasenmittelung bleibt eine eigene Annahme.

Für die zwei unabhängigen gleich starken Zeiger gilt bei angesetzter
positiver Gesamtkohärenz r = cos²(2α) auf dem Hauptzweig α = arccos(√r)/2.
Die Umrechnung η = artanh(r) braucht zusätzlich das Lorentz-Wörterbuch.
Die Identifikation von r mit dem normierten Kontaktmittel bleibt offen.
