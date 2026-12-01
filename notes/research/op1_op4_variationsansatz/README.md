# Zustandswahl und Leptonmischung aus einem gemeinsamen Feld

Die folgenden Notizen führen den Ansatz bis zum endlichen Seesaw-Matching. Die Zielwerte stammen aus dem bestehenden Vorhersageregister. Die Rechenreihe ist eine Erkundung mit kalibrierten Kopplungen.

- [Feldinvariante und Familienoperator](Familienoperator.md)
- [Rückwirkung des Leptonwinkels](Winkelbindung.md)
- [Kalibrierter Referenzfall](Referenzfall.md)
- [Landau-Potential und Seesaw-Auslese](Landau_Seesaw.md)
- [Zwei Flavons und gemeinsames Vakuum](Zwei_Flavons.md)
- [Selektiver schwerer Vermittler](Vermittlerskalar.md)
- [Radiativer Lauf der Yukawa-Kopplungen](Yukawa_Lauf.md)
- [Lauf über die Seesaw-Schwelle](Seesaw_Schwelle.md)
- [Endlicher Ein-Schleifen-Beitrag am Matchingpunkt](Endliches_Matching.md)
- [Dynamischer Beobachterrahmen und Energie bei fester Ladung](Uhrenfeld.md)
- [Rückwirkung des Maxwell-Felds auf den relativen Versatz](Maxwell_Rueckwirkung.md)
- [Räumliche Wellen des Maxwell- und Beobachterfelds](Maxwell_Wellen.md)
- [Räumliche Steifigkeit der gekoppelten Rotationsmode](Rotationsmode.md)
- [Zwei-Ableitungs-Korrekturen am Lichtkegel](Lichtkegel_Korrektur.md)
- [Gemischte Suszeptibilitäten und langsame Wellen](Gemischte_Suszeptibilitaeten.md)
- [Lichtkegel-Zertifikat für alle Wellennormalen](Alle_Richtungen.md)
- [Feste Kopplungen und Grenzfall kleiner elektrischer Verschiebung](Feste_Kopplungen.md)
- [Zwei dynamische Zeitrichtungen ohne elektrischen Fluss](Zwei_Zeitfelder.md)
- [Kopplung der relativen Zeitrichtung an die Leptonfamilien](Rapiditaet_Familien.md)
- [Vierform-Vermittlung und radiative Verschiebung des Familienwinkels](Vierform_Familien.md)
- [Voller bosonischer Ein-Schleifen-Beitrag zur Ausrichtung](Bosonische_Winkelschleife.md)
- [Vertauschungsschutz des Seesaw-Kanals und Grenze der Familienauslese](Vertauschungsschutz.md)

30.11.2026. Analytische Erkundung im homogenen, transversalen Zweikanalansatz. Die Zielrelation H9 war bekannt. Keine Anpassung an Messdaten.

## Ausgangspunkte

- H296 (r83) identifiziert den Versatz mit dem Feldverhältnis im Materie-Frame und die Portgewichte mit den normierten E- und B-Energieanteilen.
- H122 (r54) findet das Minimum der Feldenergie beim Feldruhesystem, bis auf Boosts entlang der ausgezeichneten Achse. Hier betrachten wir die dazu transversale Richtung.
- W2 gibt dem Higgs-Dublett ein radiales Potential und enthält Yukawa-Konnektoren. Im angegebenen skalaren Potential ist die relative Beobachterbewegung keine dynamische Variable. H301/H302 begründen keine zusätzliche Higgs-Kopplung, die sie auswählen würde.
- Die Wurzelkarte führt den Einsatz von β in H9 als eigene Übersetzung. Die ältere HC-Lepton-Analyse lässt die physikalische Übertragung auf die Familienoperatoren offen. Die String-Brücke I1 berührt die Zählung und die Phase der geladenen Leptonen. Der dokumentierte Ansatz lässt den Versatz und die Familienmischung offen.

## Variation des relativen Zustands

Ein elektrisch dominierter Hintergrund mit E·B = 0 hat in seinem Feldruhesystem B = 0. Für eine transversale Beobachtergeschwindigkeit b gilt in Einheiten c = 1: b = |B|/|E|. Die von diesem Beobachter gemessene Energiedichte, geteilt durch diejenige bei b = 0, ist

    X(b) = (E²+B²)/(E²−B²) = (1+b²)/(1−b²),  0 ≤ b < 1.

Die Normierung ist auf den festgehaltenen Hintergrund mit E²−B² > 0 beschränkt. Wenn eine dynamische Materiekomponente die relative Bewegung tragen soll, ist X ein möglicher Kopplungsskalar: Seine unnormierte Zählergröße ist die Maxwell-Energiedichte im lokalen Materieruhesystem. Die auswertbare Größe ist dann eine Relativbewegung zweier physikalischer Systeme, keine Variation einer Koordinatenwahl.

Ein positiver linearer Energieterm in X wählt b = 0. Als reduzierte effektive Energie sei V = aX + cX² mit c > 0 zugelassen. Durch quadratische Ergänzung liegt das Minimum bei X = max(1, −a/(2c)). Für −a/(2c) > 1 entsteht ein nichttrivialer Betrag b mit b² = (X−1)/(X+1). Die Richtung ist in der Reduktion vorgegeben. Der Registerwert würde −a/(2c) = 1,864699580 verlangen. V legt b für gegebene Koeffizienten fest. Der Bestand bestimmt deren Verhältnis in diesem Ansatz nicht. Das Minimum ist eine Aussage über die homogene reduzierte Energie. Eine kovariante Wirkung mit materieller Rückwirkung und Stabilität gegen räumliche Störungen ist damit noch nicht konstruiert.

## Auslese aus demselben Zustand

Wir versuchen die direkte isometrische Übertragung des E/B-Kanalvektors (1,b)/sqrt(1+b²) in einen reellen Zwei-Familien-Unterraum. Der Elektronenvektor des geladenen Sektors wird dabei dem B-Kanal zugeordnet und die Neutrino-Eigenrichtung 2 dem übertragenen Kanalvektor. Das sind zusätzliche Annahmen. Der Überlapp der beiden Rang-eins-Projektoren ergibt

    |U_e2|² = b²/(1+b²).

Beim Registerwert sind das 0,231860292, gegenüber 0,301846513 aus H9. Für jedes b > 0 ist die Differenz b⁴/(1+b²) positiv. Ein Einheitswechsel beider Basen gemeinsam ändert den Überlapp nicht. Wenn der Elektronenvektor weiter dem zweiten Kanal entspricht, braucht H9 für die Neutrino-Eigenrichtung das Amplitudenverhältnis b/sqrt(1−b²) anstelle von b. Die direkte Übertragung liefert diese Umrechnung nicht.

In einer Feldtheorie ist |U_e2|² der Überlapp des linksseitigen geladenen Leptonprojektors mit dem Neutrino-Massenprojektor, in der gemeinsamen Basis der geladenen schwachen Ströme. Ein X-abhängiger Vielfacher der Einheitsmatrix, oder eine bloße Skalierung eines feststehenden Massenquadrats, kann dessen Eigenrichtungen nicht verändern, solange die betrachteten Eigenwerte isoliert bleiben und ihre Zuordnung erhalten bleibt. Benötigt wird ein begründeter Beitrag zur Familienmatrix, der deren Eigenrichtungen relativ zueinander ändert. Das reduzierte Potential für X liefert diesen Beitrag nicht.

## Ergebnis und Grenzen

Der Ansatz identifiziert zwei konkrete fehlende Ableitungen: das Verhältnis a/c in der reduzierten Energie und die relative Familienausrichtung in den Leptonoperatoren. Ein nichttrivialer Feldzustand ist mit der reduzierten Energie konstruierbar. Die unmittelbare E/B-Projektion ergibt eine andere Funktion als H9. Das Ergebnis gilt für diese direkte Kanalidentifikation. Andere Kopplungen und Zuordnungen bleiben möglich. Der Registerwert diente ausschließlich zur numerischen Einordnung.

Python wertet die Größen numerisch aus. Die Wolfram-Gegenprobe prüft die Ableitung, die quadratische Ergänzung, die Projektoreigenschaft und die Differenz exakt. Die gespeicherten Nullausgaben sind Residuen. Das abschließende Null ist der Rückgabewert von Print. Der Ansatz enthält keine Quantenschaltung und keinen QAM-Steuerungsablauf. Es wird keine Schließung eines OP oder Guards behauptet.
