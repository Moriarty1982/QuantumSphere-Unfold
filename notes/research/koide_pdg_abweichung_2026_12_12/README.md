# Koide mit PDG-Massen: Abweichung von 2/3 und ihr Grund (Erkundung, 12.12.2026)

Auftrag des Autors (12.12.2026): Koide mit den konkreten PDG-Massen nachrechnen, die kleine
Abweichung von 2/3 untersuchen und festhalten; dann nach einem Grund für die Abweichung suchen.
Art: Erkundung, Rechnung und Einordnung, keine H-Nummer. Seed-Liste unverändert (6 Zahlen, 1 Bit,
8 Setzungen). Betroffener Eintrag: Z2 (K = ⅔). Status des Rückwärtsschlusses: **rückwärts bestimmt**,
nicht hergeleitet.

## 1. Koide mit PDG-Massen (MeV, PDG 2024)

m_e = 0,51099895000 ± 2,2·10⁻⁹, m_μ = 105,6583755 ± 2,3·10⁻⁶, m_τ = 1776,86 ± 0,12.

K = (m_e + m_μ + m_τ) / (√m_e + √m_μ + √m_τ)² = **0,6666605115**

2/3 = 0,6666666667; Abweichung **−6,16·10⁻⁶ absolut, −9,2·10⁻⁶ relativ** (≈ 1 Teil in 10⁵).

## 2. Grund der Abweichung: Messunsicherheit der τ-Masse

Partielle Ableitungen (je MeV): ∂K/∂m_e = −1,72·10⁻², ∂K/∂m_μ = −8,66·10⁻⁴, ∂K/∂m_τ = +5,65·10⁻⁵.
Propagierte Unsicherheit: σ_K = √(Σ (∂K/∂m_i · σ_i)²) = **6,77·10⁻⁶** — allein getragen von
σ(m_τ) = 0,12 MeV (Beitrag 6,77·10⁻⁶; e und μ vernachlässigbar).

**Die Abweichung von 2/3 beträgt 0,91 σ_K** — liegt also vollständig innerhalb der Messunsicherheit
der τ-Masse. Kein neuer Effekt nötig.

## 3. Modell-Lesart (rückwärts)

Modell-Parametrisierung K = 1/(3 cos²θ) (H471/H582): K_PDG = 0,6666605115 ↦ **θ = 44,999735°**,
also **0,95 arcsec neben dem 45°-Strahl**. Rückwärts gelesen: die gemessenen Massen zeigen auf die
strukturelle 45°-Stelle (faire Kernbedingung b_S = 0, H380; J_B = i·z̄-45°-Spiegelung, H385;
H386: S1 + Vorzeichen ⇒ K = ⅔ exakt bei θ = 45°). Damit ist K = ⅔ im Modell keine angepasste
Zahl mehr, sondern der Wert der 45°-Geometrie — vorausgesetzt, das Vorzeichen/der Kanal ist
gesetzt (offene Weggabel H388/H389, OP3 offen).

## 4. Literatur-Hinweis (RG-Running)

Unter Standardmodell-Renormierungsgruppen-Lauf erreicht der Koide-Wert bei hohen Skalen
(≈ 280 TeV) exakt 2/3 (Koide-Running, Literatur 2025). Die kleine Abweichung auf
Leptonen-Massenskala ist damit konsistent mit laufender Korrektur, nicht mit neuer Physik.

## 5. Status

- K = ⅔ bleibt gesetztes Bit Z2; die PDG-Abweichung ist 0,91 σ (Messfehler m_τ), der
  Rückwärtsschluss auf θ ≈ 45° ist rückwärts bestimmt.
- Seed-Liste unverändert (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert, OP3 offen.
- Nichts rückwärts als Herleitung darstellen (AGENTS-Regel); Vorwärts-Vorhersagen bleiben
  H96 (Ω_M = β_sym² gegen DESI DR2).

## 6. Ergänzung (12.12.2026): weitere aktuelle Messdaten an anderen Stellen

Daten: NuFIT 6.1 (Nov 2025): s12 = 0,308 ± 0,0066, s13 = 0,02248 ± 0,00057, s23 = 0,470 ± 0,0155;
DESI DR2: Ω_m = 0,2970 ± 0,0075, Σm_ν < 0,062 eV (95 %); PDG 2026: m_W = 80,369 ± 0,013 GeV,
m_τ = 1776,86 ± 0,12 MeV.

- **H9-s12 (scharfe β_sym-Vorhersage):** Modell s12 = β²/cos²θ₁₃ = 0,30862 ± 0,00018;
  NuFIT 6.1 = 0,308 ± 0,0066 → **−0,09 σ**. Implizites β daraus: 0,5487 ± 0,0060 (schwach, 30×
  schwächer als m_W für β).
- **H112-Gleichung (parameterfrei, β fällt heraus):** s12·cos²θ₁₃ = 0,30108 ± 0,0065 vs.
  DESI Ω_m = 0,2970 ± 0,0075 → **+0,41 σ**. Die strukturelle Gleichheit hält mit aktuellen Daten.
- **H15-mW:** Modell 80,3615 ± 0,0018 GeV vs. PDG 80,369 ± 0,013 → +0,58 σ. β-Anker Nummer 1.
- **m_τ:** PDG vs. Koide-exakt (1776,969): −0,91 σ; vs. H102-Lesart (1777,134): −2,28 σ —
  die H102-Lesart bleibt der einzige Ausreißer (bekannt aus k526).
- **Neutrino-Summe (H227, schärft K/Mischung, nicht β):** Modell 59,30 ± 0,24 meV = 0,0593 eV;
  DESI DR2+CMB: < 0,062 eV (95 %) → konsistent, aber der Bound nähert sich (Faktor 1,05);
  ein Bound < 0,059 eV würde refuten.
- **s23 (H46-Fenster):** NuFIT 0,470 vs. Modell 0,49449 → −1,58 σ; bekannter struktureller Rest
  (Elastizität gegen β ≤ 0,013), kein β-Test.

**Fazit:** Die neuen Daten schärfen an anderen Stellen die Struktur (H112 hält parameterfrei
bei 0,4 σ, H9-s12 bei 0,1 σ, Neutrino-Summe nähert sich der Refutationsschwelle), aber die
Trennung Register-β (0,5494056) vs. ½ ln 3 (0,5493061) bleibt mit heutiger Daten bei ~1,6 σ und
wird allein von der Frage entschieden, welcher Massen-Brücke (H15 vs. H102) man vertraut —
dafür braucht es eine unabhängige Brücke mit σ_β ≲ 3·10⁻⁵ (z. B. m_W vom FCC-ee).

## 7. Intervall-Seed: mathematische Notation (Ergänzung des Autors, 12.12.2026)

Annahme des Autors (zum Weiterrechnen): beide Registerarten für β_sym zulässig, als untere und
obere Schranke eines Zufalls. Drei Einkleidungen:

1. **Intervallarithmetik:** $\beta_{\rm sym} = [\beta^-, \beta^+] = [\tfrac12\ln 3,\ 0{,}5494056410] =
   [0{,}5493061443,\ 0{,}5494056410]$. Für monotone $g$ (β > 0): $g([\beta^-,\beta^+]) =
   [g(\beta^-), g(\beta^+)]$. Konkret: Ω_M = β² = [0,3017372402, 0,3018465584];
   γ_L = (1+β²)/(1−β²) = [1,8642512750, 1,8646997647]; 2α = 2 arctan β =
   [57,560525°, 57,569284°]. Register-Format: `{"kind": "interval", "low": "0.5493061443",
   "high": "0.5494056410"}` (Vorbild H227-m-betabeta); Seed-Liste bleibt (6, 1, 8).
2. **Zufallsvariable:** $\beta_{\rm sym} \sim U[\beta^-, \beta^+]$: E = μ = 0,5493558927,
   Var = (β⁺−β⁻)²/12 = 8,25·10⁻¹⁰, σ = 2,87·10⁻⁵. Propagation in Vorhersage y = f(β_sym):
   Var(y) ≈ f′(μ)²·Var(β_sym); intervallwertig y ∈ [f(β⁻), f(β⁺)]. Test: Daten x ± σ gegen
   Intervall, erfüllt wenn Abstand ≤ kσ. H96 bekäme intrinsisches σ(Ω_M) ≈ 3,2·10⁻⁵.
3. **Unpräzise Wahrscheinlichkeit (ohne Verteilungsannahme):** Aussagen gelten ∀β ∈ [β⁻, β⁺];
   untere/obere Schranke E̠[f] = f(β⁻), Ē[f] = f(β⁺) (Endpunkte wegen Monotonie).

Konsequenz heute: Intervallbreite in jeder Register-Zeile klein gegen Daten-σ (m_W-Spreizung
≈ 7,1 MeV vs. σ(m_W) = 13 MeV; Ω_M-Breite 1,1·10⁻⁴ vs. σ(Ω_m) = 7,5·10⁻³). Erst FCC-ee-m_W
(±1 MeV) würde die Schranke auflösen. Status: Interpretation/Erkundung, nichts hergeleitet.

## 8. Intervall-Seed als Spin-Gleichung (Ergänzung des Autors, 12.12.2026)

Klassisch (exakt, in Lean formalisiert in `formal/QSFormal/Zaehlung.lean`):
$\Delta J_x\,\Delta J_y \ge \tfrac12\,|\langle J_z\rangle|$ (Robertson; Gleichheit genau für $|m|=j$).

Mit Intervall-Seed — Koeffizient der Schranke intervallwertig statt fest ½:
$\Delta J_x\,\Delta J_y \ge \beta_{\rm sym}\,|\langle J_z\rangle|$,
$\beta_{\rm sym}\in[\beta_-,\beta_+]=[\tfrac12\ln 3,\;0{,}5494056410]$,
als Intervall-Aussage $\Delta J_x\,\Delta J_y \ge [0{,}5493061443,\;0{,}5494056410]\cdot|\langle J_z\rangle|$.

Auf dem Kern-Dublett (Pauli, $J_i=\sigma_i/2$, ħ=1; Bloch-Kugel = Field-Sphere von r70.1 mit
$(b_C,b_S,b_3)=(\langle\sigma_x\rangle,\langle\sigma_z\rangle,|\langle\sigma_y\rangle|)$):
$\Delta\sigma_x\,\Delta\sigma_y \ge 2\,\beta_{\rm sym}\,|\langle\sigma_z\rangle|$,
$2\beta_{\rm sym}\in[1{,}0986122887,\;1{,}0988112820]$.

Konkrete Zahlen (Spin-½ am Pol, $|\langle J_z\rangle|=\tfrac12$): Schranke
$\beta_{\rm sym}/2 \in [0{,}2746531,\;0{,}2747028]$ statt klassisch $\tfrac14 = 0{,}25$ —
Lift ~10 %, intrinsisches $\sigma = 2{,}87\cdot10^{-5}\cdot\tfrac12 = 1{,}4\cdot10^{-5}$.

In Lean: `hβ : β ∈ Set.Icc ((1/2) * Real.log 3) 0.5494056410` und
`∀ β ∈ [β₋, β₊]: ΔJx * ΔJy ≥ β * |⟨Jz⟩|`.

Einordnung: Unschärfe-Lift-Lesart (Minimum ½ → β_sym, GUP-artig). Im Modell selbst wird β_sym
über Ω_M = β_sym² gelesen; die Spin-Ungleichung wäre eine alternative Lesart, kein
Register-Eintrag. Status: Erkundung, nichts hergeleitet.
