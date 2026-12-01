# Vorab-Notiz H290 (k507): Die Kopien als reelle Formen von ℂ⁷. Ein Bild für H237, H238, H241, H247? Werden die Brannen-Phasen und der Versatz φ einfacher?

Stand 29.11.2026, vor der Rechnung. Anlass: Weggabel 2 aus H289, vom Autor gewählt („erstmal (a)“). Bezug: OP3; H138, H237, H238, H241,
H242, H245, H247, H289; zu φ: H225, H226, H228, H235, H236, k459, H247 D, H279. Nummern H290 und k507 gegen `main` und offene Zweige
geprüft (frei; H288/k505 und H289/k506 sind vergeben).

## Frage
H289 (nachträglich): Die 14 Richtungen von 𝕊 außerhalb des Kerns span{1, e₈} sind ℂ⁷ = Im 𝕆 ⊗ ℂ mit J: (a, b) ↦ (−b, a) als i.
1. Passen H237 (Kreis der Richtungsräume), H238 (Leck-Energie), H241 (ℤ₃-Produktregel), H247 (Spin-Lift) und H289 (Nullteiler) in **eine**
   Formel für das Produkt?
2. Was sind in dieser Sprache die Brannen-Phasen, und welche Phasen sind überhaupt messbar (invariant)?
3. Wird der Versatz φ einfacher: Gibt die Sprache einen Wert für φ ohne Anpassung?

## Vorwissen geprüft
- **H241/H242:** u_α(p)·u_β(q) = −(p·q)[cos(β−α) + sin(β−α) e₈] + u_{−(α+β)}(p × q); ein Kernel-Tripel schließt genau bei
  α₁ + α₂ + α₃ ≡ 0 (mod π).
- **H237/H238/H138:** U_θ ist Algebra genau bei θ ≡ 0 (mod π/3); L(θ) = 42 sin² 3θ.
- **H247:** S(θ) = exp(θG), G = −½L(e₈) − R(e₈); Ladungen 3/2 (Kern) und ½ (Richtungen); Brannen δ = θ/2; starre Familie mit Kernphase 3δ;
  K = ⅔ für jedes δ, wenn der Kern bei 45° fest steht; „φ ist die Verdrehung des Richtungsteils gegen den Kern“; Teil D: 168
  parameterfreie Winkel, kein Treffer für φ.
- **H245:** Bäume π/12 (Im-Sektor) und π/6 (Re-Sektor), Versatz φ > 0 in beiden gleich: δ_Im = π/12 − φ, δ_Re = π/6 − φ.
- **φ bisher:** H225 (symmetrisches Potential → π/8), H226 (Tauschbruch: höchstens lokales Minimum), H228 (keine Schleife, kein Fluss),
  H235, H236 (φ trägt den Versatz, q nur Vorzeichen), k459 (Leck-Energie legt φ nicht fest; nötiges Gewichtsverhältnis −tan 6x), H279.
  Ruheregel des Autors: φ ruht, solange keine Idee kommt, die nicht nur von φ abhängt. Der Auftrag heute hebt die Ruhe für diesen Test auf.
- **H289:** Nullteiler = Nullvektoren; die Scherungen sind phasenblind.
- Zurückgestellte Ideen I1 bis I6: kein Auslöser berührt. QAM-Lese-Server nicht erreichbar; keine gespeicherten Belege benutzt.

## Schreibweise
Kern: z = z₀ + z₁ e₈ ↔ z₀ + i z₁ ∈ ℂ. Richtungen: w = (a, b) ↔ a + i b ∈ ℂ⁷, a, b ∈ Im 𝕆. u_α(p) = e^{iα} p für reelles p.
h(w₁, w₂) = Σ w̄₁ w₂ (hermitesch), × das komplex-bilinear fortgesetzte Kreuzprodukt von Im 𝕆, q(w) = w·w (komplex-bilinear).

## Teil A: eine Formel (nicht blind)
Schon auf Papier, folgt aus H241 durch reelle Bilinearität und aus L(e₈) = −J, R(e₈) = +J (H289):

  (z₁ + w₁)(z₂ + w₂) = [z₁ z₂ − h(w₁, w₂)] + [z̄₁ w₂ + z₂ w₁ + conj(w₁ × w₂)].

Erwartete Folgerungen (alle nicht blind; die Rechnung prüft nur):
- A1: Formel exakt für beliebige Elemente (Wolfram symbolisch).
- A2 (H237/H138): e^{iθ}ℝ⁷ ist genau dann abgeschlossen, wenn e^{3iθ} = ±1.
- A3 (H238): der Anteil außerhalb ist sin 3θ je Paar verschiedener Einheiten, also 42 sin² 3θ.
- A4 (H241): Die Phase e^{2πi/3} auf ℂ⁷ (Kern fest) und die Konjugation w ↦ w̄, z ↦ z̄ sind Automorphismen; sie erzeugen das S₃.
- A5 (H247): G wirkt als −i/2 auf ℂ⁷ und als −3i/2 auf dem Kern.
- A6 (H289): x·y = 0 für Richtungen heißt h(x, y) = 0 und x × y = 0; Nullteiler sind die Nullvektoren q(w) = 0.
- A7 (auf Papier gesehen, im Bestand so nicht notiert): Das Feld F = z + u_δ(p) mit |z|² = 1, Kern bei 45° (H247: die Lage, die die
  Daten verlangen), liegt in der Quaternion-Algebra span{1, e₈, p, p·e₈}, hat Norm √2 und Realteil 1/√2, also Winkel 60° zur reellen
  Achse: **(F/√2)³ = −1 für jedes δ.** „K = ⅔ mit Kern bei 45°“ hieße dann: Das Feld ist eine sechste Einheitswurzel.

## Teil B: welche Phasen sind messbar?
- B1 (auf Papier, nicht blind): 𝕊 ist potenzassoziativ, und ein Feld z + u_δ(p) liegt in einer Quaternion-Algebra, in der die Drehung von
  δ eine Drehung um die e₈-Achse ist. Jedes Wort in **einem** Feld ist von δ unabhängig. Für ein einzelnes Brannen-Feld ist δ algebraisch
  nicht sichtbar; sichtbar wird es erst gegen etwas Zweites (eine Kopie als Bezugsrichtung, ein zweites Feld).
- B2 (überschlagen, erwartet): Zwei Richtungsfelder u_α(p), u_β(p′) erzeugen wieder eine Quaternion-Algebra; ihre Wörter haben einen
  phasenunabhängigen Kernanteil.
- B3 (**blind**): Vollständigkeit des Bildes. Für Felder w_a = u_{α_a}(p_a) mit freien Phasen und den Mengen
  S1 = {e₁, e₂}, S2 = {e₁, e₂, e₃}, S3 = {e₁, e₂, e₄}, S4 = {e₁, e₂, e₃, e₄}, S5 = {e₁, e₂, e₄, e₇}, jeweils mit und ohne den Buchstaben e₈:
  alle Wörter (alle Reihenfolgen und Klammerungen) bis Grad 4 (bei vier Feldern bis Grad 3). Fourier-Zerlegung des **Kernanteils**
  (Koeffizienten von 1 und e₈) in den Phasen. Bericht: welche ganzzahligen Kombinationen Σ m_a α_a vorkommen.
  Erwartung: nur Vielfache von α_a + α_b + α_c für Tripel mit p_a × p_b ∥ p_c (S2, in S4 das Tripel e₁e₂e₃), sonst nichts.

## Teil C: der Versatz φ (**blind festgeschrieben**)
Felder (H247, „was die Daten verlangen“): F_I(φ) = z + u_{δ_I}(e₁), F_R(φ) = z + u_{δ_R}(e₂), δ_I = π/12 − φ, δ_R = π/6 − φ,
Kern z = (1 + σ e₈)/√2 mit σ = +1 (Variante V+) und σ = −1 (Variante V−). Die Wahl e₁, e₂ ist wegen der Transitivität von G₂ auf
orthonormalen Paaren ohne Einfluss.
- **Kandidatenmenge:** alle Wörter in den Buchstaben F_I, F_R vom Grad 2 bis 5 (alle Reihenfolgen und Klammerungen, 548 je Variante).
  Für jedes Wort die 16 Komponenten als Funktion von φ. Kandidaten sind alle Nullstellen und Extrema nicht konstanter Komponenten im
  offenen Intervall (0, π/12), zusammengefasst zu verschiedenen Winkeln (Toleranz 10⁻⁹). Keine Summen von Wörtern, keine Gewichte.
- **Zielwert und Fenster:** x = 0,0395773; enges Fenster ± 1,56·10⁻⁶ (2σ, wie H228); weites Fenster ± 1 % nur als Bericht.
- **Trefferregel:** Ein Treffer zählt, wenn ein Kandidat im engen Fenster liegt **und** die Zufallserwartung
  λ = (Zahl der verschiedenen Kandidaten beider Varianten) · 3,12·10⁻⁶ / (π/12) kleiner als 0,05 ist. Sonst: kein Treffer.
- **Flachheit (blind):** Ist der Kernanteil aller dieser Wörter von φ unabhängig? (Erwartung nach B2: ja.) Dann legt keine
  Größe, die nur aus den beiden Feldern und dem Produkt gebaut ist und im Kern abgelesen wird, φ fest.
- **Nicht blind, schon auf Papier** (zählt nicht als Kandidat): Die Schließbedingung aus H242 für die beiden Sektorfelder mit einer Kopie
  als dritter Richtung, δ_I + δ_R + α₃ ≡ 0 (mod π) mit α₃ ≡ 0 (mod π/3), gibt φ = π/8 − kπ/6, also wieder den Symmetriepunkt π/8 aus
  H225; mit Halbwinkeln (θ = 2δ) π/8 − kπ/12. Die starre Familie (Kernphase 3δ) gibt φ = 0. In invarianter Form ist der Versatz die
  Phase 3φ = 6,80° zwischen Kern und Richtung im Im-Sektor; mit δ_Im = 2/9 ist das π/4 − 2/3 (der bekannte Selbstbezug aus H166).

## Suchrichtung (Rückwärtssuche)
Damit eine Größe φ festlegt, muss sie (1) von φ abhängen und (2) eine Nullstelle oder ein Extremum bei einem Winkel haben, der kein
Vielfaches von π/24 ist. Nach B1 und B2 scheitern Größen im Kern schon an (1). Größen entlang der Richtungen hängen von φ ab; (2) verlangt
dann mindestens zwei Harmonische mit festem, nicht trivialem Verhältnis in einem einzelnen Wort. Genau das zählt Teil C aus. Nach
k459 bräuchte die Leck-Energie das Verhältnis −tan 6x = −0,24203; ein Wort müsste ein solches Verhältnis von selbst liefern.

## Kriterien
- **K1 (ein Bild):** A1 bis A6 gelten exakt.
- **K2 (Phasen):** B3 zeigt genau die erwarteten Kombinationen und keine weiteren.
- **K3 (φ):** Treffer nach der Trefferregel.
- **Urteil:** *trägt*: K1, K2 und K3. *trägt teilweise*: K1 und K2 ohne K3 (ein Bild, aber φ wird nicht einfacher). *widerlegt*: K1 oder
  K2 scheitert.
- **Erwartung:** *trägt teilweise*; kein Treffer in C.
- **Look-elsewhere:** Die Kandidatenmenge in C ist groß und wird über λ verrechnet. A7 ist eine Beobachtung auf Papier und zählt nicht.

## Werkzeugwahl
Python (numpy) für die Aufzählung der Wörter, die Fourier-Zerlegung und die Kandidatensuche. Wolfram Language exakt für A1 bis A7
symbolisch, B1/B2 symbolisch an Beispielen, und für eine unabhängige Stichprobe der Kandidaten aus C (Wörter bis Grad 3, exakte
Nullstellen). Qiskit und HDL-Vergleich sind nicht einschlägig.

## Folge, vorab festgelegt
- Kein Treffer: φ bleibt Messzahl, die Ruheregel gilt wieder; Register unverändert; OP3 offen; keine Companion-Runde aus diesem Thread.
- Treffer: Der Wert wird so festgehalten, wie die Regel ihn liefert, ohne Nachjustieren; Entscheidung über Register und Runde beim Autor.
- In jedem Fall: Wiki und OP-Register nachziehen.
