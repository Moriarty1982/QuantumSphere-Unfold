# Trennschärfe idealer Zweikanal-Auslesungen

Verglichen werden die beiden Randmodelle der Transportfamilie, die denselben Tau- und Register-Zentralwert treffen. Für die symmetrischen Binärkanäle mit Einzelwahrscheinlichkeit p und Kovarianz C lautet die Verteilung der vier Ergebnisse (++,+−,−+,−−)=(p²+C,p−p²−C,p−p²−C,1−2p+p²+C).

| Ausgang | Ohne Viertelsprünge | Mit Viertelsprüngen und vollständig gemeinsamer Diffusion |
|---|---:|---:|
| ++ | 0,477717459 | 0,479419404 |
| +− | 0,220646394 | 0,221729429 |
| −+ | 0,220646394 | 0,221729429 |
| −− | 0,080989753 | 0,077121738 |

Der größte Einzelunterschied ist die Quote beider negativer Ausgänge, rund 0,387 Prozentpunkte. Für unabhängige Wiederholungen und zwei feste, exakt bekannte Modellverteilungen ist das mittlere logarithmische Likelihood-Verhältnis N mal die KL-Divergenz. Als grobe Trennschärfe dient die medianartige Näherung Z≈√(2 N D_KL). Die beiden Richtungen liefern D_KL=0,00010374056 und 0,00010220897. So ergeben sich rund 43.400 beziehungsweise 44.000 unabhängige Probenpaare für Z≈3. Das ist keine garantierte Teststärke, kein exakter p-Wert und keine Planung eines vorhandenen Experiments. Systematik, Kalibrierunsicherheit und Abhängigkeit zwischen Wiederholungen sind nicht berücksichtigt.

Die Quoten sind aus den bereits an Tau angepassten idealisierten Transportmodellen abgeleitet. Es existiert hier keine definierte experimentelle HC-Auslese. Wolfram Language liefert die Vierer-Verteilungen, KL-Divergenzen und Stichprobengrößen. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
