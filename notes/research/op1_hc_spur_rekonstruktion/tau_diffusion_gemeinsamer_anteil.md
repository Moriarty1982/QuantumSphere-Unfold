# Teilweise gemeinsame Richtungsdiffusion

Im bedingten Modell setzt sich die Diffusionszeit s aus einem gemeinsamen Anteil r s und einem unabhängigen Anteil (1−r)s je Probe zusammen. Gemeinsame Diffusion dämpft eine Mode vom Grad l mit exp[−l(l+1)rs]. Unabhängige Diffusion dämpft jedes lineare Richtungsargument mit exp[−2(1−r)s], daher dessen Produkt von l Faktoren mit exp[−2l(1−r)s]. Der kombinierte Faktor ist exp[−(2l+r l(l−1))s]. Es gilt r=0 für unabhängige und r=1 für gemeinsame Richtungen. r ist ein Anteil der modellierten Diffusionsdauer, kein direkt gemessener Korrelationskoeffizient.

Mit denselben Oktantgewichten und demselben Registerwert ergibt sich:

| Gemeinsamer Anteil r | Dt | Tau-Masse in MeV | Abstand |
|---:|---:|---:|---:|
| 0 | 0,223194703 | 1776,537133 | −4,365 σ |
| 0,25 | 0,209585666 | 1776,721502 | −2,317 σ |
| 0,50 | 0,198289970 | 1776,841346 | −0,985 σ |
| 0,75 | 0,188693027 | 1776,921952 | −0,089 σ |
| 1 | 0,180392478 | 1776,977657 | +0,530 σ |

Der untere 1σ-Endpunkt der Tau-Masse wird bei r=0,4965459879 erreicht. Der Zentralwert erfordert r=0,7810130618. Selbst r=1 überschreitet die obere 1σ-Grenze in der numerisch untersuchten Familie nicht. Die Registerantwort bei festem s fällt mit r; folglich fällt die zu einer festen Registerantwort erforderliche Zeit. Die Tau-Auswertung verwendet die bisherige Kappendiffusion mit der gleichen gesamten Zeit s. Diese Gleichsetzung und die Trennung in gemeinsamen und unabhängigen Anteil sind Annahmen des Vergleichs.

Die Daten liefern bei gültiger Modellannahme einen Zielbereich für eine aus der HC-Dynamik zu berechnende gemeinsame Fluktuation. Der Zentralwert ist eine Anpassung an Tau, keine unabhängige Vorhersage. Eine erste Auswertung warnte bei verschachtelten Wurzelsuchen über die Präzision. Der Wiederholungslauf mit abgestimmten Genauigkeitszielen bestätigte die Zahlen ohne Warnung. Wolfram Language liefert Raster und Schwellenwerte. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
