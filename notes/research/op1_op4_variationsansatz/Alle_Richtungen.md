# Lichtkegel-Zertifikat für alle Wellennormalen

30.11.2026. Fortsetzung der Erkundung in Gemischte_Suszeptibilitaeten.md. Geprüft wird genau der dort angepasste homogene Referenzpunkt mit D=Y=1, K=0,1, β=0,5494056, den gerundeten Kopplungen 0,045, 0,25 und 3,14 und derselben Konvention der gaußschen Nebenbedingung. Die Wellennormale darf jede Richtung auf der Sphäre haben. Keine Veränderung der Zustandsgleichung, keine Anpassung an Messdaten.

## Vom lokalen Wirkungs-Hessian zum Wellensymbol

Die Hesse-Matrix H der Wirkung bezieht sich auf (k₀,k_x,k_y,k_z,E_x,E_y,E_z,B_x,B_y,B_z). Der Zeit-/E-Block auf (k₀,E) ist positiv definit. Daher ist auch der longitudinale gaußsche Block für jede Richtung positiv, und seine Elimination als Schur-Komplement lässt die reduzierte Zeitmatrix M₂ positiv definit. Die Hesse-Matrix enthält alle Terme der gewählten Wirkung.

Der statische Block auf (k,B) besitzt die exakte Nullrichtung v=(0,k_x,0,−B,0,0). Sie entsteht aus der Ableitung des Kreises stationärer Lösungen unter gemeinsamer Rotation um die E-Achse. Am gekreuzten Hintergrund verschwinden die sechs statischen Ableitungen: Zwei sind die stationären Gleichungen für k_x und B_y, die anderen vier verschwinden durch die Abhängigkeit von Y, S und Q. Da B>0 ist, kann zu jedem Testvektor ein Vielfaches von v addiert werden, sodass die B_x-Komponente null wird. Das Zertifikat prüft die Einschränkung auf genau diesen fünf-dimensionalen Raum als negativ definit. Daher ist der volle statische Block negativ semidefinit. Im Wellensymbol ist d=0 für die longitudinale elektrische Amplitude ein zulässiger Testwert. Die gaußsche Minimierung kann seine nichtpositive quadratische Form nur vermindern. Damit gilt M₀≼0 für jede Wellennormale.

## Exakte Überdeckung des Lichtkegels

Bei c=1 darf in der Wahl des Vektorpotentials die longitudinale elektrische Amplitude in die freie Komponente von A entlang der Normalen aufgenommen werden. In dieser temporalen Eichung ist die volle Wellenform auf den vier Amplituden (π,A) vor gaußscher Elimination zugänglich:

    δk₀=ωπ, δk=qπ, δE=ωA, δB=q×A.

Wir halten die Nullrichtung der Welle unnormiert und setzen

    ω=1+u²+v², q=(2u,2v,±(1−u²−v²)), |q|=ω.

Die beiden Quadrate (u,v)∈[−1,1]² enthalten insbesondere je die Einheitskreisscheibe. Daraus folgen die beiden vollständigen Hemisphären nach Division durch ω. Die Wellenform ist ein 4×4-Matrixpolynom vom Grad höchstens vier in jeder Variablen. Das Programm stellt es in der Bernstein-Basis dar. Weil die Basisgewichte nichtnegativ sind und sich zu eins summieren, garantiert Positivität jeder Koeffizientenmatrix die Positivität im ganzen Teilquadrat. Exakte dyadische Halbierungen liefern pro Chart 22 zertifizierte Teilquadrate, bei maximaler Tiefe 3. Die Prüfungen der Leitminoren verwenden ausschließlich Ganzzahlen.

Die Hintergrundzahl z=B/E ist die eindeutige Wurzel von z(1−βz)−2(β−z)(1−z²)=0 in [0,β]. Das Programm schließt sie mit rationaler Bisektion ein und wertet die Wirkungs-Hesse-Matrix über nach außen gerundete Integerintervalle aus. Alle Einträge liegen weniger als 2·10⁻¹² vom rationalen Zentrum entfernt. Die daraus mögliche Änderung der vollen Wellenform ist in Operatornorm kleiner als 10·2·10⁻¹²·18, weil die unnormierte Wellenabbildung Normquadrat höchstens 2ω²≤18 hat. Der Test subtrahiert 10⁻⁸ als Sicherheitsabschlag sowie eine zusätzliche Marge von 10⁻³. Nach Normierung und gaußscher Minimierung folgt M(±1)≻(1/9000) I in der orthonormalen Amplitudenwahl. Die negative Frequenz ist durch Richtungsumkehr und Amplitudenvorzeichen eingeschlossen.

Für jede Nullstelle von det M(c) sei v ein komplexer Nullvektor. Die skalare Gleichung v* M(c)v=0 hat reelle Koeffizienten, positiven quadratischen und nichtpositiven konstanten Term. Ihre Wurzeln sind reell. Aus der strikten Positivität an ±1 folgt, dass sie zwischen −1 und 1 liegen. Dies beweist die Aussage für alle Richtungen am einzelnen Referenzpunkt. Die doppelte Rotationsnull bleibt in der Zwei-Ableitungs-Wirkung erhalten. Sie liefert keine Schätzung für starke Hyperbolizität.

## Gemeinsam mit dem Rotations-Ableitungsterm

Der in Rotationsmode.md angesetzte, auf den Uhrenraum projizierte höhere Ableitungsterm senkt im bereits gaußreduzierten Symbol nur den Uhrenfeld-Eintrag, um

    (ℓ|q|)² [1−c²+(u⁰ c−u_vec·n)²]².

Bei c=±1 ist der Faktor in eckigen Klammern nach dem Quadrieren höchstens [(1+b)/(1−b)]²<5/2, weil die Hintergrundrechnung 0<b=k_x/k₀<11/50 einschließt. Für 0<ℓ|q|≤1/200 ist seine Wirkung kleiner als die zertifizierte Lichtkegelmarge. Bei c=0 wird die statische Form streng negativ: Die einzige frühere Nullrichtung ist die Rotation, sie ist nur für die beiden Normalen ±y zugänglich und besitzt eine nichtverschwindende Uhrenamplitude.

In jedem der beiden Intervalle (−1,0) und (0,1) wechselt die korrigierte reelle symmetrische 3×3-Form daher von positiv zu negativ oder umgekehrt. Das ergibt je mindestens drei Nullstellen mit Multiplizität. Das Determinantenpolynom hat Grad acht: Der höhere Term ist Rang eins und quartisch in c, und der photonische Zeitblock bleibt auf den anderen beiden Amplituden positiv. Für große positive und negative c hat die Form eine negative Richtung aus diesem Quartikterm. Daher gibt es mathematisch je mindestens eine weitere Wurzel außerhalb der Lichtkegelwerte und genau sechs innerhalb. Die innere Sechsergruppe ist der kontrollierte Niederenergieanteil. Die zusätzlichen höheren Wurzeln werden physikalisch nicht interpretiert. Ein allgemein wohldefiniertes Anfangswertproblem, Eigenschaften oberhalb des Geltungsbereichs und eine UV-Vervollständigung folgen aus der Wurzelzählung nicht.

## Reproduktion und Prüfgrenze

- `python -B notes/research/op1_op4_variationsansatz/alle_richtungen.py`. Der deterministische Lauf mit Python 3.12.10 und NumPy 2.5.2 ist im [Laufmanifest](alle_richtungen_lauf/manifest.json) und in der [Originalausgabe](alle_richtungen_lauf/stdout.txt) abgelegt. NumPy speichert hier Integerobjekte. Der Zertifikatscode benutzt an keiner Stelle Gleitkommazahlen.
- [Wolfram-Gegenprobe](alle_richtungen_gegenprobe.wl) differenziert die zehn Komponenten direkt. Sie bestätigt Zeit- und statischen Block sowie den Rotationsrest numerisch auf hoher Präzision. Untergrenze und Sphärenüberdeckung stammen aus dem exakten Python-Zertifikat. Eine unabhängig aufgebaute numerische Bernstein-Rechnung ergab dieselben Teilflächenzahlen.
- Der Betrag des Versatzes und die Wirkungskoeffizienten sind weiterhin kalibriert. Die Leptonzuordnung, andere Hintergründe, nichtlineare Dynamik und das ungeladene Vakuum bleiben offen. OP1 und OP4 bleiben offen.
