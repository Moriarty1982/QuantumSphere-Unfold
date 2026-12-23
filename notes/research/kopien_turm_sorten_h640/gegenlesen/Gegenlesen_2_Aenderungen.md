# Gegenlesen 2 zu H640: die Änderungen am Beweis der Runde v5-r157

**Datum:** 23.12.2026. **Gegenleser:** zweite Modell-Instanz (Gegenleser), kein Mensch (Claude Opus 5.6, `claude-opus-5-6`,
Subagent). Der erste Bericht war bekannt; die Rechnungen unten sind eigene Umsetzungen. Kein Mensch hat den Beweis geprüft.

## Auftrag und Umfang

Geprüft: die Änderungen an `notes/research/v5_r157_kopien_turm_sorten/rounds/v5_r157_round.tex` gegenüber Commit f9ff826, die L1, L2,
L3 und K1 bis K6 aus `Gegenlesen_1_Beweis.md` schließen sollen (K7 nicht Gegenstand). Geprüfter Stand der Arbeitskopie: sha256
`3f4b8b031de05344f2f7ca3edf5f17aa2faee01779aa9d13601df2364fe8fe0e`.
Gelesen: der Rundentext ganz, die Vorab-Notiz ganz, aus v5-r155 der Satz, die Lemmata .3 bis .6 und die Beweise der Teile 1 bis 7,
dazu Moreno, arXiv:math/0404395 (Volltext der Quelle: Verdopplungsformel, Theorem 2.3, Lemma 3.2, Theorem 3.3 mit Beweisen).

## Urteil in einem Satz

Kein Fehler: L1, L2, L3 und K1 bis K6 sind richtig geschlossen, keine Aussage des Satzes ist geändert außer der Präzisierung der
Ordnungen in Teil (1), keine Zahl ist geändert; offen bleiben nur vier Kleinigkeiten.

## F (Fehler)

Keiner.

## L (Lücken)

Keine, die einen Schluss offen lässt. Zu den benutzten Standardtatsachen bei L3 siehe K1.

## K (Kleinigkeiten)

**K1. Beweis von Teil (5), Fall j = 3: zwei Standardtatsachen über F1 hinaus.** Der Zusatz benutzt (i) den Satz von Artin („by F1 two
elements of 𝕆 generate an associative subalgebra“) und (ii) die Form 𝕆 = H ⊕ Hℓ mit x(yℓ) = (yx)ℓ für eine **beliebige**
Quaternionen-Unteralgebra H. Beide sind richtig und bekannt, (ii) wird unter „What is used“ genannt. Die Vorab-Notiz lässt aber nur den Satz
aus H638 „mit F1 und F2“ und elementare Rechnung zu, und dass die erzeugte assoziative Unteralgebra gerade die Quaternionen sind, steht ohne
Grund da (sie ist span{1, a, b, ab}; vgl. span{1, p, q, s} im Beweis von Teil (7) in v5-r155). Das berührt nur den letzten Satz von
Teil (5), der ohnehin auf einem Zitat ruht. Wer ohne neue Standardtatsache auskommen will, kann allein mit Lemma v5-r155.5 schließen:

> Let \(p,q\) be orthonormal with \(a=\alpha p\), \(b=\beta p+\gamma q\), \(\alpha\gamma\neq0\), and let \(\ell\in\mathrm{Im}\,\mathbb O\)
> be a unit orthogonal to \(p\), \(q\) and \(p\times q\). Polarizing Lemma v5-r155.5(b) gives
> \(p\times(q\times\ell)=-q\times(p\times\ell)\). The real parts of \((p\ell)q\) and \(p(\ell q)\) agree by Lemma v5-r155.5(c), so
> \((p,\ell,q)=(p\times\ell)\times q-p\times(\ell\times q)=2\,p\times(q\times\ell)\), and in the same way \((p,\ell,p)=0\). By
> Lemma v5-r155.5(c) and (d), \(q\times\ell\) is a unit vector orthogonal to \(p\), so \((a,\ell,b)=\alpha\gamma\,(p,\ell,q)\neq0\).

(Von Hand hergeleitet und unten an 400 Paaren exakt bestätigt.)

**K2. Satz, Teil (5): „except for one step of its case j = 3“.** Der Buchstabe j ist im Satz an dieser Stelle nicht erklärt (bei Moreno
heißt die Stufe n; j wird erst im Beweis eingeführt). Vorschlag: „except for one step in the case of pairs of octonions“.

**K3. Conventions, Liste der doppelt belegten Buchstaben.** Die Liste ist richtig, aber durch L3 kommt eine Belegung hinzu: H
(Quaternionen-Unteralgebra) neben H_t (Untergruppe im Beweis von Teil (2)). Nicht genannt sind auch T_S (Stabilisator in Bemerkung
v5-r157.7) neben T, T₁, T₂ und S₃ (symmetrische Gruppe) neben S. Alles aus dem Zusammenhang eindeutig; der Text behauptet keine Vollständigkeit.

**K4. Lemma v5-r157.4(c) und Satz, Teil (1): Bereich von n.** Für t ≤ 3 sind die Hebungen „for n ≥ t“ gemeint, in den Conventions
steht „Throughout n ≥ 4“. Die Aussage gilt in beiden Lesarten (nachgerechnet für alle 1 ≤ t ≤ n ≤ 7).

## Änderung → geprüft wie → Befund

| Änderung | Geprüft wie | Befund |
|---|---|---|
| L1, Inverse in Γ_k (Teil 2) | Von Hand mit der Kompositionsregel des Texts: s′ = s, τ′ = τ, A′ = −s(A∘τ) gibt s·A(τσ) − s·A(τσ) = 0; andere Reihenfolge s·(−s·A(ττσ)) + A(σ) = 0; ss = 1, τ² = id. Aufzählung k = 1, 2, 3 vollständig, k = 4 alle 1296 Elemente auf 300 Zufallstupeln | richtig, Lücke geschlossen |
| L2, Satz Teil 1 und Lemma v5-r157.4(b), (c) | Von Hand: ε_t(u) = −u; Im A₀ = 0, also A₁ = ℂ_u und ψ₁ = 1; für t ≥ 2 ist ψ_t[p;1] = [p;ζ̄] ≠ [p;1], mit ψ_t³ = 1 Ordnung 3; θ⊕θ auf (a, 0) gibt θ zurück, also injektiv. Exakt in ℤ[√3] für 1 ≤ t ≤ n ≤ 7 | richtig, Lücke geschlossen |
| L3, Fall j = 3 von Moreno (Beweis Teil 5, „What is used“, Satz Teil 5) | Schrittweise, siehe unten; Quelle gelesen; exakt gerechnet | richtig, Lücke geschlossen (K1, K2) |
| K1 (alt), A_j mit j ≥ 0, ℂ_l mit l ≥ 0, ℂ₀ = ℝ | Verwendung in Lemma v5-r157.5(c) für b = 1 und in Teil 5 verglichen | richtig, reicht |
| K2 (alt), p² = −\|p\|² | Lemma v5-r155.3(e) gibt p̄ = −p für p ∈ Im (ē_x = −e_x für x ≠ 0), (d) gibt p p̄ = \|p\|² | Zitate zutreffend, Schluss vollständig |
| K3 (alt), „not abelian“ | ψ⁻¹ = ψ ⇒ ψ² = 1 ⇒ mit ψ³ = 1 ψ = 1, gegen Ordnung 3 (t ≥ 4). Also εψε ≠ ψ, H_t nicht abelsch, 6 Elemente ⇒ S₃ | lückenlos |
| K4 (alt), T „elementary abelian 2-group of order 2^d“ | τ_Bτ_B′ = τ_{B△B′}, τ_B² = id; d = 0 gibt die triviale Gruppe. „Involution“ kommt im Text nicht mehr vor; in Teil 3 steht jetzt τ² = id | richtig |
| K5 (alt), Ersetzungen in Teil 4 | Polynom nach dem neuen Wortlaut gebildet, k = 1 bis 5; Abgleich mit dem Absatz „By r“ (1 + 3u je Stelle, 1 + u, 1 + 3u² je Paar) | richtig, jetzt eindeutig |
| K6 (alt), Liste der Buchstaben | Jeder Eintrag im Text nachgesehen | richtig (K3) |

### L3 Schritt für Schritt

1. *Wo Moreno Theorem 2.3 braucht.* Aus Lemma 3.2 (formuliert für n ≥ 3) folgt S(x) = (a, x, b) = 0 für alle x; genau an der Stelle „By Theorem 2.3
   we have that a and b are linearly dependent“ wird der nur für n ≥ 4 formulierte Satz benutzt, sonst nirgends im Beweis von 3.3. Für j = 3
   genügt die Kontraposition: a, b unabhängig ⇒ es gibt ein x mit (a, x, b) ≠ 0. Der Text liefert x = ℓ. Das ist genau die fehlende Stelle; die Fälle
   a = 0 oder b = 0 sind abhängig. S(x) = 0 ist zusätzlich unabhängig nachgerechnet: die zweite Komponente von α(α(x, 0)), α = (a, b), ist (b, x̄, a).
2. *Erzeugte Unteralgebra.* span{1, a, b, ab} ist abgeschlossen, assoziativ und vierdimensional, also ≅ ℍ (K1).
3. *x(yℓ) = (yx)ℓ in der Konvention des Texts.* Für H = A₂ × 0, ℓ = (0, 1): yℓ = (y,0)(0,1) = (0, y) und (x,0)(0,y) = (0, yx) = (yx)ℓ. Für ein
   beliebiges H ist es die bekannte Verdopplungsform über H; aus dem Lemma v5-r155.5 folgt sie auch direkt (für orthonormale p, q, ℓ mit ℓ ⊥ pq
   ist p×(q×ℓ) in allen drei Argumenten schief, also gleich −(p×q)×ℓ). An 400 zufälligen, im Allgemeinen nicht standardmäßigen H exakt bestätigt.
4. *(a, b, ℓ) = (ab)ℓ − (ba)ℓ = (ab − ba)ℓ ≠ 0.* ab − ba = 2 a×b ≠ 0 für unabhängige a, b (Lemma v5-r155.5(d)), und die
   Rechtsmultiplikation mit der Einheit ℓ ist injektiv.
5. *(a, ℓ, b) = −(a, b, ℓ).* Der Assoziator einer alternativen Algebra ist alternierend. Richtig.

## Vergleich des Satzwortlauts

**Gegen f9ff826** (maschineller Vergleich vom Beginn des Theoremlets bis vor „The proof“). Es gibt genau drei geänderte Stellen:

1. *Teil (1):* neu „ε_t has order 2, and for t ≥ 2 ψ_t has order 3 (ψ₁ is the identity)“ und „with the same relations **and the same
   orders**“. Der Satz sagt damit mehr als in f9ff826 (dort nur ε² = 1, ψ³ = 1). Das ist eine Präzisierung, die den Wortlaut der
   Vorab-Notiz erst einholt; nichts wird zurückgenommen oder geändert.
2. *Teil (4), Ersetzungsregel:* „the base 4 of the powers“ statt „the number 4“, mit ausgeschriebenen Formen. Nur Darstellung; das Polynom ist dasselbe.
3. *Teil (5), letzter Satz:* „cited below and not proved here, except for one step of its case j = 3“ statt „cited below, not proved here“. Nur die
   Angabe, was zitiert ist; die mathematische Aussage ist dieselbe.

Teile (2), (3) und (6) und die Formeln in (4) sind wörtlich gleich. Im Absatz „Evaluation of part (4)“ (Tabelle, Zahlen je r) gibt es
keinen Unterschied. In den Conventions sind nur Bezeichnungen ergänzt; die Definitionen von Γ_k, Σ_n, „kind“, „affine“ sind unverändert.

**Gegen die Vorab-Notiz:**

- *Teil 1:* „Für jedes t ≥ 2 … (Ordnungen 2 und 3, ε_t ψ_t ε_t = ψ_t⁻¹)“ ist jetzt voll enthalten. Der Rundentext sagt zusätzlich etwas für t = 1
  (ψ₁ = 1) und nennt die Ordnungen der Hebungen; beides ist stärker, nicht anders.
- *Teile 2, 3:* τ statt τ⁻¹, gleich wegen τ² = id.
- *Teil 4:* gleiche Formeln. Die Ersetzung der 4 in S₊ ist in der Vorab-Notiz knapper („in S₊, S₋ die 4 durch 1 + 3u²“), gemeint und gerechnet dasselbe.
- *Teil 5:* gleich; neu ist nur der ausgeschriebene Schritt für j = 3.
- *Teil 6:* wie schon im ersten Bericht: schwächere, ausreichende Voraussetzung.
- *Zahlen:* alle gleich (111; 1, 7, 7, 20, 14, 32, 14, 16; 561 431; 6194; T₁, T₂, S₊, S₋ für Stufe 7 und 8).

Nach dem Wortlaut von Kriterium a sind das geschlossene Lücken ohne Änderung einer Aussage oder Zahl. Die Einordnung selbst ist Sache der Ergebnis-Notiz.

## Neue Fehler durch die Änderungen

Keine gefunden: Verweise (v5-r155.3(d), (e), v5-r155.4(c), v5-r157.4) treffen zu, die neuen Formeln sind frei von Tippfehlern, „Parts (1) to (4) and the
first three sentences of part (5) use neither“ stimmt weiter (der Moreno-Satz ist der vierte Satz von Teil 5), Klammern und Mathe-Umgebungen im Quelltext sind ausgeglichen
(gezählt, nicht gesetzt).

## Umgebende Absätze

Beim Lesen der Teile (1) bis (5) im Ganzen ist kein Fehler und keine Lücke aufgefallen, die der erste Bericht übersehen hätte. Mitgeprüft von Hand:
Erzeugung und Treue in Teil 2, die Fixpunktfälle in Teil 4, die Schlüsse „Produkt ⇔ alternativ“ und „t ist affin“ (t ändert sich um ±c_j,
c_jσ_j um ±2c_j) in Teil 5.

## Eigene Rechnungen

Zwei Python-Skripte unter `/tmp/gegenlesen2_h640/` (`gamma.py`, `algebra.py`), nicht eingecheckt; ganzzahlig bzw. in ℤ[√3], nur Ränge numerisch.
Tatsächliche Ausgaben:

```
k=1 |G|=6 6^k=6 Tupel=4 verschiedene Abb.=6 Inversenformel verletzt=0 nicht affin=0 Kompositionsregel verletzt=0
k=2 |G|=36 6^k=36 Tupel=16 verschiedene Abb.=36 Inversenformel verletzt=0 nicht affin=0 Kompositionsregel verletzt=0
k=3 |G|=216 6^k=216 Tupel=256 verschiedene Abb.=216 Inversenformel verletzt=0 nicht affin=0 Kompositionsregel verletzt=0
k=4 |G|=1296 6^k=1296 Tupel=300 verschiedene Abb.=1296 Inversenformel verletzt=0 nicht affin=0 Kompositionsregel verletzt=-
n 4 T1,T2,S+,S-: 6 6 0 0 N= 1 u^0: 1 nach r: [1]
n 5 T1,T2,S+,S-: 36 36 18 18 N= 2 u^0: 1 nach r: [1, 1]
n 6 T1,T2,S+,S-: 486 432 378 432 N= 7 u^0: 1 nach r: [1, 3, 1, 2]
n 7 T1,T2,S+,S-: 73224 20736 20088 31104 N= 111 u^0: 1 nach r: [1, 7, 7, 20, 14, 32, 14, 16]
n 8 T1,T2,S+,S-: 4297969674 15925248 17088246 34712064 N= 561431 u^0: 1 nach r: [1, 15, 35, 165, 359, 1301, 3665, 11890, 29315, 62426, 99645, 126490, 114835, 75570, 29525, 6194]
L2: Ordnungen (exakt)
 t 1 (n, ord eps, ord psi, eps psi eps psi=1): [(1, 2, 1, True), (2, 2, 1, True), (3, 2, 1, True), (4, 2, 1, True), (5, 2, 1, True), (6, 2, 1, True), (7, 2, 1, True)]
 t 2 (n, ord eps, ord psi, eps psi eps psi=1): [(2, 2, 3, True), (3, 2, 3, True), (4, 2, 3, True), (5, 2, 3, True), (6, 2, 3, True), (7, 2, 3, True)]
 t 3 (n, ord eps, ord psi, eps psi eps psi=1): [(3, 2, 3, True), (4, 2, 3, True), (5, 2, 3, True), (6, 2, 3, True), (7, 2, 3, True)]
 t 4 (n, ord eps, ord psi, eps psi eps psi=1): [(4, 2, 3, True), (5, 2, 3, True), (6, 2, 3, True), (7, 2, 3, True)]
 t 5 (n, ord eps, ord psi, eps psi eps psi=1): [(5, 2, 3, True), (6, 2, 3, True), (7, 2, 3, True)]
 t 6 (n, ord eps, ord psi, eps psi eps psi=1): [(6, 2, 3, True), (7, 2, 3, True)]
 t 7 (n, ord eps, ord psi, eps psi eps psi=1): [(7, 2, 3, True)]
L3: Oktonionen
 (x,0)(0,y)=(0,yx) und (y,0)(0,1)=(0,y) Basis H: True
 unabh. Paare 3000, x->(a,x,b) nicht null: 3000, Raenge {4: 3000}
 allg. H (400 Paare): H nicht abgeschlossen 0, x(yl)=(yx)l verletzt 0, H+Hl hat Rang 8: 400, Assoziatorkette verletzt 0, (p,l,q)=2p(ql)!=0 verletzt 0
 abh. Paare 1000, Abbildung null: 1000
 Theorem 3.3, j=3 (alternativ in A4, abhaengig): {(False, np.False_): 2000, (True, np.True_): 2000}
 ebenso alle Paare aus 0, e_i, e_i+-e_j: {(True, np.True_): 148, (False, np.False_): 2352}
 zweite Komponente alpha(alpha(x,0)) = (b,conj x,a), j=3,4: True
 j=4, unabh. duenne Paare 25200, Abbildung null: 0
```

Lesehilfe: Die Kompositionsregel ist für k = 1, 2 auf allen Tupeln und für k = 3 für alle 216² Paare auf jedem fünften der 256 Tupel geprüft, die
Inversenformel für k ≤ 3 auf allen Tupeln. Die Abbildung x ↦ (a, x, b) hat für unabhängige a, b stets Rang 4 (null genau auf H). Beim Test zu
Theorem 3.3 gibt es nur die Paare (alternativ, abhängig) und (nicht alternativ, unabhängig). Die letzte Zeile ist nur eine Stichprobe zu
Morenos Theorem 2.3 für j = 4 an Paaren aus e_i und e_i ± e_j.

## Nicht geprüft

- Morenos Theorem 2.3 für j ≥ 4 (gelesen, nicht Zeile für Zeile nachgerechnet; nur die Stichprobe oben) sowie Theorem 3.3 für j ≥ 4.
- Brown 1967 und Eakin–Sathaye 1990 an der Quelle (Teil 6 ist bedingt).
- Der Zählsatz v5-r155 wurde als bewiesen benutzt.
- Rohe Bahnen auf Stufe 7, Bahnlängen und alternative Elemente auf Stufe 7 (nicht Teil dieses Auftrags; `k915*` nicht gelesen).
- Die Automorphismus-Eigenschaft von ε_t, ψ_t wurde nur im Beweis gelesen, hier nicht erneut auf Basispaaren gerechnet.
- Der LaTeX-Satz wurde nicht wiederholt; K7 des ersten Berichts war nicht Gegenstand.
