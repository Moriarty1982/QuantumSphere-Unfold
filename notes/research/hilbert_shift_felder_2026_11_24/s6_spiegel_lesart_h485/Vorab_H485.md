# Vorab H485 · Lässt sich S6 in der Spiegel-Lesart fassen („abklingend zur Wand“ statt positive Frequenz)?

Datum 06.12.2026 (00:05 MEZ), vor der Rechnung festgeschrieben. Rechnung k716 (Python, sympy/numpy), Gegenprobe k716b (Wolfram, exakt). Ordner
`s6_spiegel_lesart_h485/`. Modell: Fable für Hypothese, Kriterium, Vorwissen und Urteil; Rechnung durch ein kleineres Modell.
Anlass: mögliche nächste Frage aus `viertelphase_paare_h484/Ergebnis_H484.md`; der Autor hat sie auf der Karte gewählt („S6 in Spiegel-Lesart
(H485)“).

**Blindheit: teilweise nicht blind.** Auf der Kern-Ebene ist K1 eine 2×2-Rechnung und vor der Rechnung klar: Die Viertelphase macht aus der
Drehung den Schub, aus imaginären Eigenwerten reelle, und (x₀ ± x_e)^k hat die Schub-Eigenwerte ∓k (H484). Blind sind K2 (Turm: welcher
Erzeuger des Bestands ist der Schub, welche Leiter erhält er, was macht G dort), K3 und K4.

## Vorwissen geprüft
- **S6** (Seed-Liste; H343, H404): Zeitentwicklung = Fluss von c·G, c ≠ 0; positive Frequenz legt die Einheit i = sign(c)·R(e₈) fest; S7 folgt.
- **H474**: S6 wählt eine der zwei harmonischen Kern-Moden w₀^k, conj(w₀)^k, J_B (S1) gibt die andere dazu.
- **H483, H484**: J_B hält die P-Zustände (x₀ ± x_e)^k einzeln fest und vertauscht die Kern-Moden; κ vertauscht beide Paare in sich. Die
  Viertelphase V führt die Paare ineinander über, ist aber keine Symmetrie; im Turm ist V_C·J_B·V_C⁻¹ = −i·C·J_B.
- **H375** (`massenwand_nullmode_h375/`): Mit G als ortsabhängigem Massenterm bindet eine Wand längs e₈ am Antikink genau die zwei Kernmoden
  (Abklingrate 3/2·μ), am Kink die Richtungsmoden (½·μ). „Abklingend an der Wand“ steht also schon im Bestand, für Grad 1; gesetzt blieb,
  dass es die Wand gibt.
- **H275, H276, H288**: Wand = Boost-Gleichung, Tiefe = Rapidität; ½ + J hat die Rapidität ½ ln 3. **H370, H371**: Tiefe = ln r, Exponenten
  r^k innen und r^(−k−2) außen (Kelvin), Tiefen-sl(2). **H480**: innen k + w, außen k + 2 − w; Seitentausch κ.
- **H479**: Unter D1 sind die 45°-Strahlen die Seiten e± der Wand; je Einbahn ruht eine.
- Nicht gefunden: eine Fassung von S6 ohne die Drehung als Uhr und eine Prüfung, ob „abklingend“ dieselbe Auswahl trifft.

## Hypothese
In der Spiegel-Lesart übernimmt der Schub der Kern-Ebene die Rolle der Uhr: Statt Frequenzen ±ik (Drehung) haben die Zustände größten
Gewichts die Raten ∓k (Schub in der Tiefe). Behauptung: (1) „Abklingend zur Wand“ wählt je Spin genau einen der zwei P-Zustände, so wie
positive Frequenz genau eine Kern-Mode wählt. (2) Der zweite Zustand kommt dann nicht vom Frame-Tausch (der hält beide fest), sondern vom
Seitentausch κ: je Seite der Wand ein abklingender Zustand. „Gewicht 2“ wäre in dieser Lesart „zwei Seiten der Wand“. (3) Eine Lesart reichte
für Z2 und C1 nur, wenn der Bestand den Schub als Fluss führt und die Abkling-Bedingung nicht neu gesetzt werden muss.

## Aufbau und Kriterien
Kern-Ebene, Sym^k (k = 1 … 8), Turm (n = 4, k ≤ 5; n = 8, k ≤ 3), Leiter S_k und V_C wie in k714/k715. Spiegel-Leiter W_k := Bild von S_k
unter f ↦ f∘V_C⁻¹ (Lösungen der Wellengleichung, Dimension k + 1).
- **K1 (Wörterbuch auf dem Kern, nicht blind):** Tabelle für beide Lesarten: Uhr (Erzeuger, Eigenwerte auf dem Paar), was die Auswahl einer
  Mode trifft, welche der Abbildungen J_B, κ, κ·J_B das Paar festhält bzw. vertauscht. Unter V wird e^{tG} auf dem Kern zu e^{−(3/2)·i·t·S}
  mit dem Schub S; mit t = it (H317) zu e^{(3/2)·t·S}. **Erfüllt**, wenn „positive Frequenz“ unter V genau in „ein Vorzeichen der Schub-Rate“
  übergeht und die Rollen von J_B und κ sich wie behauptet vertauschen (exakt, k = 1 … 8).
- **K2 (Turm, blind):** (a) Welcher Erzeuger des Bestands wirkt auf W_k als Schub: Lie-Ableitung längs J_B, längs C·J_B, längs L(e), R(e), G
  (jeweils: bleibt W_k erhalten, Eigenwerte). Erwartet: J_B erhält W_k mit reellen Eigenwerten −k, −k + 2, …, k, die Enden sind die
  Fortsetzungen von (x₀ ± x_e)^k. (b) Gegenstück in der Uhr-Lesart: Lie-Ableitung längs L(e) und längs G auf S_k (Eigenwerte, Verhältnis).
  (c) Erhält der Fluss von G die Spiegel-Leiter W_k, erhält der Fluss von J_B die Leiter S_k? **Erfüllt**, wenn ein Erzeuger des Bestands W_k
  erhält und dort die Raten ∓k an den Enden hat.
- **K3 (Auswahl und Zählung, blind):** (a) Abklingend längs des Schub-Flusses (e^{sS}, s → +∞): welche Zustände von Sym^k bzw. W_k, für
  jedes k; mit der Bedingung „Frame-Zustand“ genau einer? Ohne sie: wie viele (alle mit negativer Rate)? (b) κ bildet den abklingenden auf
  den anwachsenden Zustand ab und kehrt die Richtung der Tiefe um; „abklingend von der eigenen Seite“ gibt zwei je Spin. (c) Zählsumme:
  N = 2 → β; zum Vergleich „alle abklingenden Stufen“ (N = ⌈(k + 1)/2⌉ bzw. ⌊(k + 1)/2⌋ je Seite) → β. **Erfüllt**, wenn (a) mit
  „Frame-Zustand“ genau einen Zustand je Seite gibt und (c) β = 0,5494056.
- **K4 (steht die Abkling-Bedingung im Bestand? blind, Rechnung und Fundstellen):** (a) Vergleich mit H375: Abklingraten der gebundenen
  Kernmoden (3/2·μ) gegen die Rate des Schub-Flusses von G auf dem Kern (Betrag 3/2) und auf den Richtungen (½). (b) Vergleich der
  Schub-Raten ∓k mit den Tiefen-Exponenten k + w und −(k + 2 − w) aus H370/H480: für welches w stimmen sie überein? (c) Fundstellen: führt
  der Bestand einen Fluss längs J_B oder eine Randbedingung „abklingend“ als Regel, oder ist sie in H375 nur Folge einer gesetzten Wand?
  **Erfüllt**, wenn die Abkling-Bedingung für alle Grade aus einer Regel des Bestands folgt (nicht nur für Grad 1 und nicht nur aus einer
  gesetzten Wand).
- **K5 (Kontrolle):** N = 2: β = 0,5494056; N = 2j + 1: 0,6044682.

## Urteil, vorab festgelegt
- **trägt:** K1 bis K4 erfüllt. Dann reicht die Spiegel-Lesart für Z2 und C1, und S6 hat dort ein Gegenstück ohne neue Setzung.
- **trägt teilweise:** K1 und K3 erfüllt, K2 oder K4 nicht. Dann ist das Wörterbuch exakt (positive Frequenz ↔ abklingend, Frame-Tausch ↔
  Seitentausch), aber die Abkling-Bedingung oder der Schub als Fluss muss gesetzt werden.
- **widerlegt:** K1 oder K3 verletzt.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Senken könnte der Test den Teil C1 von S2 oder Z2 nur bei „trägt“ (beide aus einer Fassung in einer
Lesart, ohne neue Setzung). Bei „trägt teilweise“ bleibt die Zahl gleich.

## Grenzen, vorab
W_k ist über V_C definiert (H484), nicht aus einer eigenen Gleichung des Bestands. „Frame-Zustand“ ist eine Fassung aus H482. Flacher Raum,
Muster mit allen Wänden −1, n = 4 und 8.
