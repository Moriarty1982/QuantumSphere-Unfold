# Vorab-Notiz H281 (k498): Sind der Tausch der beiden Lepton-Sektoren und der Seitentausch der Wand dieselbe Symmetrie?

**Stand:** 2026-11-29, vor der Rechnung festgelegt. **Überwiegend nicht blind** (Erkundung mit festem Urteilskriterium): Die Algebra der
beiden Haupt-Einbettungen ist auf Papier überschlagen (siehe „Schon überschlagen“). Blind sind die vollständige Klassifikation aller
16 Einbettungen (Teil A), die Zahlen auf sechs Stellen mit z-Wert (Teil B), die Trefferdichte (Teil D) und die Lage der ausgezeichneten Punkte
in der Wandsprache (Teil D). Anlass: Marc, 29.11.2026, 17:03 MEZ: „was ist wenn wir das linke über das rechte legen?“ (zur Gegenüberstellung
Sektortausch / Seitentausch). Nummern H281, k498 gegen `origin/main` (7f76e58) und alle offenen Zweige geprüft.

## Frage
Zwei Zweier-Tausche stehen im Bestand nebeneinander, und die Daten wollen beide gebrochen sehen:
- **Sektortausch** (H225): V_Re(−δ; π/4 − φ) = V_Im(δ; φ). Fixpunkt φ = π/8, Daten φ = x = 0,0395773.
- **Seitentausch der Wand** (H277): u = A n₊ + B n₋, u² = −AB; der Tausch der Seiten vertauscht Hinweg und Rückweg, invariant ist |A| = |B|.
  Die Lesart β_sym = ½ ln 3 braucht B = 0.

Sind das dieselbe Symmetrie? Wenn ja: Was wird aus φ in der Wandsprache, folgt die Bindung der Sektoren aus derselben Kopplung, und gibt es
einen Zusammenhang zwischen φ und β_sym?

## Vorwissen geprüft
- **H225/k439:** Tausch exakt für jedes q und r; gemeinsame Vakuumenergie legt φ auf π/8. **H226/k440:** einfacher Tauschbruch (auch ungleiche
  Stärke |α′_Re| = κ, Term T3) macht x nicht zum Minimum; κ wirkt in führender Ordnung nicht auf φ. **H232/k446:** φ ist an jedem Gleichgewicht
  der Mittelwert der beiden Versätze. **H273/k490:** freie Sektoren laufen zu φ_Im = π/12, φ_Re = π/6.
- **H170** (Wiki Forschungsstand, r69.2): Die beiden Sektorterme sind Real- und Imaginärteil derselben Form G = −(s + iv)².
- **H276/k493:** u² = 0 ⇒ Verhältnis = Tiefe; Fenster q² ∈ [−0,00864; +0,00420]; Basiswechsel (1, j) ↔ (e₊, e₋) ist das Wörterbuch
  x = (1−b)/(1+b). **H277/k494:** Einbahn-Zerlegung, Seitentausch Ad(i) oder Ad(k). **H278/k495:** G_X = −½ L_X − R_X; an einer Spiegelwand
  Eigenwerte ∓3/2 (Seiten), ∓½ (Einbahn-Richtungen). **H280/k497:** u_eff = j + (K/2) i, u² = 1 − K²/4; K nicht festgelegt.
- **H279/k496:** φ folgt nicht aus der HC-Schleife. **H272:** Setzung SÂ.
- Suche nach „Sektortausch“ zusammen mit „Seitentausch“ in `notes/research/` und `wiki/`: keine gemeinsame Fundstelle außer der Aufzählung im
  Wiki. Eine Einbettung der Sektorkopplung in die Wandalgebra steht nicht im Bestand.
- Gesamtbild: berührt T6 (β_sym, OP1) und T8 (Massen, OP4). Zurückgestellte Ideen: kein Auslöser getroffen.

## Aufbau
**Sektorseite.** Modell H221/H225: V_s(δ) = −Re(c_s e^{2iδ}) + q cos 3δ mit c_Im = −i e^{−2iφ}, c_Re = −e^{−2iφ} (das ist α′ = ±1,
χ = π/4 bzw. 0). Der Sektortausch ist S: (c_Im, c_Re) ↦ (c̄_Re, c̄_Im), also Vertauschen und komplex Konjugieren. Die Familie des Bestands
hat c_Im = i c_Re und |c_Im| = |c_Re|.

**Wandseite.** Zwei-Wand-Algebra mit Muster (+1, −1) wie in H277, als 2×2-Matrizen: j = diag(1, −1), i = ((0, −1), (1, 0)), k = j i;
e± = ½(1 ± j), f± = ½(1 ± k), n₊ = e₋ i e₊, n₋ = e₊ i e₋.

**Einbettungen.** Die komplexe Einheit der Sektorkopplung wird mit der Verdrehung i der Wand gleichgesetzt (c = a + b i). Das Paar
(c_Im, c_Re) wird als ein Element ψ = c_Im P + c_Re Q (Koeffizienten links) oder ψ = P c_Im + Q c_Re (rechts) gelesen. Feste Liste der Paare
(P, Q): (1, j), (j, 1), (1, k), (k, 1), (e₊, e₋), (e₋, e₊), (f₊, f₋), (f₋, f₊). Das sind 16 Einbettungen. **Haupt-Einbettungen** (die beiden
Zuordnungen der Frage):
- **E1 „Sektoren = Seiten“:** (P, Q) = (e₊, e₋), links. Im ↔ die eine Seite, Re ↔ die andere.
- **E2 „Im/Re = Verdrehung/Spiegel“:** (P, Q) = (1, j), links. Im-Sektor ↔ Verdrehungsebene span{1, i}, Re-Sektor ↔ Spiegelebene span{j, k}.
Die übrigen 14 dienen als Kontrolle der Trefferdichte.

**Lesart der Zahl (vor der Rechnung fest).** ψ_φ = s + c_t i + (Spiegelanteil der Stärke c_m). Als Erzeuger der Feldregel gelesen zählt der
Anteil ohne Skalar. Zwei Normierungen, beide aus dem Bestand:
- **N1** (H276/H280, Spiegelstärke 1): q² = 1 − c_t²/c_m², also K/2 = |c_t|/c_m.
- **N2** (H277, Hinweg-Rate 1): q² = (c_m − |c_t|)/(c_m + |c_t|), also B/A = −q².
Lesart der Tiefe p = ½ ln 3: β = tanh(q p)/q für q² > 0, tan(|q| p)/|q| für q² < 0, p für q² = 0. Korridor der W-Masse (2σ):
β ∈ [0,549074; 0,549784]; m_W = m_Z γ/√(1+γ²), γ = (1+β²)/(1−β²), Messwerte wie k358/k488/k492.

## Schon überschlagen (nicht blind)
- E1: S = Ad(k) (ein Seitentausch aus H277); Ad(i) vertauscht nur, ohne zu konjugieren, und führt aus der Familie heraus. Familie
  ψ_φ = −e^{−2iφ}(e₋ + n₊). u² normiert etwa (1 + sin 4φ)/2, bei φ = x also weit von null; Lesart etwa 0,52.
- E2: S = L_j (Linksmultiplikation mit der Spiegeleinheit). Familie ψ_φ = −e^{−2iφ}(i + j); (i + j)² = 0. Die Norm von ψ_φ ist für jedes φ
  null; der skalare Anteil ist −sin 2φ. N1: q² = sin² 2φ (bei x etwa 0,0062, außerhalb des Fensters, β etwa 0,54896). N2: q² = tan² φ
  (bei x etwa 0,0016, innerhalb, β etwa 0,54922). **Die beiden Normierungen fallen also auf verschiedene Seiten der Korridorgrenze.**
- Gemeinsamer Winkel φ = Linksmultiplikation mit e^{−2iφ}; ein Winkelabstand der Sektoren = Rechtsmultiplikation. G_i = −½ L_i − R_i dreht
  die beiden Sektorphasen im Verhältnis −3 : 1.
- Lineare Kreisabbildungen (Wandrichtung ∝ 3φ oder 6φ um π/8): B/A von der Größe 0,1 bis 0,3, weit außerhalb. Sie werden nicht gewertet,
  weil sie keine Einbettung haben; nur in der Ergebnis-Notiz erwähnt.

## Hypothesen und Kriterien
- **K1 (Struktur):** In einer Haupt-Einbettung ist S exakt eine Operation der Wandalgebra aus der festen Liste
  {±L_x R_y, ±L_x R_y ∘ Transposition; x, y ∈ {1, i, j, k}} (darin Ad(i), Ad(j), Ad(k), L_x, R_x), Rest ≤ 10⁻¹². Getrennt berichtet: Ist es
  ein Seitentausch (Ad(i) oder Ad(k))?
- **K2 (Zahl):** Für dieselbe Haupt-Einbettung liegt β(x) in **beiden** Normierungen N1 und N2 im Korridor. Liegt nur eine darin, zählt das
  nicht (unentschieden). **Vorab zur Trennschärfe:** Jede Abbildung zweiter Ordnung q² = c φ² liegt für c ∈ [−5,5; +2,7] im Korridor, weil
  φ klein ist. Ein Treffer in K2 wäre deshalb nur „verträglich“ und von u² = 0 nicht zu unterscheiden; er wäre keine Bestätigung. Ein
  Abgleich mit dem Zählpostulat zählt nur bei |Δβ| < 10⁻⁶ (wie H278).
- **K3 (Bindung):** Die Operation, die die Sektoren gegeneinander verdreht (φ_Im ≠ φ_Re), kommt in den Kopplungen des Bestands (Feldregel als
  Linksmultiplikation, G_X für X = i und X = j) nicht vor. Kommt sie vor, so wird geprüft, ob das Verhältnis der Verschiebungen zu den Daten
  passt: (x − φ₀) : (x_ν − φ₀) gleich dem Verhältnis aus G innerhalb 2σ(x_ν), für φ₀ ∈ {0, π/8}; x_ν = 0,04336 ± 0,00213.
- **Urteil:** **trägt**, wenn K1, K2 und K3 für dieselbe Haupt-Einbettung erfüllt sind. **Trägt teilweise**, wenn K1 für mindestens eine
  Haupt-Einbettung gilt, aber K2 oder K3 nicht. **Widerlegt**, wenn K1 für beide Haupt-Einbettungen scheitert.
- **Kontrollen:** Tausch der Potentiale V_Re(−δ; π/4 − φ) − V_Im(δ; φ) ≤ 10⁻¹²; Assoziator der Wandalgebra ≤ 10⁻¹²; Einbettungen bijektiv
  (Rang 4).

## Teile
- **A** Alle 16 Einbettungen: Welche Operation ist S? Bleibt die Familie unter den Seitentauschen in sich?
- **B** Familie ψ_φ je Einbettung: Skalar, Verdrehung, Spiegelstärke, Norm, q² in N1 und N2 als Funktion von φ; Zahlen bei φ = x.
- **C** Erzeuger des gemeinsamen Winkels und des Winkelabstands; Wirkung von G_i und G_j auf (φ_Im, φ_Re) und auf |c_Im|, |c_Re|.
- **D** (blind) Trefferdichte über alle 16 × 2 Lesarten; Lage von φ = 0, π/8, 7π/24, π/12, π/6 in der Wandsprache; rückwärts das Fenster
  für φ, das die W-Masse je Lesart lässt; Abhängigkeit von φ_Im und φ_Re getrennt.

Werkzeuge: Python (`k498_test_h281.py` → `k498_out.txt`; numpy, mpmath), Wolfram Language exakt und unabhängig
(`k498b_gegenprobe.wl` → `k498b_out.txt`). Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung, kein endlicher Suchablauf mit RUN_TAPE).

## Folge, vorab festgelegt
- Das Register bleibt in jedem Fall beim Zählpostulat; φ bleibt die gemessene Zahl und wird nicht angepasst. OP1 und OP4 bleiben offen.
  Keine Companion-Runde aus diesem Thread.
- Bei „trägt“: Die Setzung „u² = 0 an der Wand zu M“ (H276) und die Sektorstruktur (H170) wären als eine Aussage benannt; das wäre dem Autor
  als Weggabel vorzulegen, nicht als Herleitung von β_sym.
- Bei „trägt teilweise“ oder „widerlegt“: Die beiden Tausche bleiben getrennte Setzungen; festgehalten wird, welche Einbettung was leistet.
- Die Gleichsetzung „komplexe Einheit der Sektorkopplung = Verdrehung der Wand“ und die Lesart „ψ als Erzeuger an der Wand zu M“ sind in jedem
  Fall **gesetzt**.
