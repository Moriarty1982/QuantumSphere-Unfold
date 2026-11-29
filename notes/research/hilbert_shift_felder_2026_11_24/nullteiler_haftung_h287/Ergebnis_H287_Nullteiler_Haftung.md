# Ergebnis H287 (k504): Nullteiler des Turms sind keine Scherströmung, aber der Durchgang durch zwei Wände, die sich auslöschen, ist eine

Stand 29.11.2026. Vorab-Notiz: `Vorab_H287_Nullteiler_Haftung.md` (Commit 7343bce). Anlass: Weggabel 2 aus H286, vom Autor freigegeben.
**Teils blind:** Die Aussagen bis drei Wände und für die Sedenionen selbst standen vor der Rechnung fest (zum Teil schon in H277 und H284).
Blind waren die vier Wände mit Spiegel (Teil A) und die zusammengesetzten Erzeuger (Teil B).

## Berichtigung vorweg
Der Vorschlag in H286 („Haftung heißt, u ist Nullteiler; Nullteiler stehen im Turm“) hat eine Kontrolle aus H277 übersehen: Dort ist für den
Sedenion-Nullteiler e₁ + e₁₀ schon gezeigt, dass er keinen linearen Fluss gibt. In der einfachen Fassung war die Frage also schon verneint.
H287 bestätigt das und rechnet, was offen war.

## Urteil
**Trägt teilweise** nach der vorab festgelegten Regel (K1 und K2 erfüllt, K3 nicht). Die Erwartung war *widerlegt*; K2 ist blind anders
ausgegangen.
- Ein einzelner Nullteiler des Divisionsturms ist eine Drehung mit ruhendem Unterraum, keine Scherströmung.
- Der Durchgang durch zwei Wände x und y mit x·y = 0 ist in 𝕊 immer nilpotent, also eine Scherung. Er ist das Leck der fehlenden
  Assoziativität.
- Der Bestand gibt nicht vor, dass der Erzeuger der Wand zu M ein Nullteiler oder ein solcher Durchgang ist.
- Das Register bleibt beim Zählpostulat, OP1 bleibt offen.

## Befund

**A Einordnung über alle Vorzeichenfolgen (K1, erfüllt).**
- Zwei und drei Wände, alle 12 Muster, je 2000 bis 4000 imaginäre Proben: „L_u hat einen Kern“, u² = 0 und L_u² = 0 treffen stets zusammen
  zu (0 Ausnahmen). Wolfram zeigt L_u² = u² symbolisch für alle acht Muster bei drei Wänden. Ohne Spiegelwand gibt es keines der drei.
- Der Kern hat die halbe Dimension (Rang 2 von 4, Rang 4 von 8). In der 2×2-Darstellung ist das der Rang 1 aus H286.
- Vier Wände, alle verdreht (𝕊): 84 Basis-Nullteiler. L_x ist antisymmetrisch, Rang 12, Kern 4, Rang(L²) = 12. Die Eigenwerte sind 0
  (vierfach), ±i√2 (je vierfach) und ±2i (je zweifach) bei N(x) = 2. Der Fluss ist beschränkt (Norm 1). Das ist eine Drehung mit ruhendem
  Unterraum, wie eine Drehung im Raum um eine Achse: Haftung ohne Scherung. Kein Element von 𝕊 hat u² = 0.
- Vier Wände mit mindestens einem Spiegel (15 Muster, blind): u² = 0 gibt immer einen Kern und einen Jordan-Block zur 0, aber L_u² = 0 nur
  bei 28 bis 76 von 2112 Proben je Muster. Im Regelfall ist L_u nicht nilpotent: Beispiel im Muster (−,−,−,+) mit charakteristischem
  Polynom t⁸(8 + t⁴)², also Scherung, Drehung und exponentielles Wachstum zugleich. Die Gleichwertigkeit „Kern ⇔ Scherung“ endet bei drei
  Wänden, zusammen mit der Alternativität.
- Genauer als H286: Haftung im Sinn der Strömungslehre verlangt eine Ruhemenge der Kodimension 1 in der Darstellung, in der die Strömung
  läuft. Ein kleinerer Kern (Drehachse) genügt nicht.

**B Zusammengesetzte Erzeuger aus H239/H240 (K2, erfüllt; blind).** Für alle 336 geordneten Paare von Basis-Nullteilern mit x·y = 0:
- M = L_x L_y hat Rang 8, M² Rang 2, M³ = 0, Spur 0 (Python numerisch, Wolfram exakt für alle 336). Jordan-Blöcke zur 0: zwei der Größe 1,
  vier der Größe 2, zwei der Größe 3. Dasselbe gilt für L_y L_x, L_x R_y und R_y L_x.
- Weil (x·y)·z = 0 ist, ist M z = x·(y·z) der negative Assoziator. Die Scherung ist also genau das Leck aus k452 („bei vier Wänden geht
  Intensität verloren“), als Abbildung gelesen.
- Der Fluss ist exp(sM) = 1 + sM + s²M²/2: auf vier Blöcken linear in der Tiefe, auf zwei Blöcken quadratisch. Eine reine einfache
  Scherströmung ist es nicht.
- Nicht nilpotent sind [L_x, L_y], L_x + L_y, L_x − R_x und die Ableitung D_{x,y} (Rang gleich Rang des Quadrats).

**C Mit Projektor (Kontrolle, zählt als Annahme).** Der Projektor auf den Kern von L_x ist ein Polynom in L_x. L_z P und P L_z sind für 10
von 15 Basiseinheiten z nilpotent mit Quadrat 0. Das ist H277 G5 (i) im Turm: Mit Projektor entstehen Scherungen, die Regel mit Projektor
ist aber eine Annahme.

**D Was der Bestand vorgibt (K3, nicht erfüllt).**
- Eine Spiegelwand kommt im Bestand nur aus der stabilen Trennung (k449, g = +1). Der Divisionsturm verlangt an jeder Wand die Verdrehung
  (k452). Die Zwei-Wand-Algebra (+, −) der Wand zu M ist seit H276 gesetzt.
- Keine Aussage verlangt, dass der Erzeuger der Wand Nullteiler ist. Im Gegenteil: Die Leck-Energie 42 sin² 3θ (H237, H238) hat ihre
  Minima an den drei Kopien. Der Bestand meidet Lecks; er verlangt sie nicht.
- Dass ein Durchgang durch zwei Wände (ein Produkt L_x L_y) Erzeuger der Feldregel sein darf, steht nicht im Bestand. Die Feldregel hat ein
  Element als Erzeuger.

**E Nullteiler mit Einheitsanteil.** In der Zwei-Wand-Algebra ist det L_u = N(u)². Für u = q₀ + v mit Norm 0 ist v² = q₀² ≥ 0. Die
Höhenlinie sieht nur v, also B/A = −q₀² und die Lesart tanh(q₀ p₀)/q₀ ≤ ½ ln 3: 0,549301 (q₀ = 0,01), 0,549256 (0,03), 0,549074 (0,0648),
0,548754 (0,1). „u ist Nullteiler“ allein gibt also nur die einseitige Aussage u² ≥ 0; u² = 0 folgt erst mit „u rein imaginär“.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (Python und Wolfram, exakt):** Kern ⇔ u² = 0 ⇔ L_u² = 0 bis drei Wände in allen Mustern; Sedenion-Nullteiler als Drehung mit
  ruhendem Unterraum; Ende der Gleichwertigkeit bei vier Wänden; L_x L_y nilpotent vom Exponenten 3 für alle 336 Paare und gleich dem
  negativen Assoziator; det L_u = N(u)² und die Seite der Lesart für Nullteiler mit Einheitsanteil.
- **Gesetzt:** das Muster (+, −) der Wand zu M; ein Durchgang durch zwei Wände als Erzeuger; jede Regel mit Projektor; Tiefe ½ ln 3.
- **Nachträglich:** Die Zahl 336 = 4 · 84 und die Blockgrößen wurden nicht vorhergesagt. Die einseitige Lage in Teil E (Lesart ≤ ½ ln 3)
  ist dieselbe wie bei der Relaxation in H286; beide liegen auf der anderen Seite als das Zählpostulat.

## Bilanz der Setzungen H284 bis H287 (Regel aus AGENTS.md)
Vier Runden in Folge mit „trägt teilweise“ zur selben offenen Voraussetzung. Die Bilanz war nach H286 fällig und wird hier nachgeholt.

| Runde | hergeleitet | gesetzt | wohin die offene Wahl gewandert ist |
|---|---|---|---|
| H284 | K = 2m ist der Rand zwischen exponentiellem und beschränktem Fluss | Kosten der Verdrehung, lange Wendel | „kleinste Verdrehung“ |
| H285 | Schub und Drehung aus r70 tragen die Wandalgebra auf der Höhenlinie | „Frame = Höhe“ als Dynamik, gleiche Gewichte | „beide Routen zählen gleich“ |
| H286 | Wandalgebra = Geschwindigkeitsgradienten, Q = −u², Haftung ⇒ u² = 0, Rayleigh-Rand | Lesart als Strömung, Zähigkeit, Antrieb, Dämpfung | „die Strömung haftet“ oder „relaxiert auf den Rand“ |
| H287 | Kern ⇔ Scherung bis drei Wände; Leck-Abbildung L_x L_y ist eine Scherung | Durchgang durch zwei Wände als Erzeuger | „die Wand zu M ist ein Leck“ |

- Die Setzung u² = 0 hat viermal den Namen gewechselt. Jede Runde hat sie an eine vorhandene Struktur angeschlossen; keine hat sie begründet.
- **Ist das Ziel selbst gesetzt?** Ja. Das Ziel ½ ln 3 entsteht aus zwei Setzungen (u² = 0 und Eingabe ½ der Tiefe) und ist nachträglich
  nahe am Fenster gefunden (H271, nicht blind). Der Strang begründet also eine Zahl, die selbst nicht hergeleitet ist.
- **Entsteht die Frage nur in einer gewählten Zerlegung?** Ja, zum Teil. u² = 0 ist eine Frage an die Feldregel ψ′ = u ψ in der
  Zwei-Wand-Algebra (+, −), die seit H275/H276 gesetzt ist. Im Zählpostulat kommt u nicht vor.
- **Stillschweigend gewählte Weggabelung:** Seit H284 wird die Wand als fertiges Objekt mit einem Erzeuger behandelt und nach einem Grund
  für eine Eigenschaft dieses Erzeugers gesucht. Die Alternative, die Eingabe ½ oder das Muster (+, −) selbst zu prüfen, ist seit H284
  dreimal als Weggabel genannt und nie gewählt worden.

## Weggabel für den Autor
Keine Fortsetzung ändert das Register.
1. **Den Strang „Grund für K = 2“ hier anhalten** (Empfehlung). Die Lesart ½ ln 3 bleibt benannte Alternative. Vier Anschlüsse stehen im
   Wiki; zwischen ihr und dem Zählpostulat entscheidet eine genauere W-Masse.
2. **Die Eingabe ½ der Tiefe angehen.** Sie ist die ältere Setzung und in vier Runden unberührt.
3. **Dem Leck nachgehen.** Die Scherung L_x L_y ist ein neuer, exakter Befund im Turm. Zu fragen wäre, ob die Leck-Energie aus H238 und
   diese Abbildung dieselbe Größe messen, und was ihr Fluss mit Exponent 3 als Lesart gibt. Das wäre eine Erkundung am Turm, kein
   weiterer Grund für K = 2.

## Look-elsewhere
Liste B hatte neun Operatoren; vier davon (eine Familie: Produkte aus einer Multiplikation mit x und einer mit y) sind nilpotent, dazu der
Assoziator als dieselbe Abbildung. Nach der Vorab-Notiz gibt ein Treffer dort höchstens *trägt teilweise*. Keine Zahl wurde auf das Fenster
eingestellt.

## Folge (wie vorab festgelegt)
- Register bleibt beim Zählpostulat. OP1 bleibt offen. Keine Companion-Runde aus diesem Thread.
- Kurztext: ein Satz (`../null_fluss_h276/Kurzfassung_fuer_Artikel.md`, „Ergänzung H287“).

## Werkzeuge und Grenzen
Python (numpy, scipy; `k504_test_h287.py`, `k504_out.txt`, etwa 20 Sekunden): Auszählung über 28 Muster, 336 Paare, neun Operatoren.
Wolfram Language (`k504b_gegenprobe.wl`, `k504b_out.txt`): eigenes Wandprodukt, exakt; drei Wände symbolisch, alle 336 Paare mit exakten
Rängen, ein Muster mit Spiegel bei vier Wänden, Teil E symbolisch. Alle gemeinsamen Zahlen stimmen überein. Im Python-Lauf wurde vor dem
abgelegten Lauf die Prüfung auf Nilpotenz berichtigt (die erste Fassung normierte falsch und meldete bei kleinen Zufallselementen
Nilpotenz, auch in den Quaternionen); im Wolfram-Lauf wurde eine falsch aufgebaute Auszählung der Jordan-Blöcke gestrichen (Einzelheiten in
`k504b_out.txt`). Qiskit und HDL-Vergleich nicht einschlägig. Grenzen: nur Basis-Nullteiler e_a ± e_b in Teil B (allgemeine Nullteiler nicht
geprüft); Linksmultiplikation in der regulären Darstellung; Teil D ist eine Zuordnung nach Sichtung, keine Rechnung.

Vergeben: H287, k504. Nächste frei: H288, k505 (vor Vergabe gegen `main` und offene Zweige prüfen).
