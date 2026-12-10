# Vorab k808 — SymPy-Gegenprobe der B-Stationarität (k806 L3): Sägezahn-Kaskade

**Datum:** 10.12.2026 · **Runde:** v5-r71 (Punkt 125) · **Freie Nummer:** k808
**Anlass:** k807 hat die k800–k806-Konstanten implementierungsunabhängig
bestätigt (23/23 PASS); ausgeschlossener Umfang war die L3-Stationarität.
k808 holt sie als SymPy-Gegenprobe nach (vom Nutzer per „weiter" veranlasst,
Anschluss an k807).

## Umfang (k808 — Kaskaden-Stationarität, nicht blind)

Maschine unverändert (k771/k804, wie k807): Leiter ω_n = 4/(n + τ₀/π),
τ₀/π = −0.719562, m = cosh 2η, Paar-Maschine 2×2 geschlossen, Gates offen
⟺ x = ε(n+τ)/4 ≤ m (x < 1: ab η = 0 offen — k807-Berichtigung 1).

**Kaskaden-Definitionen (k806 L3, exakt übernommen):**
- Eintrittspunkte η_e(n) = ½acosh(ε(n+τ)/4) für x ≥ 1 (sonst Eintritt bei
  η = −1, d. h. ab Anfang offen).
- Spaltensumme ColSum(n) = E_W(η_e(n)⁺) = Σ_{k=1..n} pair_eint(ω_k, η_e(n), ε)
  — genau die offene Menge {1..n} am Eintrittspunkt n (exakte Auswertung,
  kein ±δ-Sampling — methodischer Unterschied zu k806).
- Auf(n) = E_W(η_e(n+1)⁻) − E_W(η_e(n)⁺) = ColSum(n+1) − T[n+1][n+1] − ColSum(n)
  mit T[k][n] = pair_eint(ω_k, η_e(n), ε).
- Ab(n) = E_W(η_e(n+1)⁺) − E_W(η_e(n+1)⁻) = T[n+1][n+1] — **analytisch**:
  Ab(n) = (√(ω² + M²) − (ω + M))/2 mit M = ε/ω (an der Schwelle gilt
  ω·M = ε, also λ₋ = 0).
- B(n) = Auf(n)/|Ab(n)|; Stationarität ⟺ B ≈ 1.

**Prüfungen (alle vorab fixiert, k806-Protokollwerte):**
- C0 Symbolische Identität an der Schwelle: (ω² − m²)² + 4ε² = (ω² + m²)²
  für m = ε/ω (sympy.simplify → 0); numerisch T[n+1][n+1] = Ab analytisch
  für Stichproben (n+1 ∈ {9, 15, 61, 120} bei ε=½; {5, 8, 61, 120} bei ε=1),
  |diff| < 10⁻⁴⁰.
- C1 Eintrittspunkte: η_e(9, ½) = 0.132007, η_e(120, ½) = 1.69703,
  η_e(5, 1) = 0.186152, η_e(120, 1) = 2.04402 (tol 5·10⁻⁷).
- C2 Ziel-Intervalle: B(15, ½) = 0.943823, B(8, 1) = 0.926739 (tol 5·10⁻⁷).
- C3 B-Profil ε=½: B(9) = 0.867586 (5·10⁻⁷); B(22) = 0.9746, B(35) = 0.9932,
  B(48) = 0.9988, B(61) = 1.001, B(74) = 1.002, B(87) = 1.002,
  B(100) = 1.002, B(113) = 1.002 (je 5·10⁻⁵, 4-stellige Notierung).
- C4 B-Profil ε=1: B(5) = 0.820296 (5·10⁻⁷); B(19) = 0.994, B(33) = 1.004,
  B(47) = 1.005, B(61) = 1.005, B(75) = 1.005, B(89) = 1.004,
  B(103) = 1.004, B(117) = 1.003 (je 5·10⁻⁵).
- C5 Statistik: ε=½ über n = 9..119: min = 0.867586, max = 1.00234,
  Mittel = 0.991307; ε=1 über n = 5..119: min = 0.820296, max = 1.0051,
  Mittel = 0.99693 (tol 5·10⁻⁷; max ε=1 5-stellig: 5·10⁻⁶).

## Methode

SymPy, dps 50 (Abstand zu k806: dps 30 + ±δ-Sampling an den Eintrittspunkten).
Keine Imports aus k806/k807-Skripten; Definitionen oben aus der Dokumentation
nachgeschrieben. Protokoll: `run/k808_out.txt`.

## Ressourcen

RAM-Check vor dem Lauf (PowerShell FreePhysicalMemory); Rechenlast moderat
(zwei Spalten-Trichter n ≤ 120, dps 50, kein nroots nötig).

## Erwartung / Falsifizierbarkeit

Erwartet: alle Prüfungen PASS — damit wäre auch L3 (B-Profil, asymptotische
Stationarität B → 1.002–1.005, Füllzustand am Ziel B < 1)
implementierungsunabhängig bestätigt. Ein FAIL wäre ein echter Befund
(Ursachenanalyse, keine Toleranz-Anpassung).
