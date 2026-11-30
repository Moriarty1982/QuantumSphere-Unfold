# Rückwirkung des Leptonwinkels auf die Zustandswahl

30.11.2026. Analytische Erkundung nach dem Rang-eins-Ansatz aus Familienoperator.md. Reelles Zweifamilienmodell, homogene Hintergrundfelder. Wir unterscheiden im Modell die radiale Variation von der Winkelvariation. Der Winkel wird bei festgehaltenen Spektren variiert. Das ist eine gewählte Erweiterung, in der beide Komponenten des Hintergrundvektors dynamisch sein könnten.

## Gleiche Kopplung und die zweite Richtung

Ein echtes Familien-Dublett w mit kanonischer Metrik hat einen invarianten Rang-eins-Term ww†, der mit nur einem Koeffizienten an einen Familienoperator koppeln kann. Wird w zusätzlich als (B, √S) identifiziert, setzt diese Wahl beide Kopplungsbeträge gleich. Die Identifikation verlangt weiterhin, dass beide Feldgrößen gemeinsam als Dublett transformieren. Im Fall S > 0 kann diese Feldkoordinate lokal betrachtet werden. Eine Rotation, die B und √S mischt, ändert im Allgemeinen S. Die Lorentz-Transformationen in H296 halten S fest. Die Familienrotation ist damit als neue Transformation des Hintergrunds anzusetzen.

Im Ansatz, in dem beide Leptonoperatoren nur aus I und demselben Rang-eins-Projektor P(w) aufgebaut sind, teilen sie ihre Eigenrichtungen. Ihre Überlappungen sind 0 oder 1. Für einen nichttrivialen Mischungswinkel braucht dieser Ansatz zusätzlich die physikalische Elektronenrichtung, hier den unabhängig gegebenen Projektor Pₑ des geladenen Sektors. Die Aussage gilt für die beschriebene Projektoralgebra. Andere Familientensoren können sie erweitern.

H125 gibt eine Familien-su(2) auf einem Dublett. Die vorherigen Rechnungen k278 bis k281 zeigen an einem anderen Träger, wie zusätzliche Familienfelder Ausrichtungen ermöglichen oder entarten lassen. Die vorliegende Rechnung untersucht speziell die Rückwirkung der relativen Ausrichtung bei festen Spektren.

## Was die getrennten Spektren und der erste gemeinsame Beitrag liefern

Seien A und N die hermiteschen Matrizen der geladenen und neutralen Massenquadrate auf dem gemeinsamen linksseitigen Familienraum. Parametrisiere sie durch

    A = a_μ I + (aₑ−a_μ) Pₑ
    N = n₋ I + (n₊−n₋) P₂
    x = tr(Pₑ P₂) ∈ [0,1].

Bei gleichen Kopplungsbeträgen und w = (B, √S) gilt x = B²/E². Ein Vakuumbeitrag, der sich aus separaten Logdeterminanten oder beliebigen separaten Spektralfunktionen von A und N zusammensetzt, hängt bei festen Eigenwerten nicht von x ab. Dies folgt aus der Invarianz unter separater unitärer Konjugation.

Betrachte nun einen geladenen Strom mit familienuniversellem Vertex. Der Term mit zwei Vertices hat einen geladenen und einen neutralen Propagator auf derselben Schleife. Sein Familienfaktor besteht aus Ausdrücken tr[f(A)g(N)], wobei Impulse und Lorentzstrukturen in den Koeffizienten stecken. Im Zweifamilienraum ist jede Spektralfunktion wieder eine Linearkombination aus I und dem zugehörigen Projektor. Der gemischte Beitrag ist daher affin in x. Äquivalent addieren sich die vier Paarbeiträge mit Gewichten x oder 1−x. Das bleibt auch nach Summation oder Integration der Koeffizienten bei festen Eigenwerten so. Ein nichtverschwindender linearer Koeffizient bevorzugt einen Randwert. Bei verschwindendem Koeffizienten ist die Winkelrichtung flach. Ein isoliertes Minimum mit 0 < x < 1 kann dieser Beitrag alleine nicht erzeugen. Das Argument bestimmt weder die Größe noch das Vorzeichen des Koeffizienten.

## Welche Terme ein inneres Minimum erlauben

Für A und N selbst ist die Steigung der gemischten Spur (aₑ−a_μ)(n₊−n₋). Die wiederholte gemischte Spur erfüllt exakt

    tr[(AN)²] = tr(AN)² − 2 det(A) det(N).

Sie liefert damit ein Beispiel für ein Invariant mit nichtverschwindender quadratischer Winkelabhängigkeit bei einfachen Spektren. Daraus folgt noch kein bestimmter Diagrammbeitrag oder Koeffizient. Ein effektives Winkelpotential mit zusammengefassten Koeffizienten V(x) = const + kx + qx² hat bei q > 0 und −2q < k < 0 ein eindeutiges inneres Minimum x* = −k/(2q). Für x* = β_sym² aus dem Register müsste k/q ≈ −0,6036930 gelten. Diese Zahlenangabe ist eine Rückwärtsbedingung. Die einzelnen Terme der vorhandenen Wirkung wurden nicht als Quelle dieses Werts identifiziert.

## Grenzen und Rechenkontrolle

Wird S extern festgehalten und B verändert, ändert sich zusammen mit dem Winkel auch E² = S+B². Die Eigenwerte des Ansatzes können sich dann ändern. Das Resultat für die reine Winkelvariation schließt solche radialen Kräfte nicht aus. Diese Kopplung der Variationen müsste aus einer vollständigen Wirkung folgen. Die Erkundung behandelt weder drei Familien noch räumliche Stabilität oder einen vollständigen radiativen Beitrag.

Python wertet die Spuren an fünf Winkeln für ein illustratives Spektrum aus. Wolfram prüft Projektor, Spektralinvarianz, gemischte Spuren und Stationarität exakt. Die Nullausgaben sind Residuen. Das abschließende Null ist der Rückgabewert von Print. Der Aufbau verwendet keine Quantenschaltung und keine QAM-Steuerung.
