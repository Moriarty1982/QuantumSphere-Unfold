# Vorab k807 — SymPy-Gegenprobe der k800–k806-Konstanten (unabhängige zweite Implementierung)

**Datum:** 10.12.2026 · **Runde:** v5-r70 (Punkt 124) · **Freie Nummer:** k807
**Anlass:** Die gemerkten Wolfram-Gegenproben (η-Konstanten, Deckel-Hierarchie,
k806-Werte) sind blockiert: Wolfram liefert überall nur 15.0/1.14.0 (Host,
Docker, Hub, Account-Download), dessen Legacy-Auth-Flow an der abgeschalteten
API hängt (Diagnose: `tools/wolfram-mcp/README.md`). Die Werkzeugwahl fällt
daher auf **SymPy** (AGENTS: Werkzeugwahl bei Ausfall dokumentieren) — mit dem
Vorteil, dass die Gegenprobe jetzt **symbolisch** ist und die Eigenwerte über
charakteristische Polynome statt über mp.eigsy/jacobi laufen: ein echter
Implementierungswechsel, nicht nur ein zweites Aufrufen desselben Harness.

## Umfang (k807 Stufe 1 — Konstanten und geschlossene Formeln + Leiter)

Nicht-Blind-Prinzip: alle zu prüfenden Werte sind vorab fixiert; Toleranz
abs. < 5·10⁻⁷ gegen 7-stellige Doku-Werte, < 10⁻⁹ wo die Doku mehr Stellen
nennt.

**Maschine (dokumentiert, unverändert):** η_t = 0.617530; τ₀/π = −0.719562;
Leiter ω_n = 4/(n + τ₀/π), n = 1…120; m(η) = cosh 2η; Paar-Maschine (k771
Var a, 2×2): K = [[ω², ε],[ε, m²]], λ± = (s ± d)/2, s = ω² + m²,
d = √((ω² − m²)² + 4ε²), E_int = ½(√λ₊ + √λ₋) − ½(ω + m); Eintritt
om·M = ε, η_entry = ½acosh(ε(n+τ)/4) für ε(n+τ)/4 ≥ 1; E_W = Σ über offene
Gates; Var b (3×3): K = [[m², ε, ε],[ε, 1, 0],[ε, 0, v]], v = 2 sinh 2η,
E = ½ Σ√λ_i, bare k804 = ½(1+1+v), bare k771 = ½(m + 1 + √v), Gültigkeit
det = v(m² − ε²) − ε² > 0.

**Prüfungen:**
- P1 Konstanten: cosh 2η_t = γ_L = 1.8647011; sinh 2η_t = 1.5738837584;
  sech 2η_t = x_t = 0.5362789862; H74 = ½ sinh² 2η_t = 1.2385550.
- P2 Var-b-Grenze ε*_b = √(2 sinh 2η_t · cosh² 2η_t / (2 sinh 2η_t + 1)) =
  1.6244388 (und symbolisch aus det = 0 hergeleitet, nicht nur eingesetzt).
- P3 Freigabegrenze η_min(ε) = ½ asinh(√(2ε)): ε = ½ → 0.44069; ε = 1 → 0.57311.
- P4 bare-Slope-Differenz k804 − k771 am Ziel = 1.1045058492 — **symbolisch
  differenziert** (sympy.diff), nicht numerisch.
- P5 Paar-Maschine (ω = 1, ε = 1): E_int′(η_t) = 0.3031149 (Doku k771:
  0.303185 — Abstand erklären).
- P6 Leiter: E_W′(η_t) für ε = ½ → 2.3130206 und ε = 1 → 3.0112168.
- P7 Var-b: E_tot′(η_t, ε = ½/1) in beiden bare-Konventionen:
  k804-as-coded +1.2674/+2.2098; k771-getreu +2.3719/+3.3143. Eigenwerte der
  3×3 über charakteristisches Polynom (sympy), NICHT über eigsy.
- P8 Hierarchie am Ziel: H74 < ε*_b < γ_L (rechnerisch bestätigen).

**Ausgeschlossener Umfang:** B-Stationarität der Kaskade (k806 L3) —
Simulationskaskade, keine geschlossene Formel; bleibt dokumentiert und wird
ggf. in k808 als eigene Runde gefahren.

## Methode

SymPy (Symbolik: diff, solve für det = 0) + sympy-eigenes mpmath, dps 50
(Höher als der k806-Stand 30 — ein weiterer unabhängiger Abstand). Keine
Imports aus k806/k804-Skripten; Definitionen oben aus der Dokumentation
nachgeschrieben. Protokoll: `run/k807_out.txt`.

## Ressourcen

RAM-Check vor dem Lauf: 11,8/31,1 GB frei (gemessen 10.12.2026) — grün;
Rechenlast gering (Summen bis n = 120, dps 50).

## Erwartung / Falsifizierbarkeit

Erwartet: alle Prüfungen PASS. Ein FAIL wäre ein echter Befund: Abweichung
zwischen mpmath-Harness (dps 30, eigsy) und SymPy-Kette (dps 50, Cardano/
nroots) — dann Ursachenanalyse, keine Anpassung der Toleranzen.
