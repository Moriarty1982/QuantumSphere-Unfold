# Ergebnis H361 (k589): Trägt der Bestand die höheren Spins der Zählregel?

Datum: 2026-12-02. Vorab-Notiz `Vorab_H361_Hoehere_Spins.md` (Commit 15b1b13a, vor der Rechnung).
Auftrag des Autors nach H360: „erst den turm suchen“.

## Urteil: trägt teilweise (K1 erfüllt, K2 nicht)

Der Bestand enthält echte Drehgruppen mit Spin über ½, aber nur bis Spin 3, und nicht als Leiter aller Spins. Kein
Spin-Inhalt des Bestands gibt die Zählung im Fenster. **Seed-Liste: Zahl der Einträge gleich** (S2 bleibt, mit einer Notiz).

## Ergebnis nach Teilen

**A (blind): keine Drehgruppe durch G.** In allen 24 Wandmustern (Dimension 8 und 16) gibt es in span{L(x), R(x)} kein A,
das mit G und [G, A] eine so(3) oder so(2,1) schließt. Die dichtere Suche (k589c, je 150 Starts) endet bei einem Rest von
0,82 (Dimension 8) und 0,71 (Dimension 16) der Norm von G; der Anteil von [A, [G, A]] quer zu G ist immer mindestens so
groß wie der Anteil längs G. Die Werte ½ und 3/2 von G sind Ladungen einer einzelnen Drehung, kein Spin. Die Vermutung der
Vorab-Notiz (ein Spin 3/2 und sonst Spin ½) trifft nicht zu.

**B (teils nicht blind): Derivationen.** dim Der(𝕆) = dim Der(𝕊) = 14 (g₂; Wolfram exakt). Die vier Klassen von so(3) in g₂
tragen auf 𝕆: Spin 3 (einmal, Hauptklasse); Spin 1 zweimal; Spin 1 und zweimal Spin ½; zweimal Spin ½. Auf 𝕊 gibt die
Hauptklasse zweimal Spin 3 und zwei Singuletts. Größter Spin im Turm: 3 (wie in der Literatur erwartet). Der Turm fügt ab
den Sedenionen keine Derivationen hinzu (k253), also auch keine höheren Spins.

**C (blind): Verdopplungen.** Die L(ℓᵢ) der n Verdopplungseinheiten antikommutieren und quadrieren zu −1 (n = 2 … 5; Wolfram
exakt): eine Clifford-Algebra. Die so(3) aus ihren Bilinearen hat Casimir ¾, also nur Spin ½. Der symmetrische Bit-Spin
J_x = ½ΣX_i (Spin n/2 auf n Bits) liegt nicht in span{L, R} und nicht in der ersten Kommutatorstufe (relativer Rest 1,000):
Er ist symmetrisch, die Erzeuger sind antisymmetrisch. Die Lesart „Spin = Zahl der Verdopplungen“ (H356, r67.3) hat im Turm
keinen Träger.

**D (blind): Zählung mit dem vorhandenen Spin-Inhalt** (Gewicht 2, Casimir-Fläche):

| Spin-Inhalt | γ | β | Fenster |
|---|---|---|---|
| {½, 3/2} | 1,384474 | 0,401548 | außerhalb |
| {½, 1} | 1,584063 | 0,475421 | außerhalb |
| ½ bis 3 | 1,854792 | 0,547196 | außerhalb |
| 1, 2, 3 | 1,686029 | 0,505378 | außerhalb |
| nur ½ oder nur 3 | 1 | – | kein β |
| Vergleich: alle bis Spin 4 / 5 / 6 | 1,862535 / 1,864219 / 1,864592 | 0,548925 / 0,549299 / 0,549382 | außerhalb / im Fenster / im Fenster |
| Register (alle) | 1,864700 | 0,549406 | im Fenster |

Die Zählregel braucht für das Fenster Spins bis mindestens 5 (k = 10); der Turm endet bei 3.

## Hergeleitet, gesetzt, nachträglich

- Hergeleitet (blind, numerisch; Clifford und Dimensionen exakt): keine so(3) durch G in den Multiplikationen; größter
  Spin der Derivationen 3; Verdopplungen = Clifford, nur Spin ½; Zählung mit Spins bis 3 außerhalb.
- Gesetzt bleibt: S2 ganz. Die Spin-Leiter j = ½, 1, 3/2, … kommt mit dem Zählpostulat von außen (U(1)-Zählung der
  Durchstoßpunkte, H47); der Bestand der Feldgleichung liefert sie nicht.
- Nachträglich: Spin 3 der Hauptklasse ist der Spin der sieben imaginären Oktonion-Einheiten; mit dem Kern (zwei
  Singuletts auf 𝕊) ist das die Zerlegung ℂ ⊕ ℂ⁷ aus H290 als so(3)-Aussage. Keine neue Zahl.

## Grenzen

Teil A ist eine numerische Suche in span{L, R} (keine Klassifikation; die volle von L, R erzeugte Lie-Algebra ist nicht
durchsucht). Teil B nennt die so(3)-Klassen in g₂; Unteralgebren aus Multiplikationen und Derivationen gemischt sind nicht
geprüft. Im ersten Lauf lief der Minimierer in Teil A in die triviale Lösung (freies c); berichtigt mit festem c = ±1,
erster Lauf als `k589_out_lauf1.txt` beigelegt, Teile B bis D unverändert. Wolfram prüft C, die Dimensionen in B und D exakt;
A und der Spin-Inhalt in B nur in Python. Qiskit nicht einschlägig.

## Bilanz der Setzungen (H360 und H361, beide „trägt teilweise“)

| Test | hergeleitet | gesetzt | wohin die offene Wahl gewandert ist |
|---|---|---|---|
| H360 | Casimir = Betrag, glatt = Komponente von g | g_j für j > ½; M zählt den Betrag | „woher die höheren Spins“ |
| H361 | Turm trägt Spins nur bis 3, G keinen | Spin-Leiter der Zählregel (Teil von S2) | zurück zu S2: die Leiter ist Teil des Postulats |

Ist das Ziel selbst gesetzt? Ja (S2, Z1). Entsteht die Frage nur in einer gewählten Zerlegung? Nein: Die Zählregel braucht
Spins bis mindestens 5, der Bestand hat höchstens 3. Die Weggabelung, die bisher stillschweigend gewählt war: Die Zählregel
stammt aus der Zählung von Durchstoßpunkten einer Fläche (H47), nicht aus der Feldgleichung des Turms. „Fläche: Casimir oder
glatt“ ist deshalb eine Frage an diese Zählung, nicht an G.

## Weggabel für den Autor

1. Die Frage ruhen lassen (Empfehlung): S2 bleibt Postulat mit zwei benannten Teilen, Spin-Leiter und Fläche als Betrag.
2. Die Herkunft der Spin-Leiter in H47 prüfen: Was im Bestand sind die Durchstoßpunkte, und warum tragen sie beliebigen Spin?
3. Die endliche Zählung ernst nehmen (Spins nur bis 3): Sie liegt mit β = 0,5472 außerhalb; das wäre eine andere Vorhersage
   und nur mit Begründung in einer neuen Version zulässig. Nicht empfohlen.

Register unverändert (Zählpostulat, β_sym), OP1 offen. H361, k589, k589b, k589c.
