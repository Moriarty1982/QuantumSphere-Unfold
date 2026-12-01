# Vorab H254 (k471): Der K₂-Term direkt am Spinorfeld der drei Kopien als Kopplung Störung ↔ Spinorfeld

**Datum:** 2026-11-29, vor der Rechnung committet. **Anlass:** Auftrag Marc über den Koordinator (01:00 MEZ), Folgekandidat aus H253
(„K₂-Term aus k290 direkt am Spinorfeld der drei Kopien statt an den 3×3-Matrizen“). Nummern H254/k471 gegen `origin/main` geprüft (7e90f51).

**Einstufung: überwiegend nicht blind.** Die Struktur ließ sich vor der Rechnung von Hand ableiten (Abschnitt „Von Hand vor der Rechnung“).
Die Rechnung prüft diese Ableitung nach und liefert die Zahlen. Wirklich blind sind nur die unten als „blind“ markierten Punkte.

## Vorwissen geprüft
- **k290 (`feldgleichung/README.md`):** K₂ = N([X_μ, X_ν]) ist der erste nichtabelsche Term, null auf ℂ, erstmals ungleich null auf ℍ.
  Das Vorzeichen von c₂ ist frei. Die Stromvariante (K₂ aus J = ψ̄Dψ) ist eine freie Wahl des Ansatzes.
- **H247/k464:** Spinorfeld F(θ) = S(θ)(Kern + u₀(p)), δ = θ/2; Kern span{1, e₈}; Daten verlangen „Kern bei 45° fest“.
- **H249/k466:** N̂₀₂ = c = √2·o₁, N̂₀₁ = −N̂₁₂ = b mit b² = −o₀o₂, o_k = cos(δ_ν + 2πk/3); o₂ = −sin x. G_anti = span{K₂, e₂}, ℤ₃ dreht um −120°;
  Halbschritte ±30°, ±90°, ±150°.
- **H250/k467:** Fourier-Dual nicht eichinvariant; die Lage a ist nur relativ zum neutralen Sektor bestimmt.
- **H251/k468:** Richtungsteil = exp(+δ·L(e₈))·u₀(p); die komplexe Einheit ist i ↦ L(e₈).
- **H252/k469:** Regel (iv) „θ₁₃ = H207-Wert“: κ*(−30°) = 0,063074, κ*(−27,73°) = 0,062191. Regel (iii): κ = tan x·|K-2|/cos a.
- **H253/k470:** Matrix-Kommutator widerlegt. G_anti = ℤ₃-geladen und T-ungerade; ein Kandidat muss an einen Strom koppeln und eine Skala in φ tragen.
- **Zurückgestellte Ideen I1–I6:** kein Auslöser trifft zu.
- **Suchrichtung (AGENTS.md):** Nach H252 und H253 mit derselben offenen Voraussetzung zuerst rückwärts: Zielform der Störung bestimmen, dann vorwärts
  prüfen, was K₂ am Spinorfeld davon liefert.

## Von Hand vor der Rechnung (nicht blind)
**R: Rückwärtssuche, Zielform in der Ortsbasis.** Mit den Kantenströmen j_ab = i(E_ab − E_ba) gilt:
- K-2 = (−j₀₁ + j₁₂)/√2, e₂ = (j₀₁ + j₁₂ − 2j₀₂)/(2√3), Umlauf i(T − Tᵀ) = j₀₁ + j₁₂ + j₀₂.
- **G_anti ist genau der Raum der Kantenströme ohne Umlauf.** Der Umlauf ist eine Verschiebung von δ_e und wird vom Massenfit aufgefangen.
- Die drei Kantenrichtungen liegen auf den Halbschritten: +j₁₂ bei +30°, −j₀₁ bei −30°, +j₀₂ bei −90°.
- **a = −30° heißt: ein Strom auf der einzelnen Kante (0,1).** X(−30°) = −(√3/2)·j₀₁ + Umlauf. Mit Regel (iii) ist die ganze Störung
  P = −√2·tan x·j₀₁, also P₀₁ = −i·√2·tan x (0,05600); mit Regel (iv) −i·0,05462.
- Die Kante (0,1) liegt der Position 2 gegenüber. N̂ trägt auf der Kante (0,2) den Wert √2·o₁. Der Zielwert auf der Kante (0,1) ist also der
  entsprechende Wert √2·o₂ = −√2·sin x der Kopie 2, um i gedreht und im geladenen Sektor.

**N: K₂ am Spinorfeld mit einer Richtung p.**
- span{1, e₈, u₀(p), u_{π/2}(p)} ist eine Quaternionen-Unteralgebra ℍ_p. Feld und Kopien einer Richtung leben darin. Das ist die Stufe, auf der K₂
  zum ersten Mal nicht null ist.
- Eine Änderung des Feldwerts allein bleibt in den Zirkulanten (ändert nur die Kopien-Überlappe). Mit einer Richtung p hängt jede Kopplung der
  Kopien in der Ladungsbasis von einer einzigen komplexen Amplitude ab; ihr hermitescher Teil ist ein Positionsprojektor, also T-gerade. G_anti
  entsteht so nicht. Die Störung muss bilinear aus Feld und Kopie gebaut sein.
- Für Ψ = κ + ψ mit κ = a + b·e₈ und ψ = u_{−δ}(p), Kopie w_k = u_{2πk/3}(p), ô_k = sin(δ + 2πk/3):
  - Jordan-Teil: −½{Ψ, w_k} hat den Kernanteil o_k (reell). Das ist der bisher benutzte Überlapp.
  - Kommutator: ½[Ψ, w_k] hat den Kernanteil −ô_k·e₈ (Strom, erste Ordnung).
  - K₂-Form A_Ψ = ad(Ψ)ᵀad(Ψ): ⟨e₈, A_Ψ w_k⟩ = −4b·o_k; K₂(Ψ, w_k) = 4b² + 4(1 − o_k²).
  - Richtungen q ⊥ p tragen zu den Elementen Kern ↔ Kopie nichts bei.
- K₂(Ψ_e, Ψ_ν) hängt nur von δ_ν − δ_e = π/12 ab, nicht vom gemeinsamen Versatz. Der Sektor-Sektor-Kommutator ist reiner Umlauf.
  **K₂ trägt also von sich aus keine Skala in φ.**
- Jede Kopien-Amplitude der Form cos oder sin von (δ + 2πk/3) hat Summe null über k. Auf die Kanten gelegt ist sie umlauffrei, also in G_anti.

## Ansatz und Konventionen (vorab festgelegt)
Sedenionen-Produkt wie k464. Felder Ψ_s = κ + u_{−δ_s}(p), s ∈ {e, ν}, δ_e = π/12 − x, δ_ν = π/6 − x, x = φ.
- (d1) Kern κ = (1 + e₈)/√2 (H247, „Kern bei 45° fest“). Variante: starr, κ_s = cos 3δ_s − sin 3δ_s·e₈.
- (d2) Kernwert a + b·e₈ ↦ komplexe Zahl a + i·b (H242, H251).
- (d3) Kante ↔ Kopie: Kante (0,2) ↔ Kopie 1 (aus N̂₀₂ = √2·o₁); dazu die Gegenüber-Regel: (0,1) ↔ 2, (1,2) ↔ 0. Die andere Orientierung
  ((0,1) ↔ 0, (1,2) ↔ 2) wird als Kontrolle berichtet. Das ist das Orientierungsbit aus H250/H251.
- (d4) Die Amplitude z_k steht im Eintrag (i, j) mit i < j der Kante von k, die konjugierte in (j, i). Keine weiteren Vorzeichen.
- (d5) Reihenfolge im Kommutator: Feld zuerst.

**Kandidaten für die Störung des geladenen Sektors** (alle ohne freien Parameter in der Richtung):
- **W2 (K₂ im Wortlaut, Hauptkandidat):** Kantenwerte z_k = i·⟨e₈, A_ν w_k⟩/(4b)·√2, also Betrag √2·o_k^ν wie in N̂.
- **W1 (Stromvariante, erste Ordnung):** z_k = Kernanteil von ½[Ψ_ν, w_k].
- **W2Δ (Antwort auf den Versatz):** W2 beim tatsächlichen Vakuum minus W2 am Baum (δ_ν = π/6).
- Dasselbe mit dem geladenen Feld Ψ_e (Baum δ_e = π/12) als Kontrolle.

## Tests und Kriterien
- **A (nicht blind): G_anti.** f_anti = Anteil der Störung in G_anti nach Abzug des Umlaufs. Erwartet 1 für alle Kandidaten.
- **B (Richtung):** a_W im 1σ-Fenster [−40°, −18°] (H250), mit κ > 0. Zufallsrate 6,1 %.
  Von Hand erwartet: W2 bei etwa +58° oder −122° (das ist der Kandidat F′ aus H250 B1, außerhalb). W1 bei −30° − x = −32,27° oder genau
  gegenüber (147,73°); nach (d5) von Hand: gegenüber. W2Δ bei −30° − x/2 = −31,13° oder gegenüber.
  Das Gesamtvorzeichen entspricht dem Vorzeichen von c₂ (frei, k290) bzw. der Reihenfolge im Kommutator. **Es zählt als ein gesetztes Bit.**
- **C (Stärke):** |κ_W/κ*(a_W) − 1| < 5 % in der natürlichen Normierung des Kandidaten (W2 und W1: wie N̂, Faktor √2; W2Δ ebenso).
  Von Hand erwartet: W1 und W2 sind von der Ordnung 1 (nicht erfüllt). W2Δ ist von der Ordnung x, mit Faktor 3/2 gegenüber Regel (iii).
  Der Faktor 2/3 der Rahmenzerlegung u = (2/3)·Σ o_k w_k würde das genau ausgleichen; das ist eine nachträgliche Normierungswahl und zählt nicht.
- **Blind (Zahlen und Vorzeichen):**
  - B1: die Vorzeichen der Kernanteile im Sedenionen-Produkt und damit die Seite jedes Kandidaten unter (d1)–(d5).
  - B2: volle Sedenionen-Form: Beitrag aller 14 Richtungen und der Nicht-ℍ_p-Teile zu den Elementen Kern ↔ Kopie; 200 zufällige p.
  - B3: volles Modell (Massenfit, PMNS) bei jedem a_W im Fenster mit Regel (iv): θ₁₂, θ₁₃, θ₂₃, δ_CP, m_ββ. Neu wären −32,27° und −31,13°.
  - B4: P = −κ(√3/2)·j₀₁ ohne Abzug des Umlaufs gibt dieselbe PMNS-Matrix wie κ·X(−30°).
  - B5: Kopie-Kopie-Block ⟨w_k, A w_l⟩ in der Ladungsbasis (Wörterbuch Kopie = Ladungsindex): Anteil in G_anti.

**Urteil (vorab festgelegt):**
- **trägt:** W2 erfüllt B und C ohne gesetztes Bit.
- **trägt teilweise:** W2 erfüllt genau eines von B, C; oder W1 bzw. W2Δ erfüllt B (dann als Variante mit dem gesetzten Vorzeichenbit ausgewiesen).
- **widerlegt:** kein Kandidat erfüllt B.
- Der K₂-Term im Wortlaut (W2) bekommt ein eigenes Urteil.

**Erwartung vorab:** W2 im Wortlaut widerlegt (Richtung +58°/−122°, Stärke Ordnung 1). Gesamt „trägt teilweise“ über W2Δ oder W1, und nur mit dem
gesetzten Vorzeichenbit. Die Stärke folgt nicht aus K₂ allein.

## Werkzeuge
- Python `k471_test_h254.py` → `k471_out.txt`: Sedenionen wie k464, Modell-Maschinerie k463/k466 unverändert eingebunden (wie k470).
- Wolfram `k471b_gegenprobe.wl` → `k471b_out.txt`: exakt (ℍ_p, Kernanteile symbolisch, Kantenform von G_anti, Winkel a_W).
- Qiskit und HDL-Vergleich sind nicht einschlägig: keine Schaltung, kein endlicher Auswahlablauf.

## Gesetzt
Alles aus H173, H205–H207, H246, H247, H249–H252. Neu und nur für diesen Test: (d3) Kante ↔ Kopie mit Gegenüber-Regel, (d4), (d5).
N̂ fest bei x = φ. OP4 bleibt offen, φ bleibt Messzahl. Eingefrorene Vorhersagen (Register v5.6.0) werden nicht geändert.
