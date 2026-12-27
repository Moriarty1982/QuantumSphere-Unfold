# Vorab-Notiz H673: Z3 ≈ γ_W/6 als eigene Behauptung mit Zufallskontrolle (H633-Folge, Kandidat 1)

**Stand:** 27.12.2026, vor der Rechnung festgelegt. **Teilweise blind** — Autor „Kandidat 1“. Nicht blind (lagen im Bestand vor): γ_W = 0,2374758275 (E4, β_W = ½ ln 3, nicht registriert), γ_Z = γ_M = 0,2375329580, Z3 = 0,0395773407, σ_φ = 1,6e-6 (v5-r03; H494: 7,8e-7), H670-Befund d_Z = 7,1785σ, H633-Vorschlag „Z3 ≈ γ_W/6 als eigene Vorab-Behauptung mit Zufallskontrolle prüfen“. Blind ist die Rechnung.

## Vorwissen geprüft

- `notes/research/bindung_phi_e_gamma_m_h633/` (k908): γ_T = ln2/(π√3) = 0,12738402314094803, γ_L(β) = (1+β²)/(1−β²), β_W = ln3/2, γ_W = γ_L(β_W)·γ_T = 0,2374758275 (E4, verletzt die Zählgleichung um 4,7e-4, nicht registriert); x_γ = γ/6; γ* = 6·Z3 = 0,2374640442 (Koide-Punkt).
- H670 (v5-r185): x_Z = γ_M/6 liegt 7,1785σ neben Z3; kein derived Φ_e ersetzt die Bindung.
- H633 Vorab Teil c: Nullmodell 20 000 Zielwerte x gleichverteilt in [0,035; 0,045], Kriterium |z| ≤ 2, acht Vergleiche (4 Lesarten × 2 γ).
- Register v5.16.0 (`qam/recipes/data/register_v5_16_0.json`) für Scan und Zufallskontrolle.
- Frame-Werkzeug-Matrix: Zeile „Zählregeln“ (2.2, belegt) — Zählgleichung Σ_k 2^(1−γ_L·c_k) = 1, c_k = √(k(k+2)/3), k ≤ 1500 (k908); H102-Ablesung in M.

## Aufbau

- γ_T = ln2/(π·√3); γ_L(β) = (1+β²)/(1−β²); β_W = ln3/2; β_Z = 0,5494056410 (Wurzel der Zählgleichung, k908).
- γ_W = γ_L(β_W)·γ_T; γ_Z = γ_L(β_Z)·γ_T; x_W = γ_W/6; x_Z = γ_Z/6.
- Z3 = 0,0395773407; σ_φ primär 1,6e-6 (v5-r03), sekundär 7,8e-7 (H494/k725).
- Zählgleichung: S(γ_L) = Σ_{k=1}^{1500} 2^(1−γ_L·√(k(k+2)/3)); Abweichung |S−1|.
- Skript `k948_op1_z3_gammaw.py` (mpmath 40 Stellen, wie k908/k945), Ausgabe `k948_out.txt` + `k948_daten.json`; Gegenprobe `k948b_gegenprobe.py` (unabhängig, math + Bisektion; Wolfram Engine nicht aktiviert, dokumentiert).

## Frame und Versatz

- Werkzeug: „Zählregeln“ (Matrix 2.2, belegt) — Zählgleichung und γ_L-Readout; H102-Identität Φ_e = π/4 − γ/2, x = γ/6 ist eine M-Ablesung (H633). Rechen-Frame M; Zählgleichung frame-invariant (Zustandszahlen). Kein Transportfaktor; Vergleich in M.
- Offene Wahl: σ_φ — primär 1,6e-6 (v5-r03), sekundär 7,8e-7 (H494); beide gerechnet, Urteil nach primär.

## Hypothesen und Kriterien

- **H673a (numerischer Treffer):** d_W = |Z3 − γ_W/6|/σ_φ (primär σ_φ = 1,6e-6) — Treffer wenn d_W ≤ 3. (Vergleich: d_Z = 7,1785σ aus H670.)
- **H673b (Register-Trägerschaft):** erfüllt gdw. γ_W im Register v5.16.0 als registered/derived vorkommt UND |S(γ_L(β_W)) − 1| ≤ 1e-9 (Zählgleichung). H633: E4, verletzt um 4,7e-4 → b erwartet nicht erfüllt.
- **K0 (Kontrolle):** Reproduktion von H633/H670: γ_W = 0,2374758275, x_W = γ_W/6, d_Z = 7,1785σ, γ* = 6·Z3 = 0,2374640442.
- **K1 (Zufallskontrolle, nach H633 c):** 20 000 x gleichverteilt in [0,035; 0,045] (Saat 673), p2 = Anteil mit |x−Z3|/σ_φ ≤ 2, p_obs = Anteil mit ≤ d_W; Mehrfachtest-Korrektur ×8 Vergleiche (H633: 4 Lesarten × 2 γ). Bericht p2, p_obs, 8·p_obs.

## Urteil nach Wortlaut (vorab)

- **trägt:** a und b erfüllt (Z3 wäre aus registriertem γ_W hergeleitet).
- **trägt teilweise:** genau eines von a, b erfüllt — hier erwartet: a erfüllt (numerisch), b nicht (E4, Zählgleichung verletzt).
- **widerlegt:** a nicht erfüllt.

## Folge, vorab festgelegt

- Auch bei „trägt teilweise“ (a ja, b nein): Z3 bleibt Messzahl, γ_W bleibt E4 (nicht registriert), P8 bleibt gesetzte Relation — kein Seed-Eintrag fällt, Register v5.16.0 unverändert, OP1 lokal geschlossen (v5-r184), global offen. Kein OP wird als geschlossen dargestellt.
