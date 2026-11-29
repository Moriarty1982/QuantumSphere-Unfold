# Vorab-Notiz H278 (k495): Unterscheidet die Links-Asymmetrie von G die beiden Seiten der Wand und erzwingt B = 0?

**Stand:** 2026-11-29, vor der Rechnung festgelegt. **Überwiegend nicht blind** (Erkundung mit festem Urteilskriterium): Die Aussagen zu den
assoziativen Fällen (Teile B und C) sind auf Papier überschlagen, siehe „Schon überschlagen“. Blind sind Teil D (drei Wände, nicht assoziativ)
und die Zahlen in Teil E. Anlass: Marc, 29.11.2026, 13:18 MEZ: „ja, rechne das noch“ (Anschlussfrage aus H277).
Nummern H278, k495 gegen `origin/main` (5c40091) und alle Zweige geprüft.

## Frage
H277: u² = 0 heißt Wand ohne Rückweg (u = A n₊ + B n₋, u² = −AB, B = 0). Im Bestand fand sich kein Grund; Frame-Gleichberechtigung und
Intensitätserhaltung verlangen |A| = |B|. Ungeprüft blieb: Der Kopienwechsel-Erzeuger der Feldgleichung, G = −½ L(e₈) − R(e₈), ist
links-asymmetrisch (H267: Kern −3/2, Richtungen +½ in Einheiten von L(e₈), Verhältnis −3 : 1). Unterscheidet diese Asymmetrie die beiden Seiten
der Wand zu M, und erzwingt sie B = 0?

## Vorwissen geprüft
- **H267/k484** (`../hand_feldgleichung_h267/`): G = −(3/2) L(e₈) auf dem Kern span{1, e₈}, +(1/2) L(e₈) auf den 14 Richtungen.
- **H274/k491** (`../j_eindeutig_h274/`): J = −L(e₈)R(e₈) = −G² − 5/4; Minimalpolynom von G (x² + 9/4)(x² + 1/4); Kommutant von G ≅ ℂ ⊕ M₇(ℂ).
- **H272/k489** (`../bit_spiegel_h272/`): 16 Spiegel der Feldgleichung; G legt das Vorzeichenbit nicht fest.
- **H276/k493, H277/k494** (`../null_fluss_h276/`, `../einbahn_h277/`): Wand zu M als Spiegelwand gelesen (j² = +1); Null-Einheiten nur mit
  mindestens einem Spiegel; im Divisionsturm (𝕊, alle Wände −1) keine; Einbahn-Zerlegung; Fenster B/A ∈ [−0,0042; +0,0086] bei A = 1.
- **k452** (`../innen_aussen_turm_k452/`): Wandprodukt (a,b)(c,d) = (ac + g d̄b, da + b c̄), g = ±1 je Wand.
- Suche nach „Einbahn“, „Rückweg“, „nilpotent“ zusammen mit „G“ bzw. „H267“ in `notes/research/` und `wiki/`: kein Vorbefund.
- Zurückgestellte Ideen I1 bis I6: kein Auslöser trifft.

## Suchrichtung (rückwärts)
Ziel: B = 0 in u = A n₊ + B n₋. Notwendig ist, dass G (i) die Seiten e₊ und e₋ überhaupt unterscheidet, also unter dem Seitentausch **nicht**
invariant ist, und (ii) einen der Einbahn-Strahlen ℝn₊, ℝn₋ auszeichnet und den anderen ausschließt. G ist aus der äußeren Einheit e₈ gebaut.
Zu unterscheiden sind deshalb zwei Fälle: äußere Einheit mit Quadrat −1 (Verdrehung; der Fall von H267 in 𝕊) und mit Quadrat +1 (Spiegel; die
Lesart der Wand zu M aus H276). Gerechnet wird G_X = −½ L(X) − R(X) mit der jeweiligen äußeren Einheit X, nichts sonst.

## Schon überschlagen (nicht blind)
- In 𝕊 ist G antisymmetrisch (Summe aus L und R einer imaginären Einheit), also normal: keine Jordan-Kette, exp(tG) orthogonal.
- Zwei-Wand-Algebra (Muster (+1, −1), assoziativ, j² = +1, i² = −1, k = ji): mit X = i hat G_i dieselbe Struktur −3 : 1 (Kern span{1, i},
  Richtungen span{j, k}) und vertauscht mit der Konjugation durch i, die e₊ ↔ e₋ und n₊ ↔ n₋ tauscht. G_i kann die Seiten nicht unterscheiden.
- Mit X = j (Spiegel) ist G_j in der Basis (e₊, e₋, n₊, n₋) diagonal mit Eigenwerten (−3/2, +3/2, −½, +½). G_j ist unter dem Seitentausch
  ungerade, unterscheidet also die Seiten; n₊ und n₋ sind seine Eigenrichtungen. Aber: Für J-ungerades u ist exp(tG_j) u = exp(t j/2) u und
  (exp(t j/2) u)² = u². G_j erhält u², kann also aus u² ≠ 0 kein u² = 0 machen. In Einheiten des Hinwegs (A = 1) skaliert B/A mit e^{±t}.
- Wörtliche Lesart „Hinweg : Rückweg = −3 : 1“: B/A = −1/3 oder −3, weit außerhalb des Fensters.

## Aufbau (Skript `k495_test_h278.py`, Gegenprobe `k495b_gegenprobe.wl`)
- **Teil A, 𝕊 (X = e₈, Verdrehung):** G + Gᵀ; Eigenwerte; kein Jordan-Block (Rang G gegen Rang G²; ℝ[G] ohne nilpotentes Element, über das
  Minimalpolynom); Kommutant von G: Dimension und Dimension seines J-ungeraden Teils (Kern ↔ Richtungen); ad_G vertauscht mit der
  Transposition, die Hinweg-Block (A·C) und Rückweg-Block (C·A) tauscht.
- **Teil B, Zwei-Wand-Algebra, X = i (Verdrehung):** G_i auf Kern und Richtungen; Invarianz unter dem Seitentausch Ad(i); Fluss
  exp(tG_i) e₊ = e^{−t i/2} e₊ e^{−t i}: Verhältnisse der Anteile (tan, tanh oder linear?).
- **Teil C, Zwei-Wand-Algebra, X = j (Spiegel):** Eigenwerte und Eigenrichtungen von G_j; Verhalten unter dem Seitentausch; Erhaltung von u²
  auf den J-ungeraden Elementen; Skalierung von B/A unter exp(tG_j); welche Strahlen sind invariant, welcher zieht an.
- **Teil D, drei Wände mit äußerem Spiegel (blind, nicht assoziativ):** für alle vier Muster (g₁, g₂, +1), X = e₄: Spektrum von G_X; sind die
  Eigenrichtungen im J-ungeraden Teil Null-Elemente (v² = 0)? Wird u² auf dem J-ungeraden Teil erhalten? Ist G_X ungerade unter einem Seitentausch?
  Dazu zum Vergleich die vier Muster mit äußerer Verdrehung (g₃ = −1).
- **Teil E, Zahlen (bei Tiefe ½ ln 3, A = 1):** β für B/A = −1/3 und −3 (wörtliche Lesart −3 : 1); Zahl der e-Falten |t|, die von |B/A| = 1 in
  das Fenster führt; t, das dem Zählpostulat entspräche; Kontrollen der Trefferdichte: β für B/A = e^{−t} mit t ∈ {π, 2π, 3, 6, 3/2·4, ln 3 · k}.
  Ein Kontrollwert zählt nur dann als Treffer, wenn |Δβ| < 10⁻⁶ zum Zählpostulat (Kriterium wie H275 bis H277); sonst als Zufallsnähe benannt.

## Kriterien
- **K1 (unterscheidet):** Es gibt eine Lesart des Bestands (X = Verdrehung oder X = Spiegel), in der G_X unter dem Seitentausch nicht invariant ist.
- **K2 (zeichnet aus):** In dieser Lesart sind die Einbahn-Strahlen ℝn₊, ℝn₋ Eigenrichtungen von G_X mit verschiedenen Eigenwerten.
- **K3 (erzwingt):** G_X schließt B ≠ 0 aus oder führt jedes u in endlicher, im Bestand festgelegter Tiefe auf B = 0, ohne neue Setzung.
  Typfestlegung vorab: Eine Flusstiefe t, die nicht im Bestand steht, ist eine neue Setzung; ebenso eine Auswahlregel „nur Eigenrichtungen von G“.
- **Urteil:** *trägt*: K1, K2, K3. *trägt teilweise*: K1 und K2, aber nicht K3 (G unterscheidet die Seiten und zeichnet die Einbahn-Richtungen
  aus, erzwingt B = 0 aber nicht). *widerlegt*: K1 scheitert in jeder Lesart (G unterscheidet die Seiten nicht).
- **Welcher Wert als Erfolg zählt:** wie H275 bis H277 (½ ln 3 nur bei *trägt*; Zählpostulat nur bei |Δβ| < 10⁻⁶ ohne Zählsumme).
- **Kontrollen:** Wolfram exakt für A bis C; Python und Wolfram gleich in D und E.

## Folge, vorab festgelegt
- *trägt*: Die Wand ohne Rückweg wäre aus der Feldgleichung begründet; offen bliebe die Tiefe ½ ln 3. Entscheidung über das Register beim Autor.
- *trägt teilweise* / *widerlegt*: Register bleibt beim Zählpostulat. Der Kurztext für die Artikel bekommt höchstens einen Satz. OP1 bleibt
  offen. Keine Companion-Runde aus diesem Thread.

## Gesetzt in jedem Fall
Die Übertragung von G aus 𝕊 (äußere Einheit e₈, Quadrat −1) auf eine Wand mit äußerer Spiegeleinheit (Quadrat +1) mit denselben Gewichten
(−½ links, −1 rechts) ist eine Lesart, keine Herleitung. Die Seiten e± = ½(1 ± j) wie in H277.

## Werkzeugwahl
Python (numpy, scipy, mpmath) für die Hauptrechnung; Wolfram Language für exakte Algebra (Eigenwerte, Kommutant, Matrixexponential). Qiskit nicht
einschlägig (keine Schaltung, keine Messsimulation). HDL nicht einschlägig.

## Nachtrag vor der Rechnung (29.11.2026): Präzisierung von K1
„Seitentausch“ heißt: jeder Automorphismus der Wandalgebra, der e₊ und e₋ vertauscht. K1 ist erfüllt, wenn **kein** Seitentausch G_X festlässt
(G_X ↦ −G_X zählt als „nicht fest“: die Seiten sind dann bis auf die Flussrichtung unterschieden, und die Flussrichtung ist durch das Vorzeichen
von G gegeben). Gibt es einen Seitentausch, der G_X festlässt, scheitert K1 in dieser Lesart. In Teil D ist der geprüfte Seitentausch der
Graduierungs-Automorphismus (a, b) ↦ (a, −b) der äußeren Wand.
