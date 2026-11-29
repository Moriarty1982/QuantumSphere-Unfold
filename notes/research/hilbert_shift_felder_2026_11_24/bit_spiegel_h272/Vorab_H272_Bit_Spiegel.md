# Vorab H272 (k489): Legt die Asymmetrie von G oder √m ≥ 0 das Vorzeichenbit der θ₁₂-Störung fest?

**Datum:** 2026-11-29, vor der Rechnung der Teile B committet. **Anlass:** Auftrag des Autors (Fable wieder frei), offene Frage aus H269: Das Bit ist die
Händigkeit des Kopien-Tripels; legt die Asymmetrie von G = −½L(e₈) − R(e₈) oder die Bedingung √m ≥ 0 (H245) sie fest?
Nummern H272/k489 gegen `origin/main` (d062e93) geprüft; H271/k488 gehört dem Thread zu β_sym.

## Vorwissen geprüft
- **H245:** Zweigvorzeichen aus √m ≥ 0 (Im-Sektor) und N̂ reell (Re-Sektor).
- **H247:** S(θ) = exp(θG), G eindeutig als Verflechtung der Feldgleichungen D_θ; G vertauscht mit L(e₈), R(e₈).
- **H256/H257:** Nach Massen-Nachfit beide Vorzeichen energiegleich (Tr H²); Ein-Sektor-Wirkungen spektrum-blind.
- **H253:** Kommutator-Kopplung ‖[M_e, M_ν]‖² legt die Störung nicht fest (Lage +106°).
- **H259:** Kernphase (Dreierprodukt) in 1. und 2. Ordnung richtungsblind.
- **H264–H269:** Bit = L/R = Benennung k ↔ −k = s·sign(δ_e) = Händigkeit τ des Tripels (n₀, n₁, n₂); σ·sign(δ) = −τ.
- **Zurückgestellte Ideen I1–I6:** kein Auslöser.

## Schon gesehen (Erkundung vor dieser Notiz, daher nicht blind)
Am Modell aus k485 (s = ±1, s_b = ±1, π = id):
- **E1:** Die Spektren von C(ρ, δ) + sP sind für s = ±1 gleich (gleiche ρ, δ_e im Massenfit). Vermutung: das charakteristische Polynom ist exakt gerade in s.
- **E2:** In der Basis D = diag(1, −1, 1) (T wird zur reinen Verschiebung S) ist P = s·(2√2/3)·Δo·L mit (L_k)_ab = −iε_kab; das Elektron ist die Achse
  n̂ = (1,1,1)/√3; C = 1 + (ρ/√2)[cos δ (S + Sᵀ) + sin δ (1,1,1)·L].
- **E3:** |U_e1|² = 0,681 (s = +1) gegen 0,649 (s = −1), unabhängig von s_b; TM1-Wert 2/3. (s, s_b) = (−, −) hat θ₁₃ im Fenster, aber θ₁₂ nicht.
- **E4:** ‖[M_e, N̂]‖² = 6,637 (s = +1) gegen 6,155 (s = −1): „kleinster Kommutator“ wählt den verworfenen Zweig.
Diese Punkte werden in k489 Teil A exakt nachgerechnet und als **nicht blind** geführt.

## Teil A (nicht blind): exakte Fassung von E1–E4
- **A1:** det(λ − C(ρ, δ) − sP) ist gerade in s für jedes P im Raum der Kantenströme ohne Umlauf (symbolisch).
  Folge, falls es gilt: Keine Bedingung, die nur das Spektrum des geladenen Sektors sieht (insbesondere √m ≥ 0), kann s festlegen.
- **A2:** E2 exakt; Zerlegung des Elektron-Vektors in erster Ordnung: δe = −Δg·B + i·ḡ·(B × n̂) mit B = sκΔo und den Lücken-Kehrwerten ḡ, Δg.
- **A3:** K-invariante Form des Bits: Vorzeichen von |U_e1|² − 2/3.

## Teil B (blind): zwei Tests

### B1: Spiegel der Feldgleichung
Frage: Gibt es eine orthogonale Abbildung Θ auf 𝕊 (16 reelle Dimensionen), die **eine** Richtung des Tripels spiegelt, also
Θ L(e_i) Θᵀ = ε_i L(e_i) und Θ L(e_{8+i}) Θᵀ = ε_i L(e_{8+i}) für i = 1…7 mit ε₃ = −1, sonst ε_i = +1, und Θ L(e₈) Θᵀ = L(e₈)?
Dann ist ΘD_θΘᵀ für jedes θ die Feldgleichung mit gespiegelter Achse x₃ (Parität).
Gerechnet wird: Dimension des Lösungsraums (lineares Gleichungssystem), ob er ein orthogonales Element enthält, ob dieses mit G vertauscht (bis aufs Vorzeichen)
und ob es den Kern span{1, e₈} auf sich abbildet. Dazu dieselbe Frage für alle sieben Einzelspiegelungen und für die Spiegelung aller sieben Richtungen.
Erwartung ohne Rechnung: unklar. Die Clifford-Algebra der acht Erzeuger bei festem θ lässt eine Einzelspiegelung zu; ob sie für alle θ zugleich
(L(e_i) **und** L(e_{8+i})) existiert, ist offen.
- **Kein Spiegel** (Lösungsraum leer): Die Feldgleichung unterscheidet die Händigkeit; das wäre ein Ansatz, das Bit herzuleiten (Folgetest nötig).
- **Spiegel vorhanden, vertauscht mit G und erhält den Kern:** Feldgleichung, G und die Massen-Auslese (Kern + Überlapp in einer Ebene) sind spiegelsymmetrisch.
  Dann kann die Händigkeit nur über die Sedenionen-Multiplikation der Kopien-Richtungen (Wörterbuch H264) hereinkommen, also über die gesetzte Zuordnung
  der drei Richtungen zu den Kopien 0, 1, 2.
Zusatz (nicht blind): Die einfache Ebenen-Spiegelung Π₃ (−1 auf span{e₃, e₁₁}) vertauscht mit G, L(e₈)-Wirkung auf den Ebenen und lässt Kern und alle
Überlappe in den anderen Ebenen fest; sie bildet das H242-Tripel auf das gespiegelte ab. Wird mitgerechnet.

### B2: Sitzt die Wirkung der Störung in den Kantenstärken oder in den Ortsphasen?
Exakt gilt C + P = Ω·[1 + H(r, Φ)]·Ω† mit Kantenbeträgen r_k = |Z_k|, gleicher Kantenphase Φ/3 (Fluss Φ durch das Dreieck) und einer Diagonalmatrix Ω von
Ortsphasen (Eichung stetig an P = 0 angeschlossen, Ω₀ = 1). Gerechnet werden mit s = +1, s_b = +1, Massen wie im vollen Modell (kein neuer Fit):
- **Variante M (nur Beträge):** M_e = 1 + H(r, Φ), Ω = 1.
- **Variante Ω (nur Ortsphasen):** M_e = Ω·C(ρ, δ_e)·Ω†.
Kriterium wie H268 (|z₁₃| < 2, |z₁₂| < 1, |z₂₃| < 2).
- **Trägt:** genau eine Variante liegt allein im Fenster. Dann ist das Bit auf eine einzige Aussage verdichtet (Vorzeichen der Betragsantwort **oder**
  Vorzeichen der Ortsphasen), und diese wird im Ergebnis ausgeschrieben.
- **Trägt nicht:** keine oder beide Varianten im Fenster.

## Urteil insgesamt
- **Trägt** (im Sinne der Auftragsfrage „legt G oder √m ≥ 0 das Bit fest?“), wenn B1 keinen Spiegel findet **und** ein daraus abgeleitetes Vorzeichen s = +1 gibt
  (Folgetest; in dieser Notiz noch nicht festgelegt).
- **Trägt teilweise**, wenn B1 keinen Spiegel findet, ein Vorzeichen daraus aber nicht folgt, oder wenn nur B2 trägt.
- **Widerlegt** (Antwort „nein, weder G noch √m ≥ 0“), wenn A1 gilt und B1 einen Spiegel findet, der mit G vertauscht und den Kern erhält.

## Werkzeuge
Python (eigene Cayley-Dickson-Sedenionen wie k486; Modell über k485) als Hauptrechnung; Wolfram als Gegenprobe (A1 symbolisch, B1 Lösungsraum exakt).
Qiskit und HDL nicht einschlägig (keine Schaltung, kein RUN_TAPE-Ablauf).
