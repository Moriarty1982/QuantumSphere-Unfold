# Vorab-Notiz H357 (k585): Folgt die Ordnung der Neutrinomassen aus den übrigen Einträgen der Seed-Liste?

Stand 02.12.2026, vor der Rechnung. Anlass: Autor, 02.12.2026 („ja“ zum Vorschlag, zuerst das Bit Ordnung zu prüfen). Erster Test nach der
Regel „Seed-Liste als Maßstab“. **Eintrag, den der Test senken könnte: B3 (Ordnung der Neutrinomassen).** Wörterbuch: Register-Modell k525.

## Vorwissen geprüft

- H227 (`massen_bilanz_h227/`): Massen 0,379 / 8,81 / 50,11 meV „normale Ordnung“; in der Bilanz steht „Zweig/normale Ordnung (H222)“ unter gesetzt.
- H213 d (`versatz_spannung_h213/k426_out.txt`): bei K = ⅔ trifft die normale Ordnung R nur bei δ_ν = 0,4802 und dem Spiegelbild 1,6142;
  die invertierte Ordnung nur bei δ_ν ≈ π/3 ± 0,0053, das ist 16 σ vom Versatz der Leptonen.
- H222 (`zweigwahl_skalenfrei_h222/`): Zweig π/6 − φ statt π/6 + φ über das Vorzeichen von cos 3δ gewählt, Vorzeichen gesetzt.
- H173 (`mischung_h173/`): N̂ wird aus den Brannen-Wurzeln gebaut; Spalten nach dem Betrag der Eigenwerte sortiert.
- `blind_test_search_2026_11_15/README.md`: mit positiven Wurzeln ist K = ⅔ für Neutrinos nicht erreichbar; die leichteste Wurzel ist negativ.
- H347: Ordnung als Bit B3 geführt, „bis das geprüft ist“.

Damit ist ein Teil nicht blind: Am Punkt π/6 − φ ist das Spektrum normal geordnet (bekannt). Offen ist, ob das eine Folge der anderen
Einträge ist oder eine eigene Wahl.

## Aufbau

Wurzeln r_k = 1 + √(6K − 2)·cos(δ + 2πk/3), Massen m_k ∝ r_k², nach Größe sortiert m₁ ≤ m₂ ≤ m₃. „Normal“ heißt
m₂² − m₁² < m₃² − m₂² (das enge Paar ist das leichte), „invertiert“ das Gegenteil. Physikalisch gehört dazu, dass der Zustand mit dem
kleinsten Elektron-Anteil (|U_e3|²) der abgesetzte Zustand ist.

- **Teil A (Spektrum):** Ordnung als Funktion von δ bei K = ⅔ auf dem ganzen Kreis; Grenzen δ*, an denen sie wechselt (exakt, Wolfram).
  Ordnung an den vier Punkten π/6 ± φ (Re-Baum) und π/12 ± φ (Im-Baum, Sektortausch). Abstand der nächsten Grenze vom Re-Baum in
  Einheiten von φ. Dazu: Bereich von K, in dem π/6 − φ normal bleibt.
- **Teil B (Zuordnung):** Sind die Eigenwerte von N̂(δ_ν, s_b, K) genau die Brannen-Wurzeln, für beide s_b? Dann ist die Zuordnung
  Spalte ↔ Masse keine eigene Wahl.
- **Teil C (physikalische Ordnung):** Für den Registerpunkt und alle Bit-Kombinationen, die in H347 beide Winkel exakt treffen
  (8 Kombinationen), prüfen, ob die Spalte mit dem kleinsten Elektron-Anteil zur größten Masse gehört und das enge Paar das leichte ist.
- **Teil D (was vorausgesetzt bleibt):** aufschreiben, welche Einträge der Seed-Liste in die Folgerung eingehen.

## Kriterien, vorab festgelegt

- K1: Alle vier Punkte π/6 ± φ, π/12 ± φ sind normal geordnet, und die nächste Grenze δ* liegt mindestens 3 φ vom Re-Baum π/6 entfernt.
  (Am Punkt π/6 − φ nicht blind; die Lage von δ* und die anderen drei Punkte sind nicht vorab gerechnet.)
- K2: Eigenwerte von N̂ = Brannen-Wurzeln, Rest unter 10⁻¹², für s_b = ±1.
- K3: In allen 9 Fällen aus Teil C gehört der kleinste Elektron-Anteil zur größten Masse, und das enge Paar ist das leichte.

## Folge, vorab festgelegt

- **trägt:** K1, K2, K3 erfüllt. Dann folgt die Ordnung aus Z2 (K), Z3 (φ) und S3 (Bäume mit Versatz) zusammen mit dem Bau von N̂; B3 wird
  aus der Seed-Liste gestrichen (3 → 2 Bits).
- **trägt teilweise:** die Ordnung folgt nur mit einer weiteren Wahl, die nicht in der Liste steht (zum Beispiel Vorzeichen des Versatzes
  oder Sektor); dann wird B3 durch diese Wahl ersetzt, die Zahl bleibt gleich.
- **widerlegt:** innerhalb der Bäume mit Versatz ±φ ist eine invertierte Ordnung erreichbar, oder die Zuordnung Spalte ↔ Masse ist frei;
  B3 bleibt.

Grenzen: Die Messung hat die Ordnung noch nicht entschieden; der Test sagt nur, ob das Modell eine Wahl hat. Register unverändert.
Werkzeuge: Python (k525-Modell) für B und C, Wolfram exakt für die Grenzen in A; Qiskit nicht geeignet (keine Schaltung).
