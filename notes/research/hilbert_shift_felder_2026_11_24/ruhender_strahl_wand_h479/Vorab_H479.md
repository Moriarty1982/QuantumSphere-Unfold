# Vorab H479 · Ruht an der Wand zu M genau der 45°-Strahl des Kerns?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k709 (Python, numpy), Gegenprobe k709b (Wolfram, exakt). Ordner
`ruhender_strahl_wand_h479/`. Modell: Fable für Hypothese, Kriterium, Vorwissen und Urteil; Rechnung durch ein kleineres Modell.
Auftrag des Autors: 05.12.2026, 20:02 MEZ „mach das“ zum nächsten Test aus H478 (Gruppe 1 = Z2 mit Gruppe 3 = u² = 0 koppeln).

**Blindheit: teilweise nicht blind.** K1 steht mit H277 auf Papier fest. Dass unter der Spiegel-Lesart (e₈ ↦ j) der Koide-Strahl auf eine
Seite e± fällt, ist vor der Rechnung überschlagen. Blind sind die vollständige Klassifikation in K2, die Wörterbücher in K3 und die
Drei-Wand-Muster in K4.

## Vorwissen geprüft
- H276 (`null_fluss_h276/`): Wand zu M als Spiegelwand (j² = +1), Seiten e∓ = (1 ∓ j)/2; mit u² = 0 ist das Verhältnis gleich der Tiefe.
- H277 (`einbahn_h277/`): Muster (+1, −1): j² = +1, i² = −1, k = ji; u = A n₊ + B n₋, n₊ = e₋ i e₊, n₋ = e₊ i e₋, u² = −AB; e₊ = Ruheframe R.
  Frame-Gleichberechtigung als Tausch gelesen verlangt |A| = |B|.
- H278 (`einbahn_g_h278/`): Mit äußerer Einheit als Spiegel sind e± Eigenrichtungen von G_j (∓3/2), n± (∓½); mit äußerer Einheit als
  Verdrehung (e₈² = −1) keine Unterscheidung. Drei Wände mit äußerem Spiegel: Eigenräume ∓½ dreidimensional und null.
- H288 (Eingabe ½ = Gewicht des Spin-Lifts; Ebene (1, J)), H311 (HC-Projektor ½(1 ± j)), H317/H322 (t = it; Z2 als Lesart fest unter dem Tausch),
  H372–H374 ((k+1)² und u² = 0 als zwei Werte von c; Nullmode der φ⁴-Wand), H380 (reell fair nur 45°; die komplexen Eigenvektoren von G sind
  1 ∓ i·e₈), H389 (j := J_B|Kern nur Annahme), H472 (Viertelphase), H478 (Annullator jedes Kern-Strahls ist eine Nullgerade; Karte).
- Nicht gefunden: eine Prüfung, welcher Strahl der Kern-Ebene unter dem Wand-Erzeuger ruht und unter welchem Wörterbuch Kern → Wand das der
  Koide-Strahl ist.

## Hypothese
W′: „Der Kern-Zustand ruht an der Wand zu M“ (L_u ψ = 0 für den Wand-Erzeuger u und den Kern-Zustand ψ). Behauptung: W′ ist gleichwertig mit
Z2 (Zustand bei 45°, also eine reine Seite e±) **und** u² = 0 (Einbahn) zusammen, bis auf die Wahl der Seite.

## Aufbau
Wandprodukt wie in k494/k495 (H277/H278; `mul(x, y, gs)` mit Vorzeichen je Wand). Zwei Wände, Muster (+1, −1): Algebra 𝔄 = span{1, i, j, k},
Linksmultiplikation L_u als 4×4-Matrix, G_j = −L(j)/2 − R(j). Kern-Ebene der Wand: span{1, j} = span{e₊, e₋}.
Sedenion-Kern span{1, e₈} mit Koide-Strahlen v± = (1 ± e₈)/√2 und G_K wie in k708.

- **K1 (Ruhende Zustände, nicht blind):** Für u = A n₊ + B n₋: Kern von L_u auf 𝔄. Erwartet: nicht trivial genau bei AB = 0; für B = 0 gleich
  span{e₋, n₊}, für A = 0 gleich span{e₊, n₋}. Erfüllt, wenn exakt.
- **K2 (Klassifikation, blind):** Alle u ∈ span{i, j, k} mit u ≠ 0, für die L_u einen Vektor ≠ 0 aus span{1, j} annulliert. Erfüllt, wenn das
  genau die Geraden ℝn₊ und ℝn₋ sind und die ruhenden Strahlen genau e₋ bzw. e₊ (also ±45° in der Ebene (1, j)); insbesondere kein Null-Element
  mit j-Anteil und kein ruhender Strahl bei einem anderen Winkel.
- **K3 (Wörterbücher Kern → Wand, blind):** Bild von v± und ruhende Kern-Strahlen unter
  D1 (Spiegel-Lesart, reell-linear: 1 ↦ 1, e₈ ↦ j),
  D2 (Homomorphismus: 1 ↦ 1, e₈ ↦ i),
  D3 (1 ↦ 1, e₈ ↦ k),
  DW (G-verträglich, komplex: die G_K-Eigenvektoren 1 ∓ i·e₈ ↦ e± bzw. e∓; das ist die Fassung „Kern ∓3/2 wird Seiten ∓3/2“ aus H278 mit t = it).
  Für jedes Wörterbuch: Welche reellen Kern-Strahlen (Winkel κ) haben ein Bild, das unter einem Null-Erzeuger ruht? Seitengewichte des Bilds
  von v₊. Ergebnis je Wörterbuch: ruhender Winkel oder „keiner“.
- **K4 (drei Wände, blind):** Die vier nicht assoziativen Muster mit äußerem Spiegel X aus H278. Seiten e± = (1 ± X)/2, Eigenräume von G_X zu ∓½.
  Für jedes Element v dieser Eigenräume: L_v e± (welche Seite ruht), und umgekehrt die Menge der u ohne 1-Anteil mit L_u e₋ = 0. Erfüllt, wenn
  in allen vier Mustern jede Einbahn-Richtung genau eine Seite annulliert und kein anderes u eine Seite annulliert.
- **K5 (Zahlen, nicht blind):** unter W′ K = ⅔ exakt und β = ½ ln 3 = 0,549306 (H271: −0,68 σ gegen m_W; Register nutzt das Zählpostulat
  0,5494056). Keine neue Zahl erwartet; nur festhalten.

## Urteil, vorab festgelegt
- **trägt:** K1, K2, K4 erfüllt, und in K3 ruht der Koide-Strahl sowohl unter D1 als auch unter DW (die Kopplung hängt dann nicht an der Wahl
  zwischen Spiegel-Lesart und G-verträglichem Wörterbuch), und kein Wörterbuch gibt einen ruhenden reellen Strahl bei einem anderen Winkel.
- **trägt teilweise:** K1, K2 erfüllt, der Koide-Strahl ruht unter genau einem der Wörterbücher D1, DW (die Kopplung gilt, hängt aber an einer
  Lesart), oder K4 gilt nur für einen Teil der Muster.
- **widerlegt:** K2 verletzt (ruhende Strahlen bei anderen Winkeln oder mit anderen Erzeugern), oder der Koide-Strahl ruht unter keinem der
  Wörterbücher D1, DW.

## Seed-Liste
u² = 0 ist kein Eintrag (das Register nutzt S2; H372: nicht beides an derselben Wand). Senken kann der Test die Liste deshalb nicht direkt.
Bei „trägt“ wären Z2 und die Setzung der Alternativlesart β = ½ ln 3 eine einzige Aussage W′; in der Zählung der Liste bliebe die Zahl gleich,
W′ würde bei Z2 als gleichwertige Fassung vermerkt. Ob W′ selbst aus dem Bestand folgt, prüft dieser Test nicht.

## Grenzen, vorab
D1 bildet e₈ (Quadrat −1) auf j (Quadrat +1) ab und ist kein Homomorphismus; es ist die in H276 gesetzte Spiegel-Lesart der Wand zu M.
Die Wand-Algebra ist nicht der Kernblock der Sedenionen (H478 K3 rechnete mit 2×2-Matrizen auf dem Kern); hier wirkt u durch Linksmultiplikation
in der Wand-Algebra, wie in der Feldregel ψ′ = uψ von H276.
