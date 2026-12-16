# HC – Varianzgrenze, Geschwindigkeit und Maslov-Index

16.12.2026 · OP1 offen · Nachträgliche Erkundung nach #996 und #997, nicht blind.
Keine Änderung an Register, Seeds oder Manuskript. Reproduktion mit Python 3 und SymPy
im Ordner über `python check.py` ohne -O. Konventionen von H598, H604 und #997.

## Komplementarität

C ist die Halbengradierung, R = R₈, G = −L₈/2 − R, D = exp(tG), A = D C Dᵀ.
Auf den acht reellen Ebenen wirkt D mit Winkeln −mt/2 für m = 3,1,1,1,1,1,1,1.
In jeder Ebene ist C = Z, A = xZ + yX mit den reellen Pauli-Matrizen,
x = cos(mt), y = −sin(mt). Auf der äußeren Komplexifizierung ist die Summe
der Varianzen 2 minus der Summe der quadrierten Erwartungswerte. Letztere ist
die quadratische Form in den Bloch-Komponenten (Z,X) mit Matrix
[[1+x²,xy],[xy,y²]]. Ihr Maximum auf der Einheitskreisscheibe ist 1+|x|.
Ein reiner reeller Zustand erreicht es. Blockübergreifend sind die Erwartungswertpaare
konvexe Kombinationen, deren quadrierte Norm das größte Blockmaximum nicht übersteigt.

Damit ist die kleinste Varianzsumme über alle Zustände
U(t) = 1 − max(|cos(3t)|, |cos(t)|). Erstes globales Maximum bei π/2,
erneut bei 3π/2 mit umgekehrtem Spiegel. Der Erwartungswert des Kommutators
auf der ersten Hälfte ist immer null. Das Produktargument nach Robertson
allein trifft hier keine Auswahl.

## Geschwindigkeit

Für iG mit äußerem i und ħ = 1 ist die Energiestreuung im reellen Basiszustand m/2.
Der Winkel arccos|⟨v,Dv⟩| = π/4 verlangt mindestens π/(2m) Flusszeit
(Mandelstam–Tamm). Der langsame Block erreicht die Schranke π/2,
der Kern ist dann erneut bei Überlappungsquadrat 1/2. Dies ist ein Ergebnis für
diesen Generator. A vertauscht dann die Hälften, D selbst erst bei π.
Unter S6 mit internem R hat RG in denselben Basiszuständen Varianz null.
C und B = L₈C sind R-antilinear. Keine physikalische Erstwahl aus S6 abgeleitet.

## Fixräume

Λ(t) = D Fix(C) ist lagrangesch für die Form zu R, weil D orthogonal ist und
mit R kommutiert. In der komplexen Basis e_j + i e_{j+8} (Koordinaten x + iy)
ist die quadrierte Determinante der Rahmenbewegung exp(−10it).
Konvention: Windung von det². Über 2π ergibt das −10.
Offene Wege haben hier erst nach Rückwegwahl einen Schleifenindex.
Wir schließen jede Linie durch die kürzeste Drehung zum Ausgangsstrahl,
also zur nächstgelegenen ganzen Vielfachen von π im gehobenen Winkel.

| Ende | Kern | jede der sieben Richtungen | Summe |
|---|---:|---:|---:|
| π/2 | −1 | 0 | −1 |
| 3π/2 | −2 | −1 | −9 |
| 2π | −3 | −1 | −10 |

Die halbe absolute Differenz 4 ist ein nachträglicher Kandidat. Eine Zuordnung
zur Ringzahl der Wandkette und eine dynamische Pflicht zum kürzesten Rückweg fehlen.
Kein Wert für β_sym folgt aus dem Index.

## Hintergrund

- Wehner und Winter, Higher entropic uncertainty relations for anti-commuting observables, https://arxiv.org/abs/0710.1185
- Deffner und Campbell, Quantum speed limits, https://arxiv.org/abs/1705.08023
- Hori et al., Mirror Symmetry, Maslov-Index über det², https://www.claymath.org/wp-content/uploads/2022/03/Mirror-Symmetry.pdf
