# Gegenlesen H639 (Kriterium c): 84 Lean-Zielaussagen gegen die Teile 1 bis 6 des Satzes aus v5-r155

Gegenleser: Claude Opus 5.6, 23.12.2026. An den Zielaussagen nicht beteiligt, Beweise nicht gesehen.

**Ergebnis:** 4 sachliche Lücken, 6 erklärte Entscheidungen, 8 Hinweise. Keine Aussage ist leer, keine erwies sich in den
Stichproben als falsch, keine Definition weicht vom Objekt des Satzes ab. Die vier Lücken sind klein: Es fehlen Aussagen, die
der Satz ausdrücklich enthält, und keine davon betrifft eine der neun Kern-Aussagen. Solange sie offen sind, ist Kriterium c
nach seinem Wortlaut nicht erfüllt.

## Vorgehen

**Gelesen:** Vorab-Notiz H639; Satz und Beweis der Teile 1 bis 6 in `v5_r155_round.tex`; `Ergebnis_H638`; aus
`formal/QSFormal/Kopienturm.lean` die Zeilen 1–135, 415–445 und 880–1000 sowie die Namen der übrigen Aussagen (ohne die Zeilen
726–855); alle elf Dateien des Gerüsts. Andere Arbeitsordner und `hinweise/` sind nicht gelesen. Aus `/tmp/leanwork/probe/P5.lean`
sind nur die ersten 17 Zeilen (Typ `Q3`) übernommen.

**Gerechnet** (Lean 4.35.0, eigene Kopie des Gerüsts, Dateien in `/tmp/leanwork/ag_leser/`):
- `T1.lean`: Definitionen gegen die Formeln des Satzes, auf der Basis und an Zufallsvektoren über ℚ(√3).
- `T2.lean`: χ, Lösungen, Zählung, Produkte in O_u und die vorgeschlagenen Zusatzaussagen über ℚ(√3).
- `Z1.lean`: die Zusatzaussagen (typgeprüft, mit `sorry`) und fünf Ableitungen, die nur Zielaussagen des Gerüsts benutzen.

**Maßstab für „sachliche Lücke“:** Der Satz behauptet etwas ausdrücklich, keine Zielaussage sagt es, es folgt nicht schon durch
bloßes Zusammensetzen der Zielaussagen, und die Entscheidungen 1 bis 6 legen das Fehlen nicht offen.

## Definitionen

| Definition | Objekt im Satz | Befund |
|---|---|---|
| `mul`, `conj` | (a,b)(c,d) = (ac − d̄b, da + bc̄), conj(a,b) = (ā, −b) | stimmt (gelesen; Stichprobe Stufe 4) |
| `tensor` | x ⊗ (v,v′) = (x⊗v, x⊗v′), e_i ⊗ f_a = e_{8a+i} | stimmt (k = 0 bis 3, alle Basisfälle) |
| `dirMul`, `kern` | Rekursionen für M_n, K_n; k = n − 3 | stimmen, auch Reihenfolge der Argumente und Vorzeichen; (−1)^wt(a∨b) f_{a⊕b} für k = 0 bis 5, alle 1365 Paare |
| `mcMul` | i^a i^b = (−1)^wt(a∧b) i^{a⊕b} | stimmt (k = 0 bis 5, alle 1365 Paare) |
| `dagger` | (i^a)† = (−1)^wt(a) i^a | stimmt (k = 0 bis 5, alle 63 Basisvektoren) |
| `chi` | χ_σ(i^a) = ∏ c_l, c₁ = i, c_l = σ_l i | stimmt (j = 0 bis 4, alle 62 Basisvektoren). Ist Bit l der Komponentennummer gesetzt, ist σ_{l+2} = −1 |
| `chiInv` | χ⁻¹ | stimmt (j = 0 bis 4, Zufallsvektoren) |
| `Cx`, `quer`, `tw`, `betragQ` | ℂ, Konjugation, conj(zw), \|z\|² | stimmen |
| `Zulaessig` | Lösungen von conj(z²) = μz in Real- und Imaginärteil | stimmt; für μ = 0 bleibt nur z = 0 (bei 2 ≠ 0) |
| `wert` | μ·{0, 1, ω, ω̄}, ω = −1/2 + (√3/2)i | stimmt; ω³ = 1 und ω² = ω̄ nachgerechnet |
| `stern` | (s,t) ↦ conj(st) | stimmt, alle 16 Paare; auf 1, ω, ω̄ gleich u_{−(a+b)}, alle 9 Paare |
| `loesung`, `loesungen`, `oktonionische` | χ⁻¹(μt); ohne Nulltupel; ohne Null-Komponente | stimmen; Längen 3, 15, 255, 65 535 und 3, 9, 81, 6561 |
| `alle`, `alleNN`, `nullT`, `anzahlNN`, `binom` | Tupel, r, Binomialzahl | stimmen; Aufteilung nach r für j = 0 bis 3 gleich (R über r)·3^r |
| `el`, `InO` | a·1 + p ⊗ v; O_v = F·1 ⊕ Im 𝕆 ⊗ v | stimmen; reO p = 0 ist verlangt |
| `einb` | x ↦ Re x + Im x ⊗ u | stimmt |
| `reO`, `imO`, `reellO`, `dot`, `summe`, `komp`, `komp2`, `Alle`, `null` | Hilfsbegriffe | stimmen |
| `bits` | wt, auf k Stellen | stimmt für Zahlen unter 2^k, nur dort benutzt |
| `koord` | Koordinate i | stimmt; Verhalten für i ≥ 2^n ist im Kommentar genannt |

Die Stufen passen zusammen: `CD F (j+1)` ist ℝ^m mit m = 2^(j+1), `CD F (j+1+3)` ist A_n mit n = j + 4, und R = 2^j.

## Teile 1 bis 6

| Behauptung des Satzes | Lean | Befund |
|---|---|---|
| **1** Strukturformel | `struktur_allgemein`, `re_mul_imag` | vorhanden, mit Im(pq) statt p × q (Lücke 2) |
| p × q = ½(pq − qp) | – | **fehlt (Lücke 2)** |
| Rekursionen, M₃ und K₃ | Definitionen `dirMul`, `kern` | vorhanden |
| M_n bilinear | `dirMul_add`, `dirMul_smul`, `dirMul_symm` | vorhanden (zweites Argument über die Symmetrie) |
| K_n bilinear | – | **fehlt (Lücke 1)** |
| M_n symmetrisch, K_n(v,v) = \|v\|²f₀ | `dirMul_symm`, `kern_diag`, `kern_polar` | vorhanden |
| **2** Vorzeichenformel | `dirMul_basis_alle`; am Produkt `p1a_alle`, `p1c_alle`, `ef_basis_alle` | vorhanden, über ℤ (Entscheidung 4) |
| M_n(x,y) = (xy)† | `dirMul_eq_dagger` | vorhanden |
| χ linear und bijektiv | `chi_add`, `chi_smul`, `chiInv_chi`, `chi_chiInv` | vorhanden |
| χ_σ(M(x,y)) = conj(χ_σ(x)χ_σ(y)) | `chi_dirMul`, `chi_mcMul`, `chi_dagger` | vorhanden |
| Σ\|χ_σ(v)\|² = R\|v\|² | `chi_norm` | vorhanden |
| **3** abgeschlossen ⇔ M(v,v) ∈ ℝv | `abschluss_wirklich` | vorhanden, beide Richtungen |
| ⇔ es gibt μ ≠ 0 mit χ_σ(v) ∈ μ{0,1,ω,ω̄} | `abschluss_komponenten`, `zulaessig_iff`, `dirMul_selbst_null` | folgt; die Form mit μ ≠ 0 ist in `Z1.lean` (`teil3`) daraus abgeleitet |
| **4** jede abgeschlossene Gerade enthält genau ein Idempotent | `gerade_hat_idempotent`, `idempotent_eindeutig`, `mem_loesungen` | vorhanden |
| jedes Idempotent gibt ein abgeschlossenes O_u | `kopien_genau` mit v = u | folgt (`eintrag_kopie`) |
| χ bildet die Idempotente bijektiv auf die Tupel ≠ 0 ab | `chi_loesung`, `loesung_inj`, `loesung_null_iff`, `mem_loesungen`, `alle_vollstaendig` | vorhanden |
| genau 4^R − 1 Kopien | `zaehlsatz`, `InO_gerade`, `InO_skal` | folgt (`kopien_bijektion`, siehe unten) |
| (R über r)·3^r **Kopien** mit r Komponenten ≠ 0 von χ(u) | `zaehlung_nach_r` nur für Zeichentupel | **nur schwächer (Lücke 3)** |
| 3, 15, 255, 65 535 | `zahlen` | vorhanden |
| **5** λ² = R/r, Normalform 𝔸_λ | `produkt_form`, `loesung_norm` | Entscheidung 3 |
| alternativ ⇔ r = R | `alternativ_iff`, `okt_kopie_alternativ`, `nicht_alternativ` | vorhanden, beide Richtungen |
| r = R ⇒ O_v ≅ 𝕆 | `okt_kopie_iso` | Linearität fehlt (**Lücke 4**) |
| das sind 3^R Kopien | `oktonionische_length`, `oktonionische_nodup`, `mem_oktonionische` | folgt (`okt_teil`: die Liste liegt in `loesungen`) |
| gleiches r ⇒ isomorph | `iso_gleiches_r`, `el_inj` | Linearität fehlt (**Lücke 4**) |
| isomorph ⇒ gleiches r | `iso_nur_gleiches_r` | vorhanden |
| R Isomorphieklassen | `klassen_existenz`, `anzahlNN_le`, `anzahlNN_null` mit den zwei vorigen | folgt bis auf Lücke 4; r = 0 ist nur das Nulltupel |
| **6** Produktregel | `chi_dirMul`, `produkt_tupel` | vorhanden |
| Idempotente mit 0 abgeschlossen | `produktregel` | vorhanden |
| M₄(u_j,u_l) = u_{−(j+l)} | `produkt_tupel` (j = 0) mit der Tafel `stern` | vorhanden als Tafel (Hinweis 6) |

**Zur Bijektion.** „Abgeschlossene Gerade ↔ Listeneintrag“ (`zaehlsatz`) spricht über Vektoren, nicht über die Teilräume O_v.
Mit `InO_skal` (v und cv geben dasselbe O_v) und `InO_gerade` (O_v ⊆ O_v′ erzwingt dieselbe Gerade) wird daraus eine Bijektion
zwischen den Unteralgebren der Form O_v und den Einträgen. In `Z1.lean` ist das als `kopien_bijektion` allein aus den
Zielaussagen abgeleitet, zusammen mit `eintrag_kopie` für die Gegenrichtung. Hier fehlt also nichts.

## Leere oder triviale Aussagen

- **Keine leere Aussage gefunden.** `voraussetzungen_erfuellbar` nennt alle Voraussetzungen an den Körper zugleich (1/2, √3,
  3 ≠ 0, Charakteristik 0), und ℚ(√3) erfüllt sie. Das Produkt `mul`, die Zahlen 2 und 3 und die Abbildung ℕ → F stammen dabei
  aus derselben Körperstruktur.
- `iso_nur_gleiches_r` hat acht Voraussetzungen an t, t′ und φ; sie sind zugleich erfüllbar (φ = id, in `Z1.lean` geprüft).
- `3 ≠ 0` wird gebraucht: Bei 3 = 0 und w = 0 fallen 1, ω und ω̄ zusammen. Charakteristik 0 wird bei `alternativ_iff` gebraucht,
  weil dort (R − r) ≠ 0 eingeht (zum Beispiel R = 8, r = 3 in Charakteristik 5).
- `loesungen_length` und `oktonionische_length` gelten für beliebige h, w, μ. Es sind Längen von Listen, ohne Aussage über die
  Algebra. Den Inhalt bekommen sie durch `mem_loesungen`, `loesungen_nodup`, `mem_oktonionische` und `oktonionische_nodup`.
- `mem_oktonionische`, `chi_stufe4`, `zahlen`, `zahlen_okt` und `aufteilung_stufe6` sind fast Umformulierungen der Definition
  oder reine Zahlenrechnung. Das ist unschädlich, sie sollten aber nicht als eigener Befund zählen.
- Die Fälle t = Nulltupel in `loesung_norm` und `iso_gleiches_r` sind trivial wahr und stören nicht.

## Funde mit Einstufung

### Sachliche Lücken

1. **K_n ist nirgends als bilinear ausgesagt (Teil 1).** Der Satz sagt „There are bilinear maps K_n, M_n“. Für M_n stehen
   Additivität, Homogenität und Symmetrie da, für K_n nur der Wert auf der Diagonale und die Polarisation. Letztere bestimmt nur
   den symmetrischen Anteil, und K_n ist nicht symmetrisch. Auch die alte Datei enthält keine solche Aussage.
2. **p × q = ½(pq − qp) fehlt (Teil 1).** Der Satz definiert p × q so. Lean schreibt überall `imO (mul 3 p q)`, und der
   Kommentar von `struktur_allgemein` setzt „Im(p q) = p × q“ ohne Aussage dazu voraus. Für den Realteil gibt es dagegen
   `re_mul_imag`. Die Ersetzung steht in keiner Entscheidung.
3. **Die Aufteilung nach r steht nur für Zeichentupel, nicht für Kopien (Teile 4 und 5).** Im Satz ist r die Zahl der
   Komponenten ≠ 0 von χ(u). In Lean ist r = `anzahlNN t` eine Zählung an Zeichen. Keine Aussage setzt beides gleich, und
   `zaehlung_nach_r` wird nicht auf die Lösungen übertragen. Für r = R gibt es diese Übertragung (`oktonionische_nodup`,
   `mem_oktonionische`), für die übrigen r nicht. Die Bausteine (`chi_loesung`, `wert_inj`, `loesung_inj`) sind da; es fehlt
   eine Induktion über j.
4. **„Isomorph“ ist in einer Richtung schwächer als im Satz (Teil 5).** Ein Isomorphismus von Algebren ist linear.
   `iso_nur_gleiches_r` verlangt das von φ. `okt_kopie_iso` und `iso_gleiches_r` liefern nur eine multiplikative Bijektion; dass
   x ↦ `einb k u x` und a + p⊗u ↦ a + p⊗u′ additiv und homogen sind, sagt keine Aussage. Beide Richtungen reden damit über
   verschiedene Begriffe. Die Entscheidungen 3 und 5 nennen die Umschreibung, aber nicht, dass die Linearität fehlt.

Alle vier fehlenden Aussagen haben die Stichproben bestanden. Einen Fehler im Satz aus H638 zeigen sie nicht.

### Erklärte Entscheidungen

1. **Körper statt ℝ (Entscheidung 1):** richtig beschrieben.
2. **Zählung als Liste (Entscheidung 2):** richtig beschrieben. Zu ergänzen wäre, dass der Schritt von Geraden zu Teilräumen
   `InO_gerade` und `InO_skal` braucht.
3. **Typ ohne Wurzel (Entscheidung 3):** Formeln richtig (Produkt an 273 Lösungen, R·N = r für j = 0 bis 2). Unvollständig ist
   die Beschreibung bei „isomorph“ (Lücke 4).
4. **χ als Ganzes, Vorzeichenformel über ℤ (Entscheidung 4):** richtig beschrieben; die Basisformeln von `mcMul`, `dagger` und
   `chi` sind nachgerechnet, stehen aber nicht als Aussagen in Lean.
5. **Alternativ und „isomorph zu 𝕆“ (Entscheidung 5):** „alternativ“ richtig; bei „isomorph“ gilt Lücke 4.
6. **Nicht Teil des Tests (Entscheidung 6):** richtig beschrieben.

### Hinweise

1. `hauptsatz`: Der Kommentar sagt, 3^R Einträge gehörten zu Tupeln ohne Null. Die Aussage enthält nur die Länge der Liste
   `oktonionische`, nicht, dass diese Liste doppelfrei ist und in `loesungen` liegt. Das folgt aus anderen Aussagen
   (`okt_teil` in `Z1.lean`). Kommentar anpassen oder diese zwei Teile aufnehmen.
2. `hauptsatz` nennt weder 2h = 1 noch w² = 3. Nach Handrechnung erzwingen die übrigen Teile beides (Stufen 4 und 5); lesbarer
   wäre es, beides hinzuschreiben.
3. `hauptsatz` fasst nur Zählung und Alternativität zusammen, nicht Isomorphietypen, Aufteilung nach r und Produktregel.
4. `zaehlsatz`: „es gibt genau 4^R − 1 Kopien“ im Kommentar braucht zusätzlich `InO_gerade` und `InO_skal`. Ein Verweis genügt.
5. Teil 3 in der Form des Satzes (μ ≠ 0) steht nirgends als eine Aussage; sie folgt (`teil3`).
6. Die ℤ₃-Regel der Stufe 4 steht nur als Tafel `stern`, nicht mit Indizes j ∈ ℤ₃.
7. `iso_gleiches_r`: Der Kommentar „Mit `el_inj` ist … ein Isomorphismus“ sagt mehr als die Aussage (Lücke 4).
8. `dirMul_basis_alle` und `p1a_alle` gelten über ℤ, die übrigen Aussagen über F. Kein weiterer Schritt des Satzes stützt sich
   auf die ℤ-Fassung, deshalb entsteht daraus keine Lücke.

## Vorgeschlagene Zusatzaussagen

Alle sind typgeprüft (`Z1.lean`, mit `sorry`, unter `open Lean Grind` und `attribute [local instance] Semiring.natCast`).
Sie wären als „nach der Vorab-Notiz ergänzt“ zu führen und zu beweisen.

**Zu Lücke 1** (Stichprobe: k = 0 bis 4, 100 Prüfungen, keine Abweichung):

```lean
theorem kern_add_links {F : Type} [CommRing F] (k : Nat) (u v w : CD F k) :
    kern k (add k u v) w = add k (kern k u w) (kern k v w) := by
  sorry
theorem kern_add_rechts {F : Type} [CommRing F] (k : Nat) (u v w : CD F k) :
    kern k u (add k v w) = add k (kern k u v) (kern k u w) := by
  sorry
theorem kern_smul_links {F : Type} [CommRing F] (k : Nat) (c : F) (v w : CD F k) :
    kern k (smul k c v) w = smul k c (kern k v w) := by
  sorry
theorem kern_smul_rechts {F : Type} [CommRing F] (k : Nat) (c : F) (v w : CD F k) :
    kern k v (smul k c w) = smul k c (kern k v w) := by
  sorry
```

**Zu Lücke 2** (20 Zufallspaare, keine Abweichung; ohne die Voraussetzung an den Realteil ist die Aussage falsch):

```lean
theorem kreuz_im {F : Type} [CommRing F] (p q : CD F 3) (hp : reO p = 0) (hq : reO q = 0) :
    sub 3 (mul 3 p q) (mul 3 q p) = smul 3 2 (imO (mul 3 p q)) := by
  sorry
```

**Zu Lücke 3** (für j = 0, 1, 2 an allen 4, 16, 256 Tupeln: M(u,u) = u und Zahl der Komponenten ≠ 0 von χ(u) gleich
`anzahlNN t`; Längen für j = 0 bis 3 und alle r):

```lean
theorem kopien_nach_r {F : Type} [Field F] [DecidableEq F] {h w : F} (h2 : 2 * h = 1)
    (hw : w * w = 3) (h3 : (3 : F) ≠ 0) (j r : Nat) :
    (((alle j).filter (fun t => anzahlNN j t = r)).map (loesung h w 1 j)).length
        = binom (2 ^ j) r * 3 ^ r
      ∧ (((alle j).filter (fun t => anzahlNN j t = r)).map (loesung h w 1 j)).Nodup
      ∧ ∀ u : CD F (j+1),
          u ∈ ((alle j).filter (fun t => anzahlNN j t = r)).map (loesung h w 1 j)
            ↔ dirMul (j+1) u u = u
              ∧ summe (α := Nat) j
                  (komp (fun z : Cx F => if z = ⟨0, 0⟩ then 0 else 1) j (chi j u)) = r := by
  sorry
```

Für r = 0 ist das der Nullvektor allein, für r ≥ 1 sind es die Kopien mit genau r Komponenten ≠ 0.

**Zu Lücke 4**, die fehlende Linearität (k = 0 bis 3, 80 Prüfungen, keine Abweichung):

```lean
theorem el_add {F : Type} [CommRing F] (k : Nat) (u : CD F k) (a b : F) (p q : CD F 3) :
    add (k+3) (el k u a p) (el k u b q) = el k u (a + b) (add 3 p q) := by
  sorry
theorem el_smul {F : Type} [CommRing F] (k : Nat) (u : CD F k) (c a : F) (p : CD F 3) :
    smul (k+3) c (el k u a p) = el k u (c * a) (smul 3 c p) := by
  sorry
theorem einb_add {F : Type} [CommRing F] (k : Nat) (u : CD F k) (x y : CD F 3) :
    einb k u (add 3 x y) = add (k+3) (einb k u x) (einb k u y) := by
  sorry
theorem einb_smul {F : Type} [CommRing F] (k : Nat) (u : CD F k) (c : F) (x : CD F 3) :
    einb k u (smul 3 c x) = smul (k+3) c (einb k u x) := by
  sorry
```

Dazu, als Aussage des Satzes in einem Stück, mit demselben Begriff von „isomorph“ in beiden Richtungen (typgeprüft, nicht
numerisch geprüft):

```lean
theorem iso_iff_gleiches_r {F : Type} [Field F] {h w : F} (h2 : 2 * h = 1) (hw : w * w = 3)
    (hchar : ∀ n : Nat, 0 < n → ((n : Nat) : F) ≠ 0)
    (j : Nat) (t t' : CD T4 j) (ht : t ≠ nullT j) (ht' : t' ≠ nullT j) :
    (∃ φ : CD F (j+1+3) → CD F (j+1+3),
        (∀ x y, InO (j+1) (loesung h w 1 j t) x → InO (j+1) (loesung h w 1 j t) y →
          φ (add (j+1+3) x y) = add (j+1+3) (φ x) (φ y))
        ∧ (∀ (c : F) x, InO (j+1) (loesung h w 1 j t) x →
          φ (smul (j+1+3) c x) = smul (j+1+3) c (φ x))
        ∧ (∀ x y, InO (j+1) (loesung h w 1 j t) x → InO (j+1) (loesung h w 1 j t) y →
          φ (mul (j+1+3) x y) = mul (j+1+3) (φ x) (φ y))
        ∧ (∀ x, InO (j+1) (loesung h w 1 j t) x → InO (j+1) (loesung h w 1 j t') (φ x))
        ∧ (∀ x y, InO (j+1) (loesung h w 1 j t) x → InO (j+1) (loesung h w 1 j t) y →
          φ x = φ y → x = y)
        ∧ (∀ y, InO (j+1) (loesung h w 1 j t') y →
          ∃ x, InO (j+1) (loesung h w 1 j t) x ∧ φ x = y))
      ↔ anzahlNN j t = anzahlNN j t' := by
  sorry
```

**Freiwillig** (zu den Hinweisen 1, 4 und 5, keine Lücke): `teil3`, `eintrag_kopie`, `kopien_bijektion` und `okt_teil` stehen
in `Z1.lean` mit vollständiger Ableitung aus den Zielaussagen und können übernommen werden.

## Grenzen dieses Gegenlesens

- Der Gegenleser ist ein Modell, kein Mensch.
- Geprüft ist, ob die Aussagen den Satz treffen, nicht, ob sie beweisbar sind. `#eval` an kleinen Stufen (meist j ≤ 2, höchstens
  k = 5) und an Zufallsvektoren ist kein Beweis für alle Stufen.
- Die Ableitungen in `Z1.lean` stützen sich auf Zielaussagen, die im Gerüst noch `sorry` haben. Sie zeigen nur, dass die
  Aussagen zusammen ausreichen.
- Dass `el_add` und `el_smul` mit den vorhandenen Aussagen für `iso_iff_gleiches_r` genügen, ist nicht in Lean abgeleitet.
- Teil 7, G₂ und die Literatur sind nicht geprüft. Der Beweis von H638 ist gelesen, aber nicht neu nachgerechnet.
