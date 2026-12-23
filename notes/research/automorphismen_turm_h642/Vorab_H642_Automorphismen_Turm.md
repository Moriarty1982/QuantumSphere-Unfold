# Vorab-Notiz H642: Die volle Automorphismengruppe im Turm selbst beweisen

**Stand:** 23.12.2026, vor dem Ausschreiben des Beweises, vor jeder Rechnung, vor der Gegenprobe und vor dem Gegenlesen
festgelegt. Wahl des Autors vom 23.12.2026 (19:05 UTC) auf der Karte nach H641: „Automorphismen ab Stufe 7 beweisen“ (selbst
beweisen, dass Browns Gruppe ab Stufe 7 alle Automorphismen enthält; dann hängt die Zahl der Sorten an keinem Zitat mehr).
Nummern: H642, k917 (gegen main fa83013 geprüft, keine offenen PRs mit diesen Nummern), Runde voraussichtlich v5-r159. Modell:
Claude Fable 5.2 (Cloud-Thread) für Satz, Beweis, Kriterien und Urteil; Rechnung, Gegenprobe, Gegenlesen und Buchführung durch
Subagenten (Sonnet, das Gegenlesen mit Opus) und Wolfram.

**Blindheit (offen gesagt): überwiegend nicht blind.** Die Aussage ist bekannt (Brown 1967 für die Stufen 4, 5, 6; Eakin und
Sathaye 1990 für alle Stufen). Beide Beweise sind **nicht gelesen** (Brown S. 417 nicht lesbar, Eakin und Sathaye nicht
zugänglich, siehe `Literatur_H640.md`). Der Beweisweg unten ist **vor dieser Notiz von Hand skizziert**, ohne Rechner. Nicht
blind sind auch die Ansagen A1 (Literatur) und A2 für Stufe 4 (2688 steht im Bestand). **Blind sind:** ob die ausgeschriebene
Fassung das Gegenlesen besteht, alle Rechenproben, die Zahlen 5376 und 10 752 in Ansage A2 (Stufen 5 und 6, nie gerechnet) und
die Zahl 14 in A1 für die Stufen 5 und 6 im Bestand (nie gerechnet).

**Angehaltener Strang:** keiner berührt. Reine Algebra hinter H638 bis H641.

## Frage

H640 (Runde v5-r157), Teil (6): Die Sorten von Kopien sind die Bahnen unter der vollen Automorphismengruppe, **falls** jeder
Automorphismus von A_n ein Produkt aus einem g ⊗ 1 (g ∈ G₂) und einem Element von Σ_n ist. Das war für n = 4, 5, 6 ein Zitat
(Brown) und für n ≥ 7 ein Zitat aus zweiter Hand (Eakin und Sathaye); ein Vorabdruck (Wilmot, arXiv:2512.07210) widerspricht
Brown schon für die Sedenionen. Hier soll der Satz im Bestand selbst bewiesen werden. Der Auftrag nennt Stufe 7 aufwärts; der
skizzierte Weg deckt alle Stufen ab 4, das wird mit versucht und im Kriterium getrennt gewertet.

## Vorwissen geprüft

- **H640** (`notes/research/kopien_turm_sorten_h640/`, Runde v5-r157): Lemma v5-r157.3 (eine Verdopplung: A_t = ℂ_u ⊕ P,
  [p; z][q; w] = −⟨p, q⟩ z̄w + [p ∧ q; conj(zw)], [p; z]w = [p; zw]), Lemma v5-r157.4 (ε_t, ψ_t sind Automorphismen,
  ψ_t[p; z] = [p; z ζ̄], Ordnungen 2 und 3, Hebungen), Teil (2) (Σ_n ≅ S₃^(n−3)), Teil (6) mit Zitat. Folgetest in der
  Ergebnis-Notiz: „den Satz über die volle Automorphismengruppe … selbst beweisen (macht Teil 6 unbedingt)“.
- **H641** (`notes/research/moreno_satz_h641/`, Runde v5-r158): Satz v5-r158.3 (A) für **reine** a, b; Lemma v5-r158.4
  (Adjunktion), .5 (Flexibilität), .7 (Regeln für u, insbesondere w(uz) = −u(wz) für w ∈ D), .8. Grenze dort: Elemente mit
  Anteil längs u sind nicht erfasst. Dieser Anteil wird hier gebraucht und ist neu zu beweisen (Schritt 2).
- **Literatur** (`Literatur_H640.md`, Fragen 3, 4, 6): Aussage „Aut(A_{n+1}) = Aut(A_n) × Σ₃, n ≥ 3“ nur aus zweiter Hand;
  Wilmot widerspricht für die Sedenionen. Kein Beweis gelesen.
- **Bestand zu Zahlen:** 2688 Automorphismen der Sedenionen, die die Basis bis auf Vorzeichen permutieren (Erkundung „Frames im
  flachen Vier-Sektoren-Bild“, Punkt 62; Seed_Liste.md). Die Dimension der Derivationen von A_n für n ≥ 4 ist im Bestand nicht
  gerechnet (Suchmuster „derivation“, „Derivationen“: nur g₂ für die Oktonionen, k260).
- **Seed-Liste:** kein Eintrag betroffen. P3 und B4 bleiben.

## Bezeichnungen (wie in H640 und H641)

A₀ = ℝ, A_{k+1} = A_k × A_k mit (a, b)(c, d) = (ac − d̄ b, da + b c̄). u = (0, 1), ℂ_u = span{1, u}, P = ℂ_u^⊥,
[p; z] = (z₀p, z₁p) für reines p ∈ A_n und z = z₀ + z₁u, P₀ = {[p; 1]}. p ∧ q = ½(pq − qp). ε = ε_{n+1}, ψ = ψ_{n+1} (Browns
Abbildungen), θ ⊕ θ die Hebung. Ein **Automorphismus** ist eine bijektive ℝ-lineare Abbildung φ mit φ(xy) = φ(x)φ(y). Ein
**alternatives Element** x erfüllt (xx)y = x(xy) für alle y. 𝒜_m = Menge der reinen alternativen Elemente von A_m.

## Satz (Behauptung)

**Satz A.** Sei n ≥ 3. Jeder Automorphismus φ von A_{n+1} lässt sich eindeutig schreiben als φ = ε^e ψ^k (g ⊕ g) mit
e ∈ {0, 1}, k ∈ {0, 1, 2} und einem Automorphismus g von A_n. Also Aut(A_{n+1}) = Aut(A_n) × ⟨ε, ψ⟩ ≅ Aut(A_n) × S₃.

**Folgerung B.** Für jedes m ≥ 4 ist jeder Automorphismus von A_m ein Produkt aus der Hebung eines Automorphismus der
Oktonionen und einem Element von Σ_m; Aut(A_m) ≅ Aut(𝕆) × S₃^(m−3).

**Folgerung C.** Teil (6) des Satzes v5-r157.2 gilt ohne Zitat: Die Sorten sind die Bahnen der Kopien unter der vollen
Automorphismengruppe von A_n, für alle n ≥ 4.

## Beweisweg (von Hand skizziert, vor dieser Notiz)

Zugelassen: die Verdopplungsformel, Lemma v5-r155.3, die Runden v5-r157 (Lemma .3, .4) und v5-r158 (Satz .3 und Lemmata),
elementare lineare Algebra (einschließlich Spektralsatz für unitäre Abbildungen) und F1 (𝕆 ist alternativ, beidseitig).
**Nicht** benutzt werden sollen: F2, Lie-Theorie, die Struktur von G₂ und jede Literatur.

1. **Isometrie.** φ(1) = 1; x ist rein und ≠ 0 genau dann, wenn x² ein negatives Vielfaches der Eins ist. Also bildet φ reine
   Elemente auf reine ab, ist eine Isometrie und erhält die Menge der alternativen Elemente.
2. **Alternative Elemente mit Anteil längs u.** Für reine a, b′ ∈ A_n (n ≥ 3) und reelles β ist (a, β + b′) genau dann
   alternativ, wenn (a, b′) es ist: mit Y = (a, b′) gilt L_Y L_u = −L_u L_Y (Lemma v5-r158.7(d)), L_u² = −1 und
   Yu = −uY. Mit Satz v5-r158.3 (A): 𝒜_{n+1} = {[p; z] + βu : p ∈ 𝒜_n}. Folgen: 𝒜_m enthält alle Basiselemente,
   spannt die reinen Elemente auf, und x ∈ 𝒜_{n+1} ⇒ x + βu ∈ 𝒜_{n+1}.
3. **u bis aufs Vorzeichen.** 𝒩 = {x ∈ 𝒜_{n+1} : x + y ∈ 𝒜_{n+1} für alle y ∈ 𝒜_{n+1}} ist genau ℝu (für x = [p; z] + βu
   mit [p; z] ≠ 0 nimmt man q ∈ 𝒜_n unabhängig von p und y = [q; 1] oder [q; u]). φ erhält 𝒩, also φ(u) = ±u. Nach Verknüpfung
   mit ε: φ(u) = u. Dann lässt φ ℂ_u punktweise fest, erhält P und vertauscht mit der Rechtsmultiplikation mit ℂ_u.
4. **Phase, n ≥ 4.** φ erhält 𝒜_{n+1} ∩ P = {[p; z] : p ∈ 𝒜_n}. Ist [p₁; z₁] + [p₂; z₂] = [p₃; z₃] mit unabhängigen p₁, p₂,
   so ist z₁/z₂ reell. Für p ∈ 𝒜_n, p ∉ ℝu′ (u′ = (0, 1) ∈ A_n) ist p + u′ ∈ 𝒜_n; also haben φ[p; 1] und φ[u′; 1] dieselbe
   Phase bis aufs Vorzeichen. Da 𝒜_n aufspannt: φ(P₀) = P₀ z₀ mit |z₀| = 1.
5. **Phase, n = 3 (Sedenionen), mit F1.** τ = εφε φ⁻¹ ist ein Automorphismus mit τ(u) = u und ετε = τ⁻¹, also unitär auf P mit
   Eigenräumen, die von reellen Unterräumen U_λ ⊂ Im 𝕆 kommen, und U_λ ∧ U_μ ⊂ U_{conj(λμ)}. Mit orthonormalen
   Eigenvektoren x, y, z = xy, w und (xw)(yw) = −z (aus der linearisierten Alternativität) folgt λ² = κ für alle Eigenwerte,
   κ³ = 1; also τ = s·t mit s³ = 1 und t = ±1 auf E_± ⊂ Im 𝕆. Nach Verknüpfung mit einer Potenz von ψ: εφε = tφ. Dann ist
   φ[p; 1] = [P₊gp; 1] + [P₋gp; u] mit orthogonalem g, und g überführt ∧ in das Produkt
   X ⋆ Y = X₊∧Y₊ − X₋∧Y₋ − X₊∧Y₋ − X₋∧Y₊. Aus p ∧ (p ∧ q) = −|p|²q + ⟨p, q⟩p für ∧ und für ⋆ folgt
   X₊ ∧ (X₋ ∧ Y) = 0 für alle X₊ ∈ E₊ und orthogonale X₋, Y ∈ E₋; das erzwingt E₋ = 0. Also φ(P₀) = P₀ z₀.
6. **Von der Phase zu S₃.** Aus φ[p; 1] = [gp; z₀] und der Produktformel: ⟨gp, gq⟩ = ⟨p, q⟩ und
   [g(p ∧ q); 1] = [gp ∧ gq; z̄₀³]; also z₀³ = ±1, nach Vorzeichenwechsel z₀³ = 1 und g(p ∧ q) = gp ∧ gq. Dann ist
   φ = ψ^k (ĝ ⊕ ĝ) mit dem Automorphismus ĝ(ξ + p) = ξ + gp von A_n. Eindeutigkeit und direktes Produkt aus den Bildern von
   u und [p; 1].
7. **Folgerungen B, C** durch Induktion und Teil (2), (6) von v5-r157.2.

## Ansagen (für die Rechnung)

- **A1 (aus Satz A; für n ≥ 5 im Bestand nie gerechnet):** Der Raum der Derivationen von A_n (lineare D mit
  D(xy) = D(x)y + xD(y)) hat für n = 3, 4, 5, 6 die Dimension 14. (Grund: Aut(A_n) ist Aut(𝕆) mal eine endliche Gruppe.)
- **A2 (blind für n = 5, 6):** Die Zahl der Automorphismen von A_n, die die Basis {e_x} bis auf Vorzeichen permutieren, ist
  1344 · 2^(n−3): 1344 (n = 3), 2688 (n = 4, Bestand), **5376** (n = 5), **10 752** (n = 6). (Grund: in der Zerlegung aus
  Satz A muss k = 0 sein und g die Basis bis auf Vorzeichen permutieren.)
- **A3 (blind in den Zahlen):** exakte Proben (ganzzahlige Zufallsvektoren, feste Saat 642) geben keine Abweichung.

## Kriterien (vorab)

- **a (Beweis, Stufen ab 5; deckt den Auftrag „ab Stufe 7“):** Die Runde enthält einen Beweis von Satz A für alle n ≥ 4
  (Schritte 1 bis 4, 6), jeder Schritt ausgeschrieben, gestützt nur auf die zugelassenen Mittel. Zwei unabhängige Gegenleser
  (Modell-Instanzen) finden am Ende keinen Fehler und keine Lücke. Regel für gefundene Lücken wie in H639 bis H641: eine Lücke,
  die ohne Änderung der Aussage und ohne weitere Hilfsmittel geschlossen wird, lässt a erfüllt („mit geschlossenen Lücken“),
  wird aber einzeln genannt. Braucht die Schließung ein weiteres Hilfsmittel, ist a nur teilweise erfüllt. Ein nicht
  behebbarer Fehler oder ein Gegenbeispiel: a nicht erfüllt. Solange a′ nicht erfüllt ist, ruht die Folgerung B für die Stufe
  4 auf Browns Satz (Zitat) und gilt Satz A nur ab n = 4.
- **a′ (Beweis, Stufe 4):** dasselbe für den Fall n = 3 (Schritt 5), mit F1 als einzigem Zusatz.
- **b (exakte Proben, k917):** mit ganzzahligen Zufallsvektoren, exakt gerechnet, je mindestens 200 Stichproben:
  b1 Schritt 2 für n = 3, 4, 5: Alternator von (a, β + b′) gleich dem von (a, b′), und L_Y L_u + L_u L_Y = 0;
  b2 Schritt 3 für n = 3, 4, 5: für zufällige x ∈ 𝒜_{n+1} ∖ ℝu ist x + y mit dem y aus dem Beweis nicht alternativ, und
  x + βu ist alternativ; b3 Schritt 4: die Aussage über z₁/z₂ (Determinante) auf Zufallsdaten; b4 Schritt 5 in 𝕆:
  A(yw) + y(Aw) = (Ay + yA)w, p ∧ (p ∧ q) = −|p|²q + ⟨p, q⟩p, und für die Zerlegung E₊ = Im ℍ, E₋ = ℍℓ:
  X ⋆ (X ⋆ Y) + |X|²Y − ⟨X, Y⟩X = −2·X₊ ∧ (X₋ ∧ Y) ≠ 0 an mindestens einem Beispiel; b5 Schritt 6: für Produkte
  ε^e ψ^k (g ⊕ g) mit bekannten g (vorzeichenbehaftete Permutationen, die Automorphismen sind; für n = 4 auch Elemente von
  Σ_4) liefert das Verfahren aus dem Beweis (Bild von u, Phase von P₀, g) genau e, k, g zurück, für n + 1 = 4, 5, 6.
  Erfüllt, wenn es in keiner Probe eine Abweichung gibt.
- **c (Ansagen):** A1: Dimension 14 für n = 3, 4, 5 (exakt, Rang über ℚ oder modulo zweier Primzahlen); n = 6, falls der
  Speicher reicht (sonst als nicht gerechnet vermerkt, kein Abzug). A2: vollständige Suche gibt 1344, 2688, 5376 für
  n = 3, 4, 5 und 10 752 für n = 6 (n = 6, falls die Suche in zwei Stunden fertig wird; sonst vermerkt, kein Abzug). Eine
  andere Zahl wäre ein Gegenbeispiel zu Satz A oder ein Fehler der Ansage; beides zählt gegen c.
- **d (Gegenprobe):** Wolfram rechnet A1 für n = 3, 4 (und 5, falls in der Zeitgrenze) mit eigener Implementierung der
  Verdopplung exakt nach und prüft b1 und b4 auf den aus der Python-Ausgabe übernommenen Vektoren; alle verglichenen Werte
  gleich.

**Urteil:** *trägt*, wenn a, a′, b, c und d erfüllt sind. *Trägt teilweise*, wenn a erfüllt ist, aber a′ nicht oder nur
teilweise (dann steht der Satz ab Stufe 5 relativ zu Aut(A₄), und Stufe 4 bleibt Zitat), oder wenn a nur teilweise erfüllt
ist. *Widerlegt*, wenn a nicht erfüllt ist oder b, c ein Gegenbeispiel liefern.

## Seed-Liste

Kein Eintrag kann durch diesen Test fallen (reine Algebra; 6 Zahlen, 1 Bit, 8 Setzungen bleiben). Gewinn bei „trägt“: die
zitierte Voraussetzung von v5-r157.2 Teil (6) entfällt; die Sorten sind dann unbedingt die Bahnen unter allen Automorphismen.

## Frames und Werkzeuge

Kein Frame berührt (Algebra des Turms, wie H638 bis H641; Frame-Werkzeug-Matrix: nicht anwendbar). Werkzeuge: Python (exakte
ganze Zahlen und Brüche; Rang modulo Primzahlen) als Hauptrechnung, Wolfram Language als Gegenprobe. Qiskit ist ungeeignet
(keine Schaltung). Lean: nicht Teil dieses Tests; als Grenze genannt.

## Grenzen (vorab)

- Der Satz gilt über ℝ. Brown lässt andere Grundkörper zu; das ist nicht Teil der Behauptung.
- „Aut(𝕆)“ bleibt als Gruppe unbestimmt; dass sie die Lie-Gruppe G₂ ist, wird weder benutzt noch bewiesen.
- Kein Mensch prüft den Beweis. Die Aussage war bekannt; die Beweise von Brown und von Eakin und Sathaye sind nicht gelesen,
  ein Vergleich der Wege ist daher nicht möglich.
- Die Proben b und c zeigen keine Allgemeinheit; sie können nur Fehler finden. Der Widerspruch bei Wilmot wird nicht im
  Einzelnen untersucht.
