# Vorab H697 + H698 (k972, k973, v5-r212) — Erklärungskandidaten für die γ_Z vs 6φ-Spannung

**Zeitpunkt:** vor der Rechnung, 29.12.2026 (Commit dieses Vorabs).
**Autor:** „ja und auch für Kandidat 2“ — H697: Frame-Transport (Kandidat 1), H698: γ_W-Wandwert (Kandidat 2).
**Blindheit:** teilweise blind — H683 (β via γ_Z), H694 (PDG 2026: K=⅔ z_K=−0,43, H102 z=2,27 widerlegt), H695 (β_sym braucht γ_Z exakt, γ_M*/Z3=6,00175), H696 (0 echte Selektor-Treffer), H633 (γ_W = 0,2374758275, L1–L4, Zählverletzung 4,7e-4, m_τ(γ_W)=1776,997), H416/H417 lagen vor; blind sind die Transport-Abbildungen und der γ_W-Scan.

## Vorwissen geprüft
- γ_Z = 0,2375329580 (Zählregel), 6·Z3 = 0,2374638 (Koide), γ_W = 0,2374758275 (E4, „½ ln 3“), γ_T(½) = ln2/(π√3) = 0,127384023141, β_sym_voll = 0,54940564097452899867, Z3 = φ = 0,0395773.
- Frame-Werkzeug-Matrix: J_B kehrt Δ/Θ-Vorzeichen um (M↔T); Maske D = exp(εW), ε = artanh β_sym = 0,6175296; zwischen M und T **kein kinematischer Faktor**, nur J_B oder Dualitätsdrehung; γ_L = cosh 2η (Energiedichte, belegt), als Lorentz-Faktor Lesart Z1 (gesetzt); β(γ_L) = sqrt((γ_L−1)/(γ_L+1)) (M, T6).
- H633: m_τ(γ_W) = 1776,997 (+0,75σ); γ_W verletzt die Zählgleichung um 4,7·10⁻⁴; L2 (K=⅔) verlangt γ* = 0,237464 ± 1e-5 ≈ 6φ.

## Frame und Versatz (Pflicht)
- Alle γ sind M-Frame-Größen; Transport M↔T nur über J_B (Vorzeichen) oder Maske exp(±εW); kein kinematischer Faktor zwischen M und T (Matrix). Vergleich in M.

## Aufbau
- **K0 (k972/k973):** β(γ_Z/γ_T) reproduziert β_sym_voll auf ≤1e-10; m_τ(6φ) = 1776,968 (z=0,43); γ_T(½) reproduziert.
- **H697 (k972, Kandidat 1 Frame-Transport):** bilde γ_Z unter den bekannten Transport-Operationen ab — J_B (Vorzeichen), Maske exp(±ε), exp(±2ε), γ_Z/γ_L, γ_Z·γ_L, γ_Z·(1±β²), γ_Z−β², γ_Z−ε/γ_L … — Kriterium: |f(γ_Z) − 6φ| ≤ 5e-8. Zusätzlich: Δγ_L = γ_L(γ_Z) − γ_L(6φ) = 5,429e-4 gegen Frame-Größen {β, β², 1/γ_L, ε, ε/γ_L, …} bei 5e-8.
- **H698 (k973, Kandidat 2 γ_W-Brücke):** (a) Zählverletzung reproduzieren: Σ 2·exp(−2π·γ_W·a_j) − 1 (a_j = √(j(j+1)), j=½..) = 4,7e-4? (b) m_τ(γ_W) = 1776,997, z vs PDG 2026 = 0,75; (c) |6φ − γ_W| = 1,196e-5 — gegen Tokens bei 5e-8; (d) kodiert ein Kandidat γ_W (z. B. ln3/…)?

## Hypothesen und Kriterien
- **H697a:** ∃ Transport-Abbildung f aus dem Bestand mit |f(γ_Z) − 6φ| ≤ 5e-8 → Frame-Transport erklärt die Spannung. Sonst widerlegt.
- **H697b:** Δγ_L = 5,429e-4 hat einen Frame-Kandidaten bei 5e-8.
- **H698a:** Zählverletzung γ_W = 4,7e-4 reproduziert (Kontrolle). **H698b:** z(m_τ(γ_W)) = 0,75. **H698c:** |6φ−γ_W| = 1,196e-5 Treffer bei 5e-8?
- Gegenproben k972b/k973b (mpmath 50), vergleich.json je Test.

## Folge, vorab festgelegt
- H697a Treffer: Frame-Transport ist der Selektor → OP1-Schritt (noch nicht OP1-schließend, da Herleitung offen). Kein Treffer: Kandidat 1 widerlegt.
- H698: γ_W bleibt Wandwert-Kandidat (Massen-Seite), verletzt aber die Zählgleichung (4,7e-4) → kein gemeinsamer Wert; Koide 6φ bleibt Massenseite. Seed-Liste/Register unverändert in jedem Fall (beide Tests sind Audits).

## Guard
Register v5.16.0 und Seed-Liste unverändert; veröffentlichte TeX/PDF eingefroren; nichts veröffentlicht; Zenodo nur mit Freigabe des Autors.
