# Ergebnis H294 (k511): Auch eine Mischung der Richtungsphase gibt φ nicht. Im Im-Sektor ist sie exakt unmöglich: Das Lepton-Spektrum ist ein Eckpunkt

Stand 29.11.2026. Vorab-Notiz: `Vorab_H294_Richtung_Mischung.md` (Commit dd144d4, vor der Rechnung). Anlass: offene Frage aus H292, vom
Autor am 29.11.2026, 20:50 Uhr gewählt („ja bitte prüfen“), mit β_sym als Wahrscheinlichkeit. Bezug: OP3. **Teil T war nicht blind,
Teile A und B waren blind** (bis auf das Baum-Paar aus T3), **Teil R ist Bericht**. **Nachträglich** (Skript `k511c`, nach dem ersten
Lauf gestellt) sind N1 bis N4, darunter der Satz über die Eckpunkte.

## Urteil
**Widerlegt** nach der vorab festgelegten Regel: K1 nur zum Teil erfüllt (T1 gilt; die Erwartung aus T2 war für den Im-Sektor falsch),
K2 nicht erfüllt, kein naher Kandidat mit kleiner Zufallserwartung.
- Kein Treffer in A (1656 Kandidaten), B1 (300 Paare), B2 (552) und B3 (300). β_sym als Wahrscheinlichkeit: kein Treffer.
- Nachträglich und exakt: Bei scharfem Kern kann **keine** Verteilung der Richtungsphase, gleich welche, die Massen der geladenen
  Leptonen als Mischung wiedergeben. Das Spektrum ist ein Eckpunkt der Menge aller Mischungen.
- φ bleibt Messzahl, OP3 bleibt offen, das Register bleibt unverändert, die Ruheregel gilt wieder.

## Aufbau in Kürze
Kern fest bei 45° (A = 1/√2). Richtungsphase δ mit Verteilung. Lesarten: M1 Feldmittel (nicht normiert); M2n± normierte Überlagerung
mit Amplituden √p, ±√q und M1n normiertes Mittel mit Wahrscheinlichkeiten (K = ⅔ von selbst); M3 Mischung der Massen. Lagen: Vielfache
von π/24 von −π/3 bis 2π/3. Gewichte: die 23 aus H292. Ziel: φ = 0,0395773 ± 1,56·10⁻⁶ und K = ⅔ ± 2σ_K.

## Befund

**T1 (nicht blind, bestätigt): Feldmittel.** K − ⅔ = −(1 − B²)/3 mit B = |⟨e^{iδ}⟩| (Wolfram symbolisch, Rest 0). Zwei Phasen dürfen
höchstens 0,32° auseinanderliegen. Ein unnormiertes Feldmittel scheidet aus.

**T2 (nicht blind): Die Mischung hängt nur an einer komplexen Zahl.** m_k = 1 + Re[c·e^{2πik/3}] mit c = √2⟨e^{iδ}⟩ + ½⟨e^{−2iδ}⟩ (Wolfram
symbolisch; Python 1000 Zufallsverteilungen, 2·10⁻¹⁵). **Die Folgerung der Vorab-Notiz war falsch:** Dort stand, es gebe eine
einparametrige Schar von Mischungen, die das Lepton-Spektrum exakt geben. Die Abzählung übersah, dass Gewichte zwischen 0 und 1 liegen
müssen. Für den Im-Sektor gibt es keine einzige (N2).

**A (blind): normierte Überlagerung, erste Lage π/12.**
- 1656 Kandidaten. Enges Fenster: 0. Weites Fenster (1 %): 1. λ_A = 0,020.
- Der eine nahe Kandidat: Gewicht 1 − β_sym² bei π/12, Rest bei π/24, normiertes Mittel (M1n): φ_eff = 0,0394804 (−0,24 %, 124σ
  neben x). Nötig wäre p = 0,69741; 1 − β_sym² = 0,69815. Zufallserwartung für einen Kandidaten im 1-%-Fenster: 0,4 nach der Dichte um
  x, 5,0 nach der Formel der Vorab-Notiz. Nicht auffällig. Ohne die Normierung verletzt derselbe Kandidat Koide um 237σ (N4).
- Die Bäume π/12 und π/6 mit Gegenvorzeichen (nicht blind, T3): nötig q = 0,017458 (Amplitudenverhältnis 0,13330). Kein Listengewicht
  liegt dort.
- Teilfrage β in A (720 Kandidaten): eng 0, weit 1 (der oben genannte).
- Rückwärts (Bericht): Für jede zweite Lage gibt es ein Gewicht, das φ_eff = x trifft (eine Gleichung, eine Unbekannte). Es liegt je
  nach Lage zwischen 0,70 und 0,998; am nächsten an Listenwerten: 1 − β_sym² (−0,11 %, Lage π/24), 15/16 (−0,18 %, Lage −π/8), 9/10
  (−0,30 %, Lage −π/24). Bei 57 Paaren aus Lage und Lesart und 23 Gewichten sind drei Abstände unter 0,5 % kein Befund.

**B (blind): Mischung der Massen, Im-Sektor.**

| Teil | Kandidaten | beide enge Fenster | beide weite Fenster | bester |
|---|---|---|---|---|
| B1 Sehnentest (Gewicht frei) | 300 | 0 | 0 | π/24 und π/12, p = 0,352: φ_eff = 0,0552, K = 0,6494 |
| B2 Gewicht fest | 552 | 0 | 0 | π/24, p = (1 + β_sym)/2 am Baum: φ_eff = 0,03946 (−0,29 %), K = 0,6496 |
| B3 gleichverteilt | 300 | 0 | 0 | [−π/24, 5π/24]: φ_eff = 0,03966, K = 0,5609 |

- In B2 und B3 liegt kein Kandidat auch nur im weiten K-Fenster. In B1 liegen 40 im K-Fenster; das sind die Paare, bei denen das
  beste Gewicht am Rand liegt (p = 0 oder 1, also keine Mischung) und φ_eff ein Rasterwert ist.
- Teilfrage β in B2 (240 Kandidaten): kein Treffer; der beste ist der oben genannte mit K = 0,6496 (3360 σ_K neben ⅔).
- Rückwärts (Bericht): Mit erster Lage am Baum hat c = c* nur die Lösung p = 0, δ_b = δ*, in beiden Sektoren. Mit anderer erster Lage
  gibt es im Im-Sektor gar keine Lösung.

**N1 und N2 (nachträglich, exakt): Warum es im Im-Sektor keine Mischung gibt.**
- Alle Mischungen liegen im Dreieck m_k ≥ 0. Die Kurve c(δ) = √2e^{iδ} + ½e^{−2iδ} der reinen Phasen berührt jede Seite des Dreiecks
  zweimal, und zwar genau an den Im-Bäumen (δ = ±π/12 und die um 2π/3 gedrehten Punkte): Dort ist eine Wurzel null, m_k = a_k² hat eine
  doppelte Nullstelle (Wolfram: Wert und Ableitung 0).
- Die Krümmung der Kurve ist √2·cos 3δ (Wolfram symbolisch; allgemein 4A² − 2 + 2A cos 3δ). Für |δ| < π/6 ist die Kurve nach außen
  gewölbt, bei δ = π/6 hat sie einen Wendepunkt.
- Zusammen: Die Bögen |δ| ≤ π/12 sind Rand der konvexen Hülle (numerisch: Überstand über die Tangente 0 bis genau 15,0000°). **Jeder
  Punkt mit |δ| < π/12 ist ein Eckpunkt: Er lässt sich nicht als Mittel anderer Punkte schreiben.** Der Datenpunkt des Im-Sektors,
  δ* = 12,73°, liegt darin.
- Der Bereich δ ∈ [0, π/12] ist genau der Gültigkeitsbereich des Im-Sektors aus H245. In Worten: Das Spektrum der geladenen Leptonen
  ist rein. Es ist keine Mischung, weder aus zwei Phasen noch aus einer stetigen Verteilung.
- Am Rand (nachträglich, nicht gewertet): Der Wendepunkt liegt genau dann beim Re-Baum π/6, wenn A = 1/√2, also K = ⅔. Im-Baum und
  Re-Baum sind damit die zwei ausgezeichneten Punkte derselben Kurve: Berührpunkt mit „eine Masse null“ und Wendepunkt. Das ist eine
  andere Schreibweise der Baumlagen bei Kern 45°, keine Herleitung.

**N3 (nachträglich, Bericht): Re-Sektor.** Der Datenpunkt δ* = 27,73° liegt im Inneren der Hülle; Mischungen, die ihn exakt geben,
gibt es (eine Schar, in `k511c_out.txt`). Keine verbindet zwei Rasterlagen. Im Sehnentest liegen 2 von 300 Rasterpaaren in beiden weiten
Fenstern (π/8 mit π/6 bei p = 0,326; π/8 mit 5π/24 bei p = 0,694); nach 10⁵ Zufallspaaren sind 3,2 zu erwarten. Mit festen Gewichten ist
der nächste Kandidat ⅔ am Re-Baum und ⅓ am Symmetriepunkt π/8: φ_eff = 0,04025 (+1,7 %), K = 0,6674. Das ist unauffällig, und es hilft
nicht: Der gemeinsame Versatz müsste im Im-Sektor aus derselben Quelle kommen, und dort ist eine Mischung ausgeschlossen.

## Warum es scheitert
- Für die Massen zählt nur die Zahl c. Die reinen Phasen des Im-Sektors liegen auf dem Rand dessen, was Mischungen erreichen können.
  Mischen führt immer nach innen, nie entlang des Randes.
- Das Feldmittel verkürzt die Richtung (B < 1) und verletzt Koide.
- Übrig bleibt nur die normierte Überlagerung. Sie ist eine Drehung mit einem freien Gewicht: Für jede zweite Lage gibt es ein passendes
  Gewicht, und keines davon ist ein Strukturwert, der sich vom Zufall abhebt.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zwei Werkzeuge):** T1; die Formel für c in T2; die Krümmung; die Berührung an den Im-Bäumen; daraus die
  Eckpunkt-Eigenschaft für |δ| < π/12 (Berührung und Krümmung symbolisch, die Hülle numerisch auf 10⁻⁹).
- **Blind bestätigt:** kein Treffer in A, B1, B2, B3; ebenso in der Teilfrage β.
- **Gesetzt:** Auslese aus H247 mit Kern bei 45°; die Lesarten der Mittelung; die Normierung in M2n und M1n; Raster π/24 und Gewichtsliste;
  die Bäume π/12 und π/6.
- **Gemessene Eingabe:** φ = 0,0395773; Lepton-Massen für σ_K.
- **Nicht blind:** T1 bis T3. **Falsch in der Vorab-Notiz:** die Schar aus T2 für den Im-Sektor.
- **Nachträglich:** N1 bis N4.

## Kontrollen
- Auslese am Datenpunkt: φ = 0,0395773, K = ⅔ (10⁻¹⁵).
- Python und Wolfram stimmen in T1, T2, N1, N2, elf Stichproben aus A, B1, B2, B3 und zwei Rückwärtslösungen überein.
- Wolfram-Warnungen: „Symbol::undefined2“ (freies Symbol in einer symbolischen Zeile) und „Minimize::ztest1“ (exakte Null nicht
  entscheidbar; numerisch 0). Kein Rechenfehler; in `k511b_out.txt` vermerkt.

## Grenzen
- Die Eckpunkt-Aussage gilt für die Auslese aus H247 mit Kern genau bei 45°. Nach H292 darf der Kern höchstens 0,3° abweichen; das
  ändert an der Lage des Datenpunkts auf dem gewölbten Bogen nichts.
- Sie betrifft Mischungen der Massen. Überlagerungen auf Amplitudenebene sind nicht ausgeschlossen, sondern unbestimmt: Jede normierte
  Überlagerung ist wieder eine reine Phase.
- Raster und Gewichtsliste sind eine Auswahl.

## Werkzeugwahl
Python (numpy, scipy) für Kandidaten, Sehnentest, Zufallserwartung, Rückwärtssuche und die Hülle (`k511_test_h294.py`,
`k511c_nachtrag.py`). Wolfram Language für T1, T2, N1, N2 symbolisch und Stichproben (`k511b_gegenprobe.wl`, zwei Aufrufe über den
Wolfram-Dienst). Qiskit nicht eingesetzt (keine Schaltung). HDL-Vergleich nicht einschlägig. QAM-Lese-Server nicht verfügbar.

## Folge (wie vorab festgelegt)
Kein Treffer: φ bleibt Messzahl, die Ruheregel gilt wieder; Register unverändert; OP3 offen; keine Companion-Runde.

## Stand der Idee „Wahrscheinlichkeit“ nach H292 und H294
| Was ist unscharf? | Lesart | Ergebnis |
|---|---|---|
| Kern | Überlagerung oder Mischung | Koide erlaubt höchstens 0,32° bzw. 0,08° (H292) |
| Richtung | Feldmittel | Koide erlaubt höchstens 0,32° zwischen zwei Phasen (T1) |
| Richtung | Mischung der Massen | im Im-Sektor exakt unmöglich, Eckpunkt (N2) |
| Richtung | normierte Überlagerung | möglich, aber gleichbedeutend mit einer Drehung; das Gewicht ist frei und trifft keinen Strukturwert |

Beide Tests zusammen sagen: Kern und Richtung der geladenen Leptonen sind scharf. φ ist keine Unschärfe, sondern ein fester Drehwinkel.
Empfehlung: φ ruhen lassen, solange keine Idee dazukommt, die nicht nur von φ abhängt.

## Nummern
Vergeben: H294, k511 (k511, k511b, k511c). H293/k510 gehören dem Parallel-Thread. Nächste frei: H295, k512 (vor Vergabe gegen `main`
und offene Zweige prüfen).
