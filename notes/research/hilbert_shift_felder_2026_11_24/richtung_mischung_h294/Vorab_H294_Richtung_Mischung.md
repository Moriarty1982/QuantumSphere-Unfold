# Vorab-Notiz H294 (k511): Der Kern bleibt scharf bei 45°, die Richtungsphase ist gemischt. Folgt der Versatz φ aus einer Verteilung der Richtungsphase?

Stand 29.11.2026, vor der Rechnung. Anlass: H292 hat die umgekehrte Variante als offene Frage benannt; Autor am 29.11.2026, 20:50 Uhr:
„ja bitte prüfen“, mit β_sym-Varianten als Wahrscheinlichkeit. Bezug: OP3; H247, H279, H290, H292, k396. Nummern H294 und k511 gegen
`main` und offene Zweige geprüft (H293/k510 sind im Parallel-Thread vergeben). **Teil T ist nicht blind. Teile A und B sind blind**, bis
auf den unten benannten Überschlag. **Teil R ist Bericht.**

## Frage
H292: Koide hält den Kern auf 0,3° bei 45°; was φ erzeugt, muss eine reine Richtungsdrehung sein. Idee des Autors, übertragen: Die
Richtungsphase sitzt mit einer gewissen Wahrscheinlichkeit am Baum und sonst an einer anderen ausgezeichneten Phase. Folgt
δ_Im = π/12 − φ mit φ = 0,0395773 aus einer solchen Verteilung, ohne dass K = ⅔ verloren geht?

## Vorwissen geprüft
- **H292:** Verteilung des Kernwinkels widerlegt. Für das Feldmittel der Richtung bei scharfem Kern steht dort schon
  K − ⅔ = −(1 − B²)/3 (B = Betrag von ⟨e^{iδ}⟩). Mischung der Richtungsphase (Massen gemittelt) ausdrücklich nicht gerechnet.
- **H247:** Auslese a_k = cos κ + cos(δ + 2πk/3); mit Kern bei 45° ist K = ⅔ für jedes δ. Bäume π/12 (Im) und π/6 (Re).
- **H279:** Im Potential H225 braucht φ ein negatives relatives Gewicht der Sektor-Vakua (w = −1,6058), also Überlagerung mit Gegenphase
  statt Messung. Dort ging es um Minima eines Potentials, nicht um eine Überlagerung der Richtungsphasen selbst.
- **H225/H228:** Symmetriepunkt π/8; keine Schleife, kein Fluss legt φ fest. **H290:** Kandidatenmenge der Wörter leer; alle
  ausgezeichneten Phasen sind Vielfache von π/24.
- **k396:** β_sym nahe p₁ = 2^{1−γ_L}, dem Anteil der Spin-½-Durchstoßpunkte.
- Zurückgestellte Ideen I1 bis I6: kein Auslöser berührt. QAM-Lese-Server nicht verfügbar; keine gespeicherten Belege benutzt.

## Aufbau
Kern fest: A = cos 45° = 1/√2. Richtungsphase δ mit Verteilung P. Wurzeln a_k(δ) = 1/√2 + cos(δ + 2πk/3), Massen m_k = a_k².
Lesarten:
- **M1 Feldmittel:** Richtung ⟨e^{iδ}⟩ = B e^{iδ_eff}, nicht normiert.
- **M2n normierte Überlagerung:** Richtung = (√p e^{iδ_a} ± √q e^{iδ_b}), auf Betrag 1 normiert (Kern und Richtung gleiche Norm, H247).
  Dazu **M1n**: Wahrscheinlichkeiten statt Amplituden, ebenfalls normiert. Dann ist K = ⅔ von selbst, und es zählt nur φ_eff.
- **M3 Mischung:** m_k = Σ P_j a_k(δ_j)²; (K_eff, δ_eff) aus den gemittelten Massen.

## Teil T (nicht blind, auf Papier)
- T1: In M1 ist K − ⅔ = −(1 − B²)/3. Das enge K-Fenster erlaubt 1 − B² ≤ 3 · 2σ_K ≈ 3·10⁻⁵, für zwei Punkte δ ± s also s ≤ 0,0055 rad.
  Ein unnormiertes Feldmittel mit zwei getrennten Phasen ist damit ausgeschlossen; M1 wird nur als Kontrolle mitgerechnet.
- T2: In M3 gilt m_k = 1 + Re[c · e^{2πik/3}] mit **c = √2 ⟨e^{iδ}⟩ + ½ ⟨e^{−2iδ}⟩**. Das Spektrum hängt von der Verteilung nur über die eine
  komplexe Zahl c ab. Die Daten verlangen c* = √2 e^{iδ*} + ½ e^{−2iδ*} mit δ* = π/12 − x. Das sind zwei reelle Gleichungen. Eine
  Zwei-Punkt-Verteilung hat drei Zahlen (p, δ_a, δ_b); es gibt also eine einparametrige Schar von Mischungen, die das Lepton-Spektrum
  **exakt** wiedergeben. Legt man δ_a und δ_b aus der Struktur fest, bleibt eine Unbekannte für zwei Gleichungen: Das ist ein echter Test
  (liegt c* auf der Sehne zwischen c(δ_a) und c(δ_b)?).
- T3 (**Überschlag vor der Festschreibung, damit nicht blind**): In M2n mit den beiden Bäumen, a e^{iπ/12} − b e^{iπ/6}, wäre
  b/a = sin φ/sin(π/12 + φ) ≈ 0,1333 nötig, also q ≈ 0,0175. Kein Gewicht der Liste liegt dort (nächstes 1/16). Für dieses Paar ist das
  Ergebnis „kein Treffer“ schon bekannt.

## Teil A (blind): normierte Überlagerung
- Erste Lage δ_a = π/12 (Im-Baum; „dort sitzt die Phase mit Wahrscheinlichkeit p“). Zweite Lage δ_b: alle anderen Vielfachen von π/24
  von −π/3 bis 2π/3 (24 Lagen; darin Re-Baum π/6, Symmetriepunkt π/8, Kopien 0 und π/3, π/4).
- Gewichte p bei δ_a: die 23 Gewichte aus H292 (½; ⅓, ⅔; ¼, ¾; 1/10, 9/10; ⅛, ⅞; 1/16, 15/16; p₁, 1 − p₁; 1/γ_L, 1 − 1/γ_L; β_sym, 1 − β_sym;
  p₊, 1 − p₊; β_sym², 1 − β_sym²; (1 ± β_sym)/2).
- Lesarten M2n+, M2n−, M1n. Zusammen 24 · 23 · 3 = 1656 Kandidaten. Ausgabe φ_eff = π/12 − δ_eff.
- **Treffer A:** φ_eff im engen Fenster x ± 1,56·10⁻⁶ und λ_A = 1656 · 3,12·10⁻⁶/(π/12) = 0,020 < 0,05. Weites Fenster ± 1 % als Bericht.

## Teil B (blind): Mischung der Massen
- **B1 Sehnentest (Gewicht frei, Lagen fest):** alle 300 Paare (δ_a, δ_b) aus den 25 Vielfachen von π/24 in [−π/3, 2π/3]. Für jedes Paar das
  p ∈ (0, 1), das |p c(δ_a) + (1 − p) c(δ_b) − c*| am kleinsten macht; dazu (φ_eff, K_eff). Bericht: bestes p und sein Abstand zu den 23
  Gewichten.
- **B2 Gewicht und Lagen fest:** δ_a = π/12, δ_b wie in A, p aus den 23 Gewichten: 552 Kandidaten mit (φ_eff, K_eff).
- **B3 stetig:** Gleichverteilung auf dem Intervall zwischen je zwei der 25 Lagen (300 Intervalle).
- **Treffer B:** (φ_eff, K_eff) in beiden engen Fenstern (φ wie oben, K = ⅔ ± 2σ_K, σ_K = 5,08·10⁻⁶), und die Zufallserwartung kleiner
  als 0,05. Zufallserwartung für B1 und B3 aus 10⁵ zufälligen Paaren (δ_a, δ_b gleichverteilt im selben Bereich): Anteil der Paare in
  beiden engen Fenstern mal 300; für B2 wie in H292 (N · 3,12·10⁻⁶/(π/12) · f_K). Weite Fenster (1 % und 10⁻³) als Bericht.
- Re-Sektor (δ* = π/6 − x, erste Lage π/6) als Bericht in B1 und B2; dazu, ob dieselbe Verteilung beide Sektoren trägt.

## Teilfrage β
Die zehn Gewichte aus der Zählregel (β_sym, 1 − β_sym, β_sym², 1 − β_sym², (1 ± β_sym)/2, p₁, 1 − p₁, 1/γ_L, 1 − 1/γ_L) in A und B2 mit
derselben Trefferregel, eigener Bericht.

## Teil R (Bericht, kein Kandidat)
- A rückwärts: Für jede zweite Lage δ_b und jedes Vorzeichen das Gewicht p, das φ_eff = x gibt (eine Gleichung, eine Unbekannte), mit
  Abstand zum nächsten Listengewicht.
- B rückwärts: Für δ_a = π/12 die Lösungen (p, δ_b) von c = c* (zwei Gleichungen, zwei Unbekannte). Abstand von p zur Liste und von δ_b
  zum Raster. Dasselbe für den Re-Sektor mit δ_a = π/6.
Ein nachträglich „erkannter“ Wert zählt nicht.

## Kriterien und Urteil
- **K1:** T1 und T2 gelten exakt.
- **K2:** Treffer in A oder B nach den Regeln.
- **Urteil:** *trägt*: K1 und K2. *trägt teilweise*: K1, kein Treffer, aber ein Kandidat aus A im weiten φ-Fenster oder aus B in beiden
  weiten Fenstern, dessen Zufallserwartung unter 0,05 liegt. *widerlegt*: sonst.
- **Erwartung:** widerlegt. Als Ertrag erwartet: die Schar aus T2 (welche Mischungen das Spektrum exakt geben) und die Aussage, ob eine
  davon Strukturwerte trifft.

## Werkzeugwahl
Python (numpy, scipy) für Kandidaten, Sehnentest, Zufallserwartung und Rückwärtssuche (`k511_test_h294.py` → `k511_out.txt`). Wolfram
Language unabhängig: T1 und T2 symbolisch, Stichproben aus A und B, die Rückwärtslösungen mit FindRoot (`k511b_gegenprobe.wl` →
`k511b_out.txt`). Qiskit: nicht nötig (die Überlagerung ist eine Summe zweier komplexer Zahlen). HDL-Vergleich nicht einschlägig.

## Folge, vorab festgelegt
- Kein Treffer: φ bleibt Messzahl, die Ruheregel gilt wieder; Register unverändert; OP3 offen; keine Companion-Runde.
- Treffer: Der Wert wird so festgehalten, wie die Regel ihn liefert, ohne Nachjustieren; Entscheidung über Register und Runde beim Autor.
- In jedem Fall: Wiki und OP-Register nachziehen.
