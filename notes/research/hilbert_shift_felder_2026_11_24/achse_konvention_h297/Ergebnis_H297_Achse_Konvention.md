# Ergebnis H297 (k514): Die Konvention „Frames elektrisch bzw. magnetisch dominant“ legt den Dualitätsrahmen fest. Der Port der Frames ist dann ½(1 + T), nicht der Kompensator

Stand 29.11.2026. Vorab-Notiz: `Vorab_H297_Achse_Konvention.md` (Commit 6388512, vor der Rechnung). Anlass: Entscheidung des Autors vom
29.11.2026 („mach das“ auf Weggabel 2 aus H296). **Nicht blind:** lineare Algebra auf dem Dublett, vorab auf Papier. Teil N (dritter Weg
V3, Forderung des Hauptkorpus an J) ist ein **Nachtrag nach der Hauptrechnung** und stand nicht in der Vorab-Notiz.

## Urteil
**Trägt teilweise.** K1 und K2 sind erfüllt. K3 ist nur zur Hälfte erfüllt: Kein hergeleitetes Ergebnis widerspricht der Konvention, aber
es bleibt nicht bei Umbenennungen. Zwei Lesarten des Bestands verlieren unter V1 ihren Inhalt (Punkte 4 und 5 unten).
- Die Konvention lässt sich ohne Zahlenänderung umsetzen. Kein Wert des Registers bewegt sich.
- Sie ist keine neue Physik, sondern die Wahl des Dualitätsrahmens, die r07 offen gelassen hat („ob der Dualitätswinkel physikalisch ist
  oder eine Eichfreiheit, die festzulegen ist, wird hier nicht entschieden“).
- Nachträglich gefunden: Unter der Konvention tauscht J_B die Frames M und T wieder. Das ist die Eigenschaft, die der Hauptkorpus von J
  verlangt (r02.3) und die in r70 nicht galt.

## Befund

**A Was die Konvention erzwingt (K1 erfüllt, 38/38 Prüfungen).**

| | Frames auf b_S (Konvention) | Frames auf b_C (r70) |
|---|---|---|
| Gewichte 1 : x aus Konvention F liegen auf | den Ports von C_T = ½(1 + σ_z) = ½(1 + T) | den Ports von C_HC = ½(1 + σ_x) = ½(1 + J_B) |
| der jeweils andere Projektor zeigt | ½ : ½ für alle vier Frames | ½ : ½ für alle vier Frames |
| J_B (E ↔ B) | tauscht M und T, P fest, R ↦ Gegenpol | lässt alle vier fest |
| T (B ↦ −B) | lässt alle vier fest | tauscht M und T |
| D (z ↦ iz) | tauscht M und T | tauscht M und T |
| Parität (E ↦ −E) | lässt alle vier fest | tauscht M und T |

- C_T ist das Bild von C_HC unter der Dualitätsdrehung um 45° (im Skript α = −45°). Dieselbe Drehung führt J_B in T und T in −J_B über und
  lässt D fest.
- An den Frames auf b_S stimmen J_B und D in ihrer Wirkung auf den Zustand überein. Sie unterscheiden sich in der Richtung des
  Energieflusses E × B: J_B und T kehren sie um, D erhält sie.
- tr(G C_T) = E²: Der Port ist der Energieanteil des elektrischen Feldes (H296 A3).

**B V1: Der Port wechselt (K2 erfüllt, 22/22 Prüfungen).** Mit C_T an Stelle von C_HC gelten r04.3, r27.1(a) bis (c), r28.1(a) bis (c),
r70.1(b) bis (d) und r70.2(a) bis (d) mit denselben Zahlen: Überleben cos² α, ¾ bei π/6, n = 20; ein nicht selektiver Schritt bei π/6
führt R (jetzt das reine E-Feld) in den Hopf-Zustand (|b| = ½, Eigenwerte ¾ und ¼, 0,811 bit); Kickwinkel arctan β_sym = 28,7846° gibt
b_S = 1/γ_L = 0,536279 und Überleben 1/(1 + x) = 0,768140; Schub η quer zum reinen E-Feld gibt b_S = sech 2η, b_C = 0, b_3 = tanh 2η,
|B|/|E| = tanh η. Der Grund ist die Kovarianz unter der 45°-Drehung; die Rechnung bestätigt jede Formel einzeln.
Die Messschaltung aus r28.1 (gesteuertes W, zwei Qubits) wurde mit Qiskit als Dichtematrix nachgestellt: Ein Tachyon im Bezugszustand
(jetzt b_S = −1, reines B-Feld) misst ideal über **J_B** (D = 0), nicht über T und nicht über C = −1 (D = 1); als Bild des Systems gibt es
D = 0,50 über T und 0,87 über J_B. Gegenüber r28.1 sind J_B und T vertauscht, die Zahlen gleich.

**C V2: Der Kompensator bleibt Port der Frames, die Frames liegen auf b_S (5/5 Prüfungen).** Dieser Weg verliert Sätze: Alle vier Frames
haben auf C_HC die Gewichte ½ : ½. Ein nicht selektiver Schritt bei π/6 von R gibt |b| = 0,866 statt ½ (kein Hopf-Zustand); der zweite Weg
aus r70.2(d) endet bei |b_C| = 2β/(1 + x) = 0,844041 auf der anderen Achse statt bei 1/γ_L; ohne Drehung führt der Schritt R sofort in den
Lichtpunkt. Das Überleben des ersten selektiven Schritts ist ½(1 + sin 2α), nicht cos² α (die Erwartung der Vorab-Notiz „½“ gilt nur für
α → 0). **V2 scheidet aus.**

**N Nachtrag (k514c, 11/11 Prüfungen; Wolfram 10/10).**
- **V3 (nur die Namen drehen).** Nennt man den Inhalt des Kompensator-Ports elektrisch, E′ = (E + B)/√2, und den des Partner-Ports
  magnetisch, B′ = (E − B)/√2, so sind die Frames aus r70 genau die Frames aus H296: E′ ⊥ B′ und |B′|/|E′| = tan(θ/2) = β_sym bei M. r70
  und H296 beschreiben dieselben vier Zustände in zwei Dualitätsrahmen. Unter V3 bleibt r20 bis r28 und r70 Wort für Wort stehen; J_B wirkt
  in den neuen Namen als B′ ↦ −B′.
- **Forderung des Hauptkorpus.** r02.3 leitet J_B z = i z̄ daraus her, dass J eine Involution ist, die Materie und Tachyon tauscht
  (Theorem core, mit der Arbeitszuordnung r07: Materie s > 0, Tachyon s < 0). J_B schickt s nach −s̄, T schickt s nach s̄. Liegen die
  Frames auf b_S, tauscht J_B M und T; liegen sie auf b_C (r70, V3), lässt J_B beide fest. r28 hatte deshalb die Tachyon-Abbildung durch
  D ersetzt, und D ist auf dem Feld keine Involution (D² = −1). **Unter V1 gilt die Forderung an den Frames wieder, und die ursprüngliche
  Formulierung aus r22 („T ist das J_B-Bild“) stimmt wörtlich.**
- **Was der Kompensator unter V1 tut.** An jedem der vier Frames behält C_HC die Hälfte des Inhalts; der behaltene Teil liegt bei
  b_C = +1 (E = B), der entfernte bei b_C = −1. Der Kompensator bildet den unter J_B geraden Teil, also das, was M und T gemeinsam haben.
  Das passt zu r02.4 („erzeugt den Wert 0 der Materie-Tachyon-Koordinate, kein Nullfeld“).

## Liste der Umdeutungen unter V1

| Aussage des Bestands | unter V1 |
|---|---|
| r04.2(a), r07, K2.1: Materie b_S > 0, Tachyon b_S < 0, Licht in der Mitte | unverändert; jetzt dieselbe Achse wie die Frames |
| r04.3: Interferometer misst b längs der Referenzphase | unverändert; der Port der Frames ist φ = π/2 statt φ = 0 |
| r22 Konvention F: Gewichte 1 : x, x ↦ 1/x, P bei b = 0 | Zahlen unverändert; „compensator port holding p₊“ wird „Port von ½(1 + T), Energieanteil von E“ |
| r21, r22, r27: „T ist das J_B-Bild“ | gilt an den Frames wieder wörtlich |
| r28 (Korrektur): Tachyon-Abbildung ist D, J_B lässt die Ports fest | der Satz über C_HC bleibt wahr; die Ports von C_T tauschen J_B und D beide. Die Korrektur wird an den Frames unnötig |
| r27.1(a): C5-Faktor ¾ als selektiver Schritt | Algebra gleich, gehört zum Kompensator C_HC |
| r27.1(b), (c): Hopf-Zustand, Kickwinkel, Fluss zum Lichtpunkt | Zahlen unverändert, aber mit C_T (Verlust der Phase zwischen E und B) |
| **r27, Lesart „die Dynamik verbindet drei Ergebnisse“** | **verliert Inhalt:** C5-Schritt (C_HC) und Schritt von R zum Hopf-Zustand (C_T) sind zwei Projektoren, 45° auseinander |
| r28.1(a): Tachyon misst ideal über T | dreht sich um: ideal über J_B |
| r28.1(b): D = 0,50 über J_B, 0,87 über T | vertauscht |
| r28.1(c): Teiltausch | unverändert |
| **v4.10.0-r20.4, r21.1: C5_M „liest der Materie-Frame“, C5_T „liest der Tachyon-Frame“** | **verliert Inhalt:** Für alle vier Frames ist C5_M = C5_T = ½. Die Anteile heißen dann „J_B-gerade“ und „J_B-ungerade“; die Sätze über ½(1 ± b_C) bleiben |
| r69.4: „ein Frame ist die Verteilung eines Zustands auf die Ports des Kompensators“ | Ports von ½(1 + T) statt des Kompensators |
| r70.1(a), r70.3, r66, r24 | unverändert |
| r70.1(b), (c): Lage der Frames | Meridian b_S; R reines E-Feld statt E = B; die Winkel 0°, 57,57°, 90°, 122,43° bleiben Winkel vom Pol, sind aber nicht mehr der Winkel zwischen E und B (E ⊥ B, \|B\|/\|E\| = 0, β, 1, 1/β) |
| r70.1(d) | neu: D und J_B tauschen M und T, T lässt alle vier fest |
| r70.2 | bleibt als Satz über C_HC; für die Frames gilt derselbe Satz mit C_T und b_S |
| Parität | neu: Die Frames sind einzeln paritätsinvariant; auf b_C waren M und T Paritätsbilder |
| H296 | wird zur Lesart der Konvention |

## Was die Rechnung zeigt
1. **Die Konvention ist die Festlegung des Dualitätsrahmens.** Die freie Maxwell-Theorie kennt den Rahmen nicht; r07.1 ordnet Materie dem
   Winkel 0 und Tachyon dem Winkel π/2 zu. Die Frames aus r70 lagen bei ±π/4, also zwischen den Sektoren. Die Konvention stellt M auf 0
   und T auf π/2.
2. **V2 scheidet aus** (verliert r27.1(b) und r70.2(d)).
3. **V1 und V3 sind dieselbe Mathematik in zwei Buchführungen.** Sie unterscheiden sich darin, welche Aussage umgedeutet wird.
4. **V1 kostet zwei Lesarten:** die Typung der C5-Anteile nach Frames (r20.4, r21.1) und die Verbindung von C5-Schritt und Frame-Schritt in
   r27. Beide waren als Lesarten geführt (r21 „bedingt durch die Lesart von r10“), keine ist ein hergeleiteter Satz.
5. **V3 kostet die Forderung des Hauptkorpus an den Frames** (J tauscht Materie und Tachyon) und lässt die Arbeitszuordnung r07 neben den
   Frames stehen, wie bisher mit der Korrektur aus r28.
6. **Empfehlung: V1.** Sie folgt dem Hauptkorpus (r02.3, r07) und macht r28s Ersatz von J_B durch D an den Frames unnötig. Der Preis ist
   benannt und betrifft nur Lesarten.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| Teil A (Gewichte, Wirkung von J_B, T, D, Parität; C_T = gedrehter C_HC) | **hergeleitet** (exakt, zwei Werkzeuge) |
| Übertragung der Sätze r04.3, r27.1, r28.1, r70.1, r70.2 auf C_T mit gleichen Zahlen | **hergeleitet** (Kovarianz; einzeln nachgerechnet, r28.1 zusätzlich als Schaltung in Qiskit) |
| V2 verliert r27.1(b) und r70.2(d) | **hergeleitet** |
| Frames liegen auf der Achse b_S (elektrisch/magnetisch dominant) | **gesetzt** (Entscheidung des Autors vom 29.11.2026; Wahl des Dualitätsrahmens) |
| V1 als Umsetzung (Port der Frames ist ½(1 + T)) | **gesetzt** (Arbeitsumsetzung, umkehrbar; Wahl zwischen V1 und V3 liegt beim Autor) |
| Wörterbuch z = E + iB (Lesart B, r06) und Arbeitszuordnung r07 | **gesetzt** (Bestand, unverändert) |
| V3 und „J_B tauscht M und T wieder“ (Teil N) | **nachträglich** gefunden, nach der Hauptrechnung |
| β_sym, x, γ_L | Zählpostulat, unverändert; die Konvention legt keinen Wert fest |

## Bilanz der Setzungen (H296, H297)
- H296 hat die Achse als Lesart eingeführt, H297 sie als Konvention geprüft. Beide „trägt teilweise“, aber zu verschiedenen Fragen: H296
  zur Setzung u² = 0 (unverändert ohne Grund), H297 zur Verträglichkeit der Achse.
- Gesetzt kam dazu: die Achse (Autor) und V1 (Arbeitsumsetzung). Hergeleitet kam dazu: was die Achse erzwingt und was sie kostet.
- Die offene Wahl ist gewandert: von „welche Achse meint Konvention F“ (r70, offen) zu „V1 oder V3“ (welche Aussage umgedeutet wird).
- Das Ziel ist hier keine Zahl. OP1 (Wert von β_sym) ist von der Konvention nicht berührt.

## Weggabel für den Autor
1. **V1 bestätigen** (Empfehlung): Port der Frames ist ½(1 + T); Kompensator bildet den gemeinsamen Teil von M und T.
2. **V3 wählen:** Kompensator bleibt Port der Frames, „elektrisch“ heißt der Inhalt des Kompensator-Ports. Dann bleibt r70 unverändert,
   und J lässt die Frames fest.
**Entscheidung des Autors (29.11.2026, 22:32 MEZ, nach Vorlage dieser Weggabel): V1.** Runde r83 hält V1 als Wahl des Autors fest (gesetzt, umkehrbar); ein späterer Wechsel zu V3 wäre eine kurze weitere Runde, keine Korrektur von Zahlen.

## Folge (wie vorab festgelegt)
Companion-Runde v4.10.0-r83 mit der Entscheidung des Autors, V1 als Arbeitsumsetzung, der Liste der Umdeutungen und den Sätzen aus H296.
Register von v5.7.0 unverändert. Keine Veröffentlichung, kein Zenodo-Schritt. Bestehende Runden bleiben, wie sie sind.

## Werkzeuge und Grenzen
- Python (`k514_test_h297.py`, `k514_out.txt`; numpy, sympy): 65 Prüfungen in den Teilen A bis C, alle bestanden.
- Qiskit 2.6.2 (`qiskit.quantum_info`, Dichtematrizen, Teilspur): die Zwei-Qubit-Schaltungen aus r28.1 (gesteuertes W, Teiltausch), im
  selben Skript.
- Wolfram Language (`k514b_gegenprobe.wl`, `k514b_out.txt`): andere Formulierung (komplexes Feld z = E + iB), exakt, 31 Prüfungen
  bestanden. Zwei Warnungen des Kernels sind in der Ausgabedatei vermerkt; sie ändern keinen Wert.
- Nachtrag: `k514c_nachtrag.py`, `k514c_out.txt`; `k514c_gegenprobe.wl`, `k514c_gegenprobe_out.txt`.
- **Berichtigungen, offen abgelegt:** Der erste Lauf von k514 (`k514_out_lauf1_fehlerhaft.txt`) und der erste Lauf von k514c
  (`k514c_out_lauf1_fehlerhaft.txt`) meldeten je einen FEHLER, weil sympy eine wahre Identität (sech(2 artanh β); tan²(θ/2)) nicht bis 0
  vereinfachte. Geändert wurde nur die Form der Prüfung; keine Zahl hat sich bewegt.
- HDL-Vergleich nicht einschlägig (kein RUN_TAPE, kein endlicher Such- oder Guard-Ablauf).
- Grenzen: Geprüft sind die genannten Sätze, keine vollständige Durchsicht aller Runden. Die Liste der Umdeutungen nennt die Fundstellen
  einer Suche nach „compensator port“, b_C und E = B in den Schichtdateien; weitere Stellen im Hauptkorpus sind möglich. Die Konvention
  setzt das Wörterbuch z = E + iB voraus (Lesart B).

Vergeben: H297, k514, Companion-Runde v4.10.0-r83. Nächste frei: H298, k515, r84 (vor Vergabe gegen `main` und offene Zweige prüfen).
