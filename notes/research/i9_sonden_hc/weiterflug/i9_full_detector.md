# I9 – Vollständiger Flug, H561-Einsatz und HC am Gegenende

Lokale Erkundung auf 32a6bf22, nicht blind. Der Zwang zur Halbierung
ist in den geprüften offenen Modellen widerlegt. Eine bestimmte
Detektorwirkung für die physikalische Restkohärenz fehlt weiterhin.

## Modellentscheidungen

Wie in i9_open_arc.py sind die beiden Arme durch den Ort markiert.
Die Quellen senden f=(e₂+e₉)/√2 bei −1 und l=Lf bei +1. Umgekehrter
Lauf im OP5-Parameter ist ein Modell für den Gegenarm. Die ±1 aus
H349 sind eine Wahl der Skala. Es handelt sich um interne dimensionslose
Vergleiche, ohne Identifikation der OP5-Koordinate mit einer Laborzeit.
Die Zuordnung der beiden Detektorbasen wird im Hauptvergleich als
identisch gewählt. Ein zusätzlicher L-Abgleich steht im Protokoll.
Die Ausgänge P±=(I±B)/2 werden erst am gegenüberliegenden Ende angewandt.

Die H512-Bewegung nutzt alle 16 Komponenten. Für s>0 setze
W(s)=exp(iD/(8s²)), g=T/√15. Die beiden Fundamentallösungen ab dem
Mittelpunkt im Wechselwirkungsbild erfüllen
Z±′(s)=±W(s)†gW(s) Z±(s), Z±(0)=I. Setze U±=W(1) Z±(1).
Beim Ausschneiden des Intervalls (−ε,+ε) hat der Hinflug den Faktor
W(ε) Z−(ε) U−†, der Weiterflug U+ Z+(ε)† W(ε)†.
Weil Z±(ε)=I+O(ε), lauten die Grenzwerte längs einer Folge mit
q=1/(8ε²) modulo 2π und Wq=exp(iqD)

    x=U+ Wq† H₁ Wq U−† f
    y=U− Wq† H₂ Wq U+† l.

Für jedes q existiert die Folge εₙ=[8(2πn+q)]^(−1/2).
Die zentrale Wand wird in der Feldbasis eingesetzt. Der bloße Ansatz
U+ H₁ U−† entspräche q=0 oder einer Setzung im Wechselwirkungsbild.
Der unbedingte offene Eingang hat keinen stetigen Vektorgrenzwert
am Zentrum. Diese Rechnung ist ein Vergleich der Fortsetzungen.
Bei H=I heben sich die Phasen exakt auf. Für beide bisherigen räumlichen
Kontaktterme hat [D,H] Rang 8. Verschiedene Folgen liefern hier auch
verschiedene normierte Ausgangswerte, nicht nur verschiedene globale Phasen.

## H561

Für n±=(e₁±e₂)/√2 sind a,b=L L(n±)G. Die erste Variante nimmt wie
i9_halo_marks nur a,b als lokale Kontakte. Das sind keine unitären
Transferoperatoren. Als volle räumliche Übertragung verwenden die
weiteren Varianten k830 aus notes/research/wandprofil_feldgleichung_h561.
Die räumliche Koordinate wird separat integriert. Eine Kopplungsregel
zwischen der Wandbreite und dem ausgeschnittenen OP5-Zeitintervall
ist nicht vorgegeben. Der Transfer als Einsatz ist eine Modellannahme.

In der Feldbasis hebt sich der reine P1-Sprung auf. Für das lineare
Profil P2 mit Breite d=0,6 und ω=1 gilt in 16 Dimensionen

    M₀=iωL+κh,    H(h)=exp(ΔG) E exp(d M₀−ΔG) E.

D1 benutzt die auf die Mitte bezogene Konvention E=exp(−d M₀/2).
D2 benutzt E=I. Hinweg H₁=H(a), Rückweg H₂=H(b)⁻¹.
P2-D1 und P2-D2 benutzen den k830-Prüfpunkt κ²=5, Δ=1,2.
P2-quarter benutzt als weitere Variante κ²=8, Δ=π/2 mit D1.
Wandnormale und Profilwinkel sind verschiedene Größen. Eine räumliche
Transfermatrix ist im Allgemeinen keine normerhaltende Zeitentwicklung.
Die Zahlen beziehen sich auf normierte Ausgangszustände nach dem Transfer.

## Was wird verglichen?

Für O=I,P+,P−,P+Q,P−Q wird der komplexe Quotient
⟨Ox,Oy⟩/(‖Ox‖ ‖Oy‖) berechnet. Die Tabelle gibt Beträge im selben
HC-Port für beide Ausgänge an. Ohne Portauswahl werden die komplexen
Beiträge vor der Normierung addiert. Q ist der zwölfdimensionale
H512-Haloprojektor. Getrennte Ortsmoden sind orthogonal. Der Quotient
ist nur dann ein Restkohärenzfaktor, wenn die inneren Zustände als
bedingte Messzustände für zwei Alternativen identifiziert werden.
Zwei lokale Zähler allein legen dieses Messmodell nicht fest.

| Variante bei ±1 | q | HC+ | HC− |
|---|---|---|---|
| Kontakt | 0 | 0,381005 | 0,278992 |
| P1 im Feld | beliebig | 0,058969 | 0,027765 |
| P2-D1 | 0 | 0,034433 | 0,259517 |
| P2-D2 | 0 | 0,125643 | 0,426595 |
| P2-quarter | 0 | 0,008214 | 0,529514 |
| P2-quarter | π/2 | 0,454400 | 0,212862 |
| P2-quarter | gemeinsame Phase gleichverteilt | 0,179416 | 0,110452 |

Beim Phasenmittel wird die Gram-Matrix vor dem Normieren gemittelt.
Die uniforme Verteilung ist ein Zusatzmodell. Nachträglich liefert
q/π≈0,07741894 bei P2-quarter im Minusport 0,5 und im Plusport 0,079493.
Der phasenabhängige Treffer ist angepasst. Der Wert ohne HC-Auswahl
bei dieser Phase ist 0,265740. Ein festes r=1/2 folgt daraus nicht.

## Vorherige Weg- und Kernmodelle

i9_full_detector_pair.py prüft zusätzlich die beiden Wegmarken mit
vertauschter Zuordnung aus i9_hc_orbit.py. Die Spalten sind (b f,a f)
und (a l,b l), jeweils mit vollständigen Transporten und bei P2 dem
richtungsabhängigen Transfer. P2-quarter bei q=0 ergibt im Minusport
0,470729 und ohne Portauswahl 0,320900. Für die Orientierungskontrolle
werden separat die reinen Kernmoden R,V als Eingänge beider Arme benutzt.
Das sind keine stillschweigend zerlegten Anteile von f und l. Aus ihren
Ausgängen in P±Q folgen die beiden bedingten Spurenüberlappungen c_R,c_V.
P1 hinterlässt aus reinen Kerneingängen keine Halospuren. Eine erste
Prüfung brach bei der Normierung dieser Nullvektoren ab. Sie werden
nun explizit als fehlendes Signal ausgewiesen.

Für die drei Rampen und beide Ports ist bei ±1 über den gesamten
Phasenkreis numerisch |c_R|<0,783 und |c_V|>0,291. Die Kombination
|c_R|=1 und |c_V|=0 kommt dort nicht vor. Die Größe |c_V−c_R|/2 im
Protokoll ist eine Zusatzdiagnose bei angenommenen gleichen Gewichten.
Die alten Schranken für nur einseitigen Transport werden hier nicht benutzt.

## Kontrollen und Grenzen

Die regulären Gleichungen wurden mit DOP853 für drei Startabstände
0,0125, 0,00625 und 0,003125 gelöst. Im Reststück wird der ladungserhaltende
Teil von g exponentiert. Eine gesonderte Kontrolle integriert direkt
in der OP5-Koordinate bis ±ε und die P2-Rampe in der räumlichen Feldbasis.
Die beiden Rampenmatrizen stimmen auf etwa 1,2·10⁻¹² überein. Das
unergänzte Ausschneiden eines endlichen Intervalls ließ im ersten Test
bei n=512 im Plusport für q=0 eine Abweichung von 0,00369 zurück.
Die Ausgabe hält die rohen Werte und die Kontrolle mit den beiden
fehlenden ladungserhaltenden Randstücken getrennt fest. Mit Ergänzung
stimmen die vier Portbeträge bei n=512 für q=0,π/2 mit der Hauptrechnung
auf besser als 10⁻⁶ überein. Qiskit kontrolliert die HC-Projektion per
Hilfsqubit. Kein zusätzlicher Dephasierungsprozess wird simuliert.

Wq hat Ladungen 0,±1. Die Amplituden enthalten Fouriergrade bis 2,
die Gram-Einträge bis 4, deren Quadrate und Produkte bis 8. Die
Phasenkontrolle rekonstruiert Zähler und Nenner des Betragsquadrats
aus 17 Punkten. Zwischen 65536 Gitterpunkten wird für jede reelle
Größe der lineare Interpolationsfehler durch h² Σ k²|a_k|/8 begrenzt.
Bei positivem unteren Nenner liegen die Quotienten der linearen
Schranken zwischen ihren Endwerten. Diese Abschätzung betrifft die
Phase bei den numerischen Matrizen. Keine Intervallschranke für die
Integration oder Rundung, keine Behauptung über alle Wandprofile.

Aufruf aus dem Stamm mit python -B notes/research/i9_sonden_hc/weiterflug/i9_full_detector.py und analog
für die Suffixe _pair, _bounds, _check. Die gleichnamigen txt-Dateien
enthalten die Ausgaben. Wolfram ist lokal nicht aktiviert.
