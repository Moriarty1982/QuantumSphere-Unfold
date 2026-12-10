# Familie von Transportmischungen mit gleichem Register- und Tau-Wert

Seien t die gesamte kontinuierliche Diffusionszeit, r deren gemeinsamer Anteil und q die effektive Sprungzeit. Die Wahrscheinlichkeit des Flusses im Oktanten hängt nur von t und q ab. Die Registerantwort benutzt auf Grad l den Faktor exp[−(2l+r l(l−1))t−2l q]. Damit gibt es drei Parameter für die beiden Vorgaben aus Register und Tau.

Für vier vorgegebene Sprungzeiten löst Wolfram die Rückflussgleichung nach t und dann die Registergleichung nach r. Bei festem t und q ist die Registerantwort als Funktion von u=exp(−2rt) von der Form A+B u+C u³ mit B,C>0 und daher streng monoton. Dies sichert Eindeutigkeit von r für die jeweils gefundenen t und q. Die Fortsetzung ist numerisch für diese vier Punkte geprüft und beansprucht keine globale Klassifikation aller Lösungen.

| q | t | Gemeinsamer Diffusionsanteil r | Kovarianz orthogonaler Kanäle |
|---:|---:|---:|---:|
| 0 | 0,18759948 | 0,78101306 | −0,00999461 |
| 0,00050 | 0,18462726 | 0,85551656 | −0,01076418 |
| 0,00100 | 0,18157626 | 0,93597988 | −0,01156875 |
| 0,00137166 | 0,17925677 | 1,00000000 | −0,01219028 |

Die nachgelagerte Kovarianz ist [exp(−(4+2r)t−4q)−exp(−4(t+q))]/12. Für alle vier Punkte treffen Register und Tau denselben Zentralwert. W und die Zählnormierung bleiben fest. Die verschiedenen Kovarianzen liefern einen rechnerischen Unterscheidungstest. Eine native HC-Auslese dieser Kovarianzen fehlt. Genaue Zeiten und Anteile stammen aus der Anpassung und sind keine unabhängigen Vorhersagen. Wolfram Language löst die Modellgleichungen und prüft die Ableitung. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
