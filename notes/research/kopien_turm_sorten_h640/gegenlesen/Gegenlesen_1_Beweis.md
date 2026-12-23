# Gegenlesen 1 zu H640: Beweis der Runde v5-r157

**Datum:** 23.12.2026. **Gegenleser:** Claude Opus 5.6 (`claude-opus-5-6`, Subagent, ohne Kenntnis der eigenen Prüfungen des
Autors). Kein Mensch hat den Beweis geprüft.

## Was gelesen, gerechnet, nicht geprüft wurde

**Gelesen:** `v5_r157_round.tex` (ganz), `Vorab_H640_Kopien_Turm_Sorten.md` (ganz), `v5_r155_round.tex` (Satz, Lemmata
v5-r155.3 bis .6, Beweise der Teile 1 bis 7; der Schluss nur auszugsweise). Der Satz aus v5-r155 wurde als bewiesen benutzt, nicht geprüft.
Dazu an der Quelle: Moreno, arXiv:math/0404395 (Theorem 3.3 mit Beweis) und Gresnigt, Gourlay, Varma, arXiv:2306.13098, Gl. (44).
**Nicht gelesen** (Auftrag): `k915*`, `Literatur_H640.md`, Skripte und Ausgaben aus `kopien_turm_satz_h638/`.

**Gerechnet** (exakt, ganzzahlig bzw. in ℤ[√3], eigene Skripte):
- `/tmp/gegenlesen_h640/zaehlen.py`: Formel aus Teil (4) für k = 1…5, auch nach r; Fixpunkte jedes Gruppenelements durch
  Durchprobieren der Werte je Stelle bzw. je Paar (k = 1…5); Γ_k auf allen Tupeln (k = 1…4).
- `/tmp/gegenlesen_h640/algebra.py`: Produkt aus der Verdopplungsformel, ε_t und ψ_t aus der Re/Im-Formel des Rundentexts,
  Automorphismus-Eigenschaft auf allen Basispaaren, Wirkung auf e_i ⊗ u (i = 1, 2, 5) für alle Kopien, Bahnen, alternative
  Elemente, Stichprobe zu Moreno 3.3.

**Nicht geprüft:** Brown 1967 und Eakin–Sathaye 1990 an der Quelle (Teil 6 ist eine bedingte Aussage). Rohe Bahnen für k = 5
(dort nur Fixpunktsummen). Auf A₇ sind ε₇, ψ₇ auf allen Basispaaren geprüft, die Hebungen von t = 4, 5, 6 nach A₇ nur in ihrer
Wirkung auf die Kopien. Alternative Elemente nur bis A₆. Ob die Handrechnung vor jeder Rechnung stand, ist hier nicht prüfbar.

## Befunde

**F (Fehler): keiner.**

**L1. Teil (2), „The group Γ_k“.** Zitat: „So the maps γ(s,τ,A) are closed under composition; as 𝕋₀ is finite and γ(1,id,0) is
the identity, they form a group Γ_k of permutations of 𝕋₀.“ Der Schluss trägt so nicht: Eine endliche, unter Verkettung
abgeschlossene Menge von Abbildungen mit der Identität ist nur ein Monoid. Es fehlt, dass jedes γ bijektiv ist. Einsetzbarer Text:
> By the composition rule \(\gamma(s,\tau,-s\,(A\circ\tau))\,\gamma(s,\tau,A)=\gamma(1,\mathrm{id},0)\), and in the other order as
> well; as \(-s\,(A\circ\tau)\) is affine, every map has an inverse of the same form, so they form a group \(\Gamma_k\) of
> permutations of \(\mathbb T_0\).

(Nachgerechnet: s′ = s, τ′ = τ, A′ = −s(A∘τ) gibt s′(A∘τ′) + A′ = 0; umgekehrt s(−s(A∘τ)∘τ) + A = 0.) Keine Aussage ändert sich.

**L2. Teil (1) gegen Vorab-Satz 1: genaue Ordnungen.** Vorab: „Für jedes t ≥ 2 … (Ordnungen 2 und 3 …)“. Der Rundentext sagt
„For every t ≥ 1 … ε_t² = 1, ψ_t³ = 1“, also nur, dass die Ordnung 2 bzw. 3 teilt; für t = 1 ist ψ₁ = id. Für t ≥ 4 folgt die genaue
Ordnung später aus H_t ≅ S₃, für t = 2, 3 steht sie nirgends. Der Wortlaut ist hier schwächer als der festgeschriebene Satz.
Vorschlag für Teil (1) und Lemma v5-r157.4(b):
> \(\varepsilon_t\neq1\) for \(t\ge1\) and \(\psi_t\neq1\) for \(t\ge2\), so the orders are exactly 2 and 3 for \(t\ge2\) (\(\psi_1=1\)).

Beweis: ε_t(u) = −u; für t ≥ 2 gibt es 0 ≠ p ∈ Im A_{t−1}, und ψ_t[p;1] = [p;ζ̄] ≠ [p;1]. Die Hebung ist auf der ersten Komponente
gleich der Ausgangsabbildung, hat also dieselbe Ordnung.

**L3. Teil (5), Moreno für j = 3 (Lücke in der zitierten Quelle, nicht im Zitat).** Theorem 3.3 ist dort für n ≥ 3 formuliert und im
Rundentext richtig wiedergegeben und angewandt. Morenos Beweis der Richtung „(a,b) alternativ ⇒ a, b linear abhängig“ beruft sich
aber auf sein Theorem 2.3, das nur für n ≥ 4 formuliert ist. Der Fall j = 3 (Schritt A₃ → A₄, Beginn der Induktion) ist dort also
nicht belegt. Er stimmt. Möglicher Zusatz (F1 und das Lemma des Autors genügen nicht von selbst, die Standardform 𝕆 = H ⊕ Hℓ wird benutzt):
> For \(j=3\) the dependence can be seen directly: if \(a,b\in\mathrm{Im}\,\mathbb O\) are independent, they generate a quaternion
> subalgebra \(H\), and for a unit \(\ell\perp H\), \((ab)\ell-a(b\ell)=(ab-ba)\ell\neq0\); so \((a,\ell,b)=-(a,b,\ell)\neq0\).

Da Morenos Satz ausdrücklich nur zitiert wird, ist das ein Hinweis und berührt die Teile (1) bis (4) nicht. Stichprobe unten ohne Abweichung.

**K1. Lemma v5-r157.5(c), „the subalgebra ℂ_{b−1}“.** Für b = 1 (t = 4) und beim Heben kommt ℂ₀ vor; v5-r155 definiert ℂ_k nur für
k ≥ 1, und „ℂ₀ = ℝ“ steht erst im Beweis von Teil (5). Vorschlag: „\(\mathbb C_0=\mathbb R\)“ in die Conventions.

**K2. Lemma v5-r157.3(b), Verweis „By Lemma v5-r155.3(d), p² = −|p|² for imaginary p“.** Steht wörtlich im Absatz „Consequences“ am
Ende des Beweises von Lemma v5-r155.3 (folgt aus (d) mit p̄ = −p). Vorschlag: „Lemma v5-r155.3(d) and its consequences“.

**K3. Teil (2), „is not abelian (εψε = ψ⁻¹ ≠ ψ)“.** Grund für ψ⁻¹ ≠ ψ fehlt. Zusatz: „otherwise ψ² = 1, with ψ³ = 1 gives ψ = 1, and
H_t would have at most 2 elements“.

**K4. Conventions, „T = {τ_B} is a group of 2^d involutions“.** Enthält die Identität τ_∅. Besser: „an elementary abelian 2-group of
order \(2^d\)“.

**K5. Teil (4), Verfeinerung nach r.** „the number 4 by 1+3u² in S₊ and S₋“: In S₊ ist die Basis der Potenz im zweiten Argument von
U gemeint. Mit „the base 4 of the powers“ wäre das unmissverständlich.

**K6. Bezeichnungen doppelt belegt.** A_k (Turmstufe) gegen k = n − 3; d = k − 1 gegen den Eintrag d in (a,b)(c,d); T (Gruppe) gegen
T₁, T₂; S (Träger) gegen S₊, S₋; t (Stufe) gegen t (Phasenfunktion); b (Index) gegen b (Eintrag). Aus dem Zusammenhang eindeutig; ein Satz in den
Conventions genügt.

**K7. Abschnitt v5-r157.1, „Statement and verdict (H640)“.** Der gelesene Stand enthält kein Urteil, und „Purpose“ kündigt Rechnung,
Gegenprobe und Literaturnotiz an („are recorded as they stand“), die noch fehlen. Offenbar Entwurfsstand; vor dem Einbau ergänzen oder umbenennen.

## Eigene Zählungen

Teil (4), Formel; die rohen Fixpunktsummen je Fall geben für k = 1…5 dieselben vier Werte und dieselbe Aufteilung nach r:

| n | k | T₁ | T₂ | S₊ | S₋ | Summe | N(n) | r = R |
|---|---|---|---|---|---|---|---|---|
| 4 | 1 | 6 | 6 | 0 | 0 | 12 | 1 | 1 |
| 5 | 2 | 36 | 36 | 18 | 18 | 108 | 2 | 1 |
| 6 | 3 | 486 | 432 | 378 | 432 | 1728 | 7 | 2 |
| 7 | 4 | 73 224 | 20 736 | 20 088 | 31 104 | 145 152 | 111 | 16 |
| 8 | 5 | 4 297 969 674 | 15 925 248 | 17 088 246 | 34 712 064 | 4 365 695 232 | 561 431 | 6194 |

Nach r: k = 3: 1, 3, 1, 2. k = 4: 1, 7, 7, 20, 14, 32, 14, 16. k = 5: 1, 15, 35, 165, 359, 1301, 3665, 11890, 29315, 62426, 99645,
126490, 114835, 75570, 29525, 6194. N_0 bis N_4 wie im Text.

Rohe Bahnen, Γ_k auf allen Tupeln (Ausgabe, r: (Zahl, {Länge: Anzahl})):
```
Bahnen roh k 1 verschiedene Abb. 6 Sorten 1 {1: (1, {3: 1})}
Bahnen roh k 2 verschiedene Abb. 36 Sorten 2 {1: (1, {6: 1}), 2: (1, {9: 1})}
Bahnen roh k 3 verschiedene Abb. 216 Sorten 7 {1: (1, {12: 1}), 2: (3, {18: 3}), 3: (1, {108: 1}), 4: (2, {27: 1, 54: 1})}
Bahnen roh k 4 verschiedene Abb. 1296 Sorten 111 {1: (1, {24: 1}), 2: (7, {36: 7}), 3: (7, {216: 7}), 4: (20, {54: 6, 108: 6, 162: 1, 648: 7}), 5: (14, {648: 7, 1296: 7}), 6: (32, {324: 7, 648: 22, 1296: 3}), 7: (14, {648: 1, 1296: 13}), 8: (16, {81: 1, 162: 4, 324: 6, 648: 4, 1296: 1})}
```
Direkt in der Algebra:
```
t 1 eps Aut True psi Aut True psi^3=1 True psi=1 True eps psi eps=psi^-1 True konj True
t 2 eps Aut True psi Aut True psi^3=1 True psi=1 False eps psi eps=psi^-1 True konj True
t 3 eps Aut True psi Aut True psi^3=1 True psi=1 False eps psi eps=psi^-1 True konj True
t 4 eps Aut True psi Aut True psi^3=1 True psi=1 False eps psi eps=psi^-1 True konj True
t 5 eps Aut True psi Aut True psi^3=1 True psi=1 False eps psi eps=psi^-1 True konj True
t 6 eps Aut True psi Aut True psi^3=1 True psi=1 False eps psi eps=psi^-1 True konj True
t 7 eps Aut True psi Aut True psi^3=1 True psi=1 False eps psi eps=psi^-1 True konj True
 n 4 Kopien 3 M(u,u)=u: True
  n 4 eps 4 Aut(Hebung) True Wirkung wie Teil (2): True
  n 4 psi 4 Aut(Hebung) True Wirkung wie Teil (2): True
 n 4 Bahnen 1 {1: {3: 1}}
 n 4 alternative Kopien 3 = affine mit vollem Traeger: True
 n 5 Kopien 15 M(u,u)=u: True
  n 5 eps 4 Aut(Hebung) True Wirkung wie Teil (2): True
  n 5 psi 4 Aut(Hebung) True Wirkung wie Teil (2): True
  n 5 eps 5 Aut(Hebung) True Wirkung wie Teil (2): True
  n 5 psi 5 Aut(Hebung) True Wirkung wie Teil (2): True
 n 5 Bahnen 2 {1: {6: 1}, 2: {9: 1}}
 n 5 alternative Kopien 9 = affine mit vollem Traeger: True
 n 6 Kopien 255 M(u,u)=u: True
  n 6 eps 4 Aut(Hebung) True Wirkung wie Teil (2): True
  n 6 psi 4 Aut(Hebung) True Wirkung wie Teil (2): True
  n 6 eps 5 Aut(Hebung) True Wirkung wie Teil (2): True
  n 6 psi 5 Aut(Hebung) True Wirkung wie Teil (2): True
  n 6 eps 6 Aut(Hebung) True Wirkung wie Teil (2): True
  n 6 psi 6 Aut(Hebung) True Wirkung wie Teil (2): True
 n 6 Bahnen 7 {1: {12: 1}, 2: {18: 3}, 3: {108: 1}, 4: {27: 1, 54: 1}}
 n 6 alternative Kopien 27 = affine mit vollem Traeger: True
  n 7 eps 4 Aut(Hebung) - Wirkung wie Teil (2): True
  n 7 psi 4 Aut(Hebung) - Wirkung wie Teil (2): True
  n 7 eps 5 Aut(Hebung) - Wirkung wie Teil (2): True
  n 7 psi 5 Aut(Hebung) - Wirkung wie Teil (2): True
  n 7 eps 6 Aut(Hebung) - Wirkung wie Teil (2): True
  n 7 psi 6 Aut(Hebung) - Wirkung wie Teil (2): True
  n 7 eps 7 Aut(Hebung) - Wirkung wie Teil (2): True
  n 7 psi 7 Aut(Hebung) - Wirkung wie Teil (2): True
 n 7 Bahnen 111 {1: {24: 1}, 2: {36: 7}, 3: {216: 7}, 4: {54: 6, 108: 6, 162: 1, 648: 7}, 5: {648: 7, 1296: 7}, 6: {324: 7, 648: 22, 1296: 3}, 7: {648: 1, 1296: 13}, 8: {81: 1, 162: 4, 324: 6, 648: 4, 1296: 1}}
Moreno 3.3 Stichprobe (j, links, rechts): {(3, True, True): 309, (3, False, False): 291, (4, False, False): 390, (4, True, True): 210, (5, False, False): 426, (5, True, True): 174}
```
Alle Längen für k = 4 stimmen mit der Tabelle der Vorab-Notiz überein; die Zahl der verschiedenen Abbildungen ist 6^k.

## Schritt für Schritt

- **v5-r157.3:** alle drei Formeln und die Regel auf ℂ_u von Hand nachgerechnet; für t = 1 ist P = 0, nichts bricht. Kein Fehler gefunden (K2).
- **v5-r157.4:** alle vier Fälle (ℂ_u·ℂ_u, ℂ_u·P, P·ℂ_u, P·P), Relation, Konjugation, Heben richtig; t = 1…7 exakt bestätigt. Lücke L2 (nur gegenüber dem Vorab-Wortlaut).
- **v5-r157.5:** Bit b − 1 ↔ i_b, f_{a+m/2} ↔ i^a i_b ohne Vorzeichen, Hebeschritt (j − 2 > b), Kern und G₂ richtig. Kein Fehler gefunden (K1).
- **v5-r157.6:** auch b = 1 richtig (Faktoren −i und σ_j i auf beiden Seiten; beide Seiten reell-linear). Kein Fehler gefunden.
- **Teil (1):** kein Fehler gefunden; Lücke L2.
- **Teil (2):** Wirkung, Verkettungsregel, Eindeutigkeit des Tripels, Ordnung 6^k, Erzeugung, Treue über den Kern und S₃^k richtig; Lücke L1, dazu K3.
- **Teil (3):** kein Fehler gefunden.
- **Bemerkung v5-r157.7:** (i) bis (iii) kein Fehler gefunden.
- **Teil (4):** alle vier Fälle, Nullstellenzählung, Summen und Verfeinerung richtig. Der Exponent 2^{d−κ−1}N_κ(0) ist auch für κ = d ganz
  (Nullstellenmenge ist Vereinigung von Paaren). Kein Fehler gefunden (K5).
- **Teil (5):** r = 1, r = 2, Standard-Kopie kein Fehler gefunden. Alternative Elemente: v = 0, α = 0, β = 0 und negatives ρ sind richtig
  behandelt, „Produkt ⇒ voller Träger, affine Phase“ und die Umkehrung sind vollständig; Hinweis L3 zur Quelle.
- **Teil (6):** als bedingte Aussage kein Fehler gefunden.

## Vergleich mit der Vorab-Notiz

Teile (2) bis (6) und alle Zahlen stimmen inhaltlich überein. Unterschiede: t ≥ 1 statt t ≥ 2 und Ordnungen nur als Relation (L2);
τ statt τ⁻¹ (gleich, da τ² = 1); Teil (6) setzt nur „jedes Element ist ein Produkt“ voraus statt Aut(A_n) = G₂ × Σ_n (schwächere
Voraussetzung, genügt); „attributed to“ für Eakin–Sathaye ist vorsichtiger als die Vorab-Notiz. Keine geänderte Zahl.

## Verweise

v5-r155.3(c), (e), v5-r155.4(a), (b), (c) (dort im Beweis: θ ⊕ θ), Teile (2) und (4) des count theorem und F1 tragen, was sie tragen sollen;
v5-r155.3(d) mit der Anmerkung K2. Morenos Definition, Verdopplungsformel und Theorem 3.3 sowie Gl. (44) stimmen mit der Quelle überein.

## Schlussurteil

Kein Fehler gefunden; der Beweis der Teile (1) bis (5) gilt für alle n ≥ 4, sobald L1 (Bijektivität der γ) und L2 (genaue Ordnungen) mit je einem
Satz geschlossen sind, L3 betrifft nur die zitierte Quelle, und keine Aussage und keine angesagte Zahl ändert sich.
