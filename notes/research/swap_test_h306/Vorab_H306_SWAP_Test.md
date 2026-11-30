# Vorab-Notiz H306: Hypothese gegen Messung mit einem Prüf-Qubit (SWAP-Test und Paritätsvergleich)

**Stand:** 30.11.2026, vor der Rechnung festgelegt. **Nicht blind:** Die Schaltungsidentitäten (H306a, H306b) stehen analytisch fest,
und die Abstände der Registerzeilen zu den Daten sind aus r80/k526 bekannt (sin²θ₁₂ +0,07σ, sin²θ₁₃ −1,22σ, sin²θ₂₃ +1,44σ).
Die Rechnung ist eine Erkundung der Prüf-Schaltung, kein Test des Modells. Anlass: Marc, 30.11.2026 10:22 (MEZ): „drei q-bits … in
das erste geben wir den zustand wie er ist z.b. durch messungen. in den zweiten geben wir unsere hypothetischen werte, der dritte … in
einer art xor. auslesen würden wir dann den xor kern“; Freigabe „ja“ 10:24.

## Vorwissen geprüft
- `notes/research/qam_hc_flaechenquantum_2026_11_07.md` (Z. 693): Projektor auf den symmetrischen Unterraum mit einer Referenzkopie
  = symmetrischer Ausgang des Swap-Tests (Akzeptanz 1/(k+1) bei orthogonalem Index). Nur als Randbemerkung, keine Anwendung auf Daten.
- `analysis/OP5_QAM_Residual_Lift.tex` (Z. 4939): „linear-swap test“ ist dort ein anderer Begriff (Vertauschung von Termen), kein
  Quanten-SWAP-Test.
- `qam/examples/coprocessor/stufe2/` (QTape): rechnet auf symmetrischen Bändern (Spin j = k/2) mit `ADD`, `DROP`, `ROT`, `MEASURE`;
  ein kontrollierter Tausch zweier getrennter Register ist dort kein Befehl. Der Coprozessor ruht (Marc, 28.11.); er wird nicht
  angefasst. Die Schaltung läuft daher in Qiskit (Statevector, Stichprobe mit festem Startwert) mit eigener Numpy-Gegenrechnung.
- Register v5.7.0 (`qam/recipes/data/register_v5_7_0.json`), Zeilen Full-s12/s13/s23/delta (H261/H263, r80): 0,30405; 0,02180;
  0,49449; |δ| = 101,5° (mit H125: 258,5°). Daten wie in k526 (`notes/research/abhaengigkeitsnetz_k526/k526_netz_pruefen.py`):
  JUNO 2026 sin²θ₁₂ = 0,3036 ± 0,0064; NuFIT 6.1 sin²θ₁₃ = 0,02248 ± 0,00056, sin²θ₂₃ = 0,470 ± 0,017; δ_CP = 212° ± 34° (wie k447).
- Wiki Gesamtbild: berührt nur die Prüfwerkzeuge (QAM), keine These T1–T15 inhaltlich.

## Aufbau (Skript `k530_swap_test.py`, Ausgabe `k530_out.txt`; Gegenprobe `k530b_gegenprobe.wl`, `k530b_out.txt`)
1. **SWAP-Test:** Prüf-Qubit c in |+⟩, kontrollierter Tausch (Fredkin) der Register A (Messung) und B (Hypothese), Hadamard auf c,
   Messung von c. Identität: P(c = 0) = ½ + ½ F mit F = |⟨A|B⟩|².
2. **Paritätsvergleich** (Marcs „XOR“ wörtlich): CNOT A→c, CNOT B→c, Messung von c. Für Produktzustände gilt
   P(c = 1) = p_A(1 − p_B) + p_B(1 − p_A), p = Gewicht von |1⟩; Phasen gehen nicht ein.
3. **Kodierung der Mischung:** Zeile α der PMNS-Matrix als Zustand |ψ_α⟩ = Σᵢ √|U_αi|² |i⟩ (Qutrit in 2 Qubits). Die Beträge sind
   unabhängig von der Phasenwahl; F_α = (Σᵢ √(P_pred P_meas))² ist das Quadrat des Bhattacharyya-Koeffizienten. Dazu die ganze Matrix
   als 9-dimensionaler Zustand (1/√3) Σ_{α,i} |U_αi| |α⟩|i⟩ (4 + 4 Qubits + Prüf-Qubit). Einzelwinkel θ₁₂ als ein Qubit
   (cos θ|0⟩ + sin θ|1⟩, drei Qubits wie in Marcs Bild).
4. **Fehlerband:** Abstand D = 1 − F. Streuung der Daten: 2·10⁵ Ziehungen der Messgrößen (Gauß, festgelegter Startwert 20261130),
   D_Streu = D(Ziehung, Mittelwert). Kennzahl q = Anteil der Ziehungen mit D_Streu ≤ D_Register. Schussrauschen des Prüf-Qubits:
   σ_D = 2√(P₀(1 − P₀)/N); nötige Schusszahl, damit σ_D ≤ D/3.
5. **Diskrete Bits mit Paritätsvergleich:** Oktant von θ₂₃ (unten/oben), Vorzeichen von sin δ (H125), Massenordnung (NO, H227). Das
   Mess-Qubit trägt die Wahrscheinlichkeit aus der Gauß-Näherung bzw. der Daten-Präferenz.

## Hypothesen und Kriterien
- **H306a (Schaltung):** Für 200 Zufallspaare (Qubit, Qutrit in 2 Qubits, 9-dimensional in 4 Qubits) weicht P₀ aus dem Qiskit-
  Statevector von ½ + ½|⟨A|B⟩|² um höchstens 1·10⁻¹² ab. Sonst ist die Schaltung falsch aufgebaut.
- **H306b (Parität):** Für 200 Zufallspaare von Produkt-Qubits gilt die Formel aus 2. bis 1·10⁻¹²; für |+⟩, |+⟩ gibt der
  Paritätsvergleich P(1) = ½, der SWAP-Test P₀ = 1 (zeigt: XOR vergleicht nur Gewichte, nicht Zustände).
- **H306c (Anwendung, nicht blind):** Für jede PMNS-Zeile und die ganze Matrix gilt q ≤ 0,9973 („verträglich“ im Sinn von 3σ).
  Ist ein q größer: „Spannung“ für diese Kodierung.
- **Kontrolle:** F aus Qiskit gegen direkte Rechnung ≤ 1·10⁻¹²; Stichprobe (N = 10⁶ Schüsse, Startwert fest) innerhalb 4 σ_Schuss.
  Wolfram-Gegenprobe: P₀-Identität symbolisch für ein Qubit, F der Zeilen bis 1·10⁻¹⁰.

## Folge, vorab festgelegt
- H306a/b bestätigt: Die Prüf-Schaltung ist als einheitliches Werkzeug brauchbar. Es ist **kein Rechenvorteil**: F lässt sich
  klassisch direkt ausrechnen; die Schaltung liest dieselbe Zahl über ein Qubit aus.
- H306c sagt nichts Neues über das Modell: Die Beträge |U_αi| hängen nur über cos δ an δ, das Vorzeichen (101,5° vs 258,5°) ist
  unsichtbar; F gewichtet alle Einträge gleich und kennt die Messfehler nicht. Das Register wird nicht geändert.
