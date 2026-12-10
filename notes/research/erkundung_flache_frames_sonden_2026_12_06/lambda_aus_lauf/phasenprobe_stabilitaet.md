# Gegenprobe für Lauf 42 bis t = 32

Für beide zuvor geprüften Randphasen wurde die Zeit über dt/ds = J/J(t₀) neu parametrisiert. Bis zum Ereignis J = 10⁻⁶ ist diese Abbildung streng monoton. Wolfram Language bestätigt, dass sich der Faktor 1/J exakt herauskürzt. Die Gegenprobe integriert das reguläre System mit SciPy DOP853. Die beiden relativen Toleranzen 10⁻⁸ und 10⁻¹⁰ verwenden jeweils eine um den Faktor 1000 kleinere absolute Toleranz. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.

| c | Ereigniszeit bei −6,55° | Verlauf bei +9,36° |
|---:|---:|---|
| 64 | 2,386298 | hält bis 32 |
| 96 | 2,363432 | hält bis 32 |
| 324 | 2,334332 | hält bis 32 |
| 512 | 2,330035 | hält bis 32 |

Alle 16 Integrationen erreichten ein Endereignis. Die Ereigniszeiten stimmen bei beiden Toleranzen bis auf rund 3,1·10⁻¹⁰ überein. Beide Phasen erfüllen die ursprüngliche Startauswahl. Der Phaseneffekt ist an allen vier Kopplungswerten sichtbar.

Die frühere Integration in physikalischer Zeit meldete für −6,55° noch Halten bei c = 64 und für +9,36° schon Fallen bei c = 512. Die reguläre Integration ergibt das jeweils andere Resultat bereits für den ursprünglichen Zeithorizont 16. Die damaligen Schwellenintervalle sind daher numerisch nicht belastbar. Die Ursache der Diskrepanz im ursprünglichen Löser ist ungeklärt.

Skript und Ausgabe stehen in `k_lambda_phase_stabilitaet.py` und `k_lambda_phase_stabilitaet_out.txt`. Die symbolische Prüfung liegt als `.wl`-Datei mit zugehöriger Ausgabe daneben.
