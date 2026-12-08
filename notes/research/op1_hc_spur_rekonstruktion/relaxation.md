# Bedingte Herleitung durch Relaxation

Auf dem Punktierungsraum j ≥ 1/2 sei C = J², D = C − J_z² und N = √(C + I/4) − I/2. N hat Eigenwert j. Die beiden Operatoren K_M = D − N und K_T = D − I/2 sind positiv semidefinit. Es gilt K_T = K_M + N − I/2. In |j,m⟩ sind die Eigenwerte j²−m² beziehungsweise j²−m²+j−1/2.

Die starken Grenzwerte von exp(−s K_M) und exp(−s K_T) für s → ∞ sind die Projektoren auf die jeweiligen Kerne. Für M bleiben m = ±j in jedem Block. Für T muss zusätzlich j = 1/2 gelten. Die Spur mit A = √C ergibt somit die bisherige Zählrechnung.

Der Unterschied der Generatoren ist genau die spinabhängige Anhebung N − I/2. Sie verschwindet beim Abziehen des Grundwerts getrennt je erhaltenem Spinblock und bleibt bei einer gemeinsamen Grundwertsubtraktion bestehen. Eine physikalische Erklärung dieser verschiedenen Vorschriften würde beispielsweise verschiedene zugängliche Übergänge verlangen. Beide hier konstruierten Filter kommutieren selbst mit C und behaupten keine spinändernde Bestandsdynamik.

Auf zwei Kopien mit HC-Projektoren H₊ und H₋ ist sowohl I ⊗ K_M als auch H₊ ⊗ K_M + H₋ ⊗ K_T mit der HC-Involution verträglich. Das erste Modell zählt in beiden Sektoren gleich, das zweite verschieden. Daher reicht HC-Verträglichkeit als Auswahlregel nicht. Die geprüfte frühe Passage gibt L₀ auf beiden Sektoren dasselbe Spektrum. Das liefert keine Zuordnung der Generatoren des Filters und keine Identifikation L₀ → A. H475 prüft bereits eine Grundzustandswahl aus den Bestandssymmetrien und liefert sie nicht.

Die Wolfram-Ausgabe bestätigt die Eigenwertdifferenz und prüft die Kerndimensionen bis j = 3. Die Herleitung des bedingten Resultats verwendet die Faktorisierung j²−m² = (j−m)(j+m) für alle |m| ≤ j. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
