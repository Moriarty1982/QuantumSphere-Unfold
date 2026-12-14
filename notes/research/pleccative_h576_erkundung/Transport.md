# Rotation und Paralleltransport auf der Normalenkugel

Erkundung vom 14.12.2026, Vorab 1f3aff0c. Referenz H576 und v4.10.0-r74:
φ=0.0395773 rad ist ein gemessener Input. sin(12φ)=0.4572740612 ist daraus
berechnet. k863 liefert β=0.5494056410 bzw. unter der Annahme k=4
β_S=2/(4−atan(3/√2)/π). Weder die logarithmische Ablesung θ=acos(exp(−β))
noch die Identifikation einer Tangentendrehung mit φ ist hergeleitet.

## Rotation

Seien n₀ die Einheitsdiagonale und n die gekippte Normale am selben Azimut.
Die kürzeste Rotation R₀ mit R₀ n₀=n transportiert das Tangentenpaar längs
des Meridians parallel. Jede andere Lösung ist Rot(n,ψ) R₀, weil R R₀⁻¹
die Normale n fixiert. Schon für festes n sind 0 und ±φ möglich. Eine
starre Drehung der ganzen Dreierfigur erhält deren Winkel, legt aber ψ
nicht fest. Fordert man zusätzlich Kommutation mit dem zyklischen Tausch
der drei Achsen, muss die eindimensionale Fixgerade erhalten bleiben.
Dann ist selbst die kleine Neigung ausgeschlossen.

## Levi-Civita-Transport von Tangentenvektoren

θ₀=acos(1/√3), x=θ−θ₀, L=2π mal Umlaufzahl. Die Kugel hat Krümmung 1.
Im bewegten Meridianrahmen ist der Winkelzuwachs −cos θ da bei Azimut a.
Radiale Meridiane tragen null bei. Schließung über den Pol gibt L(1−cos θ),
Schließung über die Isometriebreite gibt L(cos θ₀−cos θ). Der kleine Kreis
um n₀ mit Radius x gibt L(1−cos x). Vorzeichen durch Wegumkehr, modulo 2π.
Die erste Fläche ist schon bei x=0 ungleich null für einen vollen Umlauf.
Das ist eine andere Verbindung als die Hintergrund-Hopfphase k791, die
im Bestand von der Wand entkoppelt ist. H582 legt keinen solchen Kreis fest.
Vier Umläufe als Test angesichts k=4, keine abgeleitete Wegvorschrift.

| Register, rad | Drittel | einmal | viermal |
|---|---:|---:|---:|
| kleine Kappe | 5.18e−9 | 1.55e−8 | 6.22e−8 |
| über den Pol, Hauptwert | 0.885316 | 2.655947 | −1.942581 |
| Streifen | 0.000120305 | 0.000360916 | 0.001443664 |
| sin(12 mal Streifenphase) | 0.001444 | 0.004331 | 0.017323 |

Nachtrag, allgemeine Schranke. Für jeden geschlossenen Weg im Streifen
θ₀ ≤ t ≤ θ mit vorzeichenbehafteter Windungszahl null um den Pol gilt
Ω=∮(cos θ₀−cos t) da. Für Windungszahl ungleich null gilt dies für die
Differenz zum Referenzweg mit derselben Windung. Für insgesamt höchstens
8π positiven Azimutvorschub und höchstens 8π negativen Rückweg ist daher
|Ω| ≤ 8π(cos θ₀−cos θ). Denn beide Teilintegrale liegen betragsmäßig zwischen
null und dieser Grenze und haben entgegengesetzte Vorzeichen. Der vierfache
Streifenrand erreicht die Schranke. Sie entspricht 3.648 Prozent von φ,
mit β_S 4.083 Prozent. Keine Grenze für Wege außerhalb oder mit mehr Umläufen.

Rückwärts gerechnet wären 109.658 bzw. 97.972 volle Streifenflächen für die
kleinste positive Zielphase nötig. Die Nähe zu 98 ist nachträglich bemerkt,
bei 98 mit β_S verbleiben +0.000011184 rad. Keine Auswahl dieser Zahl.
Das Vorzeichen bleibt frei. Ein beliebiger Weg kann Fläche hinzufügen.

## Reproduktion

python transport.py. SciPy integriert v'=−(v·n')n in beiden Richtungen,
Abweichung zur Flächenformel unter 1e−10 rad. Qiskit prüft Projektoren
der Streifenphasen, Wolfram Alpha bestätigt 0.000360916 für einen Umlauf.
Keine unabhängige Bestimmung von β, φ oder Z2. OP1 offen, Seed 6 Zahlen,
1 Bit, 8 Setzungen und Register unverändert.
