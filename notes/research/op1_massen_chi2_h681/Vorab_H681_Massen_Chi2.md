# Vorab-Notiz H681: Ist β_sym das gemeinsame Massen-χ²-Optimum (argmin von z_e² + z_τ² + z_W²)?

**Stand:** 27.12.2026, vor der Rechnung festgelegt. **Teilweise blind** — Autor „alle drei“ (Kandidat 3 von 3 für OP1 global). H675 testete nur z_W (β_sym m_W-optimum, z_W = −0,13), H677 nur den m_τ-Korridor (z_τ(β_sym) = +2,27σ); blind ist hier das kombinierte χ² über alle vom Modell aus β vorhersagbaren Massen.

## Vorwissen geprüft

- Modell-Massen aus β: γ_L(β) = (1+β²)/(1−β²); m_W(β) = m_Z·γ_L/√(1+γ_L²) mit m_Z = 91,1880 (H271), PDG m_W = 80,3625 ± 0,0077 → z_W. m_τ(β) via H102/k908 ratios (t = (π/4 − γ_L·γ_T/2)/3, γ_T = ln2/(π√3), Wurzel r² mit ratios(r²,t)[0] = m_e/m_μ) → z_τ = (m_τ − 1776,93)/0,09. m_e(β) = ratios[0]·m_μ, PDG m_e = 0,51099895069 ± 1,6e-10 → z_e. m_μ ist Normierung (z_μ ≡ 0, kein Beitrag). m_Z ist Eingabe (H271-Konvention), kein z_Z.
- H675/v5-r190: z_W(β_sym) = −0,1317 (argmin|z_W| = 0,5494290), z_τ(β_sym) = +2,2684; H677/v5-r192: m_τ-2σ-Korridor [0,5491263; 0,5493881] registerweit leer.
- H680/v5-r195: β_sym = β_pair(γ_M/γ_T) auf 2,5e-11.
- Register v5.16.0 für Zufallskontrolle; β_sym_voll = 0,5494056410.

## Aufbau

- χ²(β) = z_W(β)² + z_τ(β)² + z_e(β)² auf dichtem β-Gitter (200 000 in [0,50; 0,60]).
- **H681a:** β* = argmin χ²; Treffer, wenn |β* − β_sym_voll| ≤ 5e-8.
- **H681b:** Δχ² = χ²(β_sym_voll) − χ²_min; Bericht, ob β_sym im 1σ-Kontur (Δχ² ≤ 1) bzw. 2σ (≤ 4) liegt.
- **H681c:** paarweise/gewichtet — argmin |z_W|, argmin |z_τ|, argmin |z_e| einzeln; Bericht der Abstände zu β_sym.
- **K0:** z_W(β_sym) = −0,1317 und z_τ(β_sym) = 2,2684 reproduziert (H675); m_τ-Korridor [0,5491263; 0,5493881] reproduziert (H677).
- **K1:** Zufall — wie viele der 83 numerischen Register-Werte innerhalb 5e-8 von β*? Erwartung.
- Skript `k956_op1_massen_chi2.py` (mpmath 40 für K0, float-Scan) → `k956_out.txt` + `k956_daten.json`; Gegenprobe `k956b_gegenprobe.py` (float, eigene Bisektion; Wolfram Engine nicht aktiviert, dokumentiert).

## Frame und Versatz

- Alles in M; Massenvergleiche gegen PDG-Werte im M-Frame; kein Transportfaktor.

## Folge, vorab festgelegt

- Trifft H681a: β_sym ist gemeinsames χ²-Optimum → OP1 global weiter erhärtet (mit H680). Guard: OP1 nicht „geschlossen“, nur lokal geschlossen (v5-r184).
- Trifft nicht: Bericht, welches β* das χ²-Optimum ist und wie weit von β_sym; OP1 global offen bzgl. Massen-Optimum, H680-Kette bleibt. Seed-Liste/Register unverändert; kein OP geschlossen dargestellt.
