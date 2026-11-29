# Vorab H257 (k474): Warum Vorzeichen, Stärke und Faktor 2/3 der θ₁₂-Störung nicht schließen (strukturelle Diagnose)

**Datum:** 2026-11-29, vor der Rechnung committet. **Anlass:** Marc, 02:43 MEZ: „suche noch nach dem grund wieso die letzten werte nicht schließen“.
Nummern H257/k474 gegen `origin/main` (fc4acb5) geprüft. **Einstufung:** D1 nicht blind (exakt von Hand), D2 und D3 blind (Erwartung unten vorab).

## Vorwissen geprüft
- **H254/k471:** K₂ im Wortlaut gibt a = −150° + δ_ν, Stärke √6. W2Δ (Antwort auf den Versatz) gibt a = −30° − x/2, κ = 2√6 sin(x/2); im Fenster nur mit
  gesetztem Vorzeichenbit, Stärke nur mit nachträglichem 2/3. G_anti = Kantenströme ohne Umlauf, a = −30° = Strom allein auf Kante (0,1).
- **H255/k472:** 2/3 nicht aus der dualen Rahmenbasis; Knotenkopie-Regel F3 gibt a = −30° exakt und κ = 2√(2/3) sin x; das Vorzeichenbit ist nicht die
  L(e₈)-Orientierung. Bilanz der Setzungen H249–H255 gezogen (Bit existiert nur im Wörterbuch Kopie ↔ Kante).
- **H256/k473:** Kopplung c‖C + P‖² wählt bei festem Vakuum das Daten-Vorzeichen, nach Massen-Nachfit sind beide Vorzeichen energiegleich
  (‖C_fit + P‖² = Σλ²). Dritte „trägt teilweise“ in Folge.
- **H253/k470:** Kommutator-Kopplung ‖[M_e, M_ν]‖² legt die Störung nicht fest (kein Stärke-Minimum). G_anti ist ℤ₃-geladen und T-ungerade.
- **H245/k462:** Spiegelung δ → π/3 − δ; Baum δ_ν = π/6 ist ihr Fixpunkt, x wechselt darunter das Vorzeichen.
- **H246/k463, H252/k469:** Winkel a im Fenster [−40°, −18°] offen; Regel (iv) „θ₁₃ fest“ gesetzt.
- **H232/k446, H221–H231:** φ = x ist nicht herleitbar (Messzahl), φ-Strang ruht.
- **Zurückgestellte Ideen I1–I6:** kein Auslöser trifft zu (kein neuer Ansatz gescheitert, sondern Diagnose der Kette).
- **Suchrichtung:** Dies ist die Rückwärtsprüfung nach drei Varianten zur selben Voraussetzung (Regel „Suchrichtung prüfen“): statt eines weiteren
  Kandidaten wird gefragt, welche Größen eine Wirkung dieser Klasse überhaupt festlegen kann.

## Von Hand vor der Rechnung (nicht blind)
- **Spektrum-Blindheit.** Sei G der Tangentialraum der unitären Bahn von C (hermitesche Störungen i[H, C]). Hält der Massenfit die drei Eigenwerte
  fest, so ist C + P = V C' V† für ein unitäres V, und jede unitär invariante Funktion f(C + P) (‖·‖², Tr(·)³, det, ‖(·)²‖², log det) ist konstant.
  Eine Wirkung, die nur aus Invarianten **eines** Sektors besteht, sieht die Störung nach dem Nachfit nicht. Das erklärt H256 R1 und warum K₂ in H254
  nur über den Versatz (Vakuum minus Baum), nicht von sich aus eine Lage gibt.
- **Folge:** Eine Lage kann nur aus gemeinsamen Invarianten beider Sektoren kommen (Tr(f(A) g(B)), A = M_e, B = M_ν). Diese hängen nur an der
  relativen Orientierung V = U_e†U_ν, also an |V_ij|² und J: höchstens 4 reelle Richtungen.

## Hypothese H257
Die drei offenen Werte schließen nicht, weil sie **keine Folge einer Symmetrie** sind, sondern die eine freie Kopplungskonstante der linearen Antwort
auf den Versatz x:
1. Am Baum (x = 0) gibt es eine Restsymmetrie Σ (Spiegelung δ → π/3 − δ, als vorzeichenbehaftete Permutation der Orte, ggf. mit komplexer
   Konjugation). x ist unter Σ ungerade.
2. Eine Störung, die linear in x entsteht, muss sich unter Σ wie x transformieren (Schur). Ist der Unterraum von G_anti mit diesem Charakter
   **eindimensional**, so ist die Lage bis auf das Vorzeichen fest (a₀ oder a₀ + 180°), und Vorzeichen und Stärke sind **ein** reeller Koeffizient c,
   den keine Symmetrie festlegt. Das ist genau das Paar „Vorzeichenbit + Stärke (2/3)“ aus H254–H256.
3. Abweichungen der Lage von a₀ (z. B. −x/2 bei W2Δ) sind zweiter Ordnung in x und liegen unter der heutigen Auflösung von θ₁₂.
4. Eine Wirkung aus endlich vielen gemeinsamen Invarianten mit Kopplungen der Ordnung 1 hat ihre Extrema an symmetrischen Punkten (dort verschwinden
   die Gradienten in den Σ-brechenden Richtungen von selbst). Den Datenpunkt stationär zu machen, kostet so viele abgestimmte Kopplungen wie
   unabhängige Gradienten (Rang).

## Ansatz
Maschinerie k471/k466/k370 unverändert eingebunden (C(ρ, δ), N̂, Massenfit `m.solve`, G_anti-Basis e1, e2, Umlauf U). Neu nur Diagnosegrößen.
- Restsymmetrie: alle 48 vorzeichenbehafteten Permutationen g, je mit und ohne komplexe Konjugation K, die beide Baum-Matrizen festhalten
  (A₀ = C(ρ₀, π/12 + 2π/3), B₀ = N̂(π/6)), Toleranz 1e-10. Charakter χ(g) aus dB/dx und dA/dx am Baum.
- Schur-Unterraum: {P ∈ G_anti : g P g† = χ(g) P (bzw. mit K) für alle g ∈ Σ}, Dimension per SVD.
- Rang: 6 Richtungen χ (nichtdiagonal in der Eigenbasis von A), Gradienten von I₁ = Tr(AB), I₂ = Tr(A²B), I₃ = Tr(AB²), I₄ = Tr(A²B²),
  I₅ = Tr(ABAB), I₆ = Im Tr(A²B²AB), zentrale Differenzen, SVD.

## Tests und Kriterien
- **D1 (nicht blind, exakt):** Entlang κ·(Richtung in G_anti) mit Massen-Nachfit ändern sich ‖·‖², Tr(·)³, det, ‖(·)²‖² und log|det| relativ um
  weniger als 1e-9. Kontrolle ohne Nachfit: Änderung ≥ 1e-4.
- **D2 (blind, Kern):** Σ ist nicht trivial, x ist unter Σ ungerade, und der Schur-Unterraum in G_anti ist **eindimensional**; seine Gerade ist
  a₀ ∈ {−30°, +150°} (±0,5°). Zusätzlich: Die Stärke ist innerhalb Σ frei (beide Vorzeichen und jeder Betrag sind Σ-verträglich).
- **D3 (blind):** Rang der Gradientenmatrix der gemeinsamen Invarianten am Datenpunkt (A = C_fit + P_F3, B = N̂(π/6 − x)) ist 4; am Baum ist die
  Gradientenkomponente in den Σ-brechenden Richtungen null (< 1e-8) und die Norm der Gradienten am Datenpunkt skaliert linear in x
  (Exponent aus x und x/2 zwischen 0,8 und 1,2).
- **Urteil:** trägt, wenn D1, D2 und D3 erfüllt sind. Trägt teilweise, wenn D1 und D2 erfüllt sind, D3 nicht, oder wenn D2 einen eindimensionalen
  Unterraum auf einer anderen Geraden gibt. Widerlegt, wenn der Schur-Unterraum null- oder zweidimensional ist (dann ist die Lage keine
  Symmetriefolge bzw. schon in erster Ordnung frei).

## Was ein „trägt“ bedeuten würde
Das Vorzeichenbit und die Stärke sind dann eine Kopplungskonstante der noch fehlenden Wechselwirkung zwischen den Sektoren, nicht ein übersehenes
Prinzip. Sie schließen erst mit einer Wirkung, die diese Konstante festlegt (oder mit einer Messung von θ₁₂ genau genug für die zweite Ordnung).
Weitere Kandidaten derselben Klasse (Invarianten eines Sektors, Wörterbuch Kopie ↔ Kante) würden die offene Wahl nur weiterschieben.

## Werkzeuge
Python (numpy/scipy, Maschinerie k471) für Symmetriesuche, Nachfit und Gradienten; Wolfram (`k474b_gegenprobe.wl`) exakt für D1 (Invarianten
unter Konjugation) und D2 (Stabilisator und Schur-Unterraum am Baum, symbolisch). Qiskit und HDL-Vergleich nicht einschlägig.
