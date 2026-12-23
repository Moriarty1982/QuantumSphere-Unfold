# Gegenlesen 1: Beweis v5-r158 (H641, Morenos Theorem 3.3)

Gelesen: `notes/research/moreno_satz_h641/beweis_v5_r158.tex` (v5-r158.3 bis 9), dazu Lemma v5-r155.3 mit Beweis und der Abschnitt
„Alternative elements“ im Beweis von v5-r157.2 (5). Gegenleser: Modell-Instanz (Claude Opus 5.6), kein Mensch. Jeder Schritt von Hand
nachgerechnet; die Rechnung am Ende ist nur Kontrolle.

## Ergebnis

**Kein Fehler, keine Lücke gefunden.** (A) und (B) folgen für alle n ≥ 3 aus den zugelassenen Mitteln. Es bleiben Kleinigkeiten im Wortlaut.

## Je Teil

- **Notation: in Ordnung.** D = {1,u}^⊥ stimmt (1^⊥: Realteil von w₁ null; u^⊥: Realteil von w₂ null). Reelle Einträge
  annullieren den Assoziator (155.3 (a), (b)).
- **Lemma 4: in Ordnung.** (a) Alle vier Terme und Vorzeichen stimmen. Die Induktion braucht beide Gleichungen für A_k; die zweite folgt
  auf Stufe k+1 aus der ersten, also ist sie verfügbar. (b), (c) stimmen, die Normmultiplikativität wird nicht benutzt.
- **Lemma 5: in Ordnung.** (b) ist die Linearisierung von (a), (c) folgt aus (b) mit bb reell. Zurückführung auf reine x, y: a, c rein,
  b, d beliebig, richtig. xy, yx, (xy)x, x(yx) stimmen; die zweiten Einträge sind termweise gleich. b̄(bc) = β²c − b′(b′c) und
  (cb̄)b = β²c − (cb′)b′ (gemischte Terme heben sich). (*) in allen vier Fällen nachgerechnet:
  (β,δ) beide Seiten 2βδa; (β,d′) und (b′,δ) beide Seiten 0; (b′,d′) führt mit (b) für A_k genau auf
  (d′b′+b′d′)a = a(d′b′+b′d′), und die Klammer ist reell nach Lemma 4 (c). Kein Zirkel: Lemma 4 benutzt Lemma 5 nicht, und
  (b), (c) werden nur auf Stufe k benutzt.
- **Lemma 6: in Ordnung.** Benutzt nur |ae_x| = |a| für Basiselemente (155.3 (e)) und die Unabhängigkeit der Spur von L_aᵀL_a von der Basis.
- **Lemma 7: in Ordnung.** (a), (b) stimmen. (c) komponentenweise: beide Seiten (−z₂w₁+w₂z₁, −w₂z₂−z₁w₁). (d) ist die
  Konjugation von (c), je zwei Vorzeichen heben sich, z̄ durchläuft alles. (e) gilt für alle w, w′ ∈ D ohne Zusatz
  (nicht w ⊥ w′, nicht w ≠ w′): w(w′u) = −w(uw′) = u(ww′), gebraucht werden nur w′u = −uw′ und (d) für w ∈ D.
- **Lemma 8: in Ordnung.** Konjugationen und beide Einträge stimmen; der erste ist 𝒜c + (a,d̄,b), der zweite 𝒜d + (b,c̄,a) = 𝒜d − (a,c̄,b).
  „Alternativ ⇔ 𝒜 = −N und S = 0“ ist richtig: d = 0 liefert beides einzeln, die Umkehr ist klar.
- **Beweis von (B): in Ordnung.**
  - Reduktion: S ist auf V×V bilinear und schiefsymmetrisch, also überall null; V ∩ u^⊥ hat Dimension ≥ 1, also gibt es a ∈ V ∩ D, |a| = 1.
  - Form von b: (a,u,b′) = −(ab′)u + u(ab′) und (a,u,u) = 0 stimmen. Daraus ab′ = r+su, r = 0, a(au) = −u, a(ab) = sã − qu; mit
    (a,a,b) = 0 folgt b = −sã + qu. Mit Orthonormalität von ã, u folgt s²+q² = 1. b′ = 0 ist nicht ausgeschlossen und stört nicht.
  - H: alle sechs Orthogonalitäten und die vier Normen stimmen.
  - x ∈ H^⊥: x ∈ D (aus x ⊥ 1, u); ax rein (x ⊥ a) und ax ⊥ u (x ⊥ ã), also ax ∈ D. Damit sind alle Berufungen auf 7 (e) mit
    (a,x), (ax,a), (x,a) und auf 7 (d) mit w = a zulässig.
  - (a,x,u) = −2u(ax) und (a,x,ã) = −2u(a(ax)) stimmen, mit Flexibilität (ax)a = a(xa) = −a(ax).
  - Schluss: s·a(ax) = q·ax; die Schiefsymmetrie von L_a gibt q|ax|² = 0. Für q ≠ 0 und für q = 0 (dann s = ±1) folgt ax = 0.
  - Spur: |a·1|² + |aa|² + |aã|² + |au|² = 1+1+1+1 = 4, der Rest ist 0. Lemma 6 verlangt 2ⁿ·|a|² = 2ⁿ ≥ 8. Widerspruch. n ≥ 3 wird
    genau hier gebraucht; für n = 2 wäre 4 = 4, passend dazu, dass (B) in den Quaternionen falsch ist.
- **Beweis von (A): in Ordnung,** auch für a = 0 (𝒜 = L_b²), b = 0 (λ = 0) und a = b = 0. In der Umkehrung ist „eines ist
  Vielfaches des anderen“ auch dann richtig, wenn eines null ist.
- **Korollar 9: in Ordnung.** v5-r157.2 (5) benutzt den zitierten Satz nur für (p⊗w, p⊗w′) mit imaginären Einträgen in A_j, j ≥ 3, in
  beiden Richtungen und mit derselben Definition ((xx)y = x(xy) für alle y). Das ist (A) mit n = j. Der Induktionsanfang j = 3 benutzt
  weiter F1, das sagt das Korollar offen. Der Oktonionen-Schritt aus v5-r157 ist (B) für n = 3. Die Zahl 3^{n−3} = 3^k stimmt.
- **Versteckte Voraussetzungen: keine gefunden.** Im Beweis von (A) und (B) wird weder Alternativität der Oktonionen noch
  Normmultiplikativität, Assoziativität oder Kommutativität benutzt. |zu| = |z| und |ae_x| = |a| sind direkt begründet.

## FEHLER

Keine.

## LÜCKEN

Keine.

## KLEINIGKEITEN

1. „What is used“ (F1 und Literatur nicht benutzt) gilt für (A) und (B), nicht für Korollar 9 (F1 und die Lemmata aus v5-r155/r157). Ein
   Halbsatz „for (A) and (B)“ würde das klären.
2. (B), Reduktion: „By Lemma v5-r158.5“ genauer „(a) und (b)“.
3. (B): bei „(ax)u = −u(ax)“ und bei aa = −1 fehlt der Verweis (Lemma 7 (e) bzw. 4 (c)); beides ist unmittelbar.
4. Schreibweisen wie `\bar ca`, `\bar ae` (gemeint c̄·a, ā·e) sind im Satz leicht als Konjugation des Produkts zu lesen; `\bar c\,a` wäre klarer.
5. Lemma 7 für k = 1: D = {0}, die Aussagen (c) bis (e) sind dort leer; kein Problem.
6. Freiwillig: Auch F1 im Korollar ließe sich ersetzen. Für x = (a, b′) + βu in A₃ (a, b′ rein in A₂) geben Lemma 8 und die Assoziativität
   von A₂ L² = −N für (a, b′); mit Lemma 7 (d) (L_wL_u + L_uL_w = 0) und u(uz) = −z folgt L_x² = −|x|². Gebraucht wird zusätzlich nur
   „A₂ ist assoziativ“ (elementar aus der Verdopplung).

## Kontrollrechnung (ersetzt keinen Schritt)

Eigene Python-Implementierung der Verdopplung, ganzzahlig bzw. in Brüchen, Saat 158, Skript nicht abgelegt. Lemma 4 (a), 5 (a) bis (c), 7 (c) bis (e) und
8: für k = 1 bis 5 je 20 zufällige Sätze, keine Abweichung. Assoziator-Formeln auf H^⊥: k = 3, 4, 5, keine Abweichung. Dimension von
{b rein: (a,x,b) = 0 für alle x} an Basiselementen, Summen/Differenzen zweier Basiselemente und Zufallsvektoren: n = 3 und 4 immer 1, wie (B) sagt; n = 2 immer 3.

## Nicht geprüft

- Morenos Originalarbeit (Wortlaut von Theorem 3.3 nur nach dem Zitat in v5-r157).
- Theoremlet v5-r157.2 (5) über den Abschnitt „Alternative elements“ hinaus, und die dort benutzten Lemmata v5-r155.4 und .5.
- Die Skripte k916 und ihre Ausgaben, die Vorab-Notiz und die LaTeX-Übersetzung.
