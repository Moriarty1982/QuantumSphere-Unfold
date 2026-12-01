# Ergebnis H270 (k487): OP2 ohne Riemann – ein selbstadjungierter Dirac-Operator auf dem J-antisymmetrischen Sektor aus der Feldgleichung der Kopien

**Datum:** 2026-11-29. **Vorab:** `Vorab_H270_OP2_Dirac_nativ.md` (Commit f1763ae, vor der Rechnung). **Urteil: trägt teilweise** (nach dem festen Kriterium der
Vorab-Notiz). **Status: Erkundung**, nicht blind: P0, P1, P5 folgten vorab aus H237/H247/H266, P3 und P4 waren vorab analytisch abgeschätzt; alle Zahlen
wurden vor der Rechnung festgeschrieben und sind exakt eingetreten. OP2 bleibt offen (Teil D3), OP1 unverändert.

**Werkzeuge:** Python `k487_test_h270.py` → `k487_out.txt` (numerisch, 400 Zufallsimpulse und -winkel). Wolfram `k487b_gegenprobe.wl` → `k487b_out.txt`
(exakt: Clifford und Quadrat-Identität symbolisch in θ und k, charakteristisches Polynom faktorisiert; über den Wolfram-Dienst in vier Blöcken). Alle gemeinsamen
Aussagen stimmen überein. Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung, kein RUN_TAPE).

## Frage
OP2 verlangt einen Dirac-Operator D₋ auf dem J-antisymmetrischen Sektor H₋ = im ½(1 − J) mit (D1) Erhalt des Sektors, (D2) D₋² = L₀|_{H₋} + Korrektur,
(D3) β_sym als Spektralwert oder Versatz, (D4) Verträglichkeit mit der Stufenzerlegung. Die alte Schließung von Existenz (T1) und Selbstadjungiertheit (T2)
benutzte ein L₀ mit GUE-Spektrum und [J, L₀] = 0 aus der Riemann-Arbeit, die seit v4.8.0-r04 keine Beweisquelle ist. Gibt es das Gegenstück nativ?

## Setzungen
- **S1:** J := −L(e₈)R(e₈) (aus e₈ gebaut, i ↦ e₈ wie H242).
- **S2:** L₀ := Dirac-Hamiltonian der Kopien-Feldgleichung (k452/H237), Symbol H_θ(k) = Σ_{μ=1..8} k_μ iΓ_μ, Γᵢ = L(u_θ(eᵢ)), Γ₈ = L(e₈), auf L²(ℝ⁸, ℂ ⊗ 𝕊).
- **S3:** D₋ := A L₀ A (Kompression), weil die Einschränkung nicht existiert (P3).

## Ergebnisse (alle exakt, zwei Werkzeuge)
- **P0 trägt:** {Γ_μ, Γ_ν} = −2δ_μν, Γ_μ reell antisymmetrisch, für jedes θ ⇒ H_θ(k) hermitesch, H_θ(k)² = |k|². **L₀ ist selbstadjungiert ohne Riemann-Quelle**
  (konstante Koeffizienten, Fourier-Transformation; Definitionsbereich H¹).
- **P1, P2 tragen:** J² = 1, J diagonal mit **+1 auf dem Kern span{1, e₈}** und **−1 auf den 14 Kopien-Richtungen**; [J, G] = [J, S(θ)] = [J, L(e₈)] = 0;
  Rang C = 2, Rang A = 14. Der Kompensator C = ½(1 + J) ist also genau die Projektion auf den Kern aus H237.
- **P3 trägt:** Jedes Γᵢ (i = 1..7) ist zu genau 1/4 J-ungerade (Kern ↔ Richtungen), Γ₈ ist J-gerade; Gesamtanteil **7/32**. Also [J, L₀] ≠ 0: **die alte
  Route (T1) „L₀ vertauscht mit J, D₋ = L₀|_{H₋}“ gibt es nativ nicht.**
- **P4 trägt:** D₋(k) = A H_θ(k) A ist hermitesch auf H₋ und erfüllt exakt
  **D₋² = |k|²·1_{H₋} − K(k), K = A H C H A, Rang K = 2** (für jeden Impuls mit Richtungsanteil; K = 0 bei reinem e₈-Impuls).
  Charakteristisches Polynom (Wolfram, faktorisiert): **(x − k₈)(x + k₈)(x² − |k|²)⁶**. Spektrum: ±|k| je sechsfach, dazu **zwei Moden mit ±k₈**, die sich nur
  entlang e₈ ausbreiten. Sie liegen in der Ebene span{u_θ(k̂), u_{θ+π/2}(k̂)} der räumlichen Impulsrichtung. Die Kompression hängt von θ nur über S(θ) ab
  (D₋(θ₂) = S D₋(θ₁) Sᵀ).
- **P5 ohne Treffer:** Auf dem Kopien-Kreis trägt H₋ die Ladung ½, der Kern 3/2, S(2π) = −1 ⇒ Moden e^{i(n+½)θ}: **Spektralversatz auf H₋ = ½**. Keine der
  vorab gelisteten Zahlen (½, 3/2, 1/3, 1/7, 6/7, 1/8, 7/8, 3/4, 7/32, 25/32 und Wurzeln) liegt innerhalb 1 % von β_sym; nächste √(1/3) mit 5,1 %.
  β_sym − ½ = 0,0494.

## Lesart für OP2
- **(T1) Existenz und (T2) Selbstadjungiertheit sind nativ erfüllt**, ohne die Riemann-Arbeit, aber in anderer Form als im alten Text: D₋ ist die Kompression des
  Dirac-Hamiltonians der Kopien-Feldgleichung auf die 14 Richtungen, nicht seine Einschränkung. Selbstadjungiert ist sie, weil ein hermitesches Symbol mit
  konstanten Koeffizienten zwischen konstanten Projektoren hermitesch bleibt (wesentlich selbstadjungiert auf C_c^∞, abgeschlossen auf H¹).
- **(D2) hat jetzt eine explizite Korrektur:** K = A L₀ C L₀ A, der Umweg über den Kern (Kompensator). Sie hat Rang 2 je Impuls und macht aus zwei Moden
  Wellen, die nur entlang e₈ laufen. In der alten Sprache: Der antisymmetrische Sektor sieht den symmetrischen nur über eine Rang-2-Kopplung.
- **(D3) trägt nicht:** Der native Versatz ist ½ (Spinor-Holonomie), nicht β_sym. Damit ist die alte Zuordnung „Spektralversatz von OP2 = β_sym“ (Wurzelkarte
  18.11.) für diesen Operator eine Setzung; der Abstand β_sym − ½ ist derselbe offene Rest wie in OP1 (k394–k396: Fixpunkt ½; Zählpostulat r67).
- **(D4) in neuer Form:** Die Kaskadenprojektionen des alten Texts haben hier kein natives Gegenstück; verträglich ist D₋ mit der Kopien-Drehung (S(θ) vertauscht
  mit J und überführt die Kompressionen ineinander).

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt):** Clifford-Menge und Selbstadjungiertheit von L₀; Wirkung von J; Anteil 7/32; D₋² = |k|² − K, Rang K = 2; Spektrum
  (x − k₈)(x + k₈)(x² − |k|²)⁶; Versatz ½.
- **Gesetzt:** J = −L(e₈)R(e₈) als die Involution von OP2 (S1); Feldwert in 𝕊 und Dirac-Prinzip (k452); e₈ als feste achte Richtung; die Kompression als
  Definition von D₋ (S3); die Lesart „Kern = symmetrischer Sektor H₊₊“.
- **Nachträglich:** keine Zahl angepasst. Bemerkt nach der Rechnung (nicht Teil des Urteils): Die zwei e₈-Moden sind genau die Richtungen, die mit dem Kern
  koppeln; der Kern selbst trägt nur den e₈-Anteil (C L₀ C = k₈ iL(e₈)), also läuft auch der Kompensator-Sektor nur entlang e₈.

## Offen und für Fable
- Ob S1 die einzige zulässige Involution ist (andere Kandidaten im Kommutanten von G: nur Vorzeichen und J selbst geprüft) und ob die Kompression oder eine
  andere Definition (z. B. A L₀ A + A L₀ C (λ − C L₀ C)⁻¹ C L₀ A, Schur-Komplement) die physikalisch richtige ist.
- (D3): ein Grund, warum der beobachtete Versatz β_sym statt ½ ist. Das ist OP1 und braucht ein neues Prinzip; mit dem jetzigen Bestand nicht erreichbar.
