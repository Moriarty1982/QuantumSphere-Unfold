# Vorab H252 (k469): Folgt die Stärke-Regel κ = tan x / cos a aus H207, oder ist sie nur nachträglich angepasst?

**Datum:** 2026-11-29 (00:30 MEZ), vor der Rechnung committet. **Anlass:** Marc „ja, mach das“ zu Punkt 1 der Bilanz der Setzungen (PR #445): die
nachträgliche Stärke-Regel aus k466c herleiten oder verwerfen. Nummern H252/k469 gegen `origin/main` geprüft. Kern v2 macht der QAM-Thread.

## Vorwissen geprüft
- **H207/k417:** Die Störung entlang K₂ mit Stärke κ = tan x·|K-2| (x = φ) gibt θ₁₃ −1,50σ, θ₂₃ +1,4σ, |sin δ| ≈ 1, ohne freien Parameter.
- **H246/k463:** Die θ₁₂-Familie X(a) = cos a·K₂ + sin a·e₂ in G_anti, mit e₂ = (1/√3)K₊ − √(2/3)K₁ (k466). Die Stärke ist dort an θ₁₃
  gepinnt.
- **H249/k466 und k466c:** Bei a = −30° gibt Regel (ii), κ = tan x·|K-2|, θ₁₃ −3,26σ. Regel (iii), κ = tan x·|K-2|/cos a (K₂-Anteil = tan x),
  gibt θ₁₃ −1,09σ, θ₁₂ +0,14σ, θ₂₃ +1,44σ, δ_CP 101,2°. Regel (iii) ist **nachträglich** gefunden.
- **H250/k467:** Unter Regel (iii) liegt θ₁₃ bei a = 0, −12,7°, −15°, −27,7°, −30° und +27,7° zwischen 0,02158 und 0,02256, also nicht ganz konstant.
- **Bilanz 29.11. (PR #445):** Regel (iii) ist der einzige nachträglich gefundene Baustein der Mischungsvorhersage.

## Idee
H207 sagt: Die Stärke des **θ₁₃-tragenden** Anteils ist der gemeinsame Versatz. Trägt nur die K₂-Komponente θ₁₃ (in erster Ordnung) und ist e₂ für θ₁₃
blind, dann ist Regel (iii) nichts anderes als H207 auf die K₂-Komponente angewandt. Die e₂-Komponente ist dann die θ₁₂-Stärke tan x·tan a.
Trägt e₂ dagegen merklich zu θ₁₃ bei, ist (iii) nur eine Näherung an „θ₁₃ fest“ und keine Folge von H207.

Nicht vorab bekannt (blind): die erste Ordnung der θ₁₃-Amplitude in den Richtungen K₂ und e₂.

## Tests und Kriterien
**Teil A (blind): θ₁₃-Antwort erster Ordnung.** Ich bestimme U_e3 im vollen Modell (Massen nachgefittet, Maschinerie k463/k466 unverändert) für
P = ε(c₁K₂ + c₂e₂) bei kleinem ε (10⁻⁴…10⁻²). Daraus die komplexen Koeffizienten α, β in U_e3 ≈ ε(αc₁ + βc₂) + O(ε²), durch lineare Extrapolation.
- A1: Verhältnis |β|/|α|.
- A2: relative Phase arg(β/α). Bei 90° addieren sich die Beiträge quadratisch, sonst gibt es einen Kreuzterm.
- Zusätzlich die drei Basisrichtungen K₊, K₁, K₂ einzeln.

**Teil B (blind): κ*(a).** Exakt im vollen Modell: κ*(a) mit sin²θ₁₃(κ*, a) = sin²θ₁₃ von H207 (a = 0, κ = tan x·|K-2|), für a = −30° und −27,73°.
Verglichen wird mit Regel (iii): Verhältnis κ*/κ_iii.

**Teil C (blind in den Zahlen): Modellwerte** bei a = −30° und −27,73° mit Regel (iv), κ = κ*(a). θ₁₃ ist dort per Konstruktion gleich dem H207-Wert.
Berichtet werden θ₁₂, θ₂₃, δ_CP, J, m_ββ (beide Lesarten).

**Kriterien:**
- **trägt** (Regel (iii) hergeleitet als „H207 gilt für den θ₁₃-tragenden Anteil“): |β|/|α| < 0,05 **und** |κ*/κ_iii − 1| < 1 %.
- **trägt teilweise:** |κ*/κ_iii − 1| < 1 %, aber |β|/|α| ≥ 0,05. Dann nähert (iii) „θ₁₃ fest“ an, ist aber nicht strukturell; die eigentliche Regel
  wäre (iv) „θ₁₃ bleibt beim H207-Wert“.
- **widerlegt:** |κ*/κ_iii − 1| ≥ 3 %. Dazwischen (1–3 %) ebenfalls „trägt teilweise“, Zusatz „grob“.

**Erwartung vorab:** trägt teilweise. Aus den H250-Zahlen schätze ich κ*/κ_iii ≈ 0,995; ob e₂ in erster Ordnung blind ist, weiß ich nicht.

**Zufallskontrolle:** 200 zufällige Richtungen in der Ebene ⊥ K₂ innerhalb des ganzen rein geladenen Raums G (6-dim, H246). Verglichen wird die Verteilung von
|β|/|α| mit dem Wert für e₂, um zu sehen, ob e₂ besonders θ₁₃-blind ist.

## Werkzeuge
Python `k469_test_h252.py` → `k469_out.txt`; Wolfram `k469b_gegenprobe.wl` → `k469b_out.txt`: eigener Massenfit wie k466b; erste Ordnung durch
numerische Ableitung bei zwei kleinen ε; κ* bei a = −30° mit FindRoot. Qiskit und HDL nicht einschlägig.

## Gesetzt
Alles aus H173, H205–H207, H246, H249–H251 (Ein-Feld-Form, Brannen-Spektrum, G_anti, Anker); x = φ gemessen. OP4 bleibt offen.
