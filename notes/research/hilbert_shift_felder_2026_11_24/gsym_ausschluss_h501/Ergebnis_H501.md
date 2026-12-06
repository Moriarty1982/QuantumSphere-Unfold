# Ergebnis H501 · Schließt eine Bedingung des Bestands die zwei symmetrischen Kopplungen aus, sodass „nur Ströme“ folgt? Der Abschluss als Lie-Algebra lässt drei Geraden übrig

Datum 06.12.2026. Vorab `Vorab_H501.md` (Commit e482385, vor der Rechnung, unverändert). Rechnung `k732_gsym_ausschluss_h501.py` mit Ausgabe `k732_out.txt` und Fehlerausgabe
`k732_err.txt` (leer; Python, sympy exakt, numpy, scipy), Gegenprobe `k732b_gegenprobe.wl` mit Ausgabe `k732b_out.txt` (Wolfram Language über den Wolfram-Evaluator,
Ausgabe von Hand übertragen), Fundstellen `k732_fundstellen.md`. Hypothese, Kriterien, Vorwissen und Urteil: Fable. Rechnung, Gegenprobe, Fundstellen und Notizen: Sonnet-Subagent.

## Urteil: trägt teilweise (nach der Vorab-Regel)
- Die Bedingungen verkleinern den Raum (aus der stetigen Freiheit der Mischungswinkel wird eine diskrete Wahl aus drei Geraden), aber die Strom-Gerade wird nicht eindeutig. Der verbleibende
  Unterschied ist benannt: die Wahl der Strom-Gerade S unter S, T und C, gleichbedeutend mit „die Kopplung ist ungerade unter der Zeitumkehr K“.
- Die Erwartung der Vorab-Notiz (genau zwei Geraden, c = 0) war falsch; siehe unten.

## Befunde
Kontrolle K0 bestanden: Raum aus H500 reproduziert (Z01: exakter äquivarianter Raum Hom(D → G_anti) = 1, Hom(D → G_sym) = 2, gesamt 3), ‖(2/3) L_anti(Δo) − P₀‖ = 2,2·10⁻¹⁶,
Eigenbasis von n̂·L mit Orthonormalität 2,2·10⁻¹⁶. Basis des Raums (kanonisch, ‖L(e_k)‖ = 2, paarweise HS-orthogonal): S = L_anti (Ströme, Klasse-1-Operator mit a = b, c = 0, also L₊), T (a = −b, c = 0,
Tensor-Dublett {n̂·L, L₊}), C (a = b = 0, c = 2,828427, also |−⟩⟨+|, L₋²-artig).

| Teil | Befund | Status |
|---|---|---|
| K1 | Bedingung (A): i[L(u), L(v)] = f·(u × v)·U und i[U, L(u)] im Bild von L (U = n̂·L; 28 reelle Polynomgleichungen in α, β, γ, f, J). Karte α = 1: genau eine reelle Lösung (β = γ = 0); Karte α = 0, β = 1: genau eine (γ = 0); Karte α = β = 0, γ = 1: eine Lösung. Gröbner-Basen nulldimensional. Projektiv genau drei Geraden (1:0:0), (0:1:0), (0:0:1) = S, T, C, keine Mischung. Numerische Gegenprobe (60 Zufallsstarts): Rest unter 10⁻⁶ nur an den drei Achsen, kleinster Rest ausserhalb 1,92. Zahlen je Gerade: S: f = −2, Drehrate q = 1; T: f = −2, q = 1; C: f = +4, q = 2 (Jq = [[0, −2], [2, 0]]). Wolfram: genau drei isolierte projektive Lösungen, gleiche Zahl und Art. | exakt, Wolfram gleich |
| K1 (Überlapp mit H499) | Die Abbildung u ↦ b·L (Vektorteil aus H499, b = B × n̂) liegt im Bild von S (Koeffizientenmatrix [[0, 1], [−1, 0]], Rest 7,0·10⁻¹⁸), also eine Drehung von S um 90° im Dublett. Der Tensorteil {n̂·L, b·L} liegt im Bild von T (Rest 3,3·10⁻¹⁶), ebenfalls um 90° gedreht; gegen die anderen Geraden Rest 2,00. Der Tensorteil aus H499 ist also die T-Gerade. | exakt |
| K2 (A), ohne Umlauf-Anhang | Matrixfassung der Prüfgleichung (H293/H295, λ > 0 gemeinsam, Kantenbilder P_k = L(e_k)): Für jede lineare Kopplung auf dem Dublett gilt P₀ + P₁ + P₂ = 0 (Summe 1,1·10⁻¹⁶ für S, 1,9·10⁻¹⁶ für T, 0 für C), also i[P₀,P₁] = i[P₁,P₂] = i[P₂,P₀] und die drei Relationen verlangen P₀ = P₁ = P₂ = 0. Auch S erfüllt sie in dieser wörtlichen Form nicht (bestes λ′ = 0, Rest relativ 1,000). Nach der Vorab-Regel zählt diese Übersetzung nicht. Wolfram: keine Lösung mit λ′ ≠ 0, gleich. | exakt, zählt nicht |
| K2 (B-i), mit Umlauf-Anhang | P_k = L(e_k) + m Ũ (Ũ = i(T − T²) = √3 n̂·L, m eine zusätzliche Wahl des kleinen Modells, nicht Bestand), i[P_e,P_f] = λ′ P_g zyklisch: genau S, T, C haben Lösungen mit λ′ ≠ 0, je eindeutig bis auf (m, λ′) ↔ (−m, −λ′); Mischungen mit zwei oder drei Komponenten nur λ′ = 0 oder keine Lösung. Numerisch: S und T (m_n = ±0,816497, λ′ = ∓1,414214), C (m_n = ±0,816497, λ′ = ∓2,828427). S-Zweig λ′ < 0: P_k = √2 j_(Kante k) mit Rest 3,24·10⁻¹⁶ (c = −1, λ = √2). (B-ad) ((2G) ↔ ad Ũ) hat keine Lösung mit λ′ ≠ 0, auch nicht für S: zählt nicht. Wolfram: drei Geraden mit λ ≠ 0, gleich; (B-ad) wie Python. | exakt, Wolfram gleich; m ist eine Wahl |
| K3 (i) | Unter der komplexen Konjugation K von M (Kopien-Amplituden reell): conj(L_S(u)) = −L_S(u) (ungerade), conj(L_T(u)) = +L_T(u), conj(L_C(u)) = +L_C(u) (gerade), Reste 0. | exakt |
| K3 (ii) | Zuordnung Z01: Ortsgruppe 12 Elemente, 6 mit K, reine Konjugation enthalten. Die sechs Elemente der Kopien-S₃ (1, S, S², R, RS, RS²) wirken mit (g, K) wie angegeben; die drei Spiegelungen haben die antilineare Wirkung K. Äquivarianzreste für S, T, C höchstens 7,2·10⁻¹⁶: Alle drei Kopplungen sind äquivariant (Annahme von H500). | exakt |
| K3 (iii) | C (θ → −θ, H455) wirkt auf die Kopien-Amplituden als Spiegelung R der Kopien-S₃ (k → −k): o(−d) − R o(d) = 6,7·10⁻¹⁶, C Δo = R Δo (2,3·10⁻¹⁶). C ist auf den Kopien kein neues Element, sondern R, das in Z01 schon mit (g_s, K) gepaart ist. | exakt |
| K3 (Paarungen) | conj(L(u)) = ε L(q u) für q in der Kopien-S₃: q = 1, ε = −1: Dimension 1 (nur S); q = 1, ε = +1: Dimension 2 (T, C); alle anderen zehn Paarungen (q = S, S², R, RS, RS², je ε = ±1): Dimension 0 (kleinster von null verschiedener Singularwert 2,8284). Die Paarung „R auf den Kopien ↔ reines K“ lässt also keine Kopplung zu, auch die Ströme nicht. Wolfram: gleiche Dimensionen. | exakt, Wolfram gleich |
| K4 (rückwärts bestimmt) | Mischung für P = (2/3) L_Z(Δo), Massenfit wie solve_charged, Abstände in σ (s₁₂, s₁₃, s₂₃, δ_CP): S (Register): +0,07, −1,22, +1,44, −2,69. T, +: +8,24, −27,88, +1,88, −3,32; T, −: −1,83, +5,42, +1,53, −2,82. C, +: +3,14, −14,67, +1,47, −3,05; C, −: +3,14, −14,67, +2,06, −2,91. S mit umgekehrtem Vorzeichen: +6,37, −22,07, +2,00, −3,42. Nur S liegt im Fenster; T und C allein verfehlen sin²θ₁₃ um mehr als 5σ (bestes T, −: +5,42σ) beziehungsweise 14σ (C: −14,67σ). Zum Vergleich die Basis L₁, L₂ aus H500 (Mischungen aus T und C): EX1 −4,22σ (s₁₃, Vorzeichen −), EX2 +1,55σ (s₁₃, Vorzeichen +); Drehung η in der (T, C)-Ebene zur Einordnung in `k732_out.txt`. | gerechnet, rückwärts bestimmt (nur Verträglichkeit) |

## Was das heißt
1. **Abschluss als Lie-Algebra (Bedingung (A), K1):** Die Matrixfassung der Lesart „Ströme als Lie-Homomorphismus“ aus H264 verkleinert den dreidimensionalen Raum der äquivarianten Kopplungen auf genau drei
   einzelne Geraden: S (Ströme, a = b, L₊), T (a = −b, das Tensor-Dublett {n̂·L, L₊} aus H499) und C (|−⟩⟨+|, L₋²-artig). Keine Mischung erfüllt die Bedingung. Aus einer stetigen Freiheit (zwei Mischungswinkel) wird
   eine diskrete Wahl aus drei. Faktoren und Drehraten: S f = −2, q = 1; T f = −2, q = 1; C f = +4, q = 2 (su(2) auf den zwei Umlaufzuständen).
2. **Die Erwartung der Vorab-Notiz war falsch:** Erwartet waren genau zwei Geraden (c = 0, |a| = |b|). Die dritte Gerade C (a = b = 0, c ≠ 0) schließt ebenfalls ab, mit der Drehrate 2. Der Fehler lag in der Papierrechnung
   von Fable; die Nebenbedingung c = 0 war nicht begründet. Der erste K1-Lauf in der Basis (L_anti, EX1, EX2) hatte das schon gezeigt (`k732_fundstellen.md`).
3. **Die Prüfgleichung gibt nichts über (A) hinaus (K2):** Die wörtliche Matrixübersetzung (A) ist schon für die Ströme unlösbar, weil die Summe der Kantenbilder null ist, und zählt nicht. Mit einem angehängten
   Umlauf-Anteil m Ũ (zusätzliche Wahl des kleinen Modells, nicht Bestand) bleiben wieder genau S, T und C; Mischungen haben nur λ′ = 0. Die Übersetzung mit ad Ũ hat für keine Gerade eine Lösung.
4. **Zeitumkehr (K3):** Unter K ist S ungerade, T und C sind gerade. Die Forderung „ungerade unter K bei unberührten Kopien“ (q = 1, ε = −1) lässt genau die Strom-Gerade übrig; das ist die Aussage „P ist ein Strom“
   in anderer Form (H497 D4: P → −P). Der Bestand legt diese Paarung nicht fest: Die Zeitumkehr C der Kopien (θ → −θ, H455) ist die Spiegelung R der Kopien-S₃ und steckt schon in der Zuordnung Z01 (gepaart mit einer
   Ortsspiegelung mal K); dort sind alle drei Kopplungen äquivariant. Die Paarung „R auf den Kopien ↔ reines K“ ließe gar keine Kopplung zu, auch die Ströme nicht (Tabelle).
5. **Folge:** „Nur Ströme“ zerfällt in (i) Abschluss als Lie-Algebra (folgt aus der geführten Lesart H264, verkleinert auf drei Geraden) und (ii) eine diskrete Wahl aus drei, gleichbedeutend mit „die Kopplung ist ungerade
   unter der Zeitumkehr K“. (ii) ist nicht hergeleitet. Die Daten (rückwärts bestimmt, K4) liegen nur bei S im Fenster; T und C allein verfehlen sin²θ₁₃ um mehr als 5σ beziehungsweise 14σ.
6. **Nebenbefund:** Die symmetrischen Linien L₁, L₂ aus H500 liegen im Spann von T und C. Die Ausgabe belegt nur diesen Spann; dass T und C darin eine ausgezeichnete Basis geben (H500 ließ eine Drehung η frei), ist Lesart und nicht eigens geprüft.
7. **Nicht blind:** K0 und die (falsche) Erwartung zu K1. **Blind:** K2 bis K4. Der Umlauf-Anhang in K2 ist eine Wahl des kleinen Modells. OP4 bleibt offen und wird nicht als geschlossen dargestellt.
   Eine Empfehlung zum Strang wird nicht ausgesprochen.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt): drei Geraden unter (A), keine Mischung; Paritäten unter K; C der Kopien = R; Tensorteil aus H499 = T-Gerade (gedreht um 90° im Dublett).
- Gesetzt: die Wahl S unter den drei (gleichbedeutend K-ungerade); weiter Linearität, Stärke (Z4), Zuordnung (B4).
- Nur umbenannt: „nur Ströme“ ↔ „K-ungerade“.
- Rückwärts bestimmt: K4 (Abstände zur Messung).

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag fällt, keiner kommt hinzu. Vermerk zur Beobachtung aus H500: Die nicht geführte Setzung „nur Ströme“ (H246) ist jetzt genauer eine diskrete Wahl aus drei
(Informationsgehalt log₂ 3 ≈ 1,58 Bit), sobald der Abschluss aus H264 gilt; ob sie als Bit geführt wird, ist Sache des Autors (gemeldet, nichts geändert). Register unverändert.

## Grenzen
- Fundstellen nur durch Stichwortsuche; Aussagen ohne die gesuchten Wörter können übersehen sein (`k732_fundstellen.md`; kein Fund beantwortet die Frage).
- Die Lesart von (A) und ihrer Faktoren (Matrixfassung mit dem Faktor i, f U) ist eine Übersetzung der geführten Lesart aus H264, nicht deren Wortlaut. Die Übersetzungen der Prüfgleichung (A), (B-i), (B-ad) sind Wahlen des kleinen Modells; nur (B-i) mit dem Umlauf-Anhang m hat Lösungen.
- Die Wolfram-Ausgabe `k732b_out.txt` stammt aus einem einzigen Aufruf und ist von Hand verkürzt übertragen (lange Wurzelausdrücke der Karte c₁ → 1 nicht abgeschrieben); die Basis c₁, c₂, c₃ ist die Nullraumbasis von Mathematica, nicht S, T, C. Verglichen wurden nur Zahl und Art der Lösungen. Warnung Symbol::undefined2, General::messages (Ergebnisse unberührt).
- K4: σ wie in k729/H500 (σ von sin²θ₂₃ aus einer älteren Tabelle, Aktualität nicht geprüft); Massenfit mit freiem (ρ, δ_e), also Verträglichkeit des Ansatzes, keine Anpassung.
- Zeitumkehr: Die Tabelle der Paarungen gilt für die Dublett-Wirkung der Kopien-S₃ in ON-Koordinaten; andere Paarungen der Bestandswirkung (etwa mit Phasen) sind nicht geprüft.

## Mögliche nächste Frage (nicht gerechnet)
Folgt die Parität unter der Zeitumkehr aus der Feldregel, zum Beispiel weil der Kopien-Versatz φ selbst unter J_B (H386: J_B G J_B⁻¹ = −G) das Vorzeichen wechselt und die Massenmatrix gerade bleiben muss?
