---
name: quantum-protocol-verification
description: Prüfe ein spezifiziertes Quantenprotokoll durch Zustandspräparation, Schaltung, Messoperator, exakte Erwartungswerte und Simulation, etwa Swap-Test oder Prüf-Qubit.
---

# Quantenprotokolle gegenrechnen

- Definiere Eingabezustände, Registerordnung, Gatter, Messbasis und die klassische Auswertung. Gib bei parametrisierten Zuständen an, welche Zahlen eingespeist werden und welche Beobachtung das Protokoll erzeugen soll.
- Berechne mindestens einen Erwartungswert analytisch aus Zustand und Messoperator. Prüfe Grenzfälle, etwa gleiche oder orthogonale Zustände, und beachte, ob eine Größe als Überlapp, Betragsquadrat, Fidelity oder Wahrscheinlichkeit definiert ist.
- Simuliere eine explizite Schaltung unabhängig, wenn verfügbar mit Qiskit. Nutze exakte Zustandsgrößen als Referenz für endliche Stichproben. Prüfe Qubit-Reihenfolge, globale und relative Phase sowie Zählstatistik. Bei fehlendem Simulator kann direkte Matrixrechnung als unabhängige Kontrolle dienen.
- Bei einer Kodierung in eine Statistik wie χ² kontrolliere die Abbildung von der gemessenen Wahrscheinlichkeit, die benötigte Normalisierung und die Fehler- oder Unabhängigkeitsannahmen. Weise auf Daten hin, die schon bei der Präparation eingesetzt wurden.

Projektbeispiele: [Swap-Test H306](../../notes/research/swap_test_h306/Ergebnis_H306_SWAP_Test.md) und [χ²-Kodierung H307](../../notes/research/swap_test_h306/Ergebnis_H307_Chi2_Kodierung.md).
