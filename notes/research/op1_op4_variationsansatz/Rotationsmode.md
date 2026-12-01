# Räumliche Steifigkeit der gekoppelten Rotationsmode

30.11.2026. Fortsetzung von Maxwell_Wellen.md. Derselbe stationäre Maxwell-Uhrenfeld-Hintergrund mit D=1. Wir prüfen eine zusätzliche, auf den Uhrenraum projizierte Ableitung. Die gesamte Rechnung bleibt linear in den Wellenamplituden. Der neue Koeffizient ist als Modellwahl gesetzt.

## Symmetrie und Zusatzterm

Die Zwei-Ableitungs-Wirkung hat einen Kreis homogen stationärer Lösungen. Auf diesem Kreis drehen sich der räumliche Uhrenfeldgradient und das Magnetfeld gemeinsam um die elektrische Achse. Solange eine Änderung der algebraischen Wirkung diese Symmetrie und den stationären Kreis erhält, bleibt im statischen Wellensymbol entlang y der Tangentialvektor (k_x,0,−B) eine Nullrichtung. Die Rotation ist in diesem Kanal mit der gaußschen Nebenbedingung vereinbar. Das Ändern der bisherigen Koeffizienten allein kann auf dieser Art stationärem Hintergrund keine Rückstellkraft für die statische Tangente erzeugen.

Ein rotations- und shift-invarianter Term kann dagegen zwischen einer einheitlichen Rotation und einer räumlich variierenden Rotation unterscheiden. Inspiriert von der quartischen Dispersion in [Arkani-Hamed et al.](https://arxiv.org/abs/hep-th/0312099) wählen wir

    ΔL = −ℓ²/2 · [(g^{μν}−u^μu^ν) ∂_μ∂_νχ]²,   ℓ²>0.

In flacher Raumzeit verschwindet er auf dem konstanten Hintergrund. Seine linearisierte Wirkung ist räumlich in der momentanen Ruhbasis des Uhrenfelds. In der früheren Referenzbasis enthält die Projektion auch Frequenzanteile. Die Rechnung verwendet die effektive Theorie für |q|ℓ≪1 und verfolgt die mit dem Niederenergiezweig verbundenen Wurzeln. Zusätzliche Wurzeln der höheren Ableitung und eine Hochenergie-Vervollständigung werden hier nicht ausgewertet.

## Aufspaltung der Nullmode

Für Wellen entlang y ist q·u über die Zeitprojektion durch den Grundboost bestimmt. In der Referenzbasis fügt die Projektion dem bereits gaußreduzierten Symbol genau

    −(ℓ|q|)² (1 + k_x² c²/Y)² diag(1,0,0)

hinzu, wobei c=ω/|q|. Nur die Uhrenfeldamplitude ist betroffen. Der Rotationsvektor hat eine nichtverschwindende Komponente in dieser Amplitude. Normiert man ihn auf (1,0,−B/k_x) und eliminiert die beiden transversalen Maxwell-Amplituden in einer Umgebung von c=0, lautet der skalare Entwicklungsterm

    M_eff c² − (ℓ|q|)² + O(c⁴, (ℓ|q|)² c²).

Die lineare Potenz von c fehlt wegen der Spiegelung des Hintergrunds in y-Richtung. Schur-Entwicklung in Python und Wolfram gibt M_eff=8,97029259153877 und damit

    ω² = (ℓ²/M_eff) |q|⁴ + O(ℓ⁴|q|⁶).

Die zwei früher zusammenfallenden Wurzeln werden für jeden hinreichend kleinen, von null verschiedenen |q| reell aufgespalten. Der homogene Rotationsfreiheitsgrad bleibt erhalten. Bei ℓ|q|=0,03 ergibt sich c_soft≈0,01001565. Der Wert von ω²/(ℓ²|q|⁴) nähert sich für kleine Wellenzahlen dem positiven Grenzwert 0,11147908.

Die schnelle Mode entlang z bleibt für kleine |q| überlichtschnell in der lokalen Modellwirkung. Sie hat bei ℓ|q|=0,03 weiterhin c_fast≈1,66097438. Der Zusatz ist in der gaußreduzierten Gleichung von Ordnung (ℓ|q|)² und kann den Grenzwert einer einfachen schnellen Wurzel bei |q|→0 nicht ändern. Die geprüfte Änderung stabilisiert den flachen Kanal dispersiv. Eine vollständige räumliche Stabilität oder relativistische Ausbreitungsbedingung folgt daraus noch nicht.

## Kontrolle

Python verwendet die unabhängig differenzierte Wirkung aus maxwell_wellen.py. Die effektive Trägheit folgt aus der Nullprojektion mit Pseudoinverser und die Wurzeln aus Bisektion. Wolfram baut auf seiner separaten Amplitudenrechnung auf, entwickelt das skalare Schur-Komplement und prüft beide Zweige für drei Wellenzahlen bei hoher Präzision. Die abgelegte Ausgabe enthält auch die vorbereitende Wellenauswertung. Symbolische oder gerundete Nullen sind Prüfreste. Das abschließende Null ist der Rückgabewert von Print. Keine Messdaten oder Quantenschaltung. OP1 und OP4 bleiben offen.
