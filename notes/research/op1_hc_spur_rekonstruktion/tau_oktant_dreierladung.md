# Dreierladung und Auswahl ohne Wiederholung

Label 0,1,2 der drei Ports werden testweise als elektrische neutrale Z₃-Klassen gelesen, ohne eine physikalische Ladungszuordnung zu behaupten. Für drei Labels erlaubt die Regel Summe=0 modulo drei die sechs Permutationen von (0,1,2) und zusätzlich (0,0,0), (1,1,1), (2,2,2). Bei uniformem Ausgangsmaß werden dadurch nur zwei Drittel der neutralen Fälle zur benötigten Oktantmessung.

Stärker ist der vektorielle Ausgleich B=n₀+n₁ω+n₂ω²=0 mit ω=exp(2πi/3) und Besetzungszahlen n_i. Denn |B|²=[(n₀−n₁)²+(n₁−n₂)²+(n₂−n₀)²]/2. Bei insgesamt drei Strängen ist dies genau die Auswahl n₀=n₁=n₂=1. B=0 ist eine zyklisch invariante Bedingung, aber stärker als die bloße Symmetrie beziehungsweise modulare Erhaltung.

Werden die neun modular neutralen Tripel gleich gewichtet, setzt sich ihre Messantwort aus zwei Dritteln Oktantprodukt und einem Drittel gemittelten gleichachsigen Produkten zusammen. Für die zentrierte Proberichtung sind die anisotropen Ausgangskoeffizienten proportional zu 2(√3,1,1/(3√3))+(6√3/5,0,−4/(15√3)). Nach Normierung ergibt das dieselben drei Gewichte wie bei unabhängig gewählten Achsen in der vorherigen Probe. Deshalb ergeben auch die neutralen Tripel bei dieser Auslese Dt=0,2154441118 und m_τ=1776,6477424 MeV. Die Gleichheit betrifft die normierte Antwort auf der zentrierten Bahn, nicht alle Messeffekte.

Die neutrale Ladungszuordnung und das uniforme Maß sind Vergleichsannahmen. Ein nativer Ausdruck, der gerade das stärkere B=0 als Regel auswählt, ist damit nicht definiert. Wolfram Language liefert Aufzählung, die Identität für |B|² und die numerische Gegenprobe. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
