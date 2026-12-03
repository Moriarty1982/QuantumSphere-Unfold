# H386 · Folgt Z2 (Kern bei 45°) aus der Frame-Gleichberechtigung S1, also „Kern fest unter J_B“? Ergebnis

03.12.2026. Vorab `Vorab_H386.md` (56333de). Hauptrechnung k614 (Python/SymPy und numpy, `k614_test_h386.py` → `k614_out.txt`), Gegenprobe k614b
(Wolfram, Endstand gelaufen, `k614b_out.txt`). Rechnung von einem kleinen Modell, Hypothese, Kriterium und Urteil vom starken Modell. Python und
Wolfram stimmen überein; die Kontrollen gegen r63 (Median K 0,672 bei 1 gegen 2, 0,697 bei 1 gegen 7) sind reproduziert.

**Urteil: trägt teilweise.** Von den zwei Lücken, die r63 offen ließ, schließt sich eine ganz: Mit J_B = L8·C als Tausch stehen auf dem Kern
**1 gegen 1** Komponenten, der tauschungerade Massenterm 2(n_A − n_B)(2a − b) verschwindet, und der Fluss landet in 190 von 190 Fällen **exakt bei
K = ⅔** (r63 hatte mit 1 gegen 2 eine Verschiebung bis 0,678). Außerdem ist J_B eine Symmetrie der Feldregel, und zwar zusammen mit der Zeitumkehr
(J_B G J_B⁻¹ = −G auf ganz 𝕊). Offen bleibt das Vorzeichen: Ob π/4 Minimum oder Maximum ist, hängt am Vorzeichen eines einzigen Koeffizienten β
(2a − b = 4β), und keine Bestandsform legt β fest. Z2 wird damit zu „S1 auf dem Kern + ein Vorzeichen“. Seed-Zahl: **gleich** (Eintrag Z2
umgeschrieben).

## A (nicht blind)
- A1: Das r63-J (ψ ↦ U ψ̄, U = e₈) ist auf dem Kern genau L8·C = [[0, 1], [1, 0]], Fixachse 45° (auch Rechtsform und U = e_i auf span{1, e_i}).
  Auf ganz 𝕊 unterscheiden sich r63-J = L8·K und J_B = L8·C (K und C verschieden auf e₁…e₇); nur J_B ist dort Involution und antilinear.
- A2: Jeder Strahl hat einen J_B-festen Vertreter (Phase π/4 − arg z) mit ⟨C⟩ = 0. Der Inhalt von Z2 ist die Phase relativ zur Ablese-Zeitumkehr C.
- A3: Krümmung 2(2a − b) bei π/4 reproduziert; ein J-gerader Term c₃₁(φ³χ + φχ³) verschiebt sie auf 2(2a − b − c₃₁).

## B (blind)
- **B1:** J_B = L8·C (ebenso R8·C) erfüllt J_B G J_B⁻¹ = −G auf Kern, Richtungen und ganz 𝕊, also J_B S(t) J_B⁻¹ = S(−t); für D_θ gilt θ ↔ −θ
  (exakt). J_B ist bezüglich i := L8 antilinear. Es ist also eine Symmetrie von der Art der Zeitumkehr. Das r63-J = L8·K hat diese Eigenschaft auf
  ganz 𝕊 nicht (Kern −G, Richtungen +G).
- **B2:** Mit V = α|z|⁴ + β⟨z, Cz⟩² (jede J_B-symmetrische Quartik auf dem Kern bis auf c₃₁) gilt a = α + β, b = 2α − 2β, **2a − b = 4β**.
  | Invariante | 2a − b |
  |---|---|
  | \|z\|⁴, ⟨z, G²z⟩², ⟨z, Jz⟩² (Hopf), ⟨z, L8 z⟩² | 0 (flach) |
  | ⟨z, Cz⟩² (HC-Gewichtsdifferenz, Lesart von H359) | +4 (Minimum) |
  | (3/2·(φ² − χ²))² (R_KD aus H380) | +9 (Minimum) |
  | ⟨z, J_B z⟩² | −4 (Maximum) |
  Bestandsgrößen geben beide Vorzeichen; welche ins Potential gehört, ist eine Wahl. Das Koide-Kondensat aus r63.3 (κ < 0) entspricht β > α.
- **B3:** J_B hat auf 𝕊 8 Eigenwerte +1 und 8 Eigenwerte −1: Kern 1 gegen 1, Richtungen 7 gegen 7. Fluss wie k333: 1 gegen 1, 2 gegen 2, 7 gegen 7,
  8 gegen 8 je K = 0,666667 exakt (190/190); Kontrollen 1 gegen 2 (Median 0,671941), 1 gegen 7 (0,696558) wie r63. Ungleiche Zahlen entstehen nur,
  wenn man Kern (2) gegen Richtungen (14) stellt; das ist kein J_B-Tausch (2 gegen 14: Median 0,6997).
- **B4:** Der Kern ist im Bestand das Bild von ½(1 + J) mit J = L8⁻¹R8 (r79.1(c)), nicht von ½(1 + J_B). „Koide-Kern = Lichtpunkt, fester Punkt
  von J_B“ steht in H319 und v5-r04 als **Setzung** (Faktor i). C_HC = ½(1 + J_B) als gemeinsamer Teil von M und T (r83.6(d)) steht nur auf dem
  Frame-Doublet.

## Hergeleitet / gesetzt / nachträglich
| Aussage | Status |
|---|---|
| r63-J = J_B = L8·C auf dem Kern; auf 𝕊 nur J_B Involution | hergeleitet (A1) |
| J_B ist Symmetrie der Feldregel mit t ↦ −t (θ ↦ −θ) | hergeleitet (B1, blind) |
| Mit J_B als Tausch 1 gegen 1, keine Verschiebung, K = ⅔ exakt im Fluss | hergeleitet (B3, blind); schließt die r63.3-Lücke „Komponentenzahlen“ |
| π/4 ist Minimum ⇔ β > 0 | hergeleitet (B2); **β > 0 gesetzt** |
| J_B als Symmetrie des Kernzustands (nicht nur der Regel) | gesetzt (S1/T1); B1 gilt nur zusammen mit der Zeitumkehr |

## Folgen
- **Seed-Liste:** Zahl gleich. Z2 wird umgeschrieben: „K = ⅔ folgt aus S1 (J_B auf dem Kern, 1 gegen 1, exakt) und einem Vorzeichen β > 0 des
  C-Quadrats im Kernpotential; der Wert ⅔ selbst ist nicht mehr angepasst“. Ein Eintrag fällt nicht, weil das Vorzeichen gesetzt bleibt.
- **Weggabel:** (a) Strang anhalten und H382–H386 als Runde v5-r10 einbauen (Empfehlung); (b) H387: Vorzeichen β aus der Kondensation (Idee I4,
  r63.3 „Skala soll entstehen“) im heutigen 1-gegen-1-Bild prüfen; (c) zurück zu OP5.
