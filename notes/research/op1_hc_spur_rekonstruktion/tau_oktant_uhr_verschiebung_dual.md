# Gleich starke Uhr- und Verschiebungskopplungen

Für drei Achsenlabels sei U die zyklische Verschiebung und Z die diagonale Z₃-Phasenuhr. Die diskrete Fourier-Transformation F liefert F†UF=Z† in den verwendeten Vorzeichenkonventionen. Der Paarzyklus X=Σ_(i<j)(U_i U_j†+h.c.) geht daher unter Fourier in die Paaruhr Y=Σ_(i<j)(Z_i Z_j†+h.c.) über. Der Besetzungsterm |B|² ist 3I+Y. Er hat auf der ausgeglichenen neutralen Konfiguration Eigenwert 0 und auf den drei gleichachsigen Konfigurationen Eigenwert 9.

Mit gleich großen Koeffizienten von X und Y ist der Energieaufschlag also Δ=9 in Einheiten des Uhrterms. Der relative Vorzeichenvergleich im neutralen bosonischen Sektor ergibt:

| Paarzyklus | Gleichachsiger Anteil f | Dt | Tau-Masse in MeV | Abstand |
|---|---:|---:|---:|---:|
| +X | 0,2113248654 | 0,2008669982 | 1776,8164845 | −1,261 σ |
| −X | 0,0917517095 | 0,1886212428 | 1776,9224876 | −0,083 σ |

Die beiden Zeilen benutzen keine an Tau angepasste stetige Kopplungsstärke. Gleiche Beträge sind eine durch die Fourier-Konjugation motivierte Vergleichswahl. Die mit Tau verträgliche Gesamtform |B|²−X ist bis auf die Konstante 3 Fourier-ungerade auf dem gesamten Labelraum; die gleichsignierte Form ist dort Fourier-gerade. Die Fourier-Konjugation allein wählt die Minusform nicht. Die neutrale Sektorbedingung wurde bei der Massenauslese weiter vorausgesetzt und aus der Fourier-Konjugation nicht abgeleitet.

Die ersten symbolischen Kontrollen benutzten die falsche Orientierung von U für den Vergleich mit Z und eine ungebundene Variable im Besetzungsausdruck. Der gespeicherte Wolfram-Lauf behebt beide Punkte und bestätigt den Nullrest für Z† sowie die vier Besetzungswerte. Die Modellfamilie wurde nach Kenntnis der Tau-Abweichung untersucht. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
