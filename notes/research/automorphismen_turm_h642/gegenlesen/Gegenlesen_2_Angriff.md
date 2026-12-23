# Gegenlesen 2 (Angriff) zu H642, Beweis v5-r159

Stand 23.12.2026. Gegenleser: Modell-Instanz (Claude Opus 5.6), kein Mensch. Geprüft: `beweis_v5_r159.tex` ganz, dazu die
Aussagen und Beweise von Lemma v5-r157.3, .4, Teil (6) von v5-r157.2, Lemma v5-r155.3 und v5-r158.3 bis .8, soweit benutzt.
`Gegenlesen_1_Beweis.md` wurde nicht gelesen.

## Urteil

**Der Beweis hält dem Angriff stand: kein Fehler (ERROR), keine Lücke (GAP), kein Gegenbeispiel.** Jeder Schritt der Lemmata
.4 bis .10 und der Teile (A), (B), (C) wurde einzeln nachgerechnet und folgt aus den angegebenen Mitteln. Der verdächtige
Sedenionen-Fall (n = 3) ist sogar doppelt gesichert: Lemma .8 gilt mit seinem Beweis auch für n = 3, Lemma .10 (und .9) ist
dafür also gar nicht nötig (Befund B1). Die numerische Suche fand 1068 Automorphismen der Sedenionen, alle von der behaupteten
Form; Der(A₄) hat die Dimension 14. Offen bleiben nur Formulierungen (W1 bis W4).

## Befunde

### ERROR
Keine.

### GAP
Keine.

### Bemerkung zum Beweisweg

**B1 (Lemma .8 gilt schon ab n = 3; Lemma .9 und .10 sind entbehrlich).** Lemma .8 benutzt n ≥ 4 nur an einer Stelle: „By
Lemma v5-r159.5(c) (here n ≥ 4), u′ ∈ 𝒜_n and p + u′ ∈ 𝒜_n“. Für n = 3 ist 𝒜₃ = Im 𝕆 (F1), also gilt beides trivial, mit
u′ = (0,1) = e₄ ∈ A₃. Alles andere im Beweis (φ(𝒞) = 𝒞 aus Lemma .6, der Claim, die Fallunterscheidung, das Aufspannen)
verlangt nur n ≥ 3. Damit folgt φ(P₀) = P₀z₀ für die Sedenionen direkt.
*Vorschlag:* Lemma .8 für n ≥ 3 aussprechen und schreiben: „for n = 3 this is clear, as 𝒜₃ = Im 𝕆; for n ≥ 4 it is
Lemma v5-r159.5(c)“. Lemma .10 entweder streichen oder ausdrücklich als zweiten, unabhängigen Beweis für n = 3 führen, der
Theoremlet v5-r158.3 nicht für die Phase braucht. Keine weiteren Hilfsmittel nötig (F1 wird schon benutzt).

### WORDING

- **W1 („What is used“, Überschriften .9/.10).** Der Zusatz „uses F1“ steht nur bei .9 und .10. F1 geht aber schon in
  Lemma .5(c) ein (𝒜₃ = Im 𝕆) und damit in .6 und .8 für alle n. Vorschlag: auch bei .5 nennen.
- **W2 (Lemma .10, Schritt 1).** „Im 𝕆 = ⊕ U_λ“ steht ohne Grund da. Ein Halbsatz genügt: die Komponenten von [p;1] in den
  V_λ sind ε-fest, weil [p;1] es ist und εV_λ = V_λ, liegen also in P₀.
- **W3 (Lemma .10, Schritt 4 bis 6).** Bezeichnungen doppelt: A, B sind lineare Abbildungen und A_k Algebren; e ist
  Einheitsvektor in Schritt 6 (ii) und Exponent in (A). Nicht mehrdeutig, aber vermeidbar.
- **W4 (Einordnung von Wilmot, arXiv:2512.07210v4).** Falls die Runde den Widerspruch erwähnt: er liegt nicht an der hier
  benutzten Definition. Wilmot nennt dieselbe Bedingung φ(xy) = φ(x)φ(y), behauptet aber (Satz 8 und S. 27) eine Lie-Algebra
  vom „rank 49“; das ist mit dim Der(A₄) = 14 unverträglich. Gelesen wurden nur Auszüge; wo sein Argument bricht, ist nicht
  untersucht.

## Was im Einzelnen angegriffen wurde

- **Automorphismus = bijektiv, ℝ-linear, multiplikativ:** genügt. φ(1) = 1 braucht die Surjektivität, die Isometrie nur
  x² = ξ² − |x′|² + 2ξx′.
- **.5(b):** Nullvektoren, reelle Vielfache und Anteil längs u sind richtig behandelt (a = 0 oder b′ = 0 eingeschlossen).
- **.6, 𝒩 für n = 3:** 𝒩 = ℝu stimmt, obwohl dort jedes p ∈ Im 𝕆 zulässig ist; die Fälle z₁ ≠ 0 und z₁ = 0 decken alles ab.
- **.7:** Der Wechsel (z₀, g₀) → (−z₀, −g₀) ändert [g₀p; z₀] nicht, macht z₀³ = 1 und erhält alle benutzten Gleichungen.
- **.8:** Fälle p* ∥ u′* und p ∈ ℝu′ vollständig; der Claim stimmt auch bei z₃⁰ = 0.
- **.10:** ετε = τ⁻¹, h hermitesch, εV_λ = V_λ, (1) mit Konjugierten, λ² = κ, κ³ = 1, s = κ², (2), (3), (4), (5), (6)
  nachgerechnet; in (6) entsteht genau −2X₊∧(X₋∧Y). Die vier Teilfälle von Schritt 6 schließen dim E₋ = 1, …, 7 aus.
- **(A), (B), (C):** Eindeutigkeit (r = −1 scheidet wegen c³ = 1 aus), Vertauschen und inneres direktes Produkt unter der
  injektiven Hebung stimmen; Teil (6) von v5-r157.2 braucht nur „g⊗1 bildet jedes O_v auf sich ab“.

## Skript `gegenlesen_2_pruefung.py` (Ausgabe `gegenlesen_2_out.txt`)

Eigene Verdopplung, numpy in Gleitkomma, Saat 1592, Laufzeit 227 s, **0 FAIL**.

- **Derivationen:** Dimension 14 für A₃, A₄, A₅ (nächster Eigenwert der Normalmatrix 8, 12, 24, also klare Lücke); auf A₄, A₅
  gilt D(u) = 0 und D = D′ ⊕ D′ auf 2·10⁻¹⁵.
- **Suche nach Automorphismen von A₄** (‖φ(e_ie_j) − φ(e_i)φ(e_j)‖², gedämpftes Gauß-Newton):

| Start | Starts | Lösungen | Verletzungen | größte Abweichung |
|---|---|---|---|---|
| Haar-zufällig in O(15), Suche auf O(15) | 355 | 169 | 0 | 7,5·10⁻¹³ |
| wie oben, Startbild von u senkrecht auf u | 147 | 73 | 0 | 7,1·10⁻¹³ |
| gestörter Automorphismus, 15×16 Matrix ganz frei | 828 | 826 | 0 | 2,0·10⁻¹³ |

  Alle sechs Klassen (e, k) kommen in jeder Reihe vor. Der kleinste Rest der Nicht-Lösungen auf O(15) ist 168.
- **φ(u) vorgegeben als cos t·u + sin t·e₁:** Rest 0 nur bei t = 0; bei 2°, 10°, 45°, 90° bleibt 0,032, 0,79, 14,5, 28.
- **Lemma .5(b) umgekehrt geprüft:** je 200 unabhängig gesuchte alternative Elemente von A₄ und A₅, alle [p;z] + βu mit
  alternativem p.
- **Lemma .5(a), .6, .8 (Claim), .9(a) bis (e), .7, Eindeutigkeit in (A):** ohne Abweichung; .8 dabei auch für n = 3.
- **Lemma .10:** von allen Eigenwert-Mustern aus 12. Einheitswurzeln, die (1) erfüllen, sind genau 24 möglich, alle mit
  λ² = κ, κ³ = 1. Für die echte Gradierung E₊ = Im ℍ, E₋ = ℍℓ stimmen die Produktformel für ⋆ und (6)-Differenz auf 10⁻¹²,
  (6) selbst ist verletzt, und kein orthogonales g erfüllt (4) (kleinster Rest 24 aus 40 Starts).

## Grenzen

- Eine erste Fassung der Suche (freie Matrix, Haar-Start) fand **keine** Lösung (3 FAIL): sie fällt auf φ = 0 auf Im A₄
  (Rest 15). Danach wurde auf O(15) umgestellt. Das setzt Lemma .4 voraus; ohne diese Einschränkung laufen nur die gestörten
  Starts. Der untaugliche Weg steht als solcher in der Ausgabe.
- Die Suche ist stochastisch und kein Beweis der Vollständigkeit; Gleitkomma, keine exakte Rechnung.
- Keine Automorphismen-Suche auf A₅ und höher (dort nur Derivationen und Lemma-Proben), Derivationen von A₆ nicht gerechnet.
- Der Gebrauch von v5-r155 und v5-r157 wurde nur an den zitierten Stellen geprüft, Teil (6) also relativ zum Rest von v5-r157.2.
