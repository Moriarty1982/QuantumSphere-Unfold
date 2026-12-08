# Hebt der Zeta-Anteil die quadratische Ordnung auf?

Geprüft wird derselbe Vergleich wie beim Vervollständigungsfaktor: F(t) = log |ξ(1/2+it)/ξ(1/2)|. Es wird kein zusätzlicher Subtraktionsterm angepasst. Der arithmetische Anteil ist die analytisch fortgesetzte ζ-Funktion; die absolut konvergente Primzahlreihe darf bei Re(s)=1/2 nicht eingesetzt werden.

Für den quadratischen Koeffizienten von log |ζ(1/2+it)/ζ(1/2)| gilt exakt −(ζ″/ζ − (ζ′/ζ)²)(1/2)/2. Der Vervollständigungsfaktor trägt 4 − ψ′(1/4)/8 bei. Wolfram Language liefert bei 35 Stellen die Beiträge +1,8503338556866111575910851100830970 und −1,8734388488020301283800189205134360. Die Summe ist −0,023104993115418970788933810430339014.

Eine zweite Auswertung des vollständigen Ausdrucks F(t) verwendet (16 F(h/2) − F(h))/(3h²) bei h = 10⁻³, 10⁻⁵ und 10⁻⁷. Diese Kombination eliminiert den quartischen Term in der Koeffizientenschätzung. Alle drei Auswertungen bestätigen den verbliebenen quadratischen Term. Die Rechnung ist eine hochpräzise numerische Gegenprobe, keine zertifizierte Intervallschranke. Unter t = y/μ bleibt damit in diesem konkreten Vergleich eine Korrektur der Ordnung μ⁻². Ein anders gewichteter Spurvergleich wurde dadurch nicht geprüft. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
