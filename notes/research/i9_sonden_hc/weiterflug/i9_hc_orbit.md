# I9 – Kann die HC-Projektion die Halospuren selektiv zusammenführen?

Lokale Erkundung auf 32a6bf22, nicht blind. Der untersuchte Mechanismus
ist für die beiden festen H561-Richtungen und die unten getrennt
behandelten Reihenfolgen widerlegt. OP5 bleibt offen.

## Eingänge und lokaler Kontakt

Wie in i9_halo_marks.py ist Q der zwölfdimensionale H512-Haloprojektor,
B die HC-Involution und P±=(I±B)/2. Die Spalten von Y sind R=(e₈−e₀)/√2
und V=(e₈+e₀)/√2. Die Operatoren a,b sind die vollen H561-Terme
L₈ L(n) G mit n=(e₁±e₂)/√2. Keine Umdeutung des räumlichen Terms als
Zeitgenerator. Die Überlappungen sind dimensionslos.

X=QaY und Z=QbY erfüllen X†Z=0. Da Q mit B vertauscht und a,b mit B
antivertauschen, gilt BX=X diag(1,−1), ebenso für Z. Im Plusport
bleiben die zwei R-Spuren orthogonal, im Minusport verschwinden sie
beide. Für V ist die Rolle der Ports vertauscht. Ein Nullvektor liefert
keine bedingte Überlappung. Das Ergebnis gilt am unmittelbaren HC auch
für ein H561-Profil bei fester Richtung. Der Raum span(Y,aY) bleibt
unter L₈,G,a invariant. Nach Q liegt das Ergebnis in span(X), invariant
unter B. Analog für b und Z. Die zwei Halobilder bleiben orthogonal.

## Schranken für zusätzlichen H512-Transport

Für jede nicht verschwindende Spur z bilde den kleinsten unter T,D,B
invarianten Raum, der z enthält. Alle H512-Entwicklungen mit Generator
T/√15 − iD/(4t³) auf regulären Intervallen und alle HC-Filter erhalten
diesen Raum. Das schließt existierende Grenzwerte ein. Die beiden
R-Spuren nach dem lokalen Kontakt erzeugen je vierdimensionale Räume
mit Orthoprojektoren E,F. SymPy ergibt EFE=E/5. Für normierte u in E
und v in F gilt daher |⟨u,v⟩| ≤ ‖Fu‖ = 1/√5. Für die V-Spuren sind die
Räume vertauscht, wie auch D X_R=Z_V und D Z_R=X_V zeigen. Daher gilt
die Schranke selbst bei verschiedenen nachfolgenden Transporten.
Sie ist eine obere Grenze und kein behauptetes dynamisches Maximum.

In der anderen Reihenfolge durchlaufen beliebige Kernmoden zunächst
den H512-aktiven Raum span(K,TK) mit K=(e₀,e₈). Dessen Bilder unter
Qa und Qb haben je Rang vier, sind B-invariant und erfüllen EFE=5E/33.
Die Schranke √(5/33) gilt auch nach sofortiger HC-Projektion. Die zwei
Schranken dürfen nicht verkettet werden. Bei Transport vor und nach
der Wand erzeugen beide Bilder unter T,D,B den gesamten Halo.
Keine allgemeine Aussage über solche Folgen oder weitere Wandkontakte.

## Direkter Vergleich der beiden Sonden

Für f=(e₂+e₉)/√2 und l=Lf bleiben Qa f=Qb l und Qb f=−Qa l bei
jeder gemeinsamen linearen Projektion bestehen. In der vertauschten
Wegzuordnung aus i9_core_record.py, mit orthogonalen Wegmarken, vergleiche
die normierten Matrizen (Qb f,Qa f) und (Qa l,Qb l). Innerhalb des
Halokontakts haben die HC-Ports je Gewicht 1/2. Die Beiträge zum
Skalarprodukt sind −1/2 und +1/2. Nach getrennter Normierung erhält
man −1 und +1. Ohne Auswahl ist die Summe null. Dies ist ein
anderer Vergleich als die zwei Wandwege zur selben Kernmode.

Für das zusätzliche Messmodell mit gleichen Gewichten und nur diesen
Wegmarken wäre r=|c_V−c_R|/2. Der verlangte Fall |c_R|=1,c_V=0 ist
ausgeschlossen. Die Dreiecksungleichung beschränkt r durch dieselbe
jeweilige Überlappungsschranke. Die Identifikation des Halounterraums
mit einem unabhängigen Messregister folgt daraus nicht. Weder der
Winkel noch die Lorentz-Zuordnung sind damit dynamisch bestimmt.

## Reproduktion aus dem Projektstamm

- python -B notes/research/i9_sonden_hc/weiterflug/i9_hc_orbit.py prüft die exakten Identitäten mit SymPy.
- python -B notes/research/i9_sonden_hc/weiterflug/i9_hc_orbit_check.py rekonstruiert die Wandprodukte
  separat, prüft die Winkel der Räume per SVD und simuliert den HC mit
  einem Qiskit-Hilfsqubit und kontrolliertem B. Beide Ausgaben liegen
  neben den Skripten als txt. Keine Stichprobenmessung.
- i9_hc_orbit_check.wl ist eine vorbereitete Zusatzkontrolle. Der lokale
  Wolfram-Kernel ließ sich wegen fehlender Aktivierung oder Lizenzproblemen
  nicht starten. Kein Ergebnis wird Wolfram zugeschrieben.
