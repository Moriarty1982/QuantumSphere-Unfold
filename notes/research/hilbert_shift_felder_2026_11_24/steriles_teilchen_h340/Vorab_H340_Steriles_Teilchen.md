# Vorab-Notiz H340 (k567): Hat das sterile Teilchen ohne Ladungen aus H339 einen Platz im Bestand, und folgen Masse oder Mischung?

Stand 02.12.2026, vor der Rechnung. Anlass: Autor „dann prüfe so ein Teilchen“ (nach H339: als einzige Variante blieb ein steriles Singulett).
Bezug: OP4; H138, H140, H141, H227, H289, H290, H325, H328, H339. Nummern H340 und k567 gegen `main` und die offenen Zweige geprüft.

## Frage
1. **Platz:** Gibt es in ℂ⊗𝕊 einen Zustand, der Farbsingulett ist (gemeinsames su(3) der Kopien, H140a), für **alle drei** Kopienladungen
   Q_k = ½ − (i/6)L(u_k) − (i/3)R(u_k) (H140/k323) die Ladung 0 hat und zu keiner Kopie gehört (kopienblind, fest unter ψ)?
2. **Kopplung:** Verbinden die Operatoren des Bestands (G, L(e₈), R(e₈), ψ, die Q_k) diesen Zustand mit den drei Kopien-Neutrinos
   (Q_k = 0 in Kopie k)? Das wäre eine Mischung.
3. **Masse:** Gibt der Bestand eine Skala oder Zahl dafür? Was folgt im Seesaw-Bild für H227?
4. **Daten:** N_eff, Σm_ν, Kurzbasis-Anomalien (Δm² ≈ 1 eV²), Röntgenlinie (3,5 keV), Dunkle Materie.

## Vorwissen geprüft
- **H140 (k323):** su(3) ist für alle drei Kopien dasselbe; je Kopie Q-Spektrum 0, ⅓³, ⅔³, 1 (eine Generation); keine gemeinsame Ladung,
  ψQ_kψ⁻¹ = Q_{k+1}; Farbsinguletts je Kopie: Casimir 0 zweifach.
- **H141 (k324):** Φ: C₀ ⊕ C₁₂₀ ⊕ C₂₄₀ → ℂ⊗𝕊 hat Kokern genau e₈; der Kern (9) hat drei Singuletts mit (gestauchter) Ladung ½, die lecken.
- **H328:** farblose Einheiten e₀, e₇, e₈, e₁₅ (Leptonblock); R(e₇) viertes farbloses Glied der Familie ψ_c.
- **H290/H325:** Kern span{1, e₈}; L(e₈) = 2G auf den Richtungen; die Zeit-Einheit ist I = R(e₈) (Polarzerlegung G = −I·H).
- **H289:** ruhender Rest der Leck-Scherung ist span{1, e₈}.
- **H227:** drei Neutrinomassen ungleich null (0,379 / 8,808 / 50,11 meV); Seesaw-Lesarten ohne Treffer.
- **H339:** steriles Singulett ohne Ladungen bleibt als einzige verträgliche Variante; keine Generation.
- `notes/research/op5_bifocal_response_2026_11_18/Generationensperre.md`: sterile Sektoren dort ausdrücklich außerhalb des Tests.
- `notes/research/predictions/`: kein Vorbefund zu sterilen Neutrinos.

## Schon auf Papier (nicht blind)
- Die gemeinsamen Farbsinguletts in ℂ⊗𝕊 sind span{e₀, e₇, e₈, e₁₅} (Leptonblock). Die Kopien-Singuletts span{e₀, u_k} decken davon
  span{e₀, e₇, e₁₅} ab. **Erwartung: Der einzige farblose, kopienfremde Rest ist e₈**, also gerade die Kokern-Richtung aus H141 und die
  Einheit des Kerns und der Zeit (H290, H325). ψ lässt e₀ und e₈ fest.
- Ob e₈ (oder eine Kombination im Leptonblock) für alle drei Q_k die Ladung 0 hat, ist **nicht** vorab bekannt.
- **Seesaw-Rang (Papier):** Ein einziges Singulett gibt im Seesaw eine leichte Massenmatrix vom Rang ≤ 1, also höchstens eine leichte
  Masse ungleich null. H227 hat drei. **Erwartung: Ein Singulett allein kann H227 nicht als Seesaw erzeugen.**

Blind sind: der gemeinsame Kern der drei Q_k (Dimension und Lage), die Matrixelemente der Bestand-Operatoren zwischen dem Kandidaten und
den Kopien-Neutrinos, und ob der Kandidat Eigenvektor von G ist.

## Tests
- **T1 (Platz):** (a) Gemeinsames su(3) (Stabilisator von e₇ in G₂) und seine Singuletts in ℂ⊗𝕊 (Dimension, Lage). (b) Gemeinsamer Kern
  ker Q₀ ∩ ker Q₁ ∩ ker Q₂ in ℂ⊗𝕊 (komplex, 16-dimensional), auch eingeschränkt auf die Singuletts. (c) Je Kopie das Neutrino ν_k
  (Q_k = 0 auf C_k ⊗ ℂ). (d) Anteil des Kandidaten an span{C₀, C₁₂₀, C₂₄₀} und Verhalten unter ψ.
- **T2 (Kopplung):** Für O ∈ {G, L(e₈), R(e₈), ψ, Q_k}: |⟨ν_k|O|s⟩| für jeden Kandidaten s aus T1; ist s Eigenvektor von G (Eigenwert)?
- **T3 (Seesaw-Rang):** Leichte Matrix m = −m_D M⁻¹ m_Dᵀ mit einem Singulett (m_D 3 × 1): Rang und Eigenwerte für Zufalls-m_D; Vergleich
  mit den drei Massen aus H227. Dazu die kleinste Zahl von Singuletts, die drei Massen ungleich null erlaubt.
- **T4 (Daten, Bericht):** Tabelle der Fenster für ein steriles Neutrino der Masse m_s und Mischung |U_s|² (Literaturwerte unten).

## Entscheidungskriterien
- **K1 (Platz):** Es gibt einen Zustand s ≠ 0 im Farbsingulett, mit Q_k s = 0 für k = 0, 1, 2, der nicht in span{C₀, C₁₂₀, C₂₄₀} ⊗ ℂ liegt
  (oder: kopienblind, d. h. ψ-fest).
- **K2 (Kopplung):** Mindestens ein Operator des Bestands hat ein Matrixelement ≠ 0 zwischen s und einem ν_k (Mischung möglich) und legt
  dabei ein Muster fest (z. B. gleiche Mischung mit allen drei).
- **K3 (Zahl):** Der Bestand gibt eine Masse oder Skala für s.
- **Urteil:** **trägt**, wenn K1, K2 und K3 erfüllt sind und das Ergebnis mit den Daten verträglich ist. **Trägt teilweise**, wenn K1
  erfüllt ist, aber K2 oder K3 nicht. **Widerlegt**, wenn K1 nicht erfüllt ist (kein farbloser, für alle Kopien neutraler, kopienfremder
  Zustand).

## Literaturwerte (aus dem Gedächtnis, nicht frisch nachgeschlagen)
N_eff = 2,99 ± 0,17 (Planck 2018); Σm_ν < 64,2 meV (DESI DR2 + CMB, 95 %); Kurzbasis: LSND/MiniBooNE-Hinweise bei Δm² ≈ 1 eV², weitgehend
durch Verschwinden-Messungen (IceCube, MINOS+, KATRIN) und MicroBooNE in Spannung; 3,5-keV-Linie: m_s ≈ 7,1 keV, sin²2θ ≈ 10⁻¹¹ bis 10⁻¹⁰,
umstritten; Dodelson-Widrow-Produktion als ganze Dunkle Materie durch Röntgen- und Lyman-α-Grenzen ausgeschlossen.

## Werkzeuge
Python (`k567_test_h340.py` → `k567_out.txt`; Produkt, su(3) und Q_k wie k323/k324). Wolfram Language unabhängig (`k567b_gegenprobe.wl` →
`k567b_out.txt`): gemeinsamer Kern der Q_k exakt, Matrixelemente exakt, Seesaw-Rang symbolisch. Qiskit und HDL nicht einschlägig.
