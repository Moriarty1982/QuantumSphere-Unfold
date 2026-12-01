# Gemischte Suszeptibilitäten am kalibrierten Maxwell-Uhrenfeld

30.11.2026. Fortsetzung von Lichtkegel_Korrektur.md. Wir prüfen, ob eine gemeinsame Korrektur der beiden Ableitungsordnungen im linearen Niederenergiebereich möglich ist. Der stationäre Hintergrund mit D=1, Y=1, K=0,1 und x*=β_sym² wird aus der früheren Erkundung übernommen. Keine neue Kalibrierung an Messdaten.

## Rückwärtssuche nach einer Wirkung

Am bisherigen Referenzpunkt scheitert eine Korrektur nur in Y, S und P am Lichtkegel-Testvektor. Die reine x-Krümmung verliert eine statische Energierichtung, bevor sie die schnelle Mode beseitigt. Hier lassen wir x mit Y und S koppeln. Setze δY=Y−1, δS=S−S*, δx=x−x*. Der gefundene einfache Kandidat in den gewählten Einheiten ist

    ΔL = 0,045 δY δx + 0,25 δS δx + (3,14/2) δx².

Der Koeffizientensatz entstand aus einer numerischen Suche mit sieben quadratischen Invariantenkoeffizienten: YY, YS, Yx, SS, Sx, xx und PP. Paritätsungerade Mischungen mit P wurden ausgelassen. Als Bedingungen dienten eine positive Form bei beiden Lichtkegelgeschwindigkeiten, positive Zeitableitungsform und nichtnegative statische Energie. Letztere wurde für die Suche durch ein hinreichendes Kriterium ersetzt: Bei c=0 wird die gaußsche Amplitude zunächst auf ihren unmodifizierten Minimierer gesetzt. Wenn schon auf diesem Testwert L≤0 gilt und der gaußsche Block positiv bleibt, gilt das auch nach erneuter Minimierung. Die Suche fügt lineare Ungleichungen aus verletzten Matrixeigenrichtungen hinzu und minimiert die Summe der Koeffizientenbeträge. Suchrichtungen waren die drei Hauptachsen und 92 annähernd gleichverteilte Richtungen. Der gefundene Satz wurde gerundet und auf einer separaten Stichprobe validiert.

Der Zusatz und seine ersten Ableitungen verschwinden am gewählten Hintergrund. Maxwell-Stärke, Ladung, Verschiebung und kalibrierter Versatz bleiben daher bei dieser Änderung gleich. Die beiden Eigenwerte der homogenen Energiekrümmung im früheren Prüfbereich sind mit Zusatz ungefähr 0,64805 und 1,71815.

## Räumliche Wellen

Mit den gerundeten Koeffizienten liefern die drei Hauptachsen und 4096 zusätzliche Richtungen reelle charakteristische Geschwindigkeiten. Die größten Beträge an den Achsen x, y und z liegen bei ungefähr 0,96026, 0,78301 und 0,95771. Das größte |c| in der gesamten Stichprobe beträgt 0,99078215. Die kleinsten gefundenen Eigenwerte am Lichtkegel M(±1) und in der Zeitmatrix M₂ sind ungefähr 0,01486 und 0,79354. Ohne die beiden gemischten Terme bleibt entlang x eine Wurzel bei ungefähr −1,13085, obwohl die gewählte reine x-Krümmung beibehalten wird.

Die numerische Stichprobe liefert einen Kandidaten für einen anderen Ausgang als die reine Krümmungsänderung. Sie ist kein Nachweis für alle Richtungen und kein kausaler Nachweis einer vollständigen Hochenergietheorie.

## Rotationsmode und Bilanz

Die algebraischen Zusatzterme erhalten den stationären Rotationskreis. Entlang y bleibt im Zwei-Ableitungs-Teil die doppelte Null mit einer einzigen Rotationsrichtung bestehen. Der projizierte höhere Ableitungsterm aus Rotationsmode.md wirkt nach wie vor auf diese Richtung. Mit der neuen effektiven Trägheit M_eff≈8,63378582 ergibt sich in diesem Kanal bei kleinen Wellenzahlen

    ω² = 0,1158240454 ℓ² |q|⁴ + O(ℓ⁴|q|⁶).

Damit lassen sich die zwei bisher festgestellten Fluktuationsprobleme am selben Referenzpunkt getrennt angehen: Die gemischten Suszeptibilitäten bremsen die schnellen Zweige in den geprüften Richtungen, und der Ableitungsterm liefert die niederfrequente Rückstellkraft der Rotation. Die gemischten Koeffizienten, die Längenskala ℓ und die Ladungsdaten sind gewählt. Die Herleitung des absoluten Versatzes, die native Familienzuordnung und ein Nachweis für sämtliche Richtungen und Wellenzahlen bleiben offen.

## Rechenkontrolle

Python verwendet analytische Gradienten der Invarianten, lineare Schnitte für die Koeffizientensuche und eine separate numerische Richtungsprüfung. Ein erster Optimierungslauf mit Standardtoleranzen erreichte die engere Verletzungsschranke nicht. Die gespeicherte Ausgabe verwendet eine kompatibel engere LP-Toleranz und denselben Ansatz. Wolfram baut die gerundeten Terme direkt in die Wirkung ein und prüft das verschwindende erste Differential, alle Achsenwurzeln sowie Rotationsrest und Trägheit bei hoher Präzision. Das ursprünglich unmodifizierte Achsenspektrum steht ebenfalls in der Ausgabe. Nullwerte sind symbolische oder numerisch gerundete Prüfwerte. Das abschließende Null ist der Rückgabewert von Print. Keine Messdaten oder Quantenschaltung. OP1 und OP4 bleiben offen.
