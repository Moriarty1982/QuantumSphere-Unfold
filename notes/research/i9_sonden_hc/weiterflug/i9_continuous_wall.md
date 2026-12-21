# I9 – Kontinuierliche Wand während des H512-Flugs

Lokale Erkundung auf 32a6bf22, nicht blind. Der vermutete Zwang ist
für eine feste Wand endlicher Breite mit regulärem Durchlauf widerlegt.
Das physikalische Gesetz für die Messung und die Abbildung der
dimensionslosen OP5-Zeit auf die räumliche Tiefe sind offen.

## Quellen und Gleichungen

H512 (k743, k743b) startet bei t=1/2. Wie in i9_singular.py und
i9_fock.md wird die Gleichung hier einseitig in Richtung null fortgesetzt.
H561 (k830, Vorab Teil a und Mfull) beschreibt eine räumliche Übertragung.
Im rotierenden Rahmen lautet ihr Generator M₀−Θ′G mit M₀=iωL+κh,
h=L L(n) G. Das Feld ψ=S(Θ)φ mit S=exp(ΘG) erfüllt

    ∂ρψ = S M₀ S⁻¹ ψ.

Der Basiswechsel hebt den Term mit der Profilableitung auf. Wegen Gᵀ=−G
ist S unitär. Für die zeitliche Erkundung nehmen wir wie beim offenen
Experiment zwei entgegengesetzte Arme und setzen auf dem Durchgang

    ψ′ = [−i D/(4t³) + F(t)] ψ,
    F(t) = T/√15 + ρ′(t) S(Θ(ρ(t))) M₀ S⁻¹(Θ(ρ(t))).

Die Addition der Wechselwirkungen ist eine Testannahme. Außerhalb
der Wand bleibt nur H512. Die räumliche Übertragung ist im Allgemeinen
nicht unitär, also keine von sich aus normerhaltende Messdynamik.

## Exakter Befund und Reichweite

Für jedes lokal integrierbare F gilt mit W(t)=exp(iD/(8t²)) und ψ=Wz

    z′ = W† F W z,     ‖W† F W‖=‖F‖.

Für einen Durchgang mit endlicher Variation von ρ ist die Zusatzwirkung
integrierbar. Auch ein allein eingesetzter glatter Winkelpuls mit
endlicher Fläche hätte diese Eigenschaft. Der Beitrag auf |t|<ε zum
Transport von z weicht von der Eins um höchstens
exp(∫_{−ε}^{ε} ‖F‖ dt)−1 ab. Auf jeder Seite existiert ein endlicher
Grenzwert z₀. Der Grenztransport ist invertierbar. Der Pol der ursprünglichen
Gleichung bleibt bestehen. Ein Vektorgrenzwert für ψ erfordert Dz₀=0,
ein Strahlgrenzwert nur eine einzige besetzte D-Eigenwertklasse.
D hat Rang 14 und Kern span(e₀,e₈). Für die numerischen Eingänge
ist auf beiden Armen mehr als eine Klasse besetzt.

Bei identischer Fortsetzung z(0+)=z(0−) existiert ein endlicher
Endpunkttransfer. Das ist bei fester Wand die natürliche symmetrische
Fortsetzung, weil W(+ε)=W(−ε). Anders als bei einem separaten endlichen
Wandeinsatz direkt am Punkt verbleibt aus dem schrumpfenden Mittelstück
kein eigenständiger Faktor W†HW. Die einseitigen Gleichungen allein
schließen zusätzliche Randbedingungen nicht aus. Ein zusätzliches
exp(iπD/2) in der Gegenprobe ist eigens gesetzt. Der Beweis behandelt
weder eine mitschrumpfende Wand mit divergenter Stärke noch eine
Rückwirkung, die den Koeffizienten von D selbst verändert.

## Geometrie und numerische Beispiele

Die H349-Kurve (x,x³) hat bei gleicher Achsenskala Länge
2∫₀¹ √(1+9x⁴) dx = 3,095731309. Als Beispiel Gesamtflugzeit 2,
gleichförmige Bahngeschwindigkeit und Wandtiefe d=0,6 entlang des Bogens.
Dann ist die Durchquerungsdauer 2d/3,095731309=0,38763054. Für dieselbe
Breite längs x oder x³ ergeben sich 0,39042845 bzw. 0,99581299.
Die Orientierung, die Skala und die Geschwindigkeit sind zusätzliche
Vorgaben. P3 und P4 haben formal unendliche Ausläufer.

Die integrierten Fälle verwenden ρ=vt im Fenster |t|≤d/(2v), Δ=π/2,
ω=1, κ²=8, f bei −1 und Lf bei +1, n=(e₁±e₂)/√2. Die zweite Sonde
durchläuft das Intervall rückwärts. P2 ist die lineare Rampe.
P3 und P4 sind tanh und erf über ±4 Breiten, auf den vollen Hub
im Fenster normiert. Wie in i9_full_detector.py sind die HC-Ausgänge
am Gegenende Projektionen auf (I±B)/2. Verglichen wird der Betrag des
normierten inneren Produkts im jeweiligen Ausgang, bei festen gemeinsamen
Achsen. Die Ortsmarken selbst sind unterscheidbar. Die Interpretation
als Zeigerüberlappung erfordert ein gesondertes Messmodell.

| Profil | Dauer | HC+ | HC− |
|---|---:|---:|---:|
| P2 | 0,30000 | 0,255 | 0,291 |
| P2 | 0,60000 | 0,325 | 0,290 |
| P2 | 1,20000 | 0,317 | 0,279 |
| P2 | 0,38763 | 0,236 | 0,281 |
| P3 | 0,38763 | 0,186 | 0,241 |
| P4 | 0,38763 | 0,180 | 0,236 |

Das Halbieren des inneren Startabstands von 6 auf 3 Prozent der halben
Durchgangszeit verschiebt die angegebenen Überlappungen um höchstens
0,00015. Als Gegenprobe integriert ein zweites Skript für P3 die
ursprüngliche Feldgleichung in u=1/(8t²) ohne Abspaltung von W.
Beide ergänzen im Restintervall die ladungserhaltende Entwicklung.
Für die beiden P3-Dauern 0,6 und 0,38763 liegen die korrigierten
Überlappungen bei ε=0,01 innerhalb von 0,00008 der Hauptrechnung.
Die Ausgabe hält auch die Werte ohne Ergänzung fest. Konvergenzkontrolle,
keine strenge numerische Fehlerschranke.

## Was die Symmetrie halbiert

Für die geraden Pulsprofile ist bei t=0 die Hälfte der gesamten
Winkeldrehung durchlaufen. Das bekannte i9_wandmessung.py liefert mit
zwei unabhängigen Zeigern bei diesem Anteil in Modell A die Kohärenz
1/2 und in Modell B 1/4. Am Ende des Pulses ist sie in beiden Modellen
null. Das sind gesonderte Beispieldynamiken, keine Detektorsimulation
der obigen H512-Gleichung. Eine feste Restkohärenz 1/2 am Gegenende
folgt nicht. Die 22,5° und die Rapidität bleiben bedingt.

## Reproduktion aus dem Projektstamm

- python -B notes/research/i9_sonden_hc/weiterflug/i9_continuous_wall.py
- python -B notes/research/i9_sonden_hc/weiterflug/i9_continuous_wall_check.py
- python -B notes/research/i9_sonden_hc/i9_wandmessung.py

Die gleichnamigen txt-Dateien und [i9_wandmessung.txt](../i9_wandmessung.txt)
enthalten die Ausgaben. SymPy, NumPy und SciPy für Operatoren und
Integration, Qiskit für die Zeigerkontrolle. Die lokale Wolfram Engine
ist nicht aktiviert.
