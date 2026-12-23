# Gegenlesen 3: der Schritt j = 3 im Beweis von Teil (5) (H640, v5-r157)
Gelesen von: dritte Modell-Instanz (Gegenleser), kein Mensch. Claude Opus 5.6, 23.12.2026.
## Auftrag
Nur die Stelle „Moreno states the theorem for j ≥ 3 … ≠ 0“ im Beweis von Teil (5) der Datei `v5_r157_round.tex`, dazu die
zugehörigen Sätze in „What is used“, Satz Teil (5), Conventions und Lemma v5-r157.4(c). Grundlage: Lemma v5-r155.5 mit Beweis.

## Urteil
Das Argument ist richtig und vollständig: Für linear unabhängige imaginäre Oktonionen a, b gibt es ein ℓ mit (a,ℓ,b) ≠ 0, und
gebraucht werden nur Lemma v5-r155.5 (a) bis (d), Bilinearität und elementare lineare Algebra.

## Fehler
Keine gefunden.
## Lücken
Keine gefunden.
## Schrittweise (von Hand)
1. Zerlegung: a ≠ 0 und b_⊥ ≠ 0 folgen aus der Unabhängigkeit; â, b̂ orthonormal. ℓ existiert, weil 7 > 3; ob die drei Vektoren
   unabhängig sind, ist dafür gleichgültig.
2. Angezeigte Identität: (b) für p = â + b̂ minus die Fälle â und b̂ gibt genau die gemischten Terme
   ⟨â,ℓ⟩b̂ + ⟨b̂,ℓ⟩â − 2⟨â,b̂⟩ℓ, hier 0. Verweis (b) passt.
3. (âℓ)b̂ und â(ℓb̂): zweimal (a). Die Skalarprodukte ⟨â,ℓ⟩, ⟨ℓ,b̂⟩ sind 0, und (a) sichert, dass die Zwischenprodukte imaginär
   sind. Realteile gleich nach (c) mit p = â, q = ℓ, s = b̂.
4. (â,ℓ,b̂) = −b̂×(â×ℓ) + â×(b̂×ℓ) = 2 â×(b̂×ℓ): Antisymmetrie von × (Definition) und Identität aus 2. Vorzeichen stimmen.
5. (â,ℓ,â) = 0: Realteile ⟨â×ℓ,â⟩ und ⟨â,ℓ×â⟩ sind 0 nach (b), die Vektorteile heben sich auf.
6. |b̂×ℓ| = 1 nach (d); ⟨â,b̂×ℓ⟩ = ⟨â×b̂,ℓ⟩ = 0 nach (c) und Wahl von ℓ; |â×(b̂×ℓ)| = 1 nach (d). Verweise passen.
7. Trilinearität: Der Summand mit ⟨b,â⟩ fällt nach 5 weg, der Vorfaktor 2|a||b_⊥| ist nicht 0.

Reichweite: Gebraucht ist „(a,x,b) = 0 für alle x ∈ 𝕆 ⇒ a, b linear abhängig“ für imaginäre a, b. Gezeigt ist die Kontraposition,
mit einem Zeugen x = ℓ. Das reicht genau. Moreno selbst (arXiv:math/0404395, Text gelesen): Theorem 3.3 steht für n ≥ 3,
Theorem 2.3 für n ≥ 4, und der Beweis von 3.3 ruft 2.3 genau für diesen Schritt auf. Die Beschreibung im Rundentext stimmt.

## Zugehörige Sätze
- „What is used“, „it uses only Lemma v5-r155.5“: stimmt, siehe K1.
- Satz Teil (5), „except for one step in the case of pairs of octonions“: stimmt und ist ohne den Buchstaben j verständlich.
- Conventions, Buchstabenliste: Die Einträge sind richtig, auch l gegen ℓ. Siehe K2.
- Lemma v5-r157.4(c), „levels n < 4 are allowed“: stimmt. Die Lifts sind für alle n ≥ t ≥ 1 erklärt, der Beweis benutzt n ≥ 4 nicht.

## Kleinigkeiten (keine muss geändert werden)
- K1. Lemma v5-r155.5(b) bis (d) ruht selbst auf F1 (𝕆 alternativ). „Only Lemma v5-r155.5“ heißt also: mit F1 über das Lemma.
  F1 ist im selben Absatz für diesen Satz genannt, daher kein Widerspruch.
- K2. Die Buchstabenliste ist nicht vollständig: a ist auch Index bzw. Teilmenge in i^a und f_a, und a, b sind an dieser Stelle
  imaginäre Oktonionen. Der Text sagt „Some letters“ und behauptet keine Vollständigkeit.
- K3. Die Antisymmetrie von × wird benutzt, aber nicht genannt; sie folgt sofort aus der Definition.

## Eigene Rechnung
Skript `/tmp/gegenlesen3_h640/g3.py` (nicht im Repo), eigene Verdopplung, exakt mit Brüchen, Saat 6403. Tatsächliche Ausgabe:
```
exakt (Fraction), Proben: 300
{'a': 300, 'b1': 300, 'b2': 300, 'c': 300, 'd': 300, 'polar': 300, 'real': 300, 'assoc_general': 300, 'ala': 300, 'final': 300, 'norm': 300}
numerisch 300: max Abweichung 7.11e-15, min |(a,l,b)|/(2|a||b_perp|) = 1.000000000000
Rang x->(a,x,b), unabh.: {4}  abh.: {0}
Gegenprobe l = a x b: (a,l,b)=0: True
X(XY)-(XX)Y = ((a,conj d,b),(b,conj c,a)): 100 von 100
```
a bis d = Lemma; polar = Identität aus 2 für beliebige Vektoren; real, assoc_general, ala, final, norm = Schritte 3 bis 7 (ohne
Normierung). Die Gegenprobe zeigt, dass ℓ ⊥ â×b̂ nötig ist. Rang je 20 Paare. Letzte Zeile: Die Alternativität von (a,b)
führt wirklich auf (a,x,b) = 0. Die Rechnung ist eine Stichprobe; der Beweis steht oben.

## Nicht geprüft
Morenos Theorem 2.3 und 3.3 für n ≥ 4, der übrige Beweis von Teil (5), die Teile (1) bis (4) und (6), der LaTeX-Bau.
