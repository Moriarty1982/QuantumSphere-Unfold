# Phasenprobe zur oberen Kopplungsschwelle aus Punkt 93

Numerische Erkundung. Für die Läufe 17, 22 und 42 aus Saat 538 wurde die Phase der e₈-Komponente in Spalte 2 in acht Schritten von π/4 variiert. Beträge und übrige Komponenten blieben fest. Für jede Phase wurde λ = c t₀⁴/J(t₀) wie in Punkt 93 gesetzt. J(t₀) blieb bei jedem der drei Läufe über alle Phasen bis zur ausgegebenen Genauigkeit gleich. Die geänderten Zustände wurden anhand dieser positiven Anfangswerte zugelassen. Die ursprüngliche Auswahl über die Anfangsjets wurde für die geänderten Phasen nicht verlangt.

Der SciPy-Löser aus H538 prüfte das Raster c = 64, 96, 144, 216, 324, 512 bis t = 16 mit Ereignis J = 10⁻⁶ und 12 Sekunden Zeitgrenze pro Integration. Eine Bisektion war nur nach einem beobachteten Wechsel von Halten zu Fallen vorgesehen. Ein Abbruch gilt als offen. Qiskit ist für diese nichtlineare Differentialgleichung ohne definierte Schaltung ungeeignet. Wolfram Language könnte die Anfangsbilanz symbolisch prüfen. Die hier berichtete Schwellenprobe verwendet den numerischen Löser des Vergleichslaufs.

Bei Lauf 22 mit Phasenversatz π/4 trat das Ereignis an keinem Rasterpunkt auf. Bei seinen übrigen sechs veränderten Phasen und bei sämtlichen sieben veränderten Phasen der Läufe 17 und 42 trat es an jedem Rasterpunkt auf. Die Phase kann damit den Ausgang bei gleichem J(t₀) ändern. Die Probe belegt weder eine eindeutige Schwelle je Phase noch das Verhalten zwischen den Rasterpunkten. Die Referenzläufe mit unveränderter Phase sind wegen der kurzen Zeitgrenze getrennt zu bewerten.

Die Kontrollen 22 und 42 blieben offen. Für Lauf 17 mit Originalphase ergab das Raster mit anschließender Bisektion [149,58; 151,49], während Punkt 93 [193,2; 199,6] meldet. Diese Abweichung ist ungeklärt und schränkt quantitative Aussagen zur Schwelle ein.

Reproduktion aus diesem Ordner mit `python -X utf8 k_lambda_phase.py`, den Umgebungswerten `WALL=12`, `OPENBLAS_NUM_THREADS=1` und `OMP_NUM_THREADS=1`. Die erzeugte Ausgabe steht in `k_lambda_phase_out.txt`.
