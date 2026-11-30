# Vorab-Notiz H307: Kodierung in Einheiten der Messfehler, damit das Prüf-Qubit ein χ² ausliest

**Stand:** 30.11.2026, vor der Rechnung festgelegt. **Nicht blind:** Die Einzelabstände der Registerzeilen sind bekannt (H306, r80).
Erkundung der Kodierung, kein Modelltest. Anlass: Marc, 30.11.2026 10:31 (MEZ), „mach das“ auf den Vorschlag aus H306
(Kodierung so, dass 1 − F direkt ein χ² wird).

## Vorwissen geprüft
- H306 (`Ergebnis_H306_SWAP_Test.md`, k530): Kodierung √|U_αi|² gibt 1 − F ≈ ¼ Σ (ΔP)²/P, gewichtet mit P statt mit der Messvarianz;
  das Vorzeichen von δ ist unsichtbar.
- Datenwerte wie H306 (JUNO 2026, NuFIT 6.1, δ 212° ± 34° wie k447); Register Full-s12/s13/s23/delta (r80). Keine Korrelationen
  im Bestand geführt; die Kodierung wird für eine Kovarianzmatrix allgemein angegeben, gerechnet ohne Korrelationen.

## Aufbau (Skript `k531_chi2_kodierung.py`, Ausgabe `k531_out.txt`; Gegenprobe `k531b_gegenprobe.wl`, `k531b_out.txt`)
1. Jede Messgröße x_k mit Fehler σ_k wird ein Wellenpaket ψ(x) ∝ exp(−(x − μ)²/(4σ_k²)) (|ψ|² = Gauß mit Breite σ_k). Messung:
   μ = Messwert; Hypothese: μ = Vorhersage, gleiche Breite. Analytisch gilt |⟨ψ_M|ψ_H⟩|² = exp(−Δ²/(4σ²)); für mehrere Größen
   multipliziert sich F, also **χ² = −4 ln F** exakt und 1 − F ≈ χ²/4 für kleine χ². Mit Kovarianz Σ: ψ ∝ exp(−¼(x−μ)ᵀΣ⁻¹(x−μ)),
   F = exp(−¼ ΔᵀΣ⁻¹Δ).
2. Diskretisierung: n Qubits je Größe, 2ⁿ Gitterpunkte über [min − 6σ, max + 6σ]; δ als Winkel mit kürzestem Abstand.
3. SWAP-Test in Qiskit: je Größe n = 6 (13 Qubits); zwei Größen gemeinsam (θ₁₃, θ₂₃) mit n = 4 je Größe (17 Qubits).
4. Register gegen Daten für beide Vorzeichen von δ (101,5° und 258,5°, H125).

## Hypothesen und Kriterien
- **H307a (Kodierung):** Für jede Größe weicht −4 ln F aus dem Qiskit-SWAP-Test um höchstens 1·10⁻⁶ vom direkten χ²-Beitrag
  (Δ/σ)² ab; der gemeinsame Zwei-Größen-Test gibt das Produkt der Einzel-F bis 1·10⁻⁶ relativ.
- **H307b (Anwendung, nicht blind):** Gesamt-χ² (4 Größen) und p-Wert (4 Freiheitsgrade, keine angepassten Größen) für beide
  Vorzeichen; „verträglich“, wenn p ≥ 0,0027.
- **Kontrolle:** Wolfram: Überlappung zweier Gauß-Pakete symbolisch = exp(−Δ²/(4σ²)); χ²-Summen bis 1·10⁻¹⁰.

## Folge, vorab festgelegt
- H307a bestätigt: Das Prüf-Qubit liest mit dieser Kodierung direkt ein χ² aus (−4 ln F). Rechenvorteil weiterhin keiner.
- Das Vorzeichen von δ wird sichtbar, weil δ selbst kodiert ist und nicht nur |U|². Das ist eine Eigenschaft der Kodierung, keine neue
  Aussage über das Modell. Das Register wird nicht geändert; als Test zählen die Kriterien in r80.3.
