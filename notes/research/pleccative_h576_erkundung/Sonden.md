# Zwei Sonden und Polarwinkel – 14.12.2026

Vorab e065dae9, Erkundung, nicht blind. H551-Konvention wie Scherung.md.
v5-r03 beschreibt zwei gravitative Arme, v5-r33 H512 berichtet für den
dortigen Zwei-Sonden-Start J nahe null. Hier wird die symmetrische
Kreuzablesung aus analysis/OP5_Cross_Readout_Common_Action.md als
bedingte Konstruktion geprüft. Keine Identifikation dieser drei Modelle.

## Rekonstruktion

v=(1,−s)/√2, w=jv, s=±1. Nach M=I+a(j+s i) sind A=v und B=w+2av.
Für reelle Sonden sei J_g=AᵀgB. Dann

    (J_I,J_j,J_k)=(2a,1,−2sa).
    q=−J_k/(2J_j)=sa,    Q=(I+q i)/√(1+q²).

Der Winkel zum Generator i ist arctan(q). Im mathematisch positiven
Drehsinn ist sein Vorzeichen umgekehrt. Der Quotient entfernt jede gemeinsame
nichtverschwindende Skalierung, auch die Einzelnormierung der beiden
Sonden. Die Richtung der Ausleseachsen muss bekannt sein. Das Signal
identifiziert das Produkt sa. Für getrennte Bestimmung von s bei a≠0
liefert −J_k/J_I=s. Bei a=0 verschwindet die Richtungsinformation darin.

H575 D3 bildet (1,−s) auf I−sk=2vvᵀ ab. Die Rechnung nutzt die Spalten-
richtungen v,w als beschriftete Sonden, keine bereits erfolgte D3-Messung.
Im üblichen Dirac-Basisbeispiel α₁=X⊗X, α₃=X⊗Z liefert die Einbettung
V=|+⟩⊗I exakt V†α₁V=k, V†α₃V=j. Das zeigt algebraische Verträglichkeit,
keine Auswahl der Einbettung oder des Zustands durch OP5.

## Ableitungen und Kontrollen

Mit der OP5-Definition C_g=(1/2)∂J_g und unnormierten Sonden gilt
(C_I,C_j,C_k)=(∂a,0,−s∂a). C_j ist null, eine lokale Division ist
unzulässig. Bei bekanntem Start a=0 gilt q=−∫C_k entlang des Weges.
Bei variabler Normierung gilt stattdessen J_g(end)=J_g(start)+2∫C_g.
Für normierten Start mit a=0 also q=−∫C_k/(1+2∫C_j). Unbekannte
Integrationskonstanten verhindern eine eindeutige absolute Auslesung.
Bei konstantem a verschwinden alle Ableitungen unabhängig vom Winkel.

Für eine gemeinsame Rotation exp(t i) erhält man (0,cos 2t,−sin 2t).
Die beiden normierten Raumkomponenten können die Scherung imitieren,
wenn 2t=arctan(2sa). Die I-Komponente unterscheidet beide bei a≠0,
denn jede gemeinsame unitäre Entwicklung erhält Orthogonalität.
Nichtunitäre Scherung oder andere Präparation bleibt eine Setzung.
Das Verfahren liest einen Parameter aus und implementiert Q nicht.

## Reproduktion

python probes.py. SymPy exakt, Qiskit kohärenter Sondenindex und
Erwartungswerte XI, XZ, XX in getrennten Messbasen. Keine Simulation
der Erzeugung des Sondenpaars. Der erste symbolische Vergleich A==v
benötigte Vereinfachung der Differenz. Beide Vorzeichen und vier Werte
bestehen. Bei k=4 und s=+1 liefert das Beispiel 0.03956782153652 rad.
Die 98 und die Zeitzuordnung stammen aus den früheren Annahmen.
Keine physikalische Frame-Übersetzung. OP1 und Z2 offen, Seed 6 Zahlen,
1 Bit, 8 Setzungen und Register unverändert.
