# Ergebnis H440 · Schwankungen zweiter Ordnung: binden korrelierte J_B-Sprünge zweier Paare?

Datum 04.12.2026. Vorab: `Vorab_H440.md` (Commit 733f27ef, vor der Rechnung). Rechnung `k670_schwankung_h440.py` → `k670_out.txt` (Python, sympy, Qiskit),
Gegenprobe `k670b_gegenprobe.wl` → `k670b_out.txt` (Wolfram über MCP), Commit ee126b0f. Python und Wolfram stimmen in allen geprüften Größen überein
(Wolfram nur Lint-Hinweis „Global symbols undefined“, keine Nullreste).

## Urteil: trägt teilweise (K1 erfüllt, K2 und K3 verfehlt)

Die Schwankungen zweier J_B-Paare binden: Die Energieverschiebung zweiter Ordnung ist immer negativ, unabhängig von σ (H439), der Hand, der Lage und der Zeitrichtung.
Das offene Vorzeichen aus H439 wird damit für die Energie nicht gebraucht. Eine Kraft entsteht aber erst mit einem Abstandsgesetz der Felder, und das hat der Bestand nicht
(homogene Felder); die Sprungamplitude Γ ist gesetzt. Keine Skala.

## Antwort auf die Frage des Autors
1. **Woran koppeln zwei springende Paare?** Die Wechselwirkungsenergie der überlagerten Felder ist exakt W = 4 p₁·p₂ + 4 s₁s₂ q₁·q₂. Der gemeinsame (J_B-gerade) Teil p gibt
   eine feste Energie, der unterscheidende (J_B-ungerade) Teil q eine Kopplung J = 4 q₁·q₂ zwischen den Sprungzuständen s₁, s₂ (wie zwei gekoppelte Spins).
2. **Binden sie?** Ja. Mit Sprungamplitude Γ ist die Grundenergie −√(J² + 4Γ²), die Verschiebung −J²/(4Γ) + J⁴/(64Γ³) − … ist für jedes J negativ und gerade in J.
   Die Paare springen dabei korreliert (⟨s₁s₂⟩ = −J/√(J² + 4Γ²)). Das ist der Mechanismus der van-der-Waals-Kraft.
3. **Gibt es einen gerichteten Impuls?** Nein. Der Impuls-Kreuzterm ist linear in s₁ und s₂ (S_int = 2s₁ q₁ × p₂ − 2s₂ p₁ × q₂) und hat im Grundzustand den Mittelwert null.
4. **Gibt es eine Kraft und eine Skala?** Nur mit zwei Setzungen. Fällt das Feld eines Paares am Ort des anderen wie r^(−n) ab (gesetzt), zieht die Bindung an, mit Energie
   ∝ −r^(−2n) (bzw. −r^(−4n), wenn beide Felder am anderen Ort wirken). Der Bestand hat kein solches Profil und keine Γ.

## Befunde in Zahlen
- **T1:** W − (4p₁·p₂ + 4s₁s₂ q₁·q₂) = 0 symbolisch (ohne s² = 1). An M gilt |p|² = |q|² = u/4, also J = K = u bei gleicher Lage. Paar 2 um ẑ gedreht: J = K = cos ω;
  um x̂ gedreht: J = K = (1 + x cos ω)/(1 + x), bei ω = π noch 0,536 > 0.
- **T2:** Spektrum {±J, ±√(J² + 4Γ²)}; Qiskit (SparsePauliOp, exakte Diagonalisierung) bei J/Γ = 2: E₀ = −2,828427. Verschiebung ≤ 0 auf J/Γ ∈ [−10, 10],
  E₀(J) − E₀(−J) ≈ 1e-14. ⟨Z₁Z₂⟩: J/Γ = 0,5 → −0,2425; 2 → −0,7071. ⟨Z₁⟩ = ⟨Z₂⟩ = 0, also ⟨S_int⟩ = 0 (|·| < 1e-12). Zeitmittel ⟨Z₁Z₂⟩ aus |00⟩ (t bis 50/Γ):
  0,750 (±2), 0,527 (±0,5), 0,4995 (0,1), gerade in J.
- **T3:** W unter Spiegel, Parität, Zeitumkehr und σ (s ↦ −s für beide) unverändert (max |ΔW| = 0). Zeitumkehr und Parität vertauschen die Rollen von p und q (J ↔ K);
  für M ist J = K, daher ohne Wirkung.
- **T4 (Profil gesetzt):** J ∝ r^(−n) ⇒ E ∝ −r^(−2n), Kraft anziehend ∝ r^(−2n−1); beide Felder am anderen Ort ⇒ E ∝ −r^(−4n). Für |J| ≫ Γ flacht es ab (E₀ → −|J|).
- **T5:** J ist Energiedichte, Γ Energie; dimensionslos ist uV/Γ. Eine absolute Skala bräuchte Γ und das Volumen V, beide nicht im Bestand.

## Kriterien
| | Ergebnis |
|---|---|
| K1 Vorzeichen | **erfüllt:** Verschiebung −J²/(4Γ) + … ≤ 0, unabhängig von σ, Hand, Lage, Zeitrichtung |
| K2 Kraft | **verfehlt:** keine Abstandsabhängigkeit im Bestand; mit gesetztem Profil anziehend |
| K3 Skala | **verfehlt:** Γ und V gesetzt |

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet** (exakt, zwei Werkzeuge): W = 4p₁·p₂ + 4s₁s₂ q₁·q₂; Ising-Kopplung J = 4q₁·q₂ aus dem J_B-ungeraden Teil; Bindung immer negativ; kein mittlerer Impuls.
- **Gesetzt:** Sprungamplitude Γ, Volumen, Abstandsprofil r^(−n) (nur zur Einordnung).
- **Nachträglich (nicht gerechnet, nur Einordnung):** Bei homogenen Feldern ist die Verschiebung eine konstante Energiedichte, also formal vakuumartig (w = −1), aber mit
  negativem Vorzeichen gegenüber J = 0. Für Λ > 0 hätte sie das falsche Vorzeichen, und der Nullpunkt der Energie ist im Bestand nicht festgelegt. Kein Befund, nur ein Hinweis.
- **Nicht blind:** Form von W und das Vorzeichen der Verschiebung (Lehrbuch, Vorab genannt). Blind waren der Impulsteil, die Abhängigkeit von der Lage und die Zahlen.

## Bilanz H436 bis H440 (Strang „Leck M ↔ T“)
H436 widerlegt, H438 widerlegt, H439 trägt teilweise, H440 trägt teilweise. Hergeleitet: Leck = unsichtbare Dualitätsdrehung; Sprung J_B = D plus Umkehr der Bewegung von M,
tauscht Impuls zwischen M und T; erste Ordnung ohne mittlere Kraft; zweite Ordnung bindet mit festem Vorzeichen (σ aus H439 wird für die Energie unnötig). Die offene Wahl
ist gewandert: von „Vorzeichen“ zu „Abstandsprofil und Sprungamplitude Γ“. Beides ist eine Länge bzw. Energie, und eine absolute Einheit hat der Bestand nicht (r56, H283).
Das Ziel (Skala für Λ) bleibt eine gesetzte Eingabe.

## Seed-Liste
Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen). Kein Eintrag fällt weg. σ aus H439 wird für das Vorzeichen der Bindung nicht gebraucht; Γ und Profil werden nicht übernommen.
