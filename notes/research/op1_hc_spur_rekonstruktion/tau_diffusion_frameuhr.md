# Kann das R–M-Register die Diffusionszeit festlegen?

Bei isotroper Diffusion auf der Einheitskugel nimmt die Dipolmode gemäß b(s)=exp(−2s) ab, mit s=Dt. Die H297-Registerachse fällt von b_R=1 auf b_M=1/γ_L≈0,53627936. Die Gegenprobe identifiziert diese Registerlänge mit der Abschwächung der Dipolmode. Das ist eine zusätzliche Zuordnung; H297 definiert keine Diffusionsgleichung für das Register.

Mit der unveränderten Zählung ergibt sich s_RM=ln(γ_L)/2=0,3115500280. Zur aus Tau rekonstruierten Zeit s=0,18759948484 würde dagegen b≈0,68715254 gehören. Der durch die R–M-Zuordnung vorhergesagte Anteil des verdrängten Flusses im Oktanten ist 0,00538939684 oder 0,53894 Prozent. Das ist rund 15,0-mal der benötigte Anteil.

Überträgt man diesen ganzen Rückfluss in die gespeicherte Tau-Phasenformel, lautet das effektive Raumwinkeldefizit γ_M(1−p)≈0,2362527986. Die H102-Massenauslese mit dieser effektiven Größe ergibt 1774,07068 MeV, also rund 2,86 MeV unter dem verwendeten Tau-Zentralwert. Die naive Gleichsetzung von Register-Abschwächung und Flussdiffusion trägt damit nicht. Andere Zeitdefinitionen oder ein anderer Transport werden nicht ausgeschlossen.

Wolfram Language liefert die Modenrechnung mit exakten Oktantenmomenten und die H102-Inversion auf dem ursprünglichen k525-Intervall. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
