# Vorab H251 (k468): Legt die Chiralität der Feldgleichung die Orientierung der Fourier-Dualität und damit das θ₁₂-Vorzeichen fest?

**Datum:** 2026-11-29 (00:15 MEZ), vor der Rechnung committet. **Anlass:** Marc „weiter“ nach H250. Auftrag des Koordinators: eine Feldgleichung
suchen, die die beiden ℤ₃ (Kopien-Verschiebung und Uhr der Ladungsbasis) ungleich behandelt und so die Orientierung der Fourier-Dualität festlegt.
Kandidaten nach Auftrag: ein chiraler Term, die e₈-Wand als ausgezeichnete Richtung, die Spinor-Ladung 3:1. Nummern H251/k468 gegen `origin/main`
geprüft.

## Vorwissen geprüft
- **k452/H237:** Die Feldgleichung erster Ordnung ist D = ∂₀ + Σ L(eᵢ)∂ᵢ, gebaut aus **Links**multiplikationen (Dirac-Prinzip, gesetzt).
- **H242:** Einbettung i ↦ e₈ (gesetzt). Ob als L(e₈) oder R(e₈), war bisher nicht festgelegt.
- **H247/k464, k464b (exakt):**
  - S(θ) = exp(θG) mit G = −½L(e₈) − R(e₈); Ladungen 3/2 (Kern) und ½ (Richtungen), gleiches Vorzeichen unter G.
  - N1: L(e₈)·u_θ(p) = u_{θ−π/2}(p).
  - Das Feld F(θ) = S(θ)(1 + u₀(p)) hat den Skalar cos(3θ/2), den e₈-Teil −sin(3θ/2) und den Überlapp mit Kopie k (Ebene bei θ_k = 2πk/3)
    cos(θ/2 + 2πk/3). Das ist mit δ = θ/2 genau o_k = cos(δ + 2πk/3), also dieselbe Kopien-Nummerierung wie im Lepton-Sektor.
  - Teil B: gemischte Relation K_ij(α, β) = −2δ_ij[cos(α−β) − sin(α−β)·E_i] mit E_i = L_iL_{8+i}, verschieden für jedes i.
- **H250/k467:**
  - Das Fourier-Dual F·Φ(δ)·F⁻¹ (Φ = e^{iδ}T + e^{−iδ}T²) hängt von den Eigenvektorphasen ab. Eichinvariant ist nur die Phase des Dreierprodukts
    arg(P₀₁P₁₂P₂₀): −3δ für F (F bildet T auf die Kopienverschiebung +1 ab), +3δ für F′ = F·Parität.
  - F gibt Steigung −1 (a = −δ + c), F′ Steigung +1.
  - Mit dem Nabe-Anker: a = −δ_ν = −27,73° (F) bzw. +27,73° (F′). Modellzahlen bei −27,73° und −30° sind seit H250 bzw. k466c bekannt.

## Vor der Rechnung von Hand festgestellt (nicht blind)
Aus den exakten k464b-Ausgaben und N1 folgt:
- Der Richtungsteil von F(θ) ist u_{−θ/2}(p) = exp(+δ·L(e₈))·u₀(p).
- Der Kernteil ist cos 3δ − sin 3δ·e₈ = exp(−3δ·L(e₈))·1.

**Mit der Linksmultiplikation L(e₈) als komplexer Einheit trägt der Richtungsteil die Phase +δ und der Kern die Phase −3δ.** Die Ladungen sind unter G
gleichsinnig, unter L(e₈) gegensinnig.

Im Lepton-Sektor trägt das Feld e^{+iδ}. Das Fourier-Dual mit F hat die eichinvariante Kernphase −3δ, mit F′ hat es +3δ. **Verlangt man, dass die
eichinvariante Kernphase des Duals gleich der Kernphase des Feldes ist (gleiche komplexe Einheit, gleiche Kopien-Nummerierung), so ist F ausgewählt.**
Damit gilt Steigung −1, also mit Nabe-Anker a = −δ_ν = −27,73°, das Vorzeichen der Daten.

Diese Schlusskette ist **nicht blind**; die Rechnung bestätigt sie nur. Die Wahl L statt R ist der chirale Inhalt: D benutzt L.

## Tests und Kriterien
**Teil A (nicht blind, exakt):**
- A1: Richtungsteil exp(+δL(e₈))u₀(p), Kern exp(−3δL(e₈))·1 für F(θ) = S(θ)(1 + u₀(p)), symbolisch in θ.
- A2 (blind): dieselbe Zerlegung mit R(e₈) als Einheit. Auf u_θ und 1 rechne ich R(e₈) vorab nicht aus. Bericht: relatives Vorzeichen Kern : Richtung
  unter R(e₈).
- A3: arg(P₀₁P₁₂P₂₀) für F und F′ aus H250, exakt wiederholt.
- Kriterium A: Unter L(e₈) ist das Verhältnis −3 : +1, und es wählt F aus.

**Teil B (blind): Robustheit.** Für 200 zufällige Einheits-Imaginäroktonionen p und für die Startwerte F₀ = 1 + u₀(p), e₈ + u₀(p),
(λ + μe₈) + u₀(p) mit zufälligem (λ, μ): relatives Phasenvorzeichen Kern : Richtung unter L(e₈) bestimmen.
- Kriterium B: in allen Fällen dasselbe Vorzeichen; außer λ = μ = 0, dort ist der Kern leer.
- Zusätzlich die sieben Richtungsebenen (p = e₁ … e₇) einzeln.

**Teil C (blind): chiraler Term der Feldgleichung.** In der gemischten Relation K(α, β) ist die Kopplung zweier Kopien e^{−(α−β)E_i}. Ich bestimme den
Drehsinn von E_i = L_iL_{8+i} auf den Richtungen u_θ(eᵢ) und auf dem Kern, jeweils verglichen mit L(e₈).
- Kriterium C: Der Term ist mit A verträglich, wenn E_i auf den Richtungen gleichsinnig mit L(e₈) dreht (dann wählt auch er F), für alle i. Wechselt das
  Vorzeichen mit i oder ist es entgegengesetzt: berichten, „widerspricht“ bzw. „uneinheitlich“.

**Teil D (Zahlen, nicht blind):** Die Orientierung F mit den Ankern aus H250. A1: Nabe mit δ_ν, a = −27,73°. A2: Nabe mit δ_e, a = −12,73°. A3: Baum,
a = −30°.
- Die Zahlen stammen aus H250 (−27,73°, −12,73°) und k466c (−30°); sie werden nur übernommen.
- Ob die Chiralität den Anker wählt: Kriterium D erfüllt, wenn die Kernphasen-Bedingung neben der Steigung auch die Konstante c festlegt
  (eichinvariant). Erwartung: nein, denn c hängt in H250 von den Eigenvektorphasen ab, die Kernphase nicht.
- Majorana: Bericht, ob die Kernphase e^{−3iδ} der negativen Wurzel eine Phase zuordnet, die sich von (+,+,+) und Vorzeichen unterscheidet und
  S(2π)-invariant ist.

**Gesamturteil:**
- **trägt:** A, B, C erfüllt (Orientierung aus der Chiralität von D, eindeutig) und D erfüllt (Anker festgelegt).
- **trägt teilweise:** A, B erfüllt, C nicht widersprechend, D nicht erfüllt. Das Vorzeichen folgt dann, die Lage zwischen −27,7° und −30° nicht.
- **widerlegt:** B uneinheitlich, oder A/C wählen F′ (falsches Vorzeichen).

**Erwartung vorab: trägt teilweise.** Das Vorzeichen folgt aus L statt R, der Anker nicht. Die Frage „−27,7° oder −30°?“ ist mit heutigen Daten ohnehin
nicht zu trennen (θ₁₂ +0,36σ gegen +0,14σ).

## Werkzeuge
Python `k468_test_h251.py` → `k468_out.txt` (Sedenion-Maschinerie aus k464, Teile B/C numerisch). Wolfram `k468b_gegenprobe.wl` → `k468b_out.txt` (A1–A3
exakt symbolisch, C symbolisch für i = 1…7). Qiskit und HDL-Vergleich nicht einschlägig.

## Gesetzt
- Dirac-Prinzip mit Linksmultiplikation (k452); i ↦ e₈ (H242); Kopie k ↔ Ladungsindex k.
- Bedingung „Kernphase des Duals = Kernphase des Feldes“ (neu gesetzt, Lesart).
- Alles aus H246/H247/H249/H250. OP4 offen, φ bleibt Messzahl.
