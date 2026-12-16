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


## Nachtrag – Rückwegkontrollen und H549

Nachträgliche Gegenprobe zu #998. Unveränderte Hinwege bis π/2 und 3π/2.
Die ersten drei Regeln schließen jeden Block einzeln, die letzten beiden folgen dem gemeinsamen Fluss.

| Rückweg | Index 1 | Index 2 | halber absoluter Unterschied |
|---|---:|---:|---:|
| Kürzeste Drehung | −1 | −9 | 4 |
| Nächster Ausgangsstrahl in Drehrichtung | −8 | −10 | 1 |
| Nächster Ausgangsstrahl gegen die Drehrichtung | 0 | −2 | 1 |
| Hinweg rückwärts | 0 | 0 | 0 |
| Weiter mit G bis 2π | −10 | −10 | 0 |

Beim kürzesten Rückweg ist die Differenz −1 pro Block. Die Summe −8
zählt Beiträge aus acht Ebenen. Eine Identifikation mit der Windung eines Rings fehlt.

H549/k818 verwendet d(θ) = cos(θ/2) 1 − sin(θ/2) i_g mit i_g = [[0,1],[−1,0]].
Für die erste Spalte in komplexen Koordinaten gilt z = exp(iθ/2), also z² = exp(iθ).
Ein Ringumlauf θ von 0 bis 2π ergibt auf einer reellen Linie Maslov +1 bei dieser
Orientierung, obwohl der Vektor sein Vorzeichen wechselt. Für den Blattwechsel
M₁ = σ_x und v = (1,−s) ergibt sich M₁ d(2πk) v = s(−1)^(k+1) v.
Das ist eine Aussage über den Endpunkt. Sie definiert keinen zusätzlichen stetigen Weg.
Die Gleichung |Δμ| = 2k folgt aus dieser Einlinienrechnung nicht. Ringzahl und OP1 offen.


## Nachtrag – relative Windung über zwei Umläufe (H551/k820)

Nachträgliche Erkundung, nicht blind. H551 verwendet für den stetigen Blattwechsel
d(σπ) mit σ = ±1. Anders als die Spiegelung M₁ aus der H549-Kontrolle hat diese
Matrix Determinante +1. Wir wählen für einen Umlauf den gehobenen Winkel
α = 2πk + σπ + 4πn, n ganzzahlig. Der Zusatz 4πn ändert d(α) nicht.

Über zwei identische Umläufe, 0 ≤ t ≤ 2, ist die erste Spalte von d(tα)
in komplexen Koordinaten z(t) = exp(itα/2). Es gilt d(α)² = −1.
Der Strahl schließt, der Vektor wechselt das Vorzeichen. Die Windung von z² ist

$$\mu(k,\sigma,n)=\frac{2\alpha}{2\pi}=2k+\sigma+4n.$$

Bei gleicher Blattphase und gleicher Zusatzwindung für Referenz und Ringweg
folgt μ(k,σ,n) − μ(0,σ,n) = 2k. Die Referenz k = 0 bezeichnet hier nur den
isolierten Blattwechsel. Für k = 4, σ = +1 und n = 0 ergeben sich 1 und 9,
bei gemeinsamer Orientierungsumkehr −1 und −9.

Kontrolle in check.py: k = 1 bis 8, beide Vorzeichen, n = −1, 0, 1
(48 Vergleiche). Wird bei k = 4 nur im Ringweg n von 0 auf 1 geändert,
steigt die Differenz von 8 auf 12 bei gleichen Endmatrizen. Die Wahl der Wege ist wesentlich.

Der Faktor zwei folgt hier aus den zwei Umläufen. Die Zuordnung der beiden HC-Wege
zu Referenz und Ringweg sowie die Wahl der kürzesten HC-Rückwege bleiben offen.
Somit keine unabhängige Auswahl von k = 4. OP1, Register und Seeds unverändert.
