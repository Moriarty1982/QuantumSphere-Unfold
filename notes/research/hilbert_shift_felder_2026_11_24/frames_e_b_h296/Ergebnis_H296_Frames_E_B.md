# Ergebnis H296 (k513): β_sym ist das Verhältnis |B|/|E|, das M sieht. Keine Invariante legt es fest, und „u² = 0“ heißt „der Übergang wird vom Feld des Lichtpunkts erzeugt“

Stand 29.11.2026. Vorab-Notiz: `Vorab_H296_Frames_E_B.md` (Commit 6635b0b, vor der Rechnung). Anlass: Frage und Idee des Autors vom
29.11.2026 („Wieso sollte ein Zustand in einem Frame anders gelesen werden als in einem anderen?“; „Die Frames sind ja erstmal elektrisch
bzw. magnetisch dominant.“). **Überwiegend nicht blind:** Das Wörterbuch und die meisten Zahlen standen vorab auf Papier. Blind waren zehn
Gleichungen der Liste B (Erzeuger = Zustand von M oder T mit den Normierungen NE, NI und der Tiefe 1).

## Urteil
**Trägt teilweise** (wie vorab erwartet). K1 ist erfüllt, K2 nicht.
- Die Lesart des Autors ist mit r70 verträglich und gibt dieselben Zahlen. β_sym ist darin exakt das Verhältnis |B|/|E|, das M sieht.
- Keine Feldinvariante legt dieses Verhältnis fest. Das ist ein Satz, kein Suchergebnis.
- „u² = 0 ist ein Nullfeld“ gilt exakt, ist aber eine weitere Umbenennung der Setzung (die fünfte) und zählt nicht als Treffer.
- Kein Kandidat außer dieser Umbenennung liegt im Fenster der W-Masse.
- Das Register bleibt beim Zählpostulat, OP1 bleibt offen.

## Antwort auf die Fragen des Autors
1. **Warum liest ein Frame denselben Zustand anders?** Weil das Verhältnis von E zu B vom Beobachter abhängt, die Invarianten
   s = E² − B² + 2i E·B aber nicht. Ein Beobachter, der sich mit der Geschwindigkeit v quer durch ein reines E-Feld bewegt, sieht
   |B|/|E| = v (exakt).
2. **Sind die Frames elektrisch bzw. magnetisch dominant?** Ja, in der Lesart mit der Achse b_S. Dann ist R das reine E-Feld, M derselbe
   Zustand für einen Beobachter mit der Geschwindigkeit β_sym, P das Nullfeld, T das magnetische Gegenstück (|E|/|B| = β_sym) und der
   Gegenpol das reine B-Feld. R und M haben dasselbe s. Sie sind ein Zustand und zwei Beobachter.
3. **Welche Invariante legt β_sym fest?** Keine. Was zwischen R und M gleich bleibt, kann den Unterschied zwischen ihnen nicht festlegen.
   OP1 lautet in dieser Sprache: Warum bewegt sich M mit 0,5494 c gegen das Ruhesystem des Feldes?

## Befund

**A1 Der Feldtensor ist ein Erzeuger der Wandalgebra (exakt).** E erzeugt Schübe, B Drehungen. In der Spinorform f = ½(E + iB)·σ gilt
f² = ¼ s. Mit B längs z und E in der Ebene ist das die Wandalgebra aus H276: i ↔ B, (j, k) ↔ E, u² = ¼(E² − B²). Das Maß Q = −u² aus H286
ist ¼(B² − E²). Die drei Arten von Wänden sind die drei Arten von Feldern:

| Wand (H276) | Feld | Frame mit diesem Feld |
|---|---|---|
| Spiegel, u² > 0 | elektrisch dominiert | R, M |
| Null-Einheit, u² = 0 | Nullfeld, E ⊥ B und \|E\| = \|B\| | P |
| Verdrehung, u² < 0 | magnetisch dominiert | T, Gegenpol |

**A2 Die Feldregel ist die Bewegungsgleichung einer Ladung (exakt).** dU/dτ = F U für die Vierergeschwindigkeit ist in Spinorform
ψ′ = f ψ, also die Feldregel aus k253. Im Nullfeld ist die Spinorlösung exakt linear (1 + f τ) und U(τ) = (1 + τ²/2, τ²/2, τ, 0). Die
Quergröße γ v_quer wächst genau linear mit der Tiefe. Das ist in der Standardphysik die Erhaltung des kanonischen Querimpulses in einer
ebenen Welle.

**A3 Die Frames auf der Achse b_S.** Die Dualitätsdrehung um 45° führt die Lagen aus r70.1(c) (Achse b_C) in die Lesart des Autors über.
Alle Zahlen bleiben gleich:

| Frame | Feld | \|B\|/\|E\| | Energieanteil von E |
|---|---|---|---|
| R | reines E-Feld | 0 | 100 % |
| M | E ⊥ B | β_sym = 0,549406 | 76,81 % (= 1/(1 + x), das Portgewicht) |
| P | Nullfeld | 1 | 50 % |
| T | E ⊥ B | 1/β_sym = 1,820149 | 23,19 % |

Die Portgewichte 1 : x aus Konvention F sind hier die Energieanteile von E und B. Weiter gilt γ_L = u_M/u_R bei festem s. Gleichwertig:
γ_L ist die Energiedichte geteilt durch den Betrag der Lagrange-Dichte. Der fließende Anteil ist b_3 = 2β/(1 + β²) = 0,844041.

**A4 Invarianten.** Ein Schub lässt s fest und führt von R nach M, erreicht P aber für keine endliche Rapidität. T hat s < 0 und ist von R
aus mit keiner Lorentz-Transformation erreichbar. Dorthin führt nur die Dualitätsdrehung, die s dreht (s ↦ e^(−2iα) s). Die Frame-Leiter
besteht also aus zwei verschiedenen Schritten: R → M ist ein Wechsel des Beobachters, M → T ein Wechsel des Zustands.

**A5 Der Erzeuger als Frame-Zustand.** Die Algebra aus H285 wirkt auf t = |B|/|E| als t′ = (a + b) + (a − b) t², mit a für die
Dualitätsdrehung und b für den Schub. Liest man den Erzeuger nach A1 selbst als Feld (B = a, E = b), so hat er eine eigene Höhe τ = a/b.
Der reine Schub ist das Feld von R, die reine Drehung das Feld des Gegenpols, und der Null-Fluss ist das Feld von P.
**Umbenennung:** „u² = 0 an der Wand zu M“ heißt hier „der Übergang von R nach M wird vom Feld des Lichtpunkts erzeugt“. Begründet ist die
Setzung damit nicht.

**B Kandidaten (K2, nicht erfüllt).** Erzeuger = Feldzustand eines Frames, drei Normierungen, zwei Tiefen.

| Erzeuger | NA, Tiefe p₀ | NE, Tiefe p₀ | NI, Tiefe p₀ | Tiefe 1 |
|---|---|---|---|---|
| R (reiner Schub) | 0,5 | 0,5 | 0,5 | 0,761594 |
| M (selbstbezüglich) | 0,533076 | 0,747719 (blind) | keine Lösung (blind) | keine Lösung (blind) |
| P (Nullfeld) | **0,549306** (im Fenster; Umbenennung, zählt nicht) | 0,776836 | 1,098612 | 1; 1,414; 2 |
| T (selbstbezüglich) | 0,565187 | 0,790021 (blind) | keine Lösung (blind) | keine Lösung (blind) |
| Gegenpol (reine Drehung) | 0,612151 | 0,612151 | 0,612151 | 1,557408 |

Kein Kandidat mit einem anderen Erzeuger als P liegt im Fenster [0,549074; 0,549784]. Die zwei Kandidaten mit M oder T in [0,5; 0,6]
geben λ = 0,014; ein Treffer wäre also selten gewesen, es gab keinen.

**C1 Ladung im Nullfeld.** Bei der Tiefe p₀ = ½ ln 3 sind nur γ v_quer (Vektorparameter) und das Spinorverhältnis sinh(ζ/2)
(Spinorparameter) gleich der Tiefe. Die Geschwindigkeiten der Ladung liegen außerhalb: 0,494972 und 0,477297 (Vektorparameter),
0,781707 und 0,685145 (Spinorparameter). „Verhältnis = Tiefe“ ist also keine Aussage über eine Geschwindigkeit.

**C2 Gleiche Tiefenschritte.** Liegen R, M, P, T in gleichen Schritten, so folgt β = √2 − 1 = 0,414214 mit reiner Drehung (außerhalb,
bekannt aus H277).

**C3 Zählpostulat in dieser Sprache.** β_sym verlangt bei NA und Tiefe p₀ einen Erzeuger mit der eigenen Höhe τ = 1,003607
(B/A = +0,0018005), also 0,36 % magnetischer als das Nullfeld. Das ist eine Umrechnung, keine Herleitung. Fenster: B/A in
[−0,004204; +0,008640].

## Was die Rechnung zeigt
1. **Die Idee des Autors trägt als Lesart und macht die Frames anschaulich.** Sie wählt die Achse, die r70 offen gelassen hat. Die Zahlen
   ändern sich dadurch nicht.
2. **Sie spricht eher für den Bestand als für die Lorentz-Lesart ½ ln 3** (nachträgliche Lesart, nicht Teil des Urteils). Sind R und M ein
   Zustand für zwei Beobachter, dann ist der Übergang ein reiner Schub (Spiegel). M liegt dann bei der Rapidität ε = artanh β_sym = 0,6175,
   wie in r70, und die Tiefe p₀ gäbe ½. Der Null-Fluss mischt dagegen den Wechsel des Beobachters zu gleichen Teilen mit einem Wechsel des
   Zustands. Dafür gibt es in diesem Bild keinen Anlass.
3. **„Rapidität als Geschwindigkeit gelesen“ (H271) hat in der Bewegung einer Ladung kein Gegenstück.** Linear in der Tiefe ist der
   Querimpuls, nicht die Geschwindigkeit (C1).
4. **Die Frame-Leiter hat zwei Sorten von Schritten** (A4). Das war in H285 als „zwei Routen“ enthalten; neu ist die Zuordnung
   Schub = anderer Beobachter, Dualitätsdrehung = anderer Zustand.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| Feldtensor als Erzeuger, f² = ¼ s, u² = ¼(E² − B²), drei Typen | **hergeleitet** (exakt, zwei Werkzeuge; Standardphysik) |
| Feldregel = Lorentz-Kraft in Spinorform; Nullfeld gibt lineare Spinorlösung | **hergeleitet** |
| Auf der Achse b_S: \|B\|/\|E\| = β_sym für M, Portgewichte = Energieanteile, γ_L = u_M/u_R | **hergeleitet** (Identitäten aus r70 und x = β²) |
| Keine Funktion von s legt β fest; T ist von R aus nur mit der Dualitätsdrehung erreichbar | **hergeleitet** |
| Frames liegen auf der Achse b_S (elektrisch/magnetisch dominant) statt b_C | **gesetzt** (Lesart des Autors; in r70 offen, in K2.1 offene Modellentscheidung) |
| Der Erzeuger des Übergangs ist selbst ein Frame-Zustand | **gesetzt** (neu, nur für Liste B) |
| u² = 0, jetzt: „erzeugt vom Feld des Lichtpunkts“ | **gesetzt** (Umbenennung, unverändert ohne Grund) |
| Tiefe p₀ = ½ ln 3 an der Wand zu M | **gesetzt** (H288) |
| ½ ln 3 im Fenster | **nachträglich** (H271) |
| Punkt 2 oben (reiner Schub passt zum Bild) | **nachträglich**, Lesart |

## Bilanz der Setzungen (Regel in AGENTS.md)
- H284 bis H288 und H296: sechsmal „trägt teilweise“ zur selben Voraussetzung.
- Gesetzt bleibt u² = 0. Namen bisher: kleinste Verdrehung (H284), gleiche Gewichte (H285), Haftung (H286), Leck (H287), Feld des
  Lichtpunkts (H296).
- Hergeleitet kam hier dazu: was die Frames in der Sprache von E und B sind, und dass keine Invariante β_sym liefern kann.
- Die offene Wahl ist nicht gewandert. Neu sichtbar ist eine Weggabel, die bisher stillschweigend gewählt war: Ist der Schritt von R nach M
  ein Wechsel des Beobachters (reiner Schub, Bestand) oder ein gemischter Schritt (Null-Fluss, Lorentz-Lesart)?
- Das Ziel ½ ln 3 ist weiter selbst gesetzt.

## Weggabel für den Autor
Keine Fortsetzung ändert das Register.
1. **Strang „Grund für u² = 0“ anhalten** (Empfehlung, unverändert). Zwischen Zählpostulat (80,3615 GeV) und ½ ln 3 (80,3572 GeV)
   entscheidet eine W-Masse mit 1 bis 2 MeV Unsicherheit.
2. **Die Achse entscheiden.** Der Autor kann festlegen, dass Konvention F die Achse b_S meint (Frames elektrisch bzw. magnetisch
   dominant, Ports = Energieanteile von E und B). Dann wäre zu prüfen, was aus dem Kompensator ½(1 + σ_x) aus r04.1 wird; das wäre ein
   eigener kleiner Test und eine Companion-Runde.
3. **OP1 in der neuen Form angehen:** Warum bewegt sich M mit β_sym gegen das Ruhesystem des Feldes, gleichwertig warum ist die
   Energiedichte in M das γ_L-Fache der Invarianten? Dafür gibt es noch keinen Ansatz.

## Look-elsewhere
30 feste Zahlen, davon zehn blind. Im Fenster liegt eine, und sie zählte vorab nicht. Kein Parameter wurde auf das Fenster eingestellt.

## Folge (wie vorab festgelegt)
Register bleibt beim Zählpostulat. OP1 bleibt offen. Keine Companion-Runde aus diesem Thread. Die Achsenfrage aus r70 ist nicht entschieden.
Kurztext: `../null_fluss_h276/Kurzfassung_fuer_Artikel.md`, „Ergänzung H296“.

## Werkzeuge und Grenzen
- Python (`k513_test_h296.py`, `k513_out.txt`; numpy, scipy, mpmath 30 Stellen, sympy): reelle 2×2-Wandalgebra, 4×4-Erzeuger,
  Feldvektoren, Fixpunktsuche auf 4000 Stützstellen.
- Wolfram Language (`k513b_gegenprobe.wl`, `k513b_out.txt`): komplexe Spinorform, alle Identitäten mit symbolischem Rest 0, Fixpunkte mit
  25 Stellen auf anderem Gitter. Alle gemeinsamen Zahlen stimmen auf die gezeigten Stellen überein. Warnungen (Infinity::indet,
  NSum::nsnum aus der Zählsumme) stehen in der Ausgabedatei; sie ändern keinen Wert.
- **Berichtigungen, offen abgelegt:** Der erste Python-Lauf (`k513_out_lauf1_fehlerhaft.txt`) benutzte für den Schub auf (E, B) die
  Gegenrichtung und meldete in A5 einen Rest, damit formal „widerlegt“. Berichtigt wurden nur das Vorzeichen der Schubrichtung und eine
  sympy-Vereinfachung; alle Zahlen der Teile B und C sind in beiden Läufen gleich. Der erste Wolfram-Lauf hatte einen Namenskonflikt in A1
  und eine nicht greifende Ersetzung in A3 (im Skript und in der Ausgabedatei vermerkt).
- Die z-Werte hier rechnen nur mit dem Fehler von m_W (ohne den Anteil von m_Z, anders als k488); daher −0,13 und −0,69 statt −0,13 und
  −0,68.
- Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung, kein endlicher Such- oder Guard-Ablauf).
- Grenzen: nur Felder mit E ⊥ B oder E ∥ B (die Vertreter aus H285); Liste B ist eine feste Liste, keine Klassifikation; die Aussagen über
  Ladungen im Feld sind Standardphysik und hier nur nachgerechnet.

Vergeben: H296, k513. Nächste frei: H297, k514 (vor Vergabe gegen `main` und offene Zweige prüfen).
