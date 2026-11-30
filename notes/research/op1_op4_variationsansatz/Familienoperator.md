# Feldinvariante und Neutrino-Eigenrichtung

30.11.2026. Fortsetzung der analytischen Erkundung OP1/OP4. Zielrelation H9 und Feldrahmen aus H296 bekannt. Die Modellwahl unten ist rückwärts aus H9 begründet. Sie ist keine Vorhersage.

## Ein konkreter Familienoperator

Im transversalen elektrisch dominierten Zweig von H296 seien B die vorzeichenbehaftete Komponente auf der gewählten Magnetachse, E der elektrische Betrag und S = E²−B² > 0. Dann gilt E² = S+B². Der vorangegangene Versuch verwendete E und B als zwei Komponenten eines normalisierten Vektors. Die Invariante liefert eine andere Wahl: B und √S ergeben bereits die Norm E.

Wir setzen einen reellen Zweifamilienraum in der Basis der geladenen schwachen Ströme an. Der Elektronenvektor ist e₁. Für reelle Kopplungen y_B, y_S und den Vektor

    w = (y_B B, y_S √S)

wählen wir den Kandidaten Mν = m·I + wwᵀ. Der Eigenvektor entlang w wird der Neutrino-Eigenrichtung 2 zugeordnet. Die Zuordnung ist Teil des Ansatzes. Für m ≥ 0 und w ≠ 0 sind die Massenquadrate verschieden und der Projektor auf diese Eigenrichtung ist P₂ = wwᵀ/(wᵀw). Damit gilt

    |U_e2|² = (P₂)₁₁ = y_B² B²/(y_B² B² + y_S² S).

Für B ≠ 0 gilt die H9-Relation |U_e2|² = B²/E² genau dann, wenn |y_B| = |y_S| (beide ungleich null). Das Vorzeichenverhältnis bleibt durch diesen Betragsüberlapp unbestimmt. Das Zahlenbeispiel verwendet den Registerwert nur zur Einordnung.

Ein einzelner schwerer Kanal mit Massenblock [[mI, w], [wᵀ, M]] ist ein algebraisches Beispiel für die Herkunft des Rang-eins-Terms. Durch Eliminierung der schweren Komponente im Eigenwertproblem entsteht mI − wwᵀ/(M−z), wobei z der Eigenwert ist. Die zu w senkrechte Richtung entkoppelt exakt. Im leichten Unterraum für |z| ≪ |M| hat der führende Term dieselbe Projektorstruktur. Der Block realisiert weder eine eichinvariante Einbettung in W2 noch die exakte Normierung der aktiven Komponente im vollen Spektrum.

## Kann W2 die Gleichheit der Kopplungen liefern?

Das im Bestand formulierte Higgs-Potential und die angegebenen Yukawa-Konnektoren liefern keinen Übergang, der B und √S als Komponenten desselben Familienvektors identifiziert. H125 liefert eine Familien-su(2) auf dem betrachteten Lepton-Dublett und eine Beziehung der Orientierungen. Daraus allein folgt keine Gleichheit der beiden Kopplungsbeträge.

Der Einwand lässt sich auf dem Dublett präzisieren. Wenn die Feldgrößen B und √S Skalare unter einer unabhängigen Familien-SU(2) sind, muss jeder ausschließlich daraus gebaute, familieninvariante Massenoperator mit allen drei Erzeugern vertauschen. Sein Kommutant besteht aus Vielfachen der Einheitsmatrix. Eine Familienrichtung verlangt daher einen nichttrivial transformierenden Hintergrund oder einen konkreten Kopplungsterm, der Feld- und Familiendarstellung aufeinander bezieht. Der Vektor w führt genau dieses neue Datum ein.

## Rückwirkung auf die Zustandswahl

Bei gleichen Beträgen der Kopplungen hängt die nichttriviale Eigenmasse in diesem Rang-eins-Modell von wᵀw = y_S² E² ab. Für festes S ist E² = S(X+1)/2. Damit hängen die Fermionmassen im Ansatz tatsächlich vom selben Hintergrund X ab, der im ersten Versuch variiert wurde. Eine Massenabhängigkeit von X ist eine Voraussetzung für fermionische Rückwirkung. Sie bestimmt die freie Energie des Hintergrunds noch nicht. Die von den angenommenen Symmetrien zugelassenen Energieterme aX und cX² können den stationären Punkt weiterhin verschieben, bei gleicher Familienauslese als Funktion von X. Eine Festlegung des Registerwerts verlangt innerhalb dieser Route eine zusätzliche Beziehung für die Hintergrundenergie.

## Rechenkontrolle

Python wertet drei Kopplungsverhältnisse aus. Wolfram prüft Projektor, Eigenvektor, Faktorisierung der Differenz zu H9, die Spektrallücke, den schweren Block und den Kommutanten exakt. Die Warnung Solve::svars meldet beim Kommutanten die freie Diagonalkomponente. Das Resultat gibt alle drei unabhängigen Einschränkungen an. Nullvektoren und Nullmatrizen sind symbolische Residuen. Das abschließende Null ist der Rückgabewert von Print. Der Aufbau ist ein algebraisches Massenmodell ohne Quantenschaltung oder Bandsteuerung.
