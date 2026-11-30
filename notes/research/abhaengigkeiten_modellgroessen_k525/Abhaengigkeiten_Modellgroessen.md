# Abhängigkeiten der Modellgrößen (k525, Erkundung)

Stand 30.11.2026, Register **v5.7.0** (in v5.8.0 unverändert). **Erkundung, kein Test:** keine Vorab-Notiz, kein Entscheidungskriterium,
keine neue Vorhersage. Frage des Autors: „Wie hängen die ganzen Variablen, die wir momentan haben, abhängigkeitsmäßig zusammen? Welcher
Stellwert ändert das Ergebnis wie?“ Das Register bleibt unverändert.

**Kurz:**
- Das Register hat **27 Zeilen**. 25 Zahlen davon werden hier aus **13 stetigen Eingaben** und einer Handvoll **diskreter Setzungen** nachgerechnet.
  Alle stimmen in der gedruckten Rundung mit dem Register.
- Die Zeilen zerfallen in **vier fast getrennte Blöcke**:
  1. **β_sym-Block:** H9, H96, H112, H15, H102, H42/H46.
  2. **Neutrinomassen:** H227, getragen von K, φ und Δm²₃₁.
  3. **Mischung:** getragen von φ, den Polmassen und den Setzungen der Störung.
  4. **Koide und R:** getragen von K und den Polmassen.
- Die **gemessenen Eingaben** verschieben die Vorhersagen kaum: höchstens 22 ppm, außer Δm²₃₁ (0,4 % auf alle Neutrinomassen) und den
  Mischungsdaten (in m_β und m_ββ).
- Stark wirken die **gesetzten** Größen. **K = 2/3** ist der empfindlichste Stellwert des ganzen Modells: m₁ geht mit Elastizität 11, φ mit 21,
  und über φ hängt θ₁₃ mit 24 an K.
- Bei den **diskreten Setzungen** ändert jedes Umklappen eine Vorhersage um viele σ, mit einer Ausnahme: Z01 gegen Z11 verschiebt kaum.

![Abhängigkeitsgraph](k525_graph.png)

## 1. Eingaben

| Eingabe | Wert | Art | Quelle | geht ein in |
|---|---|---|---|---|
| Zählregel → β_sym | 0,5494056410 | **Postulat** | r67 | H9, H96, H112, H15, H102, H42/H46 |
| Gleichberechtigung J → K | 2/3 (Brannen-Gewicht √2) | **Postulat** | r63.7 | H227, H100, Koide-m_τ, Lesung von φ |
| φ | 0,0395773407 ± 7,8·10⁻⁷ | **Messzahl** (aus m_e/m_μ unter J) | H158d, H168 | H227, Mischung (H207, K2-min, volles Modell) |
| m_e, m_μ, m_τ | PDG-Polmassen | Messung | | φ, H100, H102, Koide-m_τ, alle Mischungsfits |
| Δm²₃₁ | 2,511·10⁻³ eV² | Messung | H227 | H227 (Skala) |
| Mischungsdaten sin²θ₁₂, sin²θ₁₃ | 0,307 / 0,0220 (H227), 0,02215 (H9), 0,02248 (K2-min) | Messung | | m_β, m_ββ, H9, Pin von K2-min |
| m_Z | 91,1880 ± 0,0020 GeV | Messung | | H15 |
| Anteil 2/3 | c_k = (2/3)·o_k | **Setzung** | H261 | volles Modell (Stärke κ) |
| Lage −30° (Wörterbuch Z01) | a = −30° − x/2 | **Setzung** | H263 | volles Modell (Richtung) |
| x (H176) | 0,04478 ± 0,00091 | **angepasst** | H176 | H176 |
| H99, N̂ reell (s_b = +1), Ein-Feld-Form, Ebene G_anti, SÂ (Â = +1), S1, V1 | diskret | **Setzungen** | H99, H173, H246, H272, H125, H105 | siehe Abschnitt 4 |

## 2. Die Kanten als Formeln

Zur Kennzeichnung: **(h)** heißt hergeleitet, also eine Formel innerhalb des Modells. **(s)** heißt gesetzt, also eine Lesart, eine Zuordnung oder ein Postulat.

**β_sym-Block**
- (s) Zählregel: Σ_{k≥1} 2^{1−γ_L c(k)} = 1 mit c(k) = √(k(k+2)/3). Daraus folgt (h) β_sym = √((γ_L−1)/(γ_L+1)), γ_L = 1,8646998.
- (h) γ_M = γ_L · ln2/(π√3) = 0,237533.
- (s) H96: Ω_m = β².
- (s) H9: sin²θ₁₂ = β²/cos²θ₁₃.
- (h) H112: sin²θ₁₂ cos²θ₁₃ − Ω_m = 0. Das ist eine Identität aus H9 und H96, der Wert hängt an keiner Eingabe.
- (s) H15: cot θ_W = γ_L, also m_W = m_Z γ_L/√(1+γ_L²).
- (s) H102: Fluss der geladenen Leptonen 3θ_e = π/4 − γ_M/2. Dazu wird ρ² aus m_e/m_μ bestimmt, Ergebnis ist m_τ.
- (s) H42/H46: Maske ε = artanh β über einem Raster; das Fenster für sin²θ₂₃ ist [0,49; 0,50].

**Neutrinomassen (H227)**
- (s) Brannen-Form √m_k = μ(1 + w cos(δ + 2πk/3)) mit w² = 6K − 2 (bei K = 2/3 ist w = √2).
- (s) H99: Re-Sektor sind die Neutrinos, Im-Sektor die geladenen Leptonen.
- (h) Zweig δ_ν = π/6 − φ. Er folgt aus N̂ reell (Setzung H173), siehe r76.9.
- (h) Skala μ_ν² = √(Δm²₃₁/(r₃⁴ − r₁⁴)).
- (h) m_β = √(Σ|U_ei|² m_i²) und m_ββ ∈ [max(0, 2 max t − Σt), Σt] mit t_i = |U_ei|² m_i.

**Koide und R**
- (h) φ = π/12 − θ_e, wobei θ_e die Brannen-Phase aus m_e/m_μ bei festem K ist.
- (h) Koide-m_τ: dasselbe θ_e, damit ist m_τ festgelegt.
- (s) H100 (A): θ_ν = θ_e + π/12 und ρ² = (3K−1)/2, daraus R = Δm²₂₁/Δm²₃₁. Kandidaten B und C brauchen weitere Eingaben (MS-bar-Yukawas, α) und sind hier nicht nachgerechnet.

**Mischung**
- (h) Die neutrale Form N̂(π/6 − φ) ist reell, ihre Eigenvektoren sind die Spalten von U_ν.
- (s) Ein-Feld-Form der geladenen Leptonen: C(ρ, δ) + P. Dabei sind ρ und δ an die drei Polmassen angepasst.
- (s/h) Volles Modell: P = s · κ · (cos a · e₁ + sin a · e₂) in der Ebene G_anti.
  - (h) κ = 6λ√(2/3) sin(x/2) mit dem gesetzten Anteil λ = 2/3; das ergibt κ = 2√(2/3)·x + O(x³).
  - (s) Lage a = −30° − x/2.
  - (s) Vorzeichen s = Â = +1 (SÂ).
- (s) K2-min und H207: P liegt allein auf K₂ (a = 0). Die Stärke ist entweder tan φ · √2 (H207) oder an θ₁₃ gepinnt.
- (s) H176: P = tan x · (K₁ + K₂)/√2 und δ_ν = π/6 − x, mit x = 0,04478 angepasst.
- (h) Die PMNS-Matrix ist U_e† U_ν. Daraus folgen sin²θ_ij und δ_CP.

**Neu bemerkt (exakt, Wolfram C1):** N̂ − 𝟙 ist homogen vom Grad 1 im Brannen-Gewicht w. Die Eigenvektoren von N̂ und damit alle
Mischungswinkel hängen bei festem φ **nicht von K** ab. K wirkt auf die Mischung nur über φ, das ja unter J aus den Massen gelesen wird.

## 3. Wie stark welcher Stellwert wirkt

Gezeigt ist die Elastizität E = ∂ln y/∂ln p: Ändert sich die Eingabe um 1 %, ändert sich das Ergebnis um E %. Sie ist partiell gerechnet,
die übrigen Eingaben bleiben fest. Grundlage ist eine zentrale Differenz bei h = 10⁻⁵; bei h = 10⁻⁴ ändert sich höchstens 1,5·10⁻⁶.
Die volle Matrix steht in `k525_out.txt` und in der Grafik.

![Heatmap der Elastizitäten](k525_heatmap.png)

**Die größten Hebel**

| Ergebnis | Eingabe | Elastizität | Lesart |
|---|---|---|---|
| φ (Messzahl) | K | **+20,8** | φ ist eine kleine Differenz, π/12 − θ_e. Eine Verschiebung von K um 10⁻⁴ verschiebt φ um 0,2 %. |
| θ₁₃ (volles Modell, H207), über φ | K | **+23,7** (total) | θ₁₃ ∝ φ^1,14 erbt den Hebel von φ. |
| m₁ | K | **+11,1** | Der leichteste Neutrinozustand sitzt nahe der Nullstelle der Brannen-Wurzel. |
| Koide-m_τ | K | **+6,6** | 1σ von m_τ (PDG, 0,09 MeV) entspricht ΔK/K = 7,6·10⁻⁶. Daran ist K = 2/3 von den Daten gebunden. |
| m_ββ min | K / sin²θ₁₂ (Daten) | **−4,7 / +2,1** | Das ist eine Auslöschung zweier Beiträge. |
| R (H100 A) | K | −2,5 | |
| Ω_m, H9 | β_sym | 2,00 | exakt |
| m_τ (H102) | β_sym | 0,43 | über γ_M |
| m_W | β_sym / m_Z | 0,30 / 1,00 | m_W ist trotzdem die schärfste Stelle, weil es so genau gemessen ist (k358). |
| θ₁₃ (volles Modell) | φ / Anteil 2/3 / m_μ | 1,14 / 0,42 / −0,23 | |
| θ₁₂ (volles Modell) | φ / Anteil 2/3 / Lage / m_μ | −0,10 / −0,06 / −0,04 / +0,04 | θ₁₂ ist sehr steif. |
| θ₂₃, δ_CP (volles Modell) | alle | ≤ 0,09 | praktisch festgelegt durch die Struktur |
| alle Neutrinomassen | Δm²₃₁ | 0,50 | reine Skala |

**Die Kette φ ← (m_e, m_μ, K):** ∂ln φ/∂ln m_e = +0,450, ∂ln φ/∂ln m_μ = −0,450, ∂ln φ/∂ln K = +20,76. m_τ geht in φ nicht ein.
Totale Elastizitäten mit mitlaufendem φ stehen in Abschnitt 3 von `k525_out.txt`. Beispiel: θ₁₃ des vollen Modells reagiert insgesamt auf
m_e mit +0,54 und auf m_μ mit −0,74.

**Was die Messfehler der Eingaben bewirken** (1σ der Eingabe als relative Änderung des Ergebnisses):

| Eingabe (1σ) | Wirkung |
|---|---|
| φ (7,8·10⁻⁷) | ≤ 22 ppm (θ₁₃); alles andere ≤ 7 ppm |
| m_τ (0,09 MeV) | R 45 ppm, θ₁₃ 10 ppm |
| Δm²₃₁ (2,05·10⁻⁵ eV²) | 0,41 % auf alle Neutrinomassen, m_β, m_ββ. Das ist die ganze Unsicherheit von Σm_ν = 59,30 ± 0,24 meV. |
| Mischungsdaten | m_ββ min 4,5 % (θ₁₂) und 2,2 % (θ₁₃), m_β 0,3 bis 0,9 % |
| m_Z (2 MeV) | m_W 22 ppm (1,8 MeV) |
| x (H176, Fitfehler) | θ₁₃ 2,2 %, θ₁₂ 0,2 % |

Die Vorhersagen sind also durch die **gesetzten** Größen bestimmt, nicht durch die Messfehler der Eingaben.

## 4. Diskrete Setzungen: was ein Umklappen ändert

| Setzung | Umgeklappt | Wirkung |
|---|---|---|
| **SÂ** (Â = +1) | Â = −1 (P → −P) | sin²θ₁₂ 0,30405 → **0,34434** (+6,4σ), θ₁₃ 0,0218 → 0,0101 (−22σ), \|U_e1\|² 0,681 → 0,649 |
| **N̂-Platzierung** (s_b = +1) | s_b = −1 | θ₁₃ → **0,0083** (−25σ), θ₁₂ 0,3135, δ_CP 255,9° |
| beide | Â = −1, s_b = −1 | θ₁₃ passt (0,0227), θ₁₂ 0,3359 (+5σ) |
| **Wörterbuch Z01** | Z11 (a = −30° + x/2) | θ₁₂ 0,3050, θ₁₃ 0,0219, δ_CP 100,8°. Das ist der **einzige schwache Schalter**; heute nicht trennbar. |
| **Ebene G_anti** | K₂ allein | θ₁₂ 0,3194, θ₁₃ 0,0229 (vgl. K2-min 0,3195) |
| Störung überhaupt | κ = 0 | θ₁₂ 0,3237, θ₁₃ 0,0143, θ₂₃ 0,5, δ_CP 90° (TM1-Kern) |
| **S1** (sin δ < 0) | ohne S1 | δ_CP 258,5° ↔ 101,5°. Der Betrag ist unverändert; nur H125 hängt daran. |
| **N̂ reell** (Zweig π/6 − φ) | Zweig π/6 + φ | Σm_ν 59,30 → **62,36 meV**, m₁ 0,379 → 0,659, R 0,0308 → 0,0533. Der Zweig ist durch N̂ reell verboten (r76.9). |
| **H99** (Re ↔ Neutrinos) | Neutrinos auf π/12 − φ | Σm_ν → **53,10 meV**, m₁ → 0,014 meV, R → 0,0035 (Daten ≈ 0,030) |
| **Zählpostulat** | Rapiditätslesart β = ½ ln 3 (H271) | m_W 80,3615 → **80,3572 GeV** (−4,3 MeV), Ω_m 0,30174, H9 0,30857, H102 m_τ 1776,997 MeV |
| **J** (K = 2/3) | K = 0,665 / 0,668 | Koide-m_τ 1747,7 / 1800,8 MeV; Σm_ν 59,31 / 59,29; Mischung unverändert (Abschnitt 2) |
| **V1** | ohne V1 | H105 entfällt; keine andere Zeile hängt daran |

**Zeilen ohne stetige Abhängigkeit:**
- H227-Ordnung (normal): bleibt in allen gerechneten Varianten normal.
- H112: Identität.
- H42/H46: Rasterscan. Die Trefferzahl springt zwischen β = 0,5493482 und dem exakten Wert, das Fenster [0,49; 0,50] bleibt (k358b).
- H125: Vorzeichen.
- H105: ΔA = 4 ln 2 · l_P² hängt nur an V1.

## Hergeleitet / gesetzt / nachträglich

- **Hergeleitet** (in dieser Erkundung neu ausgerechnet):
  - die Elastizitäten aller 25 Zahlenzeilen;
  - die Kette φ(m_e, m_μ, K);
  - die K-Unabhängigkeit der Mischung bei festem φ (exakt, Homogenität von N̂ − 𝟙);
  - die Wirkung der diskreten Schalter. Sie bestätigt die Tabellen aus H272, H261 und k358.
- **Gesetzt:** Nichts Neues. Alle Setzungen stammen aus dem Bestand; welche Kante gesetzt ist, steht in Abschnitt 2.
- **Nachträglich:** Die Lesart „K ist der stärkste Stellwert“ ist eine Beobachtung, keine Vorhersage.

## Werkzeuge, Prüfungen und Grenzen

**Skripte:**
- `k525_modell.py` baut alle Zeilen als eigenständige Funktionen nach, ohne exec-Kette. Formeln wie in k441, k222, k224, k358, k370/k371/k463/k466.
- `k525_elastizitaeten.py` rechnet Kontrolle, Matrix, Kette, Messfehler-Wirkung und Schalter. Ausgaben: `k525_out.txt` und `k525_elastizitaeten.json`.
- `k525c_grafik.py` zeichnet Graph und Heatmap (PNG und PDF).

**Gegenprobe in Wolfram (`k525b_gegenprobe.wl`, Ausgabe `k525b_out.txt`):**
- unabhängig neu aufgebaut;
- symbolisch für Ω_m, H9 und m_W, implizit für φ, H102 und Koide;
- das volle Mischungsmodell numerisch mit eigenem FindRoot.

Alle Werte stimmen mit Python überein, in der vierten bis sechsten Stelle; Beispiel: E(θ₁₃, φ) 1,14147 gegen 1,141. Ein erster Wolfram-Lauf hatte
falsche Wurzeln (Sort auf symbolischen Ausdrücken). Das ist korrigiert und in `k525b_out.txt` vermerkt.

**Qiskit und HDL:** nicht einschlägig; es gibt keine Schaltung und keinen endlichen Auswahlablauf.

**Grenzen:**
- Die Elastizitäten sind lokal am Registerpunkt gerechnet.
- Diskrete Setzungen haben keine Ableitung; dafür steht Abschnitt 4.
- Partielle Ableitungen nach φ halten die Polmassen fest, obwohl φ im Bestand aus ihnen gelesen wird; die totalen Werte stehen daneben.
- H100 B/C und H42/H46 sind nicht neu gerechnet.
- Kein Status ändert sich, OP1 bis OP5 bleiben offen. Das Register v5.7.0 bleibt, wie es veröffentlicht ist.

## Vergeben

k525, k525b, k525c (k520 ist durch H303 belegt; k521 bis k524 sind für den parallelen Strang frei gelassen). Keine H-Nummer, weil es eine Erkundung ist.
