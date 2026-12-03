# Erkundung · Kann ein gemeinsamer Vermittler die Tauschsumme für W liefern?

Die OP5-Sondenroute liefert eine Prüfsignatur für die Kopplung, die der Viertelphasenschritt W benötigt. Im angesetzten Dreisondenmodell würde eine Nullmode der geraden Sondenkombination den gewünschten Quotienten erzwingen. Der geprüfte OP5-Bestand liefert diese Nullmode bislang nicht. Die Sondenmessungen in dieser Notiz sind Modellrechnungen.

Die nach PR #626 wiederaufgenommene Feldsuche betrachtet den in der Viertelphasen-Erkundung konstruierten ganzzahligen Generator auf vier Hilfskernen. Die ersten beiden bilden das gemessene Paar, die letzten beiden das Referenzpaar. Für genau diesen Generator ist der Kreuzblock der Tauschkoeffizienten zwischen beiden Paaren M={{3,−3},{−1,−1}}. Gemeinsame Normierung und Vorzeichenwechsel der einzelnen Kopplungen am betrachteten Austauschkanal ändern den Rang nicht.

Ein einzelner Vermittlungsbeitrag der separablen Form Mᵢⱼ=λ gᵢhⱼ hat Rang höchstens eins, unabhängig von den Vorzeichen der vier Kopplungen. Der vorgegebene Block hat Rang zwei. Seine Zeilen sind proportional zu zwei verschiedenen Kombinationen der Referenz, der Differenz und der Summe. Um genau diese Tauschsumme auf diesem Weg zu gewinnen, braucht es mindestens zwei unabhängige separable Beiträge oder eine nichtseparable Kopplung.

Wolfram Language:

```wolfram
m={{3,-3},{-1,-1}};
{Det[m], MatrixRank[m], SingularValueList[m], FullSimplify[Norm[m,"Frobenius"]^2]}
```

```text
Out[1]= {-6, 2, {3*Sqrt[2], Sqrt[2]}, 20}
```

Die in H344 diskutierten Kandidaten H147 und r50/H120c spezifizieren keinen solchen Mehrkern-Tauschblock. H147 verwendet einen neutralen Skalar mit gleicher Kopplung an die vier Kopien. r50/H120c behandelt eine gerichtete Kopplung im OP5-Vergleichsmodell; eine Abbildung dieser Kopplung auf die vier Koide-Hilfskerne fehlt. Die Rangbedingung schließt genau die geprüfte Realisierung durch einen separablen Beitrag aus. Andere Generatoren mit derselben Zielprojektion bleiben offen. Die native Herleitung von W ist damit nicht erreicht. OP1 bleibt offen; kein Seed entfällt.

[Geprüfte Tauschsumme](Erkundung_HC_Viertelphase.md) · [Austauschkandidaten in H344](../../gedankenexperiment_proben_2026_11_26/zwei_arme_ablenkung_h344/Ergebnis_H344_Zwei_Arme_Ablenkung.md)
## Anschlussprüfung am OP5-Sondenexperiment

Der Zwei-Sonden-Zeuge setzt M=gσ_y im Sondenindex an und erhält den gemeinsamen Phasenstrom. Seine symmetrische Kreuzablesung ist Re(A†K^aB)/2. Der Rang vier der daraus gebauten Koframe ist kein Rangnachweis für den Vierkern-Tauschblock. Die Entwicklung ist exakt im Referenzsystem, erfüllt aber die selbstinduzierte Gleichung in keiner geprüften Umgebung des Keims. Der explizite B-Rest beginnt auf der Achse mit 544 i t² u.

Für eine diagnostische Übertragung wären zwei definierte Anregungen und zwei getrennte komplexe Ablesungen mit gemeinsamer Phasenreferenz nötig. Beim W-Zielblock prüft det M≠0 die Nichtseparierbarkeit. Der Kreuzquotient K=M₁₁M₂₂/(M₁₂M₂₁)=−1 prüft die relative Kreuzphase und ist unter nichtverschwindenden reinen Zeilen- und Spaltenfaktoren invariant. Er legt die beiden Kopplungsstärken nicht fest. Für den gewählten Tauschblock ist das Verhältnis der Singulärwerte 3:1. Eine rein reelle Kreuzablesung unterscheidet +i von −i nicht; eine um π/2 verschobene Referenz liest den fehlenden Imaginärteil aus. Vergleich mit der A-Port-Auswertung verlangt separat kalibrierten nichtseparablen Phasentransfer.

Wolfram-Ausgabe für Determinante, Singulärwerte, Kreuzquotient, Zeilen-/Spaltenreskalierung der Determinante und Quadratur:

```text
Out[1]= {-6, {3*Sqrt[2], Sqrt[2]}, -1, a*b*c*d*(w*x - y*z), {-y, y}}
```

[OP5-Zwei-Sonden-Entwicklung](../../../../analysis/OP5_Two_Probe_Exchange_Evolution.md) · [A-Port-Kreuzkontrast](../../op5_bifocal_response_2026_11_18/OP5_A_Kreuzkontrast_Aktorpruefung.md)
### Zwei getrennte Austauschkanäle im Sonden-Vergleich

Für den Zielblock M={{3,−3},{−1,−1}} führt die orthogonale Basis aus Differenz und Summe der beiden Referenzrichtungen auf M R=diag(3√2,−√2). Als Vergleichsgenerator wird auf einer gemeinsamen Zeitachse der hermitesche Blockoperator H={{0,M R},{(M R)ᵀ,0}} angesetzt. Die zwei orthogonalen Übertragungen erhalten Gesamtphase bzw. Norm im selben Sinn wie der lineare Zwei-Sonden-Zeuge. Bei t=π/(4√2) ergibt ihre Zeitentwicklung exakt den Bleibeblock diag(−1,1)/√2 und Übertragungsblock diag(−i,i)/√2. Beide Kanäle sind dann gleich stark geteilt, aber tragen entgegengesetzte transferierte Quadraturen. In der Umgebung von t=0 unterscheiden sich ihre Übertragungssteigungen um den Betrag 3. Beides sind vorgesehene Kontrollgrößen für den Vergleichsgenerator. Der Ansatz setzt die vier Sondenmoden, den Zielblock und die gemeinsame Zeitachse ein. Die vierfache Sondenabbildung auf Koide-Hilfskerne und die Selbstkonsistenz von Kopplung und Geometrie bleiben offen.

Wolfram-Ausgabe für M R, Hermitizitätsrest, Bleibeblock, Übertragungsblock und Unitaritätsrest:

```text
Out[1]= {{{3*Sqrt[2], 0}, {0, -Sqrt[2]}}, {{0, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}}, {{-(1/Sqrt[2]), 0}, {0, 1/Sqrt[2]}}, {{(-I)/Sqrt[2], 0}, {0, I/Sqrt[2]}}, {{0, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}}}
```
### Dritte Sonde und Rückwirkung auf die Kreuzablesung

Eine einzelne effektive dritte Mode, die ohne direkte Kreuzkopplung zwischen zwei Paaren vermittelt, erzeugt bei Elimination einen Term der Form M_eff(z)=u(z−ε)⁻¹v†. Sein Rang ist höchstens eins. Das gilt auch bei beliebigen komplexen Anschlusskoeffizienten u und v. Eine dritte Sonde mit mehreren unabhängig koppelnden Polarisationen oder ein zusätzlicher Direktpfad ist davon nicht erfasst.

Der in OP5 verwendete feste symmetrische Kreuzselektor entspricht auf einem Sondenpaar bis auf einen Faktor X=σ_x. Soll er auf dem ersten Paar festgehalten und durch einen hermiteschen Selektor S_R auf dem Referenzpaar ergänzt werden, ohne den Beitrag des Zielblocks zum Selektorkommutator zu ändern, müsste X M=M S_R gelten. Wegen det M≠0 ist S_R=M⁻¹ X M eindeutig. Dieser Kandidat ist genau dann hermitesch, wenn [X,M M†]=0. Beim W-Zielblock ist M M†=diag(18,2), und Wolfram gibt für den Kommutator {{0,−16},{16,0}} sowie für den Kandidaten {{−5/3,4/3},{−4/3,5/3}} aus. Damit scheitert die Forderung nach einem festen, operatorweise kompatiblen Kreuzselektor in dieser Zuordnung. OP5 kann weiterhin einen bewegten Selektor oder eine zustandsabhängige Kompensation der Koframe-Korrektur verwenden. Diese weicheren Bedingungen werden durch die Rechnung nicht ausgeschlossen.

[Native Kopplungsplätze und Selektorrückwirkung in OP5](../../../../analysis/OP5_Native_Exchange_And_Selector_Feedback.md)
### Untergrenze für Vermittlung ohne Rückterme auf derselben Seite

Zwei skalare Zwischenmoden reichen als Rangvoraussetzung für den Kreuzblock. Für eine rein vermittelte Korrektur am festen Spektralpunkt mit *beiden unveränderten Diagonalblöcken* gilt mehr. Die vollständige Korrektur H={{0,M},{M†,0}} hat bei invertierbarem 2×2-Kreuzblock Rang vier. Ein Schurterm V R V† über n Zwischenmoden hat Rang höchstens n. Daher braucht diese Variante mindestens vier Zwischenmoden, oder zusätzliche Direktterme, die den ungewollten Rückweg auf jeder Seite kompensieren. Wolfram liefert in der Summen-/Differenzbasis Determinante 36, Rang 4 und Eigenwerte ±3√2, ±√2. Die Signatur (2,2) erfordert in einer rein hermiteschen Resolventenroute mindestens zwei positive und zwei negative Beiträge. Konstruktiv lässt sich bei M in Diagonalform jeder der beiden Kanäle als Differenz der symmetrischen und antisymmetrischen Rang-eins-Projektoren auf die zwei Endpunkte schreiben. Das liefert die vier minimal benötigten Beiträge algebraisch. Weder ihre Feldherkunft noch Unverändertheit der gesamten Koframe folgen daraus. Der Ausschluss gilt nur für den strengeren rein vermittelten Ansatz ohne Diagonaländerungen.
### Frequenzsignatur der Kompensation

Für frequenzunabhängige hermitesche Zwischenmodendynamik A und feste Kopplung V gilt abseits der reellen Pole Σ(z)=V(zI−A)⁻¹V† und Σ′(z)=−V(zI−A)⁻²V†. Jede Diagonale zu einem gekoppelten Port fällt auf einem polfreien Intervall strikt. Auch ein konstanter direkter Gegenterm kann den Diagonalrückweg deshalb höchstens punktweise im selben Intervall aufheben. Das gilt unabhängig von der Anzahl der Zwischenmoden. Bei voller Zeilenrangkopplung ist die Ableitung negativ definit.

Für genau einen der entkoppelten W-Kanäle seien die Zwischenmoden bei −d,+d mit d>0 platziert und gleich stark an die symmetrische bzw. antisymmetrische Kombination der Endpunkte gekoppelt. Wolfram liefert Σ(z)=g²/(d²−z²) mal {{−z,d},{d,−z}}. Bei z=0 verschwindet der Diagonalrückweg; seine Ableitung ist −g²/d², während der Kreuzterm dort keine lineare Änderung hat. Das Verhältnis von Diagonal- zu Kreuzantwort ist −z/d. Das ist eine Prüfsignatur für diese Konstruktion bei einer kalibrierten Rückgewinnung der effektiven Antwort; sie gilt nicht direkt für beliebige unkorrigierte Sensorsignale. Frequenzabhängige Kopplungen oder andere dynamische Direktterme verlassen die Annahmen des Ausschlusses. Die Herkunft der benötigten Zwischenmoden aus OP5 und die native W-Herleitung bleiben offen.
### Symmetrische Frequenzpunkte als Rückwärtsprüfung

Im Modell mit einem Polpaar ±d, gleicher Stärke g² und beliebigen frequenzkonstanten Direktbeiträgen a₀ und b₀ seien A(z)=a₀−g²z/(d²−z²) und B(z)=b₀+g²d/(d²−z²) die phasenkalibrierte Diagonal- und Kreuzantwort nach Ausrichtung des Vorzeichens des Kanals. Für x>0 bilde A_o(x)=[A(x)−A(−x)]/2 und ΔB_e(x)=[B(x)+B(−x)]/2−B(0). Beide Direktbeiträge fallen heraus. Wolfram liefert exakt −x A_o(x)/ΔB_e(x)=d. Ein zweites Paar ±y liefert mit R=[ΔB_e(y)/y²]/[ΔB_e(x)/x²] die ausschließlich aus der Kreuzantwort gewonnene Kontrolle d²=(R y²−x²)/(R−1). Danach ergibt sich die vermittelte Stärke g²/d=ΔB_e(x)(d²−x²)/x². Die beiden ermittelten Kanalstärken lassen sich so ohne konstanten Direktanteil gegen 3:1 prüfen. Bei y,x nahe null oder sehr kleinen Kreuzdifferenzen ist die Rekonstruktion empfindlich; eine reale Anwendung muss Kontraste samt Unsicherheit und Phasenreferenz belegen. Das Verfahren ist eine Diagnose des symmetrischen Polpaarmodells und beweist weder dessen Eindeutigkeit unter anderen Modelleindrücken noch eine native OP5-Realisierung.
### Kontrolle bei affin driftendem Direktpfad

Ein linearer Direktterm in A kann den Ein-Punktepaar-Schätzer verschieben. Mit A(z)=a₀+a₁z−g²z/(d²−z²) und B(z)=b₀+b₁z+g²d/(d²−z²) bilde U(x)=[A(x)−A(−x)]/(2x) und V(x)=([B(x)+B(−x)]/2−B(0))/x². Für zwei verschiedene Radien x,y ergibt −[U(y)−U(x)]/[V(y)−V(x)] exakt d, sofern der Nenner nicht null ist. Ein dritter Radius macht die Radienunabhängigkeit prüfbar.

Exakte Wolfram-Kontrolle mit frei gewählten affinen Direkttermen A_D=7+5z, B_D=3−4z und den Radien 1/4, 1/2, 3/4: Die Ein-Polpaar-Kanäle (d,g²)=(2,6) und (2,2) ergeben auf beiden benachbarten Radienpaaren jeweils d=2. Ihre vermittelten Zentralstärken sind 3 und 1. Das Gegenbeispiel mit zwei Polpaaren (2,6) und (3,5) liefert 331/158 bzw. 1299/622 und ist daher im exakten Test inkonsistent. Übereinstimmung bei endlich vielen Radien beweist keine Eindeutigkeit. Diese Auswertung setzt phasenreferenzierte Signale und auflösbare Differenzen voraus.

```text
Out[1]= {{2, 2}, {2, 2}, {331/158, 1299/622}}
```
### Identifizierbarkeit bei gleichgerichteten symmetrischen Polpaaren

Für mehrere Polpaare ±d_j mit g_j²>0 und alle Messradien unter dem kleinsten d_j liefert der Schätzer aus x<y den gewichteten Mittelwert der d_j mit Gewichten g_j²/[d_j(d_j²−x²)(d_j²−y²)]. Beim Wechsel vom Radienpaar (x,y) zu (y,z) werden diese Gewichte bis auf einen gemeinsamen Faktor mit (d_j²−x²)/(d_j²−z²) multipliziert. Dieser Faktor fällt strikt mit d_j. Wolfram liefert für a<b die positive Differenz ((a−b)(−x²+z²))/((a−z²)(−b+z²)). Daher sinkt der Schätzer streng, sofern zwei verschiedene d_j mit positiven Gewichten vorhanden sind. Innerhalb genau dieser Klasse lässt Gleichheit nur einen gemeinsamen Polabstand zu; mehrere Beiträge mit demselben Abstand bleiben ununterscheidbar. Entgegengesetzt orientierte Kreuzbeiträge, komplexe Pole und höhergradiger Direktdrift fallen außerhalb dieser Aussage.

Lokaler Datenabgleich: Das A-Port-JSON enthält Ausgaben synthetischer Prüfungen. Die Lower-Data-Datei enthält räumliche Feldwerte eines Vergleichskeims. In den geprüften Ablagen liegt keine phasenreferenzierte Messreihe an Mitte und symmetrischen Frequenzpunkten für beide Kanäle vor.
### Direkter OP5-Tausch und eine gerade Zwischenmode

Der triadische Zwei-Sonden-Block im Companion enthält sowohl direkte Einträge T₁₂,T₂₁ als auch die Kopplungen der orthogonalen Komponente. In einer symmetrischen skalaren Reduktion sei der direkte Beitrag gσ_x. Eine einzelne unter Sondentausch gerade Zwischenmode mit Energie ε koppelt mit v an die normierte Summensonde. Ihr Schurterm verändert nur diese gerade Richtung. Wolfram liefert in der Summen-/Differenzbasis diag(g+v²/(z−ε),−g). Bei v²/(z−ε)=2g ergibt sich am gewählten Spektralpunkt der gewünschte signierte Zweikanalquotient (3g,−g). Die Tauschparität legt die getroffene Richtung fest, aber weder diese Resonanzbedingung noch das Verhältnis der Beträge. Die Gleichung ist ein effektiver Zweikanalblock auf den beiden Sonden. Sie liefert keine eigenständige Abbildung auf vier Koide-Hilfskerne und keine gemeinsame HC-Ablesung. Außerdem besitzt der Schurterm in der ursprünglichen Sondenbasis auch Diagonalelemente.

```text
Out[1]= {{{g + v^2/(-e + z), 0}, {0, -g}}, {{3*g, 0}, {0, -g}}}
```
### Arbeitspunkt als Eigenwert des gleich gekoppelten Dreikerns

Bei gleichen reellen Paarwechselwirkungen g≠0 und diagonalen Energien (0,0,ε), gemessen relativ zur gemeinsamen Energie der sichtbaren Sonden, ist H={{0,g,g},{g,0,g},{g,g,ε}}. Der ungerade Zweig hat Eigenwert −g. Bei ε=0 liefert die volle Dreieckssymmetrie die Eigenwerte 2g,−g,−g. Der Schur-Arbeitspunkt z=3g ist genau dann ein Eigenwert, wenn ε=2g, wie det(3g I−H)=8g²(2g−ε) zeigt. Die zugehörige Mode ist proportional zu (1,1,2), so dass zwei Drittel ihres Normquadrats in der dritten Sonde liegen. Es ist daher keine bloß schwach beigemischte Hilfsmode. Die Symmetrie der gleich gekoppelten Sonden bestimmt die benötigte relative Diagonalenergie nicht.

```text
Wolfram: Eigenwerte bei ε=0 {2*g,-g,-g}; Determinante bei z=3g 8*g^2*(-e+2*g); Eigenvektorrest bei ε=2g {0,0,0}.
```
### Nullmode als unabhängiges Kriterium für die Diagonalenergie

Im symmetrischen Dreisondenmodell mit g≠0 ist der gerade Block auf der Summensonde s und der dritten Sonde p gleich {{g,√2 g},{√2 g,ε}}. Bezogen auf die gemeinsame Diagonalenergie der sichtbaren Sonden erzwingt eine Nullmode in genau diesem Block ε=2g, da die Determinante g(ε−2g) ist. Dann kommt die gerade quadratische Form aus einem einzigen Quadrat g|s+√2 p|². Wolfram liefert Eigenwerte 3g und 0 und Nullrest auf (−√2,1). Der ungerade Eigenwert −g ist von diesem Schritt unabhängig. Im Quelltext werden Ω₁, Ω₂ und Ω_⊥ sowie direkte und dritte Kopplung als unterschiedliche Blöcke aufgeführt. Die geprüfte Blockgleichung legt keine Nullmode dieses geraden Sondenraums mit der benötigten Energiereferenz fest. Eine Eichnullrichtung oder eine Nullrichtung des Hauptsymbols wäre ohne explizite Abbildung kein Beleg dafür.
### Eichkern und invarianter Sondenblock

Im festen OP5-Vergleichsmodell bezeichnet ∂_ϑΨ einen Kern der linearisierten J-Blöcke beziehungsweise die zu fixierende Eichrichtung. Die Schließung [M₁₆,P_C7]=0 drückt dagegen eine Invarianz des ausgewählten Sektors aus. Keines dieser Kriterien ist die Nullwertbedingung auf dem geraden Sonden-Hamiltonoperator. Als Gegenmodell in der symmetrischen Dreisondenreduktion kommutiert der Projektor auf die unter Sondentausch geraden Zustände mit H für jedes ε. Wolfram liefert zugleich H(−1,−1,1)=(0,0,ε−2g). Bei ε=0 bleibt die gerade Ebene invariant, obwohl kein Eigenwert null ist. Ein Vergleich mit der tatsächlichen C7-Projektion oder der OP5-Eichrichtung erfordert eine Abbildung der Träger, die der geprüfte Bestand nicht liefert.

```text
Wolfram: Kommutator Nullmatrix; gesuchter Modenrest {0,0,e-2*g}; Eigenwerte für e=0 {2*g,-g,-g}.
```
