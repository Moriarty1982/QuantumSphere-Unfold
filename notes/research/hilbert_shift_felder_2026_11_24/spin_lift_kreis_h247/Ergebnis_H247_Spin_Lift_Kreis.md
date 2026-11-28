# Ergebnis H247 (k464): Das Feld dreht auf dem Kreis der Kopien als Spinor mit; Kern und Richtungen tragen die Ladungen 3 : 1

**Datum:** 2026-11-28. **Vorab:** `Vorab_H247_Spin_Lift_Kreis.md` (Commit 9e58ab2, vor der Rechnung). **Urteil: trägt teilweise.**
Teil A trägt (blind), Teil B trägt nicht (blind), Teil C ist nach Wortlaut nicht erfüllt und trägt erst mit einem geänderten Startfeld (nachträglich),
Teil D gibt keinen Treffer für φ. φ bleibt Messzahl; OP1–OP5 bleiben offen.

**Werkzeuge:** Python `k464_test_h247.py` → `k464_out.txt` (numerisch); Wolfram unabhängig `k464b_gegenprobe.wl` → `k464b_out.txt` (exakt, symbolische
Nullreste, ein Aufruf über den Wolfram-Dienst; Warnung „undefined2“ betrifft nur lokale Namen). Alle gemeinsamen Aussagen stimmen überein.
Qiskit und der HDL-Vergleich sind nicht einschlägig.

## Frage
k452 und H237 gaben für jeden Winkel θ eine Feldgleichung erster Ordnung D_θ = ∂₀ + Σ L(u_θ(eᵢ))∂ᵢ + L(e₈)∂₈ auf ganz 𝕊. H238 bis H245 gaben die
ℤ₃/ℤ₆-Struktur der drei Kopien auf diesem Kreis. Gesucht war die Verbindung: Was macht das **Feld**, wenn der Richtungsraum auf dem Kreis dreht, und
legt das die Brannen-Phase oder den Versatz φ fest?

## Teil A (blind): der Spin-Lift. Trägt
- **A1:** Für jedes θ gibt es bis auf den Faktor genau eine Abbildung S(θ) der Feldwerte mit S·L(u₀(eᵢ))·Sᵀ = L(u_θ(eᵢ)) und S·L(e₈)·Sᵀ = L(e₈)
  (Intertwiner-Raum der Dimension 1, S orthogonal). Also sind alle Feldgleichungen des Kreises **dieselbe** Gleichung in einem mitgedrehten Feld:
  D_θ = S(θ)·D₀·S(θ)ᵀ.
- **Erzeuger:** S(θ) = exp(θG) mit **G = −½·L(e₈) − R(e₈)**, exakt (Wolfram: Kommutatoren und Verflechtung symbolisch 0).
- **A2 Holonomie:** **S(2π) = −1**, S(4π) = +1. Das Feld ist auf dem Kreis ein Spinor. Kriterium erfüllt.
- **A3 Ladungen:** Eigenwerte von G/i sind ±3/2 (einmal) und ±½ (siebenmal). Der Kern span{1, e₈} (H237) läuft mit Ladung 3/2, jede der sieben
  Ebenen (eᵢ, e₈₊ᵢ) mit Ladung ½. Halbzahlig, Kriterium erfüllt. Das Verhältnis ist 3 : 1.
- **A4 und ℤ₆:**
  - S(4π/3) ist ein Algebra-Automorphismus von 𝕊 (der Kopien-Automorphismus der Ordnung 3 aus H138).
  - −S(2π/3) ist ebenfalls ein Automorphismus, S(2π/3) selbst nicht.
  - S(2π/3) hat die Ordnung 6, und S(2π/3)³ = −1. **Der Schritt zur nächsten Kopie erzeugt also genau ℤ₆ = ℤ₃ × ℤ₂. Das ℤ₂ ist das Spinor-Vorzeichen.**
  - S(π/3) ist im Kern eine Vierteldrehung (1 → −e₈, e₈ → 1).
  - G vertauscht mit L(e₈) und R(e₈).

## Teil B (blind): gemischte Relation. Trägt nicht
- Auf Elementebene gilt die Regel aus H241: Der Skalarteil von u_β(p)u_α(q) ist −(p·q)[cos(α−β) + sin(α−β)e₈].
- Auf Operatorebene gilt L_β(eᵢ)L_α(eᵢ) = −[cos(α−β) + sin(α−β)·Eᵢ] mit **Eᵢ = −L(eᵢ)L(e₈₊ᵢ)**, Eᵢ² = −1. Die Eᵢ sind für verschiedene i verschieden;
  nur auf dem Kern stimmen sie überein (1 → e₈). Die Nebendiagonale K_ij, i ≠ j, verschwindet nicht (Betrag bis 2|sin(α−β)|).
- **Die Kopplung zweier Winkel in der Feldgleichung ist also keine einzelne komplexe Zahl.** Eine gemeinsame komplexe Einheit gibt es nur auf dem
  Kern. Nur Bericht: ΣEᵢ = L(e₈) + 6R(e₈).

## Teil C (blind nach Wortlaut, sonst nachträglich): Auslese der Kopien
- **Nach Wortlaut (F₀ = 1 im Kern): nicht erfüllt.** Der Kern bleibt im Kern, F(θ) = cos(3θ/2) − sin(3θ/2)·e₈. Eine von der Kopie abhängige Auslese
  entsteht daraus nicht.
- **Abweichung von der Vorab-Notiz (nachträglich):** Startfeld F₀ = 1 + u₀(p), das Einheitsfeld der Kopie 1 (Skalar und Richtung je mit Norm 1).
  Dann ist exakt (Wolfram symbolisch)
  F(θ): Skalar cos(3θ/2), e₈-Teil −sin(3θ/2), Überlapp mit Kopie k: cos(θ/2 + 2πk/3).
  - Der Richtungsteil trägt den **halben** Winkel: Mit δ = θ/2 steht dort genau cos(δ + 2πk/3), die Brannen-Form. Die Lesart δ = −θ aus H238 B wird
    damit für das Feld durch δ = θ/2 ersetzt.
  - Der Kern trägt den **dreifachen** Winkel: cos 3δ. Das ist dieselbe Größe wie die kubische Invariante der Wurzelmatrix
    (det = −½ + cos 3δ/√2, H222), an der das Zweigvorzeichen hängt.
- **Starre Familie** a_k(δ) = cos 3δ + cos(δ + 2πk/3) (Feld starr mitgedreht, kein Parameter):
  - K(δ) = ⅓ + 1/(6cos²3δ). **K = ⅔ genau bei cos²3δ = ½, also bei δ = π/12.** Dort gilt √2·a_k = 1 + √2cos(π/12 + 2πk/3) exakt, und die kleinste
    Wurzel ist 0. Das ist der Baum des Im-Sektors (H245), ohne dass √2 gesetzt wird: Die √2 ist cos 45°.
  - θ = 2δ = π/6 ist das Maximum der Leck-Energie. Der Kern steht dort bei 45°, also zu gleichen Teilen in 1 und e₈.
  - Abseits davon trägt die starre Familie nicht: Bei δ = π/12 − x ist K = 0,6032, die Daten haben ⅔ (Koide 0,43σ, H227).
- **Was die Daten verlangen:** Kern bei 45° fest, nur der Richtungsteil gedreht. Dann ist a_k = 1/√2 + cos(δ + 2πk/3) und K = ⅔ für jedes δ
  (Wolfram exakt). Mit δ = π/12 − x und π/6 − x ergeben sich die bekannten Wurzeln (2,3794; 0,0404; 0,5802) und (2,2518; −0,1958; 0,9440) aus H227.
  Die reine Richtungsdrehung hat den Erzeuger (L(e₈) − R(e₈))/2; er ist auf dem Kern null.
- **Übersetzungen (exakt):**
  - Leck-Energie: 42 sin²3θ = 168·a²b² für den Kern a + b·e₈. Minima auf den Achsen 1 und e₈, Maxima auf den Diagonalen.
  - Gültigkeitsbereiche aus H245: Im-Sektor δ ∈ [0, π/12] heißt Kernwinkel 3δ ∈ [0°, 45°]. Re-Sektor δ ∈ [0, π/6] heißt 3δ ∈ [0°, 90°].
    Die Bäume liegen bei 45° und 90°.
  - Mit θ = 2δ liegt der Re-Baum auf einer Kopie (Leck 0) und der Im-Baum auf dem Leck-Maximum. Die Summe der Leck-Energien beider Sektoren ist für
    jeden gemeinsamen Versatz konstant (N3). Der gemeinsame Versatz ist eine exakt flache Richtung.

## Teil D (blind): φ. Kein Treffer
168 parameterfreie Winkel (Nullstellen, Extrema und Kreuzungen der Kern- und Kopien-Komponenten und der starren Auslese, je als δ = θ/2 und δ = θ).
Zufallserwartung für einen Treffer im 1-%-Fenster: 0,13. **Treffer: 0.** 26 der Kandidaten liegen genau auf den Baumlagen π/12 oder π/6. Die
Konstruktion zeichnet also die Bäume aus, nicht den Versatz. φ = 0,0395773 bleibt Messzahl; die Ruheregel gilt weiter.

## Zufallskontrolle (eingeschränkt)
- Andere Paarungen eᵢ → ±e₈₊σ(i): 0 von 3000 erfüllen die Clifford-Bedingung. Zufällige achte Richtung statt e₈: 0 von 200.
- Der Kreis U_θ mit e₈ ist damit unter diesen Varianten einzeln. Eine Häufigkeit für „Holonomie −1 durch Zufall“ gibt die Kontrolle deshalb **nicht**
  her; sie ist schwächer als in der Vorab-Notiz vorgesehen. A priori war das Vorzeichen offen (zwei Möglichkeiten).

## Lesart
- **Die Feldgleichung und die ℤ₆-Struktur sind dieselbe Sache.** Der Kreis der Feldgleichungen ist eine einzige Gleichung in einem mitgedrehten
  Spinorfeld. Der Kopien-Schritt ist die sechste Einheitswurzel dieser Drehung, sein Vorzeichen ist das ℤ₂ aus H244/H245.
- **Kern und Richtungen laufen 3 : 1.** Deshalb gehört zur Brannen-Phase δ der Richtungen die Kernphase 3δ. Das erklärt, warum cos 3δ die Größe ist, an
  der Zweig und Gültigkeit hängen, und warum der Baum bei π/12 liegt (3 · π/12 = 45°).
- **K = ⅔ heißt in dieser Sprache:** Kern und Richtung haben gleiche Norm, und der Kern steht zu gleichen Teilen in 1 und e₈. Die zweite Aussage
  hat die Form der Frame-Gleichberechtigung (Postulat des Autors vom 26.11., mit i ↦ e₈). Das ist eine Lesart, keine Herleitung.
- **φ ist die Verdrehung des Richtungsteils gegen den Kern.** Starr mitgedreht wäre K ≠ ⅔. Die Daten halten den Kern bei 45° und drehen nur die
  Richtungen um φ. Offen ist, was den Kern hält und was die Richtungen dreht.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zwei Werkzeuge):**
  - S(θ) = exp(θG), G = −½L(e₈) − R(e₈), eindeutig; D_θ = S D₀ Sᵀ.
  - Holonomie −1; Ladungen 3/2 und ½; ℤ₆ aus S(2π/3); S(4π/3) Automorphismus.
  - Operatorform der gemischten Relation mit Eᵢ = −L(eᵢ)L(e₈₊ᵢ).
  - Starre Familie und K(δ); K = ⅔ bei festem Kern; Leck 168a²b²; flache Richtung.
- **Gesetzt:**
  - Feldwert in 𝕊, Dirac-Prinzip (k452); e₈ als feste achte Richtung; i ↦ e₈ (H242).
  - Auslese = Skalarteil plus Überlapp mit der Kopienrichtung; Startfeld 1 + u₀(p) mit gleichen Normen.
  - „Kern bei 45° fest“ ist an die Daten angepasst, nicht hergeleitet.
  - Zirkulantenbild der Leptonen, Baumlagen (H173, H221, H245).
- **Nicht blind:** N1 (L(e₈) als Vierteldrehung auf dem Kreis), N3 (flache Richtung), N4.
- **Nachträglich gefunden:**
  - Startfeld 1 + u₀(p) statt Kern allein (Abweichung von der Vorab-Notiz).
  - K = ⅔ und verschwindende Wurzel der starren Familie genau am Leck-Maximum.
  - Kernphase 3δ gleich der Invariante cos 3δ.
  - Die Ladungen 3 : 1 haben die Form des Verhältnisses der elektrischen Ladungen von geladenem Lepton und Down-Quark. Der Kern ist das G₂-Singulett,
    die sieben Ebenen sind die 7 von G₂. Nicht geprüft und nicht gewertet; die 7 enthält unter SU(3) auch ein Singulett mit Ladung ½.

## Grenzen
- Keine Dynamik gerechnet: Es gibt noch keine Lösung einer Feldgleichung mit ortsabhängigem θ. Die Auslese ist eine Projektion, kein Eigenwertproblem.
- Der Re-Sektor wird nur über die Zirkulanten-Wurzeln mit festem Kern wiedergegeben; die Mischung (TM1-Baum, v₀, K₂) ist hier nicht behandelt.
- Die Halbwinkel-Lesart führt die Spiegelung r → 2 − r als Spinor-Vorzeichen mit (H245); ob das die negative Wurzel des Re-Sektors (H99) erklärt, ist
  nicht geprüft.
- Kopien = Generationen bleibt ungezeigt.

## Nächster Schritt (Vorschlag, braucht eigene Vorab-Notiz)
Die eine Feldgleichung hinschreiben, die daraus folgt: D₀(∂ + G·∂θ)χ = 0 für χ = Sᵀψ, also ein Dirac-Feld auf 𝕊 mit einem U(1)-Zusammenhang G·∂θ
(Ladungen 3/2 und ½), dazu die Leck-Energie 168a²b² als Potential des Kerns. Zu prüfen wäre, ob ihre stationären Lösungen den Kern auf der Diagonale
halten und den Richtungsteil frei lassen (dann wäre „gemeinsamer Versatz“ hergeleitet), und ob eine Wand zwischen zwei Kopien (θ von 0 nach π/3) gebundene
Zustände mit dem Brannen-Spektrum trägt.

## Rückwärtssuche zum nächsten Schritt (ohne Rechnung, nur notwendige Bedingungen)
Ziel wäre, „Kern fest bei 45°, Richtungen frei drehbar“ herzuleiten. Dafür muss eine Größe existieren, die unter der reinen Richtungsdrehung
(Erzeuger (L(e₈) − R(e₈))/2) invariant ist, aber nicht unter G.
- **Potenzen des Feldes allein reichen nicht.** 𝕊 ist potenzassoziativ, ψⁿ liegt in span{1, Im ψ} und hängt nur vom Skalarteil a und von |Im ψ| ab.
  Solche Terme unterscheiden den e₈-Teil b des Kerns nicht vom Richtungsteil. Sie können K = ⅔ nur als a² = ½|p|² ausdrücken, wenn b = 0 gesetzt wird.
- **Es braucht einen Term, der e₈ ausdrücklich kennt.** Die Leck-Energie in der starren Form 168a²b² hält den Kern auf den Achsen, nicht auf der
  Diagonale; sie hat also das falsche Vorzeichen. Die Diagonale wäre das Minimum von (a² − b²)² = [Re κ²]², gleichbedeutend mit κ² = e₈: Der Kern
  wäre die Wurzel aus der Dual-Abbildung „mal e₈“. Das ist eine Benennung der nötigen Bedingung, keine Herleitung.
- **Folge:** Eine Wand-Rechnung mit der Leck-Energie allein kann den Kern nicht auf der Diagonale halten. Ein Test lohnt erst mit einem begründeten
  Term der Form [Re κ²]² (Kandidat: Frame-Gleichberechtigung als Symmetrie 1 ↔ e₈ des Kerns).

Vergeben: H247, k464. H248/k465 sind für den OP4-Strang reserviert; nächste frei danach: H249, k466 (vor Vergabe gegen `main` prüfen).
