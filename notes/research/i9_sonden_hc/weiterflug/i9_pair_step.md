# I9 – Gemeinsamer Dreierschritt und zwei Zeiger

Lokale Erkundung auf 32a6bf22. Reproduktion mit python -B notes/research/i9_sonden_hc/weiterflug/i9_pair_step.py.
Die Rechnungen verwenden die H512/H561-Matrizen aus i9_halo_frame und den H571-Schritt aus i9_spinlift.

## Diagonale Wirkung

Auf der Schale hat U die Form (I+√3 L)/2 und U³ = −I. Die gleichzeitige
Wirkung auf zwei unabhängige Kopien ist U⊗U. Ihr Kubus ist +I.
Für die reellen HC-Spalten V_j und W_j = LV_j, Wandkontakt A und
Phase R = exp(ixD) sind ARV_j und ARW_j gleich lang und orthogonal,
für jede der beiden 45°-Richtungen. Deshalb hat ARV_j mit ARUV_j
die normierte Überlappung 1/2 bei nichtverschwindendem Kontakt.
Die Zweierüberlappung beträgt 1/4, auch bei gemeinsamer Phase. Dies
betrifft Kontaktprofile, keine vollständigen Detektorzustände.
Bei komplexer Präparation ist m = −i⟨L⟩ reell. Zwei konjugierte
Überlappungen ergeben (1+3m²)/4. Die Hälfte verlangt |m| = 1/√3.

## Kollektiver Schritt als zusätzliche Annahme

Für einen unitären Paaroperator H mit H³ = −I und ⟨p,Hp⟩ = +1/2
ist H²p = Hp − p. Denn die Eigenwerte sind exp(±iπ/3) und −1,
und der Realteil 1/2 schließt jedes Gewicht auf −1 aus. Auf dem
verbleibenden Spektralraum gilt H² − H + I = 0.

Sind p und q = Hp Produkte und beide lokalen Überlappungsbeträge gleich,
sind sie 1/√2. In lokalen Basen sind dann p = |00⟩, q = |++⟩,
|+⟩ = (|0⟩+|1⟩)/√2. Der dritte Zustand hat die Koeffizientenmatrix
[[-1,1],[1,1]]/2 mit reduzierter Dichtematrix I/2. Er ist maximal
verschränkt. Dies verbietet drei durchgehend unabhängige Paarzustände.
Das gilt auch für zwei gleich präparierte bosonische Moden im symmetrischen
Tensorraum als Aussage über die fehlende Produktform.

Für jedes der zwei symmetrischen Ziele q = |++⟩ oder
q = (|00⟩+√3|11⟩)/2 liefert eine Drehung um 60° in span(p,q) und
−I auf dessen Komplement einen austauschsymmetrischen H mit H³ = −I.
Beide haben dieselbe Gesamtüberlappung, nur das erste Ziel ist ein Produkt.
Die Beispiele sind mathematische Erweiterungen, keine abgeleiteten OP5-Terme.
Der HC muss die kollektive Paarwirkung und die Auswahl der beiden
Produktzustände erst begründen. Auch die Lorentz-Identifikation bleibt offen.

## Nachtrag – Kontaktmatrix und verschränkter dritter Zustand

Für A₋ und das helle Paar (V₁,W₁) ergibt 2A₋[V₁,W₁] in der Kernbasis
(e₀,e₈) die orthogonale Matrix O = [[1,−1],[−1,−1]]/√2. Die Matrix des
dritten Zustands q−p ist exakt −O/√2. Bei A₊ und (V₂,W₂) gilt das
entsprechende Ergebnis für q = |−−⟩ mit umgekehrtem Gesamtvorzeichen
der Zuordnung. Der Winkel der Spiegelachse von O ist −π/8.

Die Matrix als Zweizeigerzustand zu lesen verlangt Vektorisierung und eine
Identifikation des Kern- mit einem Zeigerraum. Lokale Anwendung von O⊗O
auf p erhält dagegen die Produktform. Für den gewählten dritten Zustand
b hat p+zb die Koeffizientendeterminante z(1−z)/2. Bei |z| = 1 gibt daher
nur z = 1 einen Produktzustand. Die relative Phase ist dynamisch zu begründen.
Eine zusätzliche Drehung nur des identifizierten Ausgangsraums um 45° lässt
OᵀO gleich und beseitigt bei der festgehaltenen Zuordnung die Produktform.
Die Identität ist exakt, die physikalische Zuordnung bleibt offen.
