# I9 – Offene Arme, Auslesung am jeweils anderen Ende

Lokale Erkundung mit python -B notes/research/i9_sonden_hc/weiterflug/i9_open_arc.py. Basis wie i9_band136.
Die beiden räumlichen Arme markieren die Sonden. Das Skalarprodukt
vergleicht die inneren Zustände nach Wahl gemeinsamer Detektorachsen.
Getrennte Ortsmoden sind orthogonal. Zwei Zählungen allein messen keine
komplexe Überlappung. Das Modell enthält hier keinen zusätzlichen
Messapparat und keine Paarwechselwirkung.

H349-Enden als OP5-Parameter ±1, f links, l=Lf rechts. Mit a=U+, b=U−
ist S=a b† die offene Übertragung bei identischer Verklebung in der
Wechselwirkungsdarstellung. S† beschreibt den inversen Weg im Parameter.
Die physische zweite Vorwärtsbewegung ist damit nicht festgelegt.
Alternativen sind gespiegelte Vorwärtsentwicklung L S Lᵀ und bei
antiunitärer Umkehr O K der Ansatz O Sᵀ Oᵀ. Der Vergleich nach L ist
eine weitere Wahl für die Orientierung der Ausgänge. Π aus H561 wird
nur als hypothetischer Endfilter benutzt. Die Spalten im Protokoll sind
Beträge vor und nach Ausrichtung mit L, dieselben nach Π und Normierung,
dann die beiden Einzelwahrscheinlichkeiten für Empfang in l bzw. f.

Bei inverser Übertragung x=S f, y=S† l sind die Empfangsamplituden
komplex konjugiert, ihre Betragsquadrate je 0,0189131. Die Gleichheit
legt keinen Wert fest. Die Überlappung beträgt 0,01197312 bzw. 0,09271445
nach L-Ausrichtung. Für gespiegelte Vorwärtsentwicklung y=Lx gilt
der ausgerichtete Betrag exakt 1. Bei Sᵀ und Π ohne L-Ausrichtung
ergibt die Verkleinerung des inneren Startabstands 0,0125 → 0,00625
→ 0,003125 die Beträge 0,50133875 → 0,50133482 → 0,50133414.
Das ist eine numerische Konvergenzkontrolle ohne strenge Fehlerschranke.
Mit C16 K statt K beträgt der gefilterte Wert 0,4831752.

Die offene Fortsetzung ist eine Zusatzwahl. Die ankommenden Daten
b†f ⊗ a†l haben nur 0,703838 Gewicht bei Gesamtladung null. Damit
existiert für die volle Präparation kein stetiger Vektorgrenzwert bei
null. Alternative Phasen an der Naht verändern den Vergleich.
Bedingte Auswahl des neutralen Anteils liefert einen verschränkten
Zustand mit Tauscherwartung 0,0700583 und gemeinsamer Empfangschance
0,00005844 im inversen Modell. Diese Größen sind keine Einzelüberlappung.

Eine Identifikation der inneren Überlappung mit der Restkohärenz zweier
bedingter Messzweige wäre separat zu begründen. Es folgt kein fixes r.
