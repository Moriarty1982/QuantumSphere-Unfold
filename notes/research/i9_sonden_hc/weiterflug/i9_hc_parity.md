# I9 – Kohärente ungleiche Parität am Mittelpunkt

Lokale Erkundung auf 32a6bf22, nicht blind. Reproduktion vom Projektordner
mit python -B notes/research/i9_sonden_hc/weiterflug/i9_hc_parity.py. Das Skript nutzt notes/research/i9_sonden_hc/weiterflug/i9_wall_c3.py und
die H512/H561/H571-Matrizen des I9-Ordners. Paarraum zweier Sonden mit
je vier Moden E = [V₁,V₂,W₁,W₂], W=LV. Diese vier Moden bilden den
H571-Abschluss, zu unterscheiden vom Quaternionenträger unter T und D.

## Projektion und Zeitgrenze

Mit P=(1+B)/2 und Q=I−P ist Π=P⊗Q+Q⊗P=(I−B⊗B)/2. Kohärente Projektion
ρ → ΠρΠ verlangt den Erhalt der Kreuzterme zwischen PQ und QP.
Zwei getrennte Messungen mit nachträglichem Vergessen löschen diese.
Die HC-Zerlegung allein wählt kein Messinstrument. Für zwei unabhängige
Kopien von Licht B mit f=(V₁+V₂)/√2 ist Df=f. Der singuläre Transport
exp(ixD)⊗exp(±ixD), x=1/(8t²), fügt dem Paar nur eine Gesamtphase hinzu.
Die ungleiche Parität hat daher Wahrscheinlichkeit 1/2 auf beiden Seiten.
Für den regulären H512-Anteil im Wechselwirkungsbild ist die Norm pro
Sonde 1, sein Beitrag im schrumpfenden einseitigen Fenster geht gegen null.
Dies sagt nichts über eine vorausgehende endliche Wechselwirkung aus.

Die kohärente Auswahl ergibt ℬV=(V₁⊗V₂+V₂⊗V₁)/√2. Für jeden Eingang
v⊗v mit v=cos α V₁+sin α V₂ entsteht nach Normierung bis auf Phase
derselbe Zustand für nichtverschwindende Treffer. Trefferwahrscheinlichkeit
sin²(2α)/2, also 1/4 bei 22,5°. Die beiden Wände selektieren auf V bei
Nullphase komplementäre Kanäle. Bei gemeinsamer Phase bildet dieselbe
Wand auf beiden Sonden ℬV bei nichtverschwindendem Kontakt auf ein Produkt ab.

## Vorzeichen und Sektoren

U ist der H571-Einzelschritt mit U³=−I. F=U⊗U hat F³=I. Zum Vergleich
mit der früheren Wahl H³=−I wird H=−F betrachtet. Der Projektor auf
Eigenwert −1 ist R=(I−H+H²)/3. Er kommutiert mit Π. Mit ℬW analog gilt
RℬV=(ℬV+ℬW)/2, das Gewicht ist 1/2. Im symmetrischen ungleichen Raum
von Dimension vier hat R Rang eins. Die Differenz (ℬV−ℬW)/√2 vermeidet
ihn, doch die Parität unterscheidet Summe und Differenz nicht.

Der Wand-Bell-Zustand (V₁⊗W₁+W₁⊗V₁)/√2 hat Gewicht null, für den
gegenläufigen Vergleich −U⊗U⁻¹ dagegen eins. Bei ℬV bleibt das Gewicht
in beiden Fällen 1/2. Die Produktentwicklung erhält den Schmidt-Rang.
Ein Wechsel zwischen Produkt und Bell-Zustand benötigt eine andere
Dynamik oder Messung. Die Einordnung als Restkohärenz und die Abbildung
auf eine Lorentz-Rapidität sind zusätzliche Voraussetzungen.
