# Gegenlesen 1: Beweis v5-r159 (H642)

Gegenleser: Modell-Instanz Claude Opus 5.6 (Subagent), 23.12.2026. Kein Mensch hat geprüft. Gelesen: `beweis_v5_r159.tex` (Stand
Commit 59f0f51) vollständig, die Vorab-Notiz und die zitierten Aussagen im Wortlaut (v5-r155.3, v5-r157.2 bis .4, v5-r158.3, .4, .5, .7, .8).

## Urteil

Ich habe jeden Schritt der Lemmata v5-r159.4 bis .10 und des Beweises von (A), (B), (C) von Hand nachgerechnet und finde **keinen
Fehler und keine Lücke**. Jedes Zitat sagt das, wofür es benutzt wird, und es kommt kein Hilfsmittel außerhalb der zugelassenen
Liste vor (nicht benutzt: F2, Lie-Theorie, Struktur von G₂, Literatur). **(a) Der Fall n ≥ 4 (Stufen ab 5) ist vollständig bewiesen.
(a′) Der Fall n = 3 (Sedenionen) ist vollständig bewiesen**, mit F1. Wichtigste Bemerkung (kein Mangel): Die Einschränkung n ≥ 4 in
Lemma .8 ist unnötig. Mit 𝒜₃ = Im 𝕆 (F1) gilt der Beweis von Lemma .8 wörtlich auch für n = 3; die Lemmata .9 und .10 sind richtig,
aber für den Satz entbehrlich.

## Befunde

**ERROR:** keine.

**GAP:** keine.

**WORDING** (keine logische Folge):

1. **Lemma .8, „(here n ≥ 4)“; Vereinfachung.** n ≥ 4 wird nur für „u′ ∈ 𝒜_n und p + u′ ∈ 𝒜_n“ angeführt (Lemma .5(c), dort für
   m ≥ 4). Für m = 3 gilt beides trivial, weil 𝒜₃ = Im 𝕆 nach F1 ein Vektorraum ist. Alle übrigen Schritte (Lemma .5(b), Lemma .6,
   Claim, Fall p* ∥ u′*, Aufspannen, Dimension) gelten schon für n ≥ 3. Vorschlag: Lemma .5(c), letzter Satz, für m ≥ 3 formulieren
   (m = 3: F1) und Lemma .8 für n ≥ 3. Lemma .9 und .10 können dann entfallen oder als zweiter, unabhängiger Weg für n = 3 stehen
   bleiben. Kein weiteres Hilfsmittel nötig.
2. **Wo F1 eingeht.** Nur Lemma .9 und .10 tragen den Zusatz „uses F1“. F1 wird aber schon in Lemma .5(c) benutzt
   (𝒜₃ = Im 𝕆, Induktionsanfang) und damit in Lemma .6, .8, also auch für n ≥ 4. Zugelassen, sollte aber dort dabeistehen.
3. **„What is used“.** (B) und (C) benutzen die Definition von Σ_n und (C) den Beweis von Teil (6) des Theoremlets v5-r157.2; dieses
   fehlt in der Liste.
4. **Lemma .7, vorletzter Satz.** Lemma v5-r157.4(c) verlangt, dass g mit der Konjugation vertauscht. Das ist nach Konstruktion klar
   (g(1) = 1, g(Im A_n) = Im A_n), wird hier aber nicht gesagt, erst später unter „Commuting“. Ein Halbsatz genügt.
5. **Lemma .10, Schritt 1.** „Im 𝕆 = ⊕ U_λ“ ist knapp: P = ⊕ V_λ, V_λ = (V_λ ∩ P₀) ⊕ (V_λ ∩ P₀)u und P = P₀ ⊕ P₀u; der P₀-Teil der
   Zerlegung eines Elements von P₀ gibt die Behauptung. Ein Satz mehr wäre lesbarer.
6. **Lemma .10, Schritt 6 (i)** ist entbehrlich: E₊ ≠ 0 folgt in (iii) aus v = X₋Y ∈ E₊; (ii) schließt dim E₋ = 1 aus.

## Nachgerechnet, Punkt für Punkt

- **.4:** Kennzeichnung der reinen Elemente ≠ 0 über x² ∈ ℝ_{<0}; Isometrie; Umkehrabbildung. Richtig.
- **.5(a):** L_Y L_u = −L_u L_Y ist v5-r158.7(d) mit w = Y ∈ D; L_u² = −1 aus .7(a); XX = YY − β², L_X² = L_Y² − β². Der Alternator
  bleibt gleich. **(b), (c):** Theoremlet v5-r158.3(A) wird nur für reine a, b′ und n ≥ 3 benutzt. Richtig.
- **.6:** 𝒩 = ℝu; beide Fälle z₁ ≠ 0 und z₁ = 0 geben unabhängige Komponenten. φ(𝒩) = 𝒩 braucht φ(𝒜) = 𝒜, vorhanden.
- **.7:** z̄₀³ reell, weil p ∧ q = ±e₃ ≠ 0; z₀³ = ±1; der Vorzeichenwechsel ändert z₀³ und lässt [g₀p; z₀] fest; ψ^k gibt ζ̄^k;
  Übereinstimmung auf P₀ und ℂ_u reicht wegen P = P₀ ⊕ P₀u. Richtig.
- **.8:** Claim (Determinante = u-Koeffizient von z̄₁z₂) richtig, auch wenn z₃⁰ = 0. Fall p* = λu′*: c = λz_p z_{u′}⁻¹, die
  ℂ_u-Linearität gibt [p; 1] = [u′; c], also p ∈ ℝu′, Widerspruch. Richtig.
- **.9:** (a) bis (e) richtig, alle drei Paare (x, y), (y, z), (z, x) sind zulässig (w ⊥ x, y, z).
- **.10:** ετε = τ⁻¹; h hermitesch und positiv; εV_λ = V_λ (die zwei Konjugationen heben sich auf); (1); λ₄² = λ_i², κ³ = 1,
  κ̄² = κ, s² = κ⁴ = κ; (2) mit conj(s²) = s; ψ^{−m}τψ^{−m} = ±s·s⁻⁴ = ±1; (3); g orthogonal; Vorzeichen in ⋆ mit ūu = 1,
  conj(u) = −u, conj(u²) = −1; (4), (5); in (6) bleibt genau 2X₊ ∧ (X₋ ∧ Y) = 0; Dimensionsargument 1, 6, 5. Richtig.
- **(A):** Existenz, Vertauschen, Eindeutigkeit (r = −1 scheitert an c³ = c′³ = 1), direktes Produkt richtig. **(B):** Induktion richtig;
  ε_t^{(m)} ⊕ ε_t^{(m)} = ε_t^{(m+1)}, ebenso für ψ. **(C):** Teil (6) von v5-r157.2 benutzt von g nur g(O_v) = O_v; G₂ ist im
  Bestand als Aut(𝕆) definiert (v5-r155), der Wortlaut der Voraussetzung passt also.

## Numerische Proben

Eigenes Skript (`/tmp/ref1/chk.py`, nicht im Repo; eigene Verdopplung, ganze Zahlen exakt, ψ modulo einer Primzahl mit √3; Saat 15901).
Die Proben zeigen keine Allgemeinheit.

```
r157.3(b) n=3,4,5: je 100 Proben, 0 Abweichungen
.5(a) n=3,4,5 (L_Y L_u = -L_u L_Y, L_u^2 = -1, Alternator gleich): je 100 Proben, 0 Abweichungen
.5(b) m=4,5 Elemente [p;z]+beta u alternativ: je 40 Proben, 0 Abweichungen
.6 m=4,5 x+y mit dem y des Beweises nicht alternativ: je 40 Proben, 0 Abweichungen
.9(a,c,d): 500 Proben, 0 Abweichungen;  .9(e) skaliert: 300 Proben, 0 Abweichungen
Schritt 5, E+ = Im H, E- = H l, Y in E-: X*(X*Y) - X^(X^Y) = -2 X+^(X-^Y): 300 Proben, 0 Abweichungen, 300 mal != 0
psi, eps Automorphismen, (eps psi)^2 = 1 auf A_4: 100 Proben, 0 Abweichungen
dim Der A_3, A_4, A_5 = 14, 14, 14 (Rang modulo 2147483629)
n=3: (a, beta+b') alternativ <=> a, b' abhängig, a, b' beliebig in Im O: 200 Proben, 0 Abweichungen (stützt Bemerkung 1)
```

Grenze: Die Beweise der zitierten Lemmata der Runden r155, r157 und r158 wurden nicht eigens nachgerechnet; abgeglichen ist ihr Wortlaut.
